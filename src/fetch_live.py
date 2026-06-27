"""
fetch_live.py -- Reproducible live data fetchers for the judgment-proofing study.

These functions pull the "first-best" quantitative inputs directly from public
APIs:

  * FRED (Federal Reserve Z.1 Financial Accounts) -- macro nonfinancial
    corporate leverage, 1945-present.
  * SEC EDGAR XBRL "frames" API -- firm-level balance-sheet items, which let
    you replicate and extend James White's Compustat asset-to-liability and
    secured-debt analysis using public-domain data, 2009-present.

They are intentionally dependency-light (requests + pandas) and write tidy CSVs
into data/processed/.

NOTE: In the environment where this repository was built, outbound HTTPS was
restricted to GitHub + package registries by an organizational egress policy,
so fred.stlouisfed.org and data.sec.gov returned HTTP 403 and these fetchers
could not run. They are provided for full reproducibility in any environment
with open network access. The committed analysis (build_datasets.py /
make_plots.py) does NOT depend on them -- it runs on the curated public-record
datasets in data/raw/.

Usage:
    python src/fetch_live.py --fred
    python src/fetch_live.py --sec --year 2020
    python src/fetch_live.py --all
"""
from __future__ import annotations

import argparse
import io
import os
import time

import pandas as pd
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
PROCESSED = os.path.join(HERE, "..", "data", "processed")
UA = {"User-Agent": "judgment-proofing-research (contact: researcher@example.com)"}

# ---------------------------------------------------------------------------
# FRED: macro nonfinancial corporate leverage
# ---------------------------------------------------------------------------
# Series chosen to operationalize LoPucki's macro prediction (rising reliance
# on debt that crowds out the residual available to involuntary/tort creditors)
# and White's counter (aggregate balance sheets stay healthy).
FRED_SERIES = {
    "BCNSDODNS": "nonfin_business_debt_securities_and_loans_$B",
    "NCBCMDPMVCE": "nonfin_corp_debt_pct_of_equity_mktval",
    "BOGZ1FL104104016A": "nonfin_corp_debt_pct_of_net_worth",
    "NCBDBIQ027S": "nonfin_corp_debt_securities_$M",
    "TNWMVBSNNCB": "nonfin_corp_net_worth_mktval_$B",
}


def fetch_fred_series(series_id: str) -> pd.DataFrame:
    """Download one FRED series as a tidy (date, value) DataFrame."""
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"
    r = requests.get(url, headers=UA, timeout=60)
    r.raise_for_status()
    df = pd.read_csv(io.StringIO(r.text))
    df.columns = ["date", "value"]
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    df["series_id"] = series_id
    return df.dropna(subset=["value"])


def fetch_all_fred() -> pd.DataFrame:
    frames = []
    for sid, label in FRED_SERIES.items():
        print(f"[FRED] {sid} ({label}) ...")
        d = fetch_fred_series(sid)
        d["label"] = label
        frames.append(d)
        time.sleep(0.5)
    out = pd.concat(frames, ignore_index=True)
    os.makedirs(PROCESSED, exist_ok=True)
    path = os.path.join(PROCESSED, "fred_nonfinancial_leverage.csv")
    out.to_csv(path, index=False)
    print(f"[FRED] wrote {path} ({len(out)} rows)")
    return out


# ---------------------------------------------------------------------------
# SEC EDGAR: firm-level balance-sheet items (White replication, 2009-present)
# ---------------------------------------------------------------------------
# The XBRL "frames" API returns one reported value of a concept per filer for a
# given period -- a cross-section of the entire reporting universe in one call.
# Pulling Assets and Liabilities for each year-end lets you compute the
# distribution of the asset-to-liability ratio across thousands of public firms
# and watch whether its lower tail (the judgment-proof zone) thickens over time.
SEC_FRAMES = "https://data.sec.gov/api/xbrl/frames/us-gaap/{concept}/USD/CY{year}Q4I.json"


def fetch_sec_concept(concept: str, year: int) -> pd.DataFrame:
    url = SEC_FRAMES.format(concept=concept, year=year)
    r = requests.get(url, headers=UA, timeout=60)
    r.raise_for_status()
    data = r.json()["data"]
    df = pd.DataFrame(data)[["cik", "entityName", "val"]]
    df = df.rename(columns={"val": concept})
    return df


def build_sec_al_ratio(year: int) -> pd.DataFrame:
    """Asset-to-liability ratio cross-section for one fiscal year-end."""
    assets = fetch_sec_concept("Assets", year)
    liabs = fetch_sec_concept("Liabilities", year)
    df = assets.merge(liabs, on=["cik", "entityName"], how="inner")
    df = df[df["Liabilities"] > 0].copy()
    df["asset_to_liability"] = df["Assets"] / df["Liabilities"]
    df["year"] = year
    os.makedirs(PROCESSED, exist_ok=True)
    path = os.path.join(PROCESSED, f"sec_al_ratio_{year}.csv")
    df.to_csv(path, index=False)
    print(f"[SEC] {year}: {len(df)} firms -> {path}")
    return df


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fred", action="store_true")
    ap.add_argument("--sec", action="store_true")
    ap.add_argument("--year", type=int, default=2020)
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    if args.all or args.fred:
        fetch_all_fred()
    if args.all or args.sec:
        for y in ([args.year] if not args.all else range(2010, 2025)):
            try:
                build_sec_al_ratio(y)
            except Exception as e:  # noqa: BLE001
                print(f"[SEC] {y} failed: {e}")
    if not (args.fred or args.sec or args.all):
        ap.print_help()


if __name__ == "__main__":
    main()
