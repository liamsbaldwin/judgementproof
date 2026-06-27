# The Death of Liability, Thirty Years On: A Time Series of Judgment Proofing

*An empirical companion to Lynn LoPucki's* The Death of Liability *(1996), James
J. White's response (1998), and the surrounding debate.*

---

## 1. Abstract

In 1996 Lynn LoPucki argued that the American system of civil liability was
dying: firms were learning to arrange their affairs so that, when a tort
judgment finally arrived, there would be nothing left to collect. James White
answered in 1998 with Compustat data showing healthy, stable corporate balance
sheets and concluded the trend was "fictional." This project builds a time
series to adjudicate that debate with thirty additional years of evidence.

The central design choice is to measure judgment proofing **where it is actually
realized** — in the bankruptcy and trust system — rather than where White looked,
on the consolidated balance sheets of going concerns. Using the public legal
record, I assemble a 1982–2025 series of the vehicles through which firms facing
mass corporate-liability suits move those claims into undercapitalized entities:
asbestos §524(g) trusts, modern mass-tort Chapter 11 settlement trusts, and the
divisional-merger ("Texas Two-Step") cases.

The finding is a synthesis that the original debate could not see. **Both men
were right, because they were measuring different things.** Aggregate balance
sheets did *not* deteriorate (White wins on his own terms), yet the targeted
judgment proofing of liability defendants has *industrialized* (LoPucki's
mechanism is plainly operating) — and it now runs through exactly the structural,
group-level channel that LoPucki said in his rejoinder would be invisible in
firm-level financial data. The clearest single number: a worker with a valid
mesothelioma claim against Johns-Manville, the archetype, now collects about
**5 cents on the scheduled dollar**, down from 100 cents in 1988.

---

## 2. The debate

**LoPucki, *The Death of Liability*, 106 Yale L.J. 1 (1996).** LoPucki argued
that liability is collapsing because the cost of becoming judgment proof has
fallen far enough that it is now rational for ordinary firms. He grouped the
techniques into four families:

1. **Secured debt** — encumber every asset so that a secured lender (often an
   affiliate) stands ahead of any future tort judgment creditor.
2. **Ownership** — scatter assets across subsidiaries and securitization
   vehicles so the operating entity that incurs the liability owns little.
3. **Exemption** — exploit statutory exemptions and asset forms that are hard
   to reach.
4. **Foreign havens** — move value beyond the practical reach of U.S. courts.

His prediction was dynamic: computerization lowers transaction costs → adoption
spreads → the cultural and political stigma erodes → the system fails.

**White, *Corporate Judgment Proofing: A Response*, 107 Yale L.J. 1363 (1998).**
White ran the numbers. Using Compustat for 1981–1995 he found:

- the median asset-to-liability ratio of large public firms stayed in a stable
  band of roughly **1.67–1.85** — no downward drift toward the judgment-proof
  zone;
- large firms held about **174% of assets per dollar of liabilities** in 1995;
- **secured debt was only about 1%** of the median firm's assets; and
- most large firms carried **liability insurance**.

He concluded LoPucki's trend was "fictional."

**LoPucki, *Virtual Judgment Proofing: A Rejoinder*, 107 Yale L.J. 1413 (1998).**
LoPucki's reply is the hinge of this whole project. He argued White was looking
in the wrong place: judgment proofing of large companies *would not show up in
Compustat*, because (a) it is not primarily accomplished through secured debt or
leasing, and (b) Compustat aggregates data **by corporate group**, so isolating
a liability in an asset-poor subsidiary nets out at the consolidated level. In
other words, the maneuver is structural and intra-group, and the very data White
trusted is blind to it by construction.

**Schwarcz, *The Inherent Irrationality of Judgment Proofing*, 52 Stan. L. Rev.
1 (1999)** (with LoPucki's reply and Schwarcz's rejoinder) added the economic
objection: arm's-length asset sales return value to the firm, and the costs of
proofing (taxes, publicity, personal and criminal exposure) make wholesale
proofing irrational. The distinction that survives is **arm's-length vs.
non-arm's-length** — and, as we will see, the modern divisional-merger maneuver
is precisely a *non*-arm's-length transaction designed to dodge that objection.

---

