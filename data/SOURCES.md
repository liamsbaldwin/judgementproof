# Data Sources & Provenance

This file documents the provenance of every dataset in `data/raw/`. Read it
alongside `WRITEUP.md`, which explains the methodology and the reasoning behind
the data-collection choices.

## A note on how these data were collected

The intended "first-best" pipeline for this project pulls firm-level and
macro data live from two public APIs:

- **FRED** (Federal Reserve Economic Data) for the Fed's Z.1 Financial
  Accounts series on nonfinancial corporate leverage, and
- **SEC EDGAR** (the XBRL `frames` and `companyconcept` APIs) for firm-level
  balance-sheet items (Assets, Liabilities, secured debt, etc.) to replicate
  and extend James White's Compustat analysis.

That fetch code is implemented and documented in `src/fetch_live.py`. It runs
in any environment with open outbound HTTPS.

**In the execution environment where this project was actually built, outbound
network access was restricted by an organizational egress policy to GitHub and
package registries only.** `fred.stlouisfed.org`, `data.sec.gov`,
`www.sec.gov`, `gao.gov`, and similar hosts returned `403` at the proxy and
could not be reached. This is documented rather than hidden because it directly
shaped the design: instead of bulk-downloading firm panels, the analysis is
built on **the public legal/regulatory record of judgment proofing as it was
actually realized** — bankruptcy filings, §524(g) asbestos trusts, and
divisional-merger ("Texas Two-Step") cases — which is the single most direct,
on-thesis measure of "the undercapitalization of firms involved in corporate
liability suits," and which can be reconstructed from the published record.

Every figure below was cross-checked against multiple public sources. Where a
dollar amount is approximate or sources disagree, the row carries an
`amount_confidence` flag (`high`/`med`/`low`) and the analysis relies on
quantities that are robust to small per-entity errors (counts per year,
cumulative funding, payment percentages).

---

## 1. `asbestos_524g_trusts.csv`

Major U.S. asbestos personal-injury bankruptcy trusts established under (or as
predecessors to) 11 U.S.C. § 524(g). One row per trust: the corporate
defendant, the Chapter 11 filing year, the year the trust became funded/
operational, approximate total funding, and the current scheduled-value payment
percentage where reported.

- This is a **curated set of the major trusts**, not an exhaustive census of all
  60+ trusts. The included trusts hold the large majority of the ~$30B in
  aggregate trust assets, so the time distribution and cumulative-funding
  series are representative.
- `trust_year` is the year the trust was funded/operational, which is distinct
  from (and usually several years after) the Ch.11 filing year.

Primary sources cross-checked:
- U.S. GAO, *Asbestos Injury Compensation: The Role and Administration of
  Asbestos Trusts*, GAO-11-819 (2011) — roster and establishment years.
- RAND Institute for Civil Justice: Dixon & McGovern, *Asbestos Bankruptcy
  Trusts: An Overview of Trust Structure and Activity* (TR872, 2010) and
  *Asbestos Bankruptcy Trusts and Tort Compensation* (MG1104, 2011).
- U.S. Chamber Institute for Legal Reform, *Dubious Distribution: Asbestos
  Bankruptcy Trust Assets and Compensation* (2020).
- WikiMesothelioma 524(g) trust pages (current payment percentages and
  scheduled values).

## 2. `modern_masstort_bankruptcies.csv`

Major mass-tort Chapter 11 cases that channel tort liability into a settlement
or §524(g)-style trust, 1982–2024, plus the divisional-merger ("Texas
Two-Step") cases. Includes pre-1996 cases (A.H. Robins/Dalkon Shield, Johns-
Manville, Dow Corning) that were part of the factual backdrop to LoPucki's
1996 article, so the series spans the full debate window.

Sources cross-checked: court dockets and reporting summarized via public
sources; RAND, *Bankruptcy and Mass Torts After Harrington v. Purdue*
(RRA3790-1, 2024); Skadden, *Mass Tort Bankruptcy Settlements in Purdue's Wake*
(2025); Wikipedia "Texas two-step bankruptcy"; Wake Forest Law Review,
*Don't Mess with Texas(?): Analyzing the Texas Two-Step Bankruptcies* (2025);
state AG and trust-administration (Kroll) settlement notices.

## 3. `trust_payment_percentages.csv`

Scheduled-value payment percentages over time. The payment percentage is the
fraction of a trust's posted "scheduled value" for a disease that a qualifying
claimant actually receives; it is the cleanest single measure of how far a
valid tort claim is written down once liability has been channeled into a
trust.

Sources: RAND MG1104 (2010 median ~25% across the 26 largest trusts; range
1.1%–100%); WikiMesothelioma trust pages (current percentages: Johns-Manville
~5.1%, Owens Corning ~4.7%, Babcock & Wilcox ~4.7%); Johns-Manville trust
history (opened ~100% in 1988, payments paused twice, reduced to ~5%).

## 4. `white_compustat_findings.csv`

The empirical figures James J. White reported in *Corporate Judgment Proofing:
A Response to Lynn LoPucki's The Death of Liability*, 107 Yale L.J. 1363 (1998),
based on Compustat data 1981–1995. Stored as the discrete summary statistics
White reported (median asset-to-liability ratio band 1.67–1.85; ~174% assets
per dollar of liabilities for large firms in 1995; secured debt ~1% of median
assets; widespread liability insurance). No annual series is fabricated — only
the values White actually reported are recorded.

## 5. `macro_nonfinancial_leverage.csv`

Documented anchor values for U.S. nonfinancial corporate/business leverage from
the Federal Reserve Z.1 Financial Accounts (current release, 2026Q1: total
nonfinancial business debt ~$22.2T). The full historical series (1945–present)
are fetched live by `src/fetch_live.py` from FRED:
`BCNSDODNS` (debt securities and loans), `NCBCMDPMVCE` (debt as % of market
value of equities), `BOGZ1FL104104016A` (debt as % of net worth),
`NCBDBIQ027S` (debt securities outstanding). These could not be downloaded in
the build environment (egress policy); the code is provided for reproducibility.

---

## Key literature (for `WRITEUP.md`)

- Lynn M. LoPucki, *The Death of Liability*, 106 Yale L.J. 1 (1996).
- James J. White, *Corporate Judgment Proofing: A Response to Lynn LoPucki's
  The Death of Liability*, 107 Yale L.J. 1363 (1998).
- Lynn M. LoPucki, *Virtual Judgment Proofing: A Rejoinder*, 107 Yale L.J. 1413
  (1998).
- Steven L. Schwarcz, *The Inherent Irrationality of Judgment Proofing*, 52
  Stan. L. Rev. 1 (1999), with LoPucki's reply *The Irrefutable Logic of
  Judgment Proofing* and Schwarcz's rejoinder.
