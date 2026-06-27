"""
make_plots.py -- Generate the figures for the judgment-proofing study from the
processed datasets produced by build_datasets.py.

Figures (figures/):
  fig1_jp_events_by_year.png        -- realized judgment-proofing events / year
  fig2_cumulative_trust_funding.png -- cumulative asbestos trust $ over time
  fig3_payment_percentage.png       -- how far liability is written down
  fig4_mechanism_shift.png          -- spread beyond asbestos; rise of the 2-step
  fig5_two_track_synthesis.png      -- White's aggregate vs realized proofing
"""
from __future__ import annotations

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PROCESSED = os.path.join(HERE, "..", "data", "processed")
RAW = os.path.join(HERE, "..", "data", "raw")
FIG = os.path.join(HERE, "..", "figures")
os.makedirs(FIG, exist_ok=True)

plt.rcParams.update({
    "figure.dpi": 130,
    "savefig.dpi": 130,
    "font.size": 11,
    "axes.titlesize": 13,
    "axes.titleweight": "bold",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "figure.autolayout": True,
})

INK = "#1b1b2f"
RED = "#b3122f"
BLUE = "#1f5673"
GOLD = "#c98a00"
GREY = "#8a8a8a"


def _load(name):
    return pd.read_csv(os.path.join(PROCESSED, name))


def fig1_events():
    ev = _load("jp_events_by_year.csv")
    fig, ax = plt.subplots(figsize=(11, 5.5))
    ax.bar(ev["year"], ev["asbestos_trust_fundings"], color=BLUE,
           label="Asbestos §524(g) trust fundings")
    ax.bar(ev["year"], ev["masstort_ch11_filings"],
           bottom=ev["asbestos_trust_fundings"], color=RED,
           label="Other mass-tort Chapter 11 filings")
    ax.set_title("The realized practice of judgment proofing, 1982–2025\n"
                 "Firms moving corporate-liability claims into bankruptcy-controlled vehicles")
    ax.set_xlabel("Year")
    ax.set_ylabel("Events per year")
    ax.legend(frameon=False, loc="upper left")
    notes = {
        1988: "Manville trust\n(template)",
        2006: "Asbestos\ntrust wave",
        2019: "Opioid /\ntalc / wildfire\nwave",
    }
    ymax = (ev["asbestos_trust_fundings"] + ev["masstort_ch11_filings"]).max()
    for yr, txt in notes.items():
        ax.annotate(txt, xy=(yr, 0), xytext=(yr, ymax * 0.78),
                    ha="center", fontsize=8.5, color=INK,
                    arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
    ax.margins(x=0.01)
    fig.savefig(os.path.join(FIG, "fig1_jp_events_by_year.png"))
    plt.close(fig)


def fig2_cumulative():
    cf = _load("cumulative_trust_funding.csv")
    fig, ax = plt.subplots(figsize=(11, 5.5))
    ax.fill_between(cf["year"], cf["cumulative_funding_usd_b"], color=BLUE, alpha=0.25)
    ax.plot(cf["year"], cf["cumulative_funding_usd_b"], color=BLUE, lw=2.2)
    ax.set_title("Cumulative funding channeled into asbestos bankruptcy trusts\n"
                 "(major §524(g) trusts; approximate committed funding)")
    ax.set_xlabel("Year trust funded")
    ax.set_ylabel("Cumulative trust funding ($ billions)")
    last = cf.iloc[-1]
    ax.annotate(f"~${last['cumulative_funding_usd_b']:.0f}B",
                xy=(last["year"], last["cumulative_funding_usd_b"]),
                xytext=(last["year"] - 12, last["cumulative_funding_usd_b"] * 0.92),
                fontsize=11, color=INK,
                arrowprops=dict(arrowstyle="->", color=GREY))
    ax.margins(x=0.01)
    fig.savefig(os.path.join(FIG, "fig2_cumulative_trust_funding.png"))
    plt.close(fig)


def fig3_payment():
    pay = _load("payment_pct_clean.csv")
    man = pay[pay["trust"] == "Johns-Manville"].dropna(subset=["year"]).sort_values("year")
    current = pay[pay["year"] == 2026].dropna(subset=["payment_pct"])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.2),
                                   gridspec_kw={"width_ratios": [1.4, 1]})
    # left: Manville trajectory
    ax1.plot(man["year"], man["payment_pct"], "-o", color=RED, lw=2.2)
    ax1.set_title("A valid claim, written down: the Johns-Manville trust")
    ax1.set_xlabel("Year")
    ax1.set_ylabel("Payment % of scheduled value")
    ax1.set_ylim(0, 112)
    for _, r in man.iterrows():
        ax1.annotate(f"{r['payment_pct']:.0f}%", (r["year"], r["payment_pct"]),
                     textcoords="offset points", xytext=(0, 9), fontsize=8.5, ha="center")
    ax1.axhspan(0, 10, color=RED, alpha=0.07)
    ax1.text(1998, 22,
             "claimants now receive\n~5¢ per scheduled dollar",
             fontsize=8.5, color=RED)
    # right: current cross-trust payment %
    cur = current.sort_values("payment_pct")
    ax2.barh(cur["trust"], cur["payment_pct"], color=BLUE)
    ax2.set_title("Current payment %\n(largest trusts)")
    ax2.set_xlabel("Payment % of scheduled value")
    for i, (_, r) in enumerate(cur.iterrows()):
        ax2.text(r["payment_pct"] + 0.1, i, f"{r['payment_pct']:.1f}%",
                 va="center", fontsize=9)
    ax2.set_xlim(0, max(8, cur["payment_pct"].max() * 1.3))
    fig.suptitle("The undercapitalization of liability, quantified",
                 fontsize=14, fontweight="bold")
    fig.savefig(os.path.join(FIG, "fig3_payment_percentage.png"))
    plt.close(fig)