## 3. The measurement problem (and how it dictates the design)

The debate is, at bottom, a disagreement about **what to measure**. White
measured the *capacity* to pay on the balance sheets of living firms. LoPucki
said the action is in the *structure* and only becomes visible when liability
actually crystallizes. A time series meant to settle this has to confront three
facts:

1. **Going-concern balance sheets are the wrong instrument for LoPucki's claim.**
   A firm that has perfectly judgment-proofed a tort claim — by parking it in a
   thin subsidiary it will later put into bankruptcy — can still show a pristine
   consolidated A/L ratio right up until the day it files. White's healthy
   aggregates are therefore *consistent with* LoPucki being right; they cannot
   refute him. This is LoPucki's rejoinder, and it is methodologically correct.

2. **The realized outcome is observable.** When judgment proofing *succeeds*, it
   leaves a public record: a bankruptcy filing, a channeling injunction, a trust
   with a posted "payment percentage." That record is the natural place to build
   a time series of judgment proofing as actually practiced against liability
   plaintiffs.

3. **The payment percentage is a direct undercapitalization metric.** A §524(g)
   trust publishes a "scheduled value" for each disease and a "payment
   percentage" — the fraction of scheduled value a qualifying claimant actually
   receives. A payment percentage of 5% is a 95% write-down of a *valid* claim.
   This is "the death of liability" expressed as a number.

So the empirical core is a **realized-judgment-proofing series**: the rate,
scale, and depth at which firms facing corporate-liability suits move those
claims into undercapitalized vehicles, 1982–2025. White's aggregate measure is
retained as a second track, for contrast.

### A candid note on data access

The first-best version of this study also pulls (a) the Fed's Z.1 nonfinancial
corporate leverage series from FRED and (b) a firm-level asset-to-liability
panel from the SEC EDGAR XBRL API, to extend White's Compustat exercise to 2025
with public-domain data. That fetch code is written and committed
(`src/fetch_live.py`) and runs anywhere with open networking.

**It did not run in the environment where this project was built.** Outbound
HTTPS there was restricted by an organizational egress policy to GitHub and
package registries; `fred.stlouisfed.org`, `data.sec.gov`, and similar hosts
returned `403` at the proxy. Rather than fake a smooth macro series, I (i) kept
the live-fetch code for reproducibility, (ii) recorded only the macro values I
could document and cite, and (iii) built the analysis on the public legal record
of realized judgment proofing — which, as Section 3 argues, is the *more*
on-thesis measure anyway. Full provenance for every datum is in
[`data/SOURCES.md`](data/SOURCES.md).

---

## 4. Data and methods

Three curated datasets, all reconstructed from the public legal/regulatory
record and cross-checked across multiple sources (GAO-11-819; RAND TR872 and
MG1104; the U.S. Chamber ILR *Dubious Distribution* report; court dockets;
trust-administration disclosures; WikiMesothelioma trust pages). See
`data/SOURCES.md` for citations and confidence flags.

| Dataset | Rows | What it captures |
|---|---|---|
| `asbestos_524g_trusts.csv` | 38 major trusts | Defendant, Ch.11 filing year, trust funding year, approx. funding, current payment % |
| `modern_masstort_bankruptcies.csv` | 24 cases | Mass-tort Ch.11 vehicles 1982–2024 (opioids, talc, abuse, wildfire, earplugs) + Texas Two-Step flag |
| `trust_payment_percentages.csv` | panel | Payment % of scheduled value over time |

Supporting, documented-only: `white_compustat_findings.csv` (White's reported
statistics, not a fabricated series) and `macro_nonfinancial_leverage.csv`
(Fed Z.1 anchor values; full series via `fetch_live.py`).

**Pipeline.** `build_datasets.py` cleans the raw files and derives the time
series (events per year, cumulative funding, the payment-percentage panel, and a
`summary_stats.json`). `make_plots.py` renders the five figures. Everything is
reproducible with `pip install -r requirements.txt && python src/build_datasets.py
&& python src/make_plots.py`.

