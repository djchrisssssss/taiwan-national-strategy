# Data Verification Report

**v1.1.2** uses the data and checks of v1.1.0. On 2026-12-17 we reassessed [all 55 withheld statistics and four legacy attributions](reassessment.md). Verification flags summarize reviews to date within each record’s stated period and scope. Pending counts all excluded original values, including withdrawals.

| Item | Result |
|---|---:|
| Report Date | 2026-12-17 |
| Total Sources | 393 |
| Total Tracked URLs | 393 |
| Total Data Points | 239 |
| Marked verified | 187 |
| Pending | 52 |
| Overdue for review | 0 |
| Quarterly or annual periods over a year old | 84 |
| `tier_1_primary` | 156 |
| `tier_2_secondary` | 74 |
| `tier_3_estimate` | 4 |
| `tier_4_forward_looking` | 5 |
| `high` | 124 |
| `low` | 56 |
| `medium` | 59 |
| URL status: `access_restricted` | 80 |
| URL status: `missing` | 0 |
| URL status: `other` | 20 |
| URL status: `reachable` | 293 |
| All 393 bibliography sources have unique `id` fields (src-001 through src-393) | PASS |

## Evidence and limits

Evidence tiering is now tracked separately from the binary `verified` flag. The flag covers the scope of the recorded check. Read the measurement period, access date, unit and verification note together.

- **Definitions.** NSB [188] and [301] are editions of one report. Cases and people prosecuted in 2024 are separate. DGBAS [277] table 2-2 uses thousands of people. Divide the fertility figure in table 2-6 by one thousand. Table 2-5 counts people in its marriage registration column and couples in the separate percentage. The entry application panel covers 1987-01 through 2025-12. See [261] for registered births.
- **Law and policy.** [278]–[291] distinguish statutes, ministry positions, prosecutorial guidance and a first-instance judgment. ITU studies, commentary, adopted rules and service contracts have different force. The local trial is a research proposal.

## 2026-12-17 decisions and local evidence

Of the [55 reviewed records](../../references/reassessment.csv), 3 return with narrower definitions. The 52 other original values remain excluded, with alternatives for 12, withdrawal of 25 and unresolved evidence for 15. Of 14 alternative observations, 5 already existed and 9 were added, raising the count from 230 to 239. Of 84 periods ending over 366 days earlier, 44 remain withheld and 40 are valid only for the stated historical period.

- Central bank footnote 28 on p. 105 [459] supplies participation. The FSC [460] only checks the population. The school [461] supplies a self-reported lower bound. DSP [462][463][487] supports [annual point-estimate ranks](../../data/evaluation/dsp-taiwan.csv) recomputed from a single release. Rater counts, sample composition and overlapping intervals limit interpretation.
- For §17.9 we transcribed village names and times for 6 entries from indexed passages on 5 bulletin pages [478]–[482], keeping co-published entries separate. A static check cannot recover every detail on these JavaScript pages. The [two registry extracts](../../data/evaluation/village-counts.csv) were recalculated from ministry downloads [483][484]. Registration proves neither exposure nor receipt. The [jurisdiction coverage figures](../../data/evaluation/water-coverage.csv) [490] are an undated snapshot.
- Only the posted rates and time valuation benchmark in the [40 scenarios](../../data/evaluation/incremental-costs.csv) come from [473][474]. Hours, outcomes and the decision ceiling are assumptions. Net benefits remain unknown without actual bills and paired exercises. The analysis is separate from training expenditure in §17.8.

## 2026-12-16 snapshot of historical observations and policy costs

The following counts preserve the [previous review](vintage-review.md). See above for subsequent changes.

The [decision ledger](../../references/vintage-review.csv) covers all 118 quarterly and annual observations ending more than 366 days before review in revision fe4037f. We updated 26, changed the scope of 31, kept 14 benchmarks and withheld 47. Eight previously withheld values bring the total to 55. Four separate records preserve comparisons for global semiconductor sales, Taiwan merchandise trade, Taiwan–US trade and monthly overflights.

Of the 77 observations still beyond the age threshold, 47 are withheld. The remaining 30 comprise 14 historical benchmarks, 11 changes of scope and 5 updates. For example, all three water-use shares refer to 2024, regardless of the review date. Equipment sales cannot establish installed inventories. Global cable faults cannot establish a regional count.