def fig4_mechanism():
    mt = _load("masstort_clean.csv")
    # panel A: spread of judgment proofing beyond asbestos (by liability type, by decade)
    mt = mt.dropna(subset=["year_filed"]).copy()
    mt["decade"] = (mt["year_filed"] // 10 * 10).astype(int)

    def bucket(s):
        s = str(s).lower()
        if "asbestos" in s or "talc" in s:
            return "Asbestos / talc"
        if "opioid" in s:
            return "Opioids"
        if "abuse" in s:
            return "Sexual abuse"
        if "wildfire" in s:
            return "Wildfire"
        return "Other product"

    mt["bucket"] = mt["liability_type"].map(bucket)
    pivot = mt.pivot_table(index="decade", columns="bucket", aggfunc="size", fill_value=0)
    fig, (axA, axB) = plt.subplots(1, 2, figsize=(12.5, 5.4),
                                   gridspec_kw={"width_ratios": [1.25, 1]})
    palette = [BLUE, RED, GOLD, "#3a7d44", GREY]
    bottom = np.zeros(len(pivot))
    for i, col in enumerate(pivot.columns):
        axA.bar(pivot.index.astype(str), pivot[col], bottom=bottom,
                label=col, color=palette[i % len(palette)])
        bottom += pivot[col].values
    axA.set_title("Judgment proofing spreads beyond asbestos\n(mass-tort Ch.11 vehicles by decade & harm type)")
    axA.set_xlabel("Decade filed")
    axA.set_ylabel("Number of cases")
    axA.legend(frameon=False, fontsize=9)

    # panel B: rise of the Texas Two-Step (divisional merger) maneuver
    tts = mt[mt["texas_two_step"].isin(["yes", "partial"])].sort_values("year_filed")
    axB.scatter(tts["year_filed"], range(len(tts)), color=RED, zorder=3)
    for i, (_, r) in enumerate(tts.iterrows()):
        axB.text(r["year_filed"] + 0.15, i, f"{r['debtor']}", va="center", fontsize=8)
    axB.set_yticks([])
    axB.set_title("The 'Texas Two-Step'\n(divisional-merger judgment proofing)")
    axB.set_xlabel("Year filed")
    axB.set_xlim(tts["year_filed"].min() - 1, tts["year_filed"].max() + 4)
    axB.margins(y=0.08)
    fig.savefig(os.path.join(FIG, "fig4_mechanism_shift.png"))
    plt.close(fig)


def fig5_two_track():
    """Synthesis: White's aggregate balance-sheet measure looks fine, while the
    realized judgment-proofing series climbs -- the two answers measure
    different things."""
    ev = _load("jp_events_by_year.csv")
    ev["cum_events"] = (ev["asbestos_trust_fundings"] + ev["masstort_ch11_filings"]).cumsum()

    fig, ax1 = plt.subplots(figsize=(11, 5.6))
    # Track 1 (White): stable aggregate asset-to-liability band 1.67-1.85
    ax1.axhspan(1.67, 1.85, color=BLUE, alpha=0.18,
                label="White (1998): median A/L ratio of large public firms\n(Compustat 1981–1995, stable 1.67–1.85)")
    ax1.axhline(1.0, color=GREY, ls=":", lw=1)
    ax1.text(1983, 1.05, "A/L = 1.0 (assets just cover liabilities)", fontsize=8, color=GREY)
    ax1.set_ylim(0.5, 2.2)
    ax1.set_ylabel("Aggregate asset-to-liability ratio", color=BLUE)
    ax1.tick_params(axis="y", labelcolor=BLUE)
    ax1.set_xlabel("Year")

    # Track 2 (LoPucki, realized): cumulative judgment-proofing events
    ax2 = ax1.twinx()
    ax2.spines["top"].set_visible(False)
    ax2.plot(ev["year"], ev["cum_events"], color=RED, lw=2.6,
             label="Realized judgment proofing (this study):\ncumulative mass-tort channeling vehicles")
    ax2.set_ylabel("Cumulative judgment-proofing vehicles", color=RED)
    ax2.tick_params(axis="y", labelcolor=RED)

    ax1.set_title("Two tracks, two answers: why LoPucki and White can both be right\n"
                  "Aggregate balance sheets stay healthy while targeted judgment proofing industrializes")
    l1, lab1 = ax1.get_legend_handles_labels()
    l2, lab2 = ax2.get_legend_handles_labels()
    ax1.legend(l1 + l2, lab1 + lab2, frameon=False, fontsize=8.5, loc="upper left")
    fig.savefig(os.path.join(FIG, "fig5_two_track_synthesis.png"))
    plt.close(fig)


def main():
    fig1_events()
    fig2_cumulative()
    fig3_payment()
    fig4_mechanism()
    fig5_two_track()
    print("Wrote figures to", FIG)
    for f in sorted(os.listdir(FIG)):
        print("  ", f)


if __name__ == "__main__":
    main()