**What is robust vs. approximate.** Individual trust dollar amounts are
approximate and flagged (`amount_confidence`); sources disagree at the
single-trust level. The analysis therefore leans on quantities that are robust
to small per-entity error: **counts per year**, **cumulative funding**, and
**payment percentages**. The curated roster covers the major trusts holding the
large majority of aggregate trust dollars; it is not a census of all 60+ trusts.

---

## 5. Findings

### 5.1 Judgment proofing became an institution (Figure 1)

![Figure 1](figures/fig1_jp_events_by_year.png)

The realized-judgment-proofing event count is essentially zero before
Johns-Manville's 1988 trust, then recurs in waves: an asbestos build-out cresting
in the 2000–2006 reorganizations, and a second, broader wave from ~2017 driven
by opioids, talc, sexual-abuse, and wildfire cases. Counting events by decade:
**4 (1980s) → 12 (1990s) → 16 (2000s) → 17 (2010s) → 13 (2020s, partial).** What
began as an asbestos-specific improvisation has become a standing feature of how
large liability is resolved. This is the *adoption-and-normalization* dynamic
LoPucki predicted, even if the dominant *mechanism* turned out to be bankruptcy
channeling rather than the secured-debt route he emphasized in 1996.

### 5.2 The scale is enormous (Figure 2)

![Figure 2](figures/fig2_cumulative_trust_funding.png)

Cumulative funding committed to the major asbestos trusts climbs to roughly
**$40 billion** (the commonly cited ~$30B figure refers to *current* assets, net
of decades of payouts). Whatever the exact figure, the order of magnitude makes
the point: tens of billions of dollars of tort liability have been routed out of
the tort system and into trusts that pay fractions on the dollar.

### 5.3 The undercapitalization, quantified (Figure 3)

![Figure 3](figures/fig3_payment_percentage.png)

This is the heart of the matter. The Johns-Manville trust opened in 1988 paying
**100%** of scheduled value; within two years it was insolvent relative to claims
and cut to ~10%; it now pays about **5.1%**. The pattern generalizes — Owens
Corning and Babcock & Wilcox currently pay **~4.7%**, and RAND found a median
payment percentage of ~25% across the 26 largest trusts as of 2010, with a range
down to ~1%. A claimant whose injury the trust itself values at, say, $90,000
collects roughly $4,200. The liability has not been adjudicated away; it has been
**written down by ~95%**. That write-down *is* LoPucki's "death of liability,"
made concrete.

### 5.4 The maneuver spread beyond asbestos — and got more aggressive (Figure 4)

![Figure 4](figures/fig4_mechanism_shift.png)

Two shifts. First, **diffusion**: through the 1990s, mass-tort channeling was
overwhelmingly asbestos; by the 2010s–2020s it spans opioids (Purdue,
Mallinckrodt, Endo), talc (Imerys, J&J), sexual abuse (Boy Scouts, USA
Gymnastics), wildfire (PG&E), and product defects (Aearo/3M). The template
proved portable to any mass liability.

Second, **the rise of the "Texas Two-Step"** (right panel). Beginning with
Bestwall in 2017, solvent companies began using Texas's divisional-merger statute
to split into a "GoodCo" (the real business) and a "BadCo" loaded with the tort
liability and a funding agreement, then putting only BadCo into bankruptcy. This
is LoPucki's **ownership strategy** (#2) executed with surgical precision — and,
crucially, it is a *non-arm's-length* internal restructuring, the exact case
Schwarcz conceded could enable proofing. It is also the living proof of
LoPucki's rejoinder: the maneuver happens *inside the corporate group*, so a
consolidated balance sheet of the parent shows nothing.

### 5.5 Synthesis: two tracks, two answers (Figure 5)

![Figure 5](figures/fig5_two_track_synthesis.png)

Plot White's measure and LoPucki's realized measure together and the resolution
is visible. The aggregate asset-to-liability band (White) sits comfortably above
1.0 the entire time — **on his own metric, White was right**: there is no
economy-wide collapse of corporate solvency, and broad balance sheets did not
hollow out toward the judgment-proof line. Simultaneously, the cumulative count
of judgment-proofing vehicles (this study) climbs relentlessly — **on his
metric, LoPucki was right**: targeted judgment proofing of liability defendants
industrialized.

