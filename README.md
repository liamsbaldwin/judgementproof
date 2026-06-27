# Judgment Proofing: A Time Series

An empirical study of **the undercapitalization of firms involved in corporate
liability suits**, built as a companion to Lynn LoPucki's *The Death of
Liability* (106 Yale L.J. 1, 1996), James J. White's response (107 Yale L.J.
1363, 1998), and the surrounding debate.

**Read [`WRITEUP.md`](WRITEUP.md) first** — it explains the question, the data,
the methodology, and the findings, and reproduces the figures.

## The headline finding

LoPucki and White can both be right because they measured different things.
Aggregate corporate balance sheets stayed healthy (White), while the *targeted*
judgment proofing of mass-tort defendants industrialized (LoPucki) — running
through exactly the group-internal, bankruptcy-channeling structures LoPucki said
would be invisible in firm-level financials. A valid mesothelioma claim against
Johns-Manville now pays about **5 cents on the scheduled dollar**, down from 100
in 1988.

## Repository layout

```
data/
  raw/         curated source datasets (digitized from the public record)
  processed/   cleaned/derived series (generated)
  SOURCES.md   full per-datum provenance + the data-access caveat
src/
  fetch_live.py     reproducible FRED + SEC EDGAR fetchers (open networks)
  build_datasets.py clean raw data -> processed time series + summary_stats.json
  make_plots.py     render the five figures
figures/       generated PNGs (fig1..fig5)
WRITEUP.md     the analysis and findings
```

## Reproduce

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python src/build_datasets.py   # clean + derive series
python src/make_plots.py        # render figures/
# optional, requires open outbound HTTPS to FRED + SEC:
python src/fetch_live.py --all
```

## Data-access note

This was built in an environment whose egress policy allowed only GitHub and
package registries, so FRED and SEC EDGAR could not be reached at build time
(documented in `data/SOURCES.md`). The analysis therefore rests on the public
legal record of *realized* judgment proofing (bankruptcy trusts, §524(g) trusts,
Texas Two-Step cases) — which is the more direct measure of the thesis — while
`src/fetch_live.py` preserves the live macro/firm-level pipeline for any open
environment.
