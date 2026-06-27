"""
build_datasets.py -- Load the curated public-record raw data, clean it, and
derive the judgment-proofing time series consumed by make_plots.py.

Outputs (data/processed/):
  * asbestos_trusts_clean.csv         -- cleaned trust roster
  * jp_events_by_year.csv             -- judgment-proofing events per year
  * cumulative_trust_funding.csv      -- cumulative asbestos trust $ over time
  * masstort_clean.csv                -- cleaned modern mass-tort roster
  * texas_two_step.csv                -- divisional-merger cases
  * payment_pct_clean.csv             -- payment-percentage panel
  * summary_stats.json                -- headline numbers for the writeup
"""
from __future__ import annotations

import json
import os

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "data", "raw")
PROCESSED = os.path.join(HERE, "..", "data", "processed")
os.makedirs(PROCESSED, exist_ok=True)


def _p(name: str) -> str:
    return os.path.join(PROCESSED, name)


def load_raw() -> dict[str, pd.DataFrame]:
    return {
        "asbestos": pd.read_csv(os.path.join(RAW, "asbestos_524g_trusts.csv")),
        "masstort": pd.read_csv(os.path.join(RAW, "modern_masstort_bankruptcies.csv")),
        "payment": pd.read_csv(os.path.join(RAW, "trust_payment_percentages.csv")),
        "white": pd.read_csv(os.path.join(RAW, "white_compustat_findings.csv")),
        "macro": pd.read_csv(os.path.join(RAW, "macro_nonfinancial_leverage.csv")),
    }


def clean_asbestos(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    for c in ("ch11_filing_year", "trust_year"):
        df[c] = pd.to_numeric(df[c], errors="coerce").astype("Int64")
    df["total_funding_usd_b"] = pd.to_numeric(df["total_funding_usd_b"], errors="coerce")
    df["current_payment_pct"] = pd.to_numeric(df["current_payment_pct"], errors="coerce")
    # lag from Ch.11 filing to a funded trust -- a measure of how long claimants wait
    df["years_filing_to_trust"] = (df["trust_year"] - df["ch11_filing_year"]).astype("Int64")
    df.to_csv(_p("asbestos_trusts_clean.csv"), index=False)
    return df


def clean_masstort(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["year_filed"] = pd.to_numeric(df["year_filed"], errors="coerce").astype("Int64")
    df["vehicle_amount_usd_b"] = pd.to_numeric(df["vehicle_amount_usd_b"], errors="coerce")
    df["texas_two_step"] = df["texas_two_step"].str.strip().str.lower()
    df.to_csv(_p("masstort_clean.csv"), index=False)
    tts = df[df["texas_two_step"].isin(["yes", "partial"])].copy()
    tts.to_csv(_p("texas_two_step.csv"), index=False)
    return df


def build_events_by_year(asb: pd.DataFrame, mt: pd.DataFrame) -> pd.DataFrame:
    """A unified annual count of realized judgment-proofing events.

    Two complementary event clocks:
      - asbestos trust *fundings* by trust_year (when claimants' recovery got
        fixed at the trust's payment percentage), and
      - mass-tort Chapter 11 *filings* by year (when liability was moved into a
        bankruptcy-controlled vehicle).
    """
    asb_year = (
        asb.dropna(subset=["trust_year"])
        .groupby("trust_year")
        .size()
        .rename("asbestos_trust_fundings")
    )
    mt_year = (
        mt.dropna(subset=["year_filed"])
        .groupby("year_filed")
        .size()
        .rename("masstort_ch11_filings")
    )
    tts_year = (
        mt[mt["texas_two_step"].isin(["yes", "partial"])]
        .dropna(subset=["year_filed"])
        .groupby("year_filed")
        .size()
        .rename("texas_two_step_filings")
    )
    years = range(1982, 2026)
    out = pd.DataFrame(index=years)
    out.index.name = "year"
    for s in (asb_year, mt_year, tts_year):
        out = out.join(s)
    out = out.fillna(0).astype(int)
    out["total_jp_events"] = out["asbestos_trust_fundings"] + out["masstort_ch11_filings"]
    out = out.reset_index()
    out.to_csv(_p("jp_events_by_year.csv"), index=False)
    return out


def build_cumulative_funding(asb: pd.DataFrame) -> pd.DataFrame:
    d = asb.dropna(subset=["trust_year"]).sort_values("trust_year")
    by_year = (
        d.groupby("trust_year")["total_funding_usd_b"]
        .sum(min_count=1)
        .reindex(range(int(d["trust_year"].min()), 2026))
        .fillna(0)
    )
    cum = by_year.cumsum()
    out = pd.DataFrame({
        "year": by_year.index,
        "annual_funding_usd_b": by_year.values,
        "cumulative_funding_usd_b": cum.values,
    })
    out.to_csv(_p("cumulative_trust_funding.csv"), index=False)
    return out


def clean_payment(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["year"] = pd.to_numeric(df["year"], errors="coerce").astype("Int64")
    df["payment_pct"] = pd.to_numeric(df["payment_pct"], errors="coerce")
    df.to_csv(_p("payment_pct_clean.csv"), index=False)
    return df


def summarize(asb, mt, events, cumfund, pay) -> dict:
    manville = pay[(pay["trust"] == "Johns-Manville")].sort_values("year")
    decade = events.copy()
    decade["decade"] = (decade["year"] // 10) * 10
    by_decade = decade.groupby("decade")["total_jp_events"].sum().to_dict()
    summary = {
        "n_asbestos_trusts": int(asb.shape[0]),
        "total_asbestos_trust_funding_usd_b": round(float(asb["total_funding_usd_b"].sum()), 1),
        "first_trust_year": int(asb["trust_year"].min()),
        "median_years_filing_to_trust": float(asb["years_filing_to_trust"].dropna().median()),
        "n_modern_masstort_cases": int(mt.shape[0]),
        "n_texas_two_step": int((mt["texas_two_step"].isin(["yes", "partial"])).sum()),
        "modern_settlement_total_usd_b": round(float(mt["vehicle_amount_usd_b"].sum()), 1),
        "manville_payment_pct_first": float(manville["payment_pct"].iloc[0]) if len(manville) else None,
        "manville_payment_pct_latest": float(manville["payment_pct"].iloc[-1]) if len(manville) else None,
        "cumulative_trust_funding_usd_b": round(float(cumfund["cumulative_funding_usd_b"].iloc[-1]), 1),
        "jp_events_by_decade": {int(k): int(v) for k, v in by_decade.items()},
        "current_payment_pct_examples": {
            row["trust"]: float(row["payment_pct"])
            for _, row in pay[pay["year"] == 2026].iterrows()
        },
    }
    with open(_p("summary_stats.json"), "w") as f:
        json.dump(summary, f, indent=2)
    return summary


def main() -> None:
    raw = load_raw()
    asb = clean_asbestos(raw["asbestos"])
    mt = clean_masstort(raw["masstort"])
    pay = clean_payment(raw["payment"])
    events = build_events_by_year(asb, mt)
    cumfund = build_cumulative_funding(asb)
    summary = summarize(asb, mt, events, cumfund, pay)
    print(json.dumps(summary, indent=2))
    print("\nWrote processed datasets to", PROCESSED)


if __name__ == "__main__":
    main()