**Cost evidence.** The per-person baseline in §17.8 comes from a local plan. New Taipei’s 2025 report [386], pp. 197–198, gives a budget, a rounded execution rate and certificates for several groups. Their implied average cannot establish a purchase price. Taiwan Tech [387] specifies whole-class charges and Ming Chuan [453] lists prices by location. Only indexed text of the audit [388] was available. It describes the bundled contract and communities supported without a separable price per exercise.

The [class scenarios](../../data/scenarios/training-contracts.csv) cover 2 venues, 3 resource limits and 2 price levels. At NT$300,000 and 500 staff hours the first year covers 10 communities on campus or 6 offsite. These results assume 4 trainees per community, pooled classes, urban–rural pairs and no repeat initial training in the following two years. Attendance, transport, venues and outcomes require pilot data.

## Prior review and continuing limitations

The [first review](../../references/statistics-review.json) preserves earlier claims. The [follow-up log](../../references/evidence-followup.json) records decisions, source IDs and changed definitions. Of ten withheld records, ch03-003 now documents only a ceremony date [366] and ch03-006 uses the June 2024 register [367][368]. Eight original figures remain excluded. Numbers below refer to the [English text](full-text.md).

| Exclusion | Evidence and limits |
|---|---|
| ch04-005, ch04-009 | [339] gives an aggregate without the required subset. [369] confirms reorganization without comparable counts across the break. |
| ch05-016 | [324] PDF pp. 55 and 121 use different design assumptions. A common interval cannot be established. |
| ch07-002 | [370] describes inventories with mixed operating status. Without a country count at a common date both editions withdraw the old figure. |
| ch13-006 | The NSB collects messages. IORG counts domain shares. Neither gives monthly original articles by publisher.[373][374] |
| ch13-014 | [375] reports formal investigations in two categories. These cannot establish a cross-platform count of distinct deepfakes. |
| ch13-018 | [340][376] share underlying documents. Vendor account entries cannot establish distinct people or organizations. |
| ch15-001 | Exports and worldwide sales use different definitions. Separate records ch15-011 and 013 measure ICs as a share of domestic merchandise exports.[380]–[384] |