The two curves do not contradict each other because they measure different
objects. White measured the *average firm's capacity to pay*. LoPucki was
describing a *targeted, structural maneuver* deployed by the specific firms that
draw mass liability — a maneuver designed to be invisible in exactly the
aggregate White trusted. Thirty years of data vindicate LoPucki's *rejoinder*
more than either of his original four mechanisms taken literally: the dominant
channel is not pervasive secured-debt encumbrance across the economy, but
group-internal liability isolation that surfaces only at the moment of
bankruptcy.

---

## 6. So who won?

- **White won the empirical question he posed.** There is no broad secular march
  of public-company balance sheets toward insolvency; secured debt did not
  swallow the unsecured tort creditor across the economy; aggregate leverage did
  not detonate the system. If you define "the death of liability" as economy-wide
  balance-sheet hollowing, it did not happen.

- **LoPucki won the larger argument, on the terms of his rejoinder.** For the
  firms that actually face mass corporate-liability suits, judgment proofing went
  from improvisation (Manville) to institution (the §524(g) machinery) to
  off-the-shelf product (the Texas Two-Step), and it routinely writes valid
  claims down to single-digit cents on the dollar. It does so through
  group-internal structures invisible to consolidated financials — precisely as
  he said it would.

- **Schwarcz's economic objection holds for arm's-length deals and fails for the
  maneuver that won.** Wholesale, arm's-length proofing did not sweep the economy
  (as he predicted). But the technique that did take hold — the non-arm's-length
  divisional merger — is the special case his own analysis flagged as the
  exception.

The honest one-sentence verdict: **liability did not die in the aggregate, but
for the plaintiffs who matter most — victims of mass corporate torts — it has
been quietly and lawfully marked down to a nickel on the dollar.**

---

## 7. Limitations and how to extend

- **Curated, not census.** The trust roster covers the major trusts, not all
  60+. Single-trust dollar figures are approximate (flagged). Conclusions rest on
  counts, cumulative totals, and payment percentages, which are robust to this.
- **The macro/firm-level track is documented, not freshly downloaded**, because
  of the build environment's egress restriction. Running `python src/fetch_live.py
  --all` in an open environment pulls the live FRED Z.1 leverage series and builds
  a public-domain SEC EDGAR asset-to-liability panel (2009–present) that would let
  one literally re-run White's Compustat test on 2025 data and overlay the lower
  tail of the A/L distribution (the true "judgment-proof zone") on Figure 5.
- **Selection on realization.** This series measures judgment proofing that
  *surfaced*. Successful proofing that deterred suit entirely, or settled quietly,
  is by construction unobserved — which means these figures are a *lower bound* on
  the phenomenon LoPucki described.

---

## 8. References

- Lynn M. LoPucki, *The Death of Liability*, 106 Yale L.J. 1 (1996).
- James J. White, *Corporate Judgment Proofing: A Response to Lynn LoPucki's The
  Death of Liability*, 107 Yale L.J. 1363 (1998).
- Lynn M. LoPucki, *Virtual Judgment Proofing: A Rejoinder*, 107 Yale L.J. 1413
  (1998).
- Steven L. Schwarcz, *The Inherent Irrationality of Judgment Proofing*, 52 Stan.
  L. Rev. 1 (1999); Lynn M. LoPucki, *The Irrefutable Logic of Judgment Proofing*
  (reply); Schwarcz rejoinder.
- U.S. GAO, *Asbestos Injury Compensation: The Role and Administration of Asbestos
  Trusts*, GAO-11-819 (2011).
- L. Dixon & G. McGovern (RAND ICJ), *Asbestos Bankruptcy Trusts* (TR872, 2010);
  *Asbestos Bankruptcy Trusts and Tort Compensation* (MG1104, 2011).
- U.S. Chamber Institute for Legal Reform, *Dubious Distribution: Asbestos
  Bankruptcy Trust Assets and Compensation* (2020).
- RAND, *Bankruptcy and Mass Torts After Harrington v. Purdue* (RRA3790-1, 2024).
- Skadden, *Mass Tort Bankruptcy Settlements in Purdue's Wake* (2025); Wake Forest
  Law Review, *Analyzing the Texas Two-Step Bankruptcies* (2025).

*Full per-datum provenance: [`data/SOURCES.md`](data/SOURCES.md).*