**Calculations and periods.** Section 15.1 uses EX美國 divided by 出口IC times 100 in the [ministry data file](https://service.mof.gov.tw/public/Data/statistic/d3.js/demo/trade06/data.csv). Rows 113 and 114 use US$100 million units. The 2025 figures use the annual dashboard vintage throughout, avoiding preliminary January 2026 values. The new scope of ch15-005 is ICs only. Gold is reported in the central bank’s units [371][372]. Figure 4 in [377] and coverage in [378] draw on the same agency. The 2026 count of people indicted runs only to the October report. November registration [379] and the year-end projection [325] have distinct dates.

**Source matching.** All 239 records match a chapter source ID and exact URL. For withheld records, these identify evidence of limitations. The [bindings](../../references/fulltext-statistics.json) check values, periods and units for 111 records at 115 locations per edition. Legacy chapter codes must also resolve to verified records. Untagged figures still require manual checks.

**Satellite spending.** MODA [364] confirms NT$550 million across 2023–2024 for the fourth-stage proof of concept. Withdraw the dollar denomination in US currency and the 2029 horizon. The Triton mission follows TASA [365].

**Literature.** We revisited [four legacy attributions](../../references/legacy-en-review.json). The related title for [42] differs, and [49] lacks a matching publisher record. For [82], the related publication [488] credits Bateman and acknowledges Feldstein. The main title and year of old [149] match CFR Report 81 but the credits differ. Chapter 15 cites [385] independently on the limits of deterrence. Of 495 numbers, 367 appear in the body and 128 are listed separately, including sources for the appendix. The [structural comparison](../citation-parity-report.md) found identical citation sequences across 473 headings.

## v1.1.0 citation and URL checks

Each edition contains 564 numbered citation occurrences using 367 distinct numbers. The [chapter index](../../references/citation-index.csv) identifies 249 numbers whose links all match registry entries, 67 with other direct links and 51 with bibliographic text only. For that last group, check editions, pages and claim support before reuse. The 128 entries outside the body include appendix sources and withdrawn leads. These counts measure traceability. They cannot establish that every sentence has undergone scholarly review.

- **Scope and population** [472] measures global exchanges. Accidental human activity in [418] extends beyond fishing and anchoring. The cable breaks in [491] cannot establish nationwide bandwidth loss. [494] distinguishes total pro-Ukrainian fundraising from government wallet receipts.
- **Timing and authority** [492][493] identify the scope and timing of separate EU measures. [91] describes CBDC research at the time. [495] records a project target the operator no longer expected to meet. We removed unsupported single-fab consumption and an unsubstantiated comparison of democracies.

**Counting rules** The [registry](../../references/source-registry.json) contains 393 records covering 381 distinct URLs. Of the records, 293 were reachable, 80 restricted and 20 had other errors. We also tested 71 additional direct URLs in the bibliography. Deduplicating exact URLs gives 452 in total, with 347 reachable, 85 restricted and 20 other results. No 404 was observed. Links on the same domain are counted separately.

The [release audit](../../references/url-audit-v1.1.0.csv) lists initial responses, final responses after selective retries and classifications. Zero means no HTTP code. Challenges and index-only responses may be classified as restricted. A 202 alone does not count as reachable. JavaScript pages can return 200 for the shell alone. Indexed passages and abstracts support only what is visible. See the [earlier repair log](../../references/link-repairs.json).

## Replication and limits

The [NDC anchors](../../data/scenarios/ndc-2026.csv) come from [325], Tables 1 and 2. Other years in §14.10 are interpolated. The three availability and demand scenarios have no assigned probabilities. T, X and H in the [dependency table](../../data/dependencies/matrix.csv) denote Taiwanese examples, foreign studies and hypotheses. In §17.8 the separate costing code H denotes administrative hours. [Rates and assumptions](../../data/scenarios/assumptions.json) remain editable. Pilot delivery and independent review are counted separately. Items awaiting quotes have unknown costs.

See the [README](../../README.md) for the order of commands to reproduce the bilingual appendices, scenarios and citation index. Revisit the interpretation when assumptions change. Review dates never replace observation dates.

To reproduce the source check, run `python3 scripts/policy_evaluation.py --fetch`. It downloads both registry tables, the Taiwan Water table and the DSP archive, verifies SHA-256 for the 4 CSV files and compares reconstructed results. Offline mode recomputes local and cost totals only. It cannot detect upstream revisions.
<!-- historical-snapshot -->
<details>
<summary>Previous audit for historical context only. The table above supersedes these counts and findings.</summary>

# Data Verification Report

**Taiwan National Strategy Project**

| Field | Value |
|-------|-------|
| Report Date | 2026-03-30 |
| Data Audit Date | 2026-03-30 (bibliography, source registry, statistics) |
| Total Sources | 196 |
| Total Tracked URLs | 196 |
| Total Data Points | 204 |
| Chapters Covered | 16 data-bearing chapters (Ch01--Ch16); Ch17 is synthesis-only |

---

## 1. Executive Summary

This report documents the current verification methodology and results for all structured quantitative data points used in the Taiwan National Strategy project. The repository currently tracks 196 bibliography sources, 196 auditable URLs, and 204 individually sourced statistics across 16 data-bearing chapters. All data points carry a `verified: true` flag with an accompanying verification note, but evidence strength is now tracked separately through `evidence_tier`, `claim_type`, `confidence_level`, and `verification_mode`. The source registry now reflects live HTTP audit categories rather than assumed validity.

> **Note (2026-03-30)**: This report reflects the current 17-chapter full-text structure, including the new synthesis conclusion chapter, while the structured statistics layer continues to cover Ch01--Ch16. Bibliography / registry reconciliation, citation-integrity validation, and the refreshed live URL audit are all already represented in the current bibliography, statistics files, and source registry. Note on scope: citation-integrity validation checks identifiers and consistency; it does not check whether a cited source supports the claim it is attached to (see the Citation Integrity Validation bullet in the source-management section).

> **Data vintage (2026-12-05)**: This report is a point-in-time audit of 2026-03-30. 162 of the 204 data points carry a 2023 or 2024 date and 29 carry 2025–2026; 23 were re-checked on 2026-12-05 in the first data refresh and the rest were last checked in March 2026. The report does not claim that the figures are current.

Key findings:

- **Source quality is strong but concentrated.** Government and report-type sources account for 168 of 196 bibliography entries (85.7%), giving the project a heavily institutional evidence base.
- **Live URL audit is now implemented.** The 2026-03-30 audit recorded 126 `reachable`, 27 `access_restricted`, 15 `missing`, and 12 `other` URL states; 16 sources added on 2026-12-05 were read directly during the data refresh and are listed as `reachable` without having been part of that audit.
- **Structured data integrity is high.** All 204 statistics currently pass schema validation, remain marked `verified: true`, and now carry evidence-tier metadata.
- **Evidence tiering is now explicit.** The current distribution is 120 `tier_1_primary`, 64 `tier_2_secondary`, 14 `tier_3_estimate`, and 6 `tier_4_forward_looking` data points.
- **The main maintenance burden is link decay and gated access, not missing citations.** The biggest current verification gaps now come from 404s, redirects, timeouts, and access-restricted sources rather than absent source documentation.

---

## 2. Methodology

### 2.1 Source Selection Criteria

Sources were selected according to a tiered reliability framework:

| Tier | Source Category | Selection Criteria |
|------|----------------|--------------------|
| 1 (Highest) | Government agencies (Taiwan, US, Japan, UN) | Official statistics with institutional authority |
| 2 | International organizations (IEA, FAO, UNCTAD, IISS) | Peer-reviewed or editorially controlled data |
| 3 | Industry bodies and corporate filings (SIA, TSMC IR, ASML) | Audited financial data and industry consensus figures |
| 4 | Research institutions and think tanks (CSIS, RAND, Stanford HAI) | Expert analysis with transparent methodology |
| 5 | News organizations (Reuters, Bloomberg, DigiTimes) | Investigative reporting with editorial standards |
| 6 | Independent trackers and databases (TeleGeography, Gerald C. Brown ADIZ tracker) | Open-source intelligence with documented methodology |

Sources were excluded when they: (a) lacked identifiable institutional backing, (b) could not be cross-referenced with at least one other source, or (c) presented analysis without disclosing methodology.

### 2.2 Data Point Verification Process

Each data point underwent a four-step verification process:

1. **Source identification** -- The primary authoritative source was identified for each statistic (e.g., TSMC Investor Relations for revenue figures, Taiwan MND for defense budget).
2. **Cross-referencing** -- Where possible, the figure was compared against at least one secondary source. The `verification_note` field in each statistics JSON file documents the cross-reference.
3. **Contextual plausibility check** -- Each figure was assessed for consistency with related data points (e.g., TSMC revenue vs. Taiwan total semiconductor industry revenue; defense budget vs. GDP percentage).
4. **Documentation** -- The source URL, access date, and verification notes were recorded in structured JSON format.

### 2.3 JSON Schema Validation

All statistics files conform to the schema defined in `data/schemas/statistics-schema.json`. The schema enforces:

- Required fields: `id`, `metric`, `value`, `unit`, `date`, `as_of`, `refresh_cycle`, `source` (with `name` and `url` sub-fields), `evidence_tier`, `claim_type`, `confidence_level`, and `verification_mode`
- ID pattern: `^ch[0-9]{2}-[0-9]{3}$`
- Value type: `number` or `string` (accommodating both quantitative values and qualitative descriptors)
- Optional fields: `context`, `verified`, `verification_note`, `source.doi`, `source.accessed`

### 2.4 Evidence Tiering and Confidence Labels

Evidence tiering is now tracked separately from the binary `verified` flag.

| Field | Meaning |
|------|---------|
| `verified` | Source traceability has been checked and documented |
| `tier_1_primary` | Primary official or first-party institutional record |
| `tier_2_secondary` | Secondary analysis, think-tank material, academic synthesis, or curated database |
| `tier_3_estimate` | Journalistic aggregation, market estimate, or third-party tracking figure |
| `tier_4_forward_looking` | Policy target, roadmap, or forward-looking scenario benchmark |
| `high` | Strongly anchored to the cited source, with limited ambiguity |
| `medium` | Usable figure with caveats, estimate language, or contextual uncertainty |
| `low` | Forward-looking or scenario-shaped figure where uncertainty is explicit |

### 2.5 Cross-Referencing Methodology

The bibliography (`references/bibliography.json`) and source registry (`references/source-registry.json`) serve as the dual backbone of source management:

- **Bibliography**: Records 196 sources with metadata including type, authors, publication date, URL, DOI (where available), chapters cited, and verification status.
- **Source Registry**: Tracks URL-level verification with status flags (`reachable`, `access_restricted`, `missing`, `other`), last-checked dates, and per-URL notes on access restrictions or stability risks.
- **Citation Integrity Validation**: The validator (a) cross-checks `src-*` citations in per-chapter reference documents and full-text chapters against the bibliography and registry, and verifies statistics JSON source URLs against cited registry entries whenever a chapter reference table provides explicit source mappings; (b) since 2026-12-05, checks that every numbered full-text citation `[n]` has an entry in the same language file and that no reference number is defined twice; and (c) checks that statistics dates are ISO 8601. It also reports, without failing, zh-TW/en reference parity and never-cited references (`docs/citation-parity-report.md`). It does not check that a cited source supports its claim; that remains manual review.

Cross-referencing between these two registries and the per-chapter statistics files ensures traceability from any data point back to its authoritative source.

---

## 3. Data Inventory

### 3.1 Summary Statistics

| Metric | Count |
|--------|-------|
| Total unique sources in bibliography | 196 |
| Total tracked URLs in source registry | 196 |
| Total data points across all chapters | 204 |
| Chapters with statistics files | 16 |
| Sources with DOI | 4 |
| Sources with live URL status recorded | 196 / 196 |
| Data points marked `verified: true` | 204 / 204 |
| `tier_1_primary` | 119 |
| `tier_2_secondary` | 65 |
| `tier_3_estimate` | 14 |
| `tier_4_forward_looking` | 6 |
| `high` | 88 |
| `medium` | 112 |
| `low` | 4 |

### 3.2 Breakdown by Source Type

| Source Type | Count | Percentage |
|-------------|-------|------------|
| Government | 82 | 45.6% |
| Report | 74 | 41.1% |
| Database | 13 | 7.2% |
| Academic | 8 | 4.4% |
| News | 3 | 1.7% |

### 3.3 Breakdown by Verification Status

| Status | Count | Notes |
|--------|-------|-------|
| `verified: true` | 204 | All data points carry source-traceability flags |
| `verified: false` | 0 | No unverified data points remain in the dataset |
| URL status: `reachable` | 142 | 126 HTTP 2xx/3xx during the 2026-03-30 audit, plus 16 sources read directly during the 2026-12-05 refresh |
| URL status: `access_restricted` | 27 | HTTP 401/403 or equivalent access gating |
| URL status: `missing` | 15 | HTTP 404 during live audit |
| URL status: `other` | 12 | Timeouts, server errors, or unstable responses |

### 3.4 Breakdown by Evidence Tier

| Evidence Tier | Count | Notes |
|---------------|-------|-------|
| `tier_1_primary` | 119 | Government, official, or first-party institutional records |
| `tier_2_secondary` | 65 | Think tanks, academic synthesis, curated databases, and secondary reporting layers |
| `tier_3_estimate` | 14 | Market estimates, journalistic aggregation, or third-party trackers |
| `tier_4_forward_looking` | 6 | Targets, projections, or forward-looking scenario benchmarks |

### 3.5 Breakdown by Confidence Level

| Confidence Level | Count | Notes |
|------------------|-------|-------|
| `high` | 88 | Limited ambiguity in the cited figure |
| `medium` | 112 | Estimate language, methodological caveats, or bounded uncertainty |
| `low` | 4 | Explicitly forward-looking or scenario-shaped figure |

---

## 4. Per-Chapter Verification Summary

| Chapter | Title | Data Points | Source Types | Verification Coverage | Key Sources |
|---------|-------|:-----------:|--------------|:---------------------:|-------------|
| Ch01 | Geopolitical Position and Maritime Geography | 12 | Government, database, report, news | 100% | NGA, GEBCO, UNCTAD, DoD, Japan MOD |
| Ch02 | Semiconductor Industry and Silicon Shield | 13 | Report, government, corporate | 100% | TrendForce, TSMC IR, ASML, SIA, TSIA |
| Ch03 | Defense Capabilities and Military Modernization | 19 | Government, report | 100% | Taiwan MND, IISS, DSCA, CSIS, Janes, CSIS Missile Threat, MDA, NPA |
| Ch04 | Electromagnetic Warfare | 10 | Government, report | 100% | MND, CSIS, NCSIST, DSCA, DoD, NCC |
| Ch05 | Energy Security and Infrastructure Vulnerability | 23 | Government, report, corporate | 100% | BOE, Taipower, CPC, IEA, GWEC, TSMC ESG, ITER, LLNL, FIA |
| Ch06 | Food Security and Water Resources | 15 | Government | 100% | COA, USDA FAS, WRA, FAO, TSMC ESG, CWA |
| Ch07 | Biological Security | 11 | Government, report, academic, international organizations | 100% | UN BWC, ODNI, WHO, Taiwan CDC, MOHW, NAS, House Select Committee, Fresno County DPH |
| Ch08 | Communications Resilience | 10 | Database, report, news, government | 100% | TeleGeography, Reuters, TWNIC, NCC, NDC |
| Ch09 | Financial and Digital Resilience | 12 | Government, database, report | 100% | CBC Taiwan, FSC, TWSE, SWIFT, WGC |
| Ch10 | Space Capabilities | 10 | Government, report | 100% | TASA, NOAA/COSMIC, NSTC, Space Foundation |
| Ch11 | AI, Distributed Computing, and Brain-Computer Interfaces | 14 | Government, report, database, news | 100% | NCHC, NSTC, Scopus, SIA, Stanford HAI, DARPA, Grand View Research |
| Ch12 | Quantum Security | 10 | Government, report, academic | 100% | NIST, GRI, NSTC, USTC, IBM, NSA |
| Ch13 | Cognitive Defense — CCP Cognitive Warfare | 20 | Report, government, academic, news | 100% | DoubleThink Lab, IORG, DataReportal, V-Dem, Reuters Institute, King/Pan/Roberts, Microsoft MTAC, OpenAI, Meta, NSB |
| Ch14 | Technology Ethics | 8 | Government, report, academic, international organizations | 100% | Chilean Senate, MOHW, DARPA, HCCH, UN CCW, Neuralink |
| Ch15 | International Linkages | 10 | Report, government | 100% | SIA, MOFA, DSCA, CSIS AMTI, US Census |
| Ch16 | Airspace Anomaly Governance and Strategic Foresight | 7 | Government, report | 100% | AARO, NASA, GEIPAN, MOTC |
| **Total** | | **204** | | **100%** | |

---

## 5. Source Quality Assessment

### Tier 1: Highest Reliability (Government and International Organizations)

These sources carry institutional authority, undergo official review processes, and are typically the primary data generators.

| Source Examples | Chapters |
|----------------|----------|
| Taiwan Ministry of National Defense | Ch03, Ch04 |
| U.S. Department of Defense (China Military Power Report) | Ch01, Ch04 |
| Taiwan Bureau of Energy / MOEA | Ch05 |
| Central Bank of the Republic of China (Taiwan) | Ch09 |
| Taiwan Council of Agriculture | Ch06 |
| NIST (Post-Quantum Cryptography) | Ch12 |
| USDA Foreign Agricultural Service | Ch06 |
| FAO AQUASTAT | Ch06 |
| U.S. Energy Information Administration | Ch01 |
| National Geospatial-Intelligence Agency | Ch01 |

### Tier 2: High Reliability (Industry Bodies and Audited Corporate Filings)

These sources produce data under regulatory or market scrutiny, with established reputations.

| Source Examples | Chapters |
|----------------|----------|
| TSMC Investor Relations (SEC-filed) | Ch02, Ch05, Ch15 |
| ASML Annual Report (audited) | Ch02 |
| Semiconductor Industry Association (SIA) | Ch02, Ch11, Ch15 |
| IISS Military Balance | Ch03, Ch04 |
| TrendForce | Ch02, Ch15 |
| World Gold Council | Ch09 |

### Tier 3: Good Reliability (Research Institutions and Think Tanks)

Expert analysis with transparent methodology, though subject to analytical framing.

| Source Examples | Chapters |
|----------------|----------|
| CSIS (multiple programs) | Ch01, Ch03, Ch04, Ch15 |
| Congressional Research Service | Ch03, Ch04 |
| Stanford HAI AI Index | Ch11 |
| V-Dem Institute | Ch13 |
| Global Risk Institute | Ch12 |
| Reuters Institute for the Study of Journalism | Ch13 |

### Tier 4: Moderate Reliability (News and Independent Trackers)

Journalistic reporting and open-source tracking subject to editorial selection effects.

| Source Examples | Chapters |
|----------------|----------|
| Bloomberg | Ch01 |
| Reuters | Ch08 |
| DigiTimes | Ch11 |
| Gerald C. Brown ADIZ Tracker | Ch01, Ch04 |
| Jonathan McDowell orbital tracker | Ch10 |
| DoubleThink Lab / IORG | Ch13 |

### Tier 5: Lower Reliability (Market Research Estimates)

Commercial market research with proprietary methodology; figures should be treated as estimates.

| Source Examples | Chapters |
|----------------|----------|
| Triple-A (crypto ownership) | Ch09 |
| Arizton Advisory (data center market) | Ch11 |
| Counterpoint Research (foundry market share) | Ch02 |

---

## 6. Known Limitations

### 6.1 Data Currency

| Issue | Details |
|-------|---------|
| Rapidly evolving statistics | Defense budgets, semiconductor market share, and energy capacity figures are updated quarterly or annually. Most figures in this dataset reflect 2023--2024 data; 23 were re-checked on 2026-12-05, and each data point's `as_of` and `refresh_cycle` show when it was last checked and how often it should be. |
| Lagging official publications | Some government sources (COA food statistics, BOE energy data book) publish with a 6--12 month lag. The most recent official data may reference the prior calendar year. |
| Forward projections | Several data points represent government targets or roadmap projections (e.g., 20.5 GW offshore wind by 2035, FORMOSAT-8 constellation by 2028). These are policy statements, not accomplished facts. |

### 6.2 Access Restrictions

| Source | Restriction |
|--------|-------------|
| IISS Military Balance | Full dataset requires paid subscription (~$1,200/year) |
| Janes Fighting Ships / Defence News | Full dataset requires paid subscription |
| Scopus | Full bibliometric analysis requires institutional subscription |
| Counterpoint Research | Detailed reports require purchase |
| Arizton Advisory | Market reports require purchase |
| Bloomberg (interactive features) | Some content behind paywall |
| DigiTimes | Some articles behind paywall |

### 6.3 URL Stability Risks

| Risk Category | URLs Affected | Notes |
|---------------|:------------:|-------|
| Access-restricted or login-gated sources | 27 | Subscription services, bot protection, and document portals can return 401/403 even when the source remains valid |
| Missing pages | 15 | Several legacy URLs now return 404 and should be replaced with current landing pages, archives, or updated reports |
| Other / transient failures | 12 | Timeouts, redirects, and server-side failures require periodic manual follow-up |
| External tracker / third-party hosting | 1 | The Gerald C. Brown ADIZ tracker remains externally hosted and therefore more fragile than government archives |

### 6.4 Translation Accuracy

All data points were originally sourced in their language of publication (primarily English, with some Mandarin Chinese sources for Taiwan government data). Where Taiwan government statistics are published in both English and Chinese, the English versions were used as primary sources. Discrepancies between English and Chinese publications of the same data may exist due to rounding, currency conversion, or translation differences.

### 6.5 Methodological Limitations

| Limitation | Impact |
|-----------|--------|
| Live HTTP checks are point-in-time | URL status can change because of paywalls, bot protection, redirects, or transient outages even when a source remains substantively valid |
| Single-point-in-time audit | The bibliography, source registry, and statistics reflect the 2026-03-30 audit snapshot; data drift is expected |
| Qualitative data points | Several data points use string values rather than numeric (e.g., "multiple documented", "informal but expanding") where precise quantification was not possible |
| Estimation ranges | Some figures represent ranges (e.g., "3-5 EW brigades", "2029-2035 CRQC timeline") reflecting genuine uncertainty in the underlying data |

---

## 7. Recommendations for Future Updates

### Priority 1: Refresh Quarterly

These data points change frequently and should be updated on a quarterly cycle:

| Data Point | Chapter | Reason |
|-----------|---------|--------|
| TSMC foundry market share | Ch02, Ch15 | TrendForce publishes quarterly rankings |
| TSMC revenue and capex | Ch02 | Quarterly earnings releases |
| Taiwan foreign exchange reserves | Ch09 | CBC publishes monthly |
| TWSE market capitalization | Ch09 | Changes daily; quarterly snapshot appropriate |
| PLA ADIZ incursion count | Ch01, Ch04 | Continuously tracked; annual cumulative should be updated |

### Priority 2: Refresh Annually

| Data Point | Chapter | Reason |
|-----------|---------|--------|
| Taiwan defense budget | Ch03, Ch04 | Annual budget cycle (October fiscal year) |
| Energy mix percentages | Ch05 | BOE publishes annual energy data book |
| Offshore wind / solar capacity | Ch05 | Annual installed capacity updates |
| Food self-sufficiency ratio | Ch06 | COA annual publication |
| Diplomatic allies count | Ch15 | Changes with diplomatic switches |
| AI research publication count | Ch11 | Annual Scopus/Stanford AI Index update |
| Global semiconductor market size | Ch02 | SIA annual report |
| Reservoir effective capacity | Ch06 | Annual WRA sedimentation survey |

### Priority 3: Refresh on Event Trigger

| Data Point | Chapter | Trigger Event |
|-----------|---------|---------------|
| IDS submarine program status | Ch03 | Sea trial completion, second hull launch |
| FORMOSAT-8 constellation status | Ch10 | Satellite launches |
| CBDC pilot status | Ch09 | Phase 3 announcement or deployment |
| NIST PQC additional standards | Ch12 | FIPS 206 (FALCON) publication |
| TSMC overseas fab milestones | Ch15 | Arizona/Japan/Germany fab operational dates |
| Taiwan 2nm production status | Ch02 | Volume production confirmation |
| Nuclear power phase-out status | Ch05 | Maanshan decommission or policy reversal |

### Priority 4: Structural Updates

| Task | Description |
|------|-------------|
| Maintain live URL checking | Keep automated URL audits in CI and periodically sync `source-registry.json` with current status categories |
| Repair or archive missing URLs | Replace current 404s with updated official pages, stable archives, or better landing pages where possible |
| Add DOI coverage | Currently 4 sources have a DOI; seek DOI-linked versions of academic and report sources |
| Add ISBN/ISSN identifiers | Improve long-term discoverability for book and serial sources |
| Schema versioning | Add schema version field to enable migration tracking |

---

## 8. Appendix: Verification Checklist

### 8.1 Per-Chapter Checklist

| # | Check | Status |
|---|-------|--------|
| 1 | All statistics files conform to `statistics-schema.json` | PASS |
| 2 | Every data point has a unique ID following the `ch##-###` pattern | PASS |
| 3 | Every data point has a non-empty `source.name` field | PASS |
| 4 | Every data point has a non-empty `source.url` field | PASS |
| 5 | Every data point has a `date` field indicating measurement period | PASS |
| 6 | Every data point has a `context` field providing interpretive background | PASS |
| 7 | Every data point carries `verified`, `verification_note`, `evidence_tier`, `claim_type`, `confidence_level`, and `verification_mode` metadata | PASS |
| 8 | No duplicate IDs exist across any statistics file | PASS |
| 9 | All statistics files are present for Ch01--Ch16 | PASS |
| 10 | Structured verification counts are synchronized with bibliography and source registry metadata | PASS |

### 8.2 Bibliography Checklist

| # | Check | Status |
|---|-------|--------|
| 1 | All 196 bibliography sources have unique `id` fields (src-001 through src-196) | PASS |
| 2 | All sources have a `type` classification | PASS |
| 3 | All sources have `chapters_cited` arrays linking to specific chapters | PASS |
| 4 | All sources have `verified: true` and `last_checked` dates | PASS |
| 5 | Source types are consistently applied across entries | PASS |

### 8.3 Source Registry Checklist

| # | Check | Status |
|---|-------|--------|
| 1 | All 196 URLs are present in the registry | PASS |
| 2 | Each URL entry has a `source_id` linking back to bibliography | PASS |
| 3 | Each URL entry uses one of `reachable`, `access_restricted`, `missing`, or `other` | PASS |
| 4 | Each URL entry has a `last_checked` date | PASS |
| 5 | Each URL entry has a `notes` field documenting stability assessment | PASS |
| 6 | No orphaned URLs (all registry entries correspond to bibliography entries) | PASS |

### 8.4 Data Integrity Checks

| # | Check | Status |
|---|-------|--------|
| 1 | Live URL audit executed on 2026-03-30 and synchronized to `source-registry.json` | PASS |
| 2 | Numeric values are plausible within stated context | Manual review on 2026-03-30; not machine-checked |
| 3 | Units are consistently formatted across chapters | Manual review on 2026-03-30; not machine-checked |
| 4 | Statistics date fields use ISO 8601 | PASS (machine-checked since 2026-12-05; 16 non-compliant values were corrected) |
| 5 | Cross-chapter references are internally consistent (e.g., TSMC market share in Ch02 vs. Ch15) | PASS -- minor variance noted (64.9% in Ch02 Q3 2024 vs. 61.7% in Ch15 Q3 2024 due to different reporting methodologies) |
| 6 | Every numbered full-text citation `[n]` has a reference entry in the same language file, and no number is defined twice | PASS (machine-checked since 2026-12-05) |
| 7 | The same `[n]` points to the same source in the zh-TW and en texts | NOT MET -- reported only in `docs/citation-parity-report.md`; planned to reach zero with the single-registry migration |
| 8 | Each cited source supports the claim it is attached to | NOT MACHINE-CHECKED -- manual review only; seven mis-pointed Chapter 3 citations were corrected in v1.0.1 |

---

*This verification report was last audited on 2026-03-30 and amended on 2026-12-05 (data vintage notice and the scope of the citation checks). It should be treated as a point-in-time audit. Periodic re-verification is recommended according to the update schedule in Section 7.*

</details>
