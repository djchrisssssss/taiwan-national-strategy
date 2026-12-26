# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [1.1.2] - 2026-12-26

- Typeset both PDFs as two-column academic papers, with an abstract, numbered tables, running heads, page references in the contents and linked citations.
- Refer to China consistently in both editions. No statistic, citation or recommendation changes.
- 中英文 PDF 改採雙欄學術論文版式，加入摘要、表號、頁首、目錄頁碼與可點選的引註。
- 統一兩版對中國的稱呼，統計數值、引註及政策建議不變。

## [1.1.1] - 2026-12-26

- Name the author, affiliation and ORCID, and add typeset PDFs of both editions.
- State evidence gaps directly in the text. No statistic, citation or recommendation changes.
- 標明作者、單位與 ORCID，新增中英文 PDF。
- 正文直接說明證據缺口，統計數值、引註及政策建議不變。

## [1.1.0] - 2026-12-17

### Release summary / 發行摘要

- Align both abstracts, chapter navigation and citation metadata. Connect each numbered entry to its chapter locations and distinguish legacy references without URLs.
- Correct the scope of cable statistics, EU financial restrictions and Ukraine fundraising. Update the Canadian project timeline and distinguish scenario costs from measured service outcomes.
- 統一雙語摘要、章節導覽與引用資訊，新增引文索引與連線紀錄，標示只有書目線索的舊引文。
- 修正海纜統計、歐盟金融限制與烏克蘭募款的口徑，更新加拿大計畫時程。地方試算與實測成果分列。
- 統計共 239 筆，187 筆在限定範圍內核對，52 筆原值停用。下列歷次數字均為查核當日紀錄。Earlier counts below are dated snapshots.

### Validation

- Use Taiwan time for review dates on local and hosted runners. Preserve checks against future dates and distinguish old measurement periods from overdue reviews.

### Local evidence and reassessment · 2026-12-17

- Reassess 55 exclusions, retain 52, qualify 3 and add 9 observations with different scopes. Keep four unmatched legacy attributions excluded.
- Compare six urban, rural and island notice areas across two registry months. Model incremental notice costs separately from measured outcomes.
- Reproduce the annual DSP rankings, village aggregates and cost scenarios. Refresh both editions and the 389-URL status register.

### Historical data and training costs · 2026-12-16

- Review all 118 older observations in fe4037f. Update 26, redefine 31, retain 14 benchmarks and withhold 47. Add four separate observations and publish both language editions of the ledger.
- Compare reported program execution with published training charges. Model 12 whole-class scenarios and test when a second class becomes necessary.
- Check statistical bindings, source links and citation alignment across both editions. Document the 55 excluded values and 77 older periods separately.

### Follow-up evidence review · 2026-12-16

- Revisit all ten withheld figures, restore two dated records and keep eight unsupported figures excluded. Preserve definitions and evidence in the follow-up log.
- Update both editions with November registration, prosecution periods, formal election investigations, customs shares and official gold units. Recheck four disputed attributions and all 285 registered links.
- Reject legacy statistic markers that cite missing or withheld data. Add arithmetic checks for the published ratios.

### Demographic scenarios, dependencies and resources · 2026-12-15

- Added §§14.10, 17.7 and 17.8 in both languages. Model local service capacity, test rankings against evidence exclusions and compare pilot budgets under staffing limits.
- Added 42 structured sources and reviewed 35 statistics against the ad71693 baseline. Withhold 10 unsupported figures. Record prior values, 15 English citation decisions and 10 URL replacements.
- Separate cited sources from uncited legacy entries, require exact URLs for verified data, and regenerate both editions from one set of scenario inputs.

### Evidence and resilience review · 2026-12-15

- Added a demographic comparison and local staffing measure, a legal comparison of voting, candidacy and appointment, and an evidence-based review of local interference in both editions.
- Distinguished frequency assignment, station exemptions, network approvals, contract rights and ITU proposals. Separated solar radio blackouts, radiation and geomagnetic storms. Proposed a local service trial with explicit outcomes and a competing hypothesis.
- Added 27 sources (`src-197` through `src-223`), including the DGBAS yearbook and dated NCC service list. Restored 15 prosecutions alongside 64 people in the 2024 NSB data. Withdrew unsupported counts for election deepfakes and GoLaxy targets pending evidence.
- Added a shared full-text catalog, tagged numeric checks, negative tests and bilingual verification summaries. The subsequent review records decisions on the retained English alternatives.

### Earlier data refresh · 2026-12-05

#### Added

- Statistics: every data point has `as_of` (the date the value was last checked against its source) and `refresh_cycle` (`quarterly`, `annual`, `event` or `static`); both are required by the schema. The validator reports, without failing, the points past their re-check interval and the quarterly or annual points whose measurement period ended more than 12 months ago; `--today YYYY-MM-DD` overrides the date.
- Both full texts: a "2025–2026 developments" section at the end of each of the 16 domain chapters (facts, their bearing on the chapter's conclusions, with inferences marked as the author's judgment and unread sources marked as to be verified); section 17.5 compares ten recommendations with current policy (consistent, behind, ahead, to be verified); 54 new reference entries [223]–[276].
- 16 new bibliography and registry sources (src-181 to src-196) for the refreshed statistics.

#### Changed

- Figures refreshed to 2026 sources, in text and statistics: Taiwan defense budgets (FY2026 NT$949.5 billion, 3.32% of GDP on a NATO-style basis; FY2027 NT$1.1225 trillion including special budgets still to be reviewed), the PRC 2026 defense budget (RMB 1.9096 trillion), the special act (NT$780 billion ceiling), drone procurement (48,750 units), the T-Dome estimate, TSMC's share (72.5% in 2Q26) and 2nm production, TSMC's U.S. commitment (US$265 billion), imported energy share (95.4%) and generation mix, the Maanshan shutdown and the 2025 and 2026 referendums, LNG safety stock (11 days from 2025, 14 days from 2027), solar and offshore wind, food self-sufficiency (30.4%), submarine cables, foreign exchange reserves, FORMOSAT-8, the AI Basic Act, the Virtual Asset Service Act, NIST IR 8547, U.S. arms-sale notifications, the U.S.-Taiwan Agreement on Reciprocal Trade (signed 2026-02-12, not yet sent to the Legislative Yuan as of 2026-11-26), Prime Minister Takaichi's remarks and the 2025 fertility rate.
- Expired targets (solar 20 GW, renewables 20%) are restated as original target, actual result and new target.
- Chapter 3 force-size table: the Taiwan figures for personnel, combat aircraft and ships (about 188,000, 400 and 26) could not be traced to a source and were withdrawn; the PRC figures now carry year and source (2024 editions of the U.S. DoD report and IISS, via Heritage); ratios are no longer given.
- `ch16-004`: AARO case holdings are 1,870 as of 2025-05-30 (FY2025 report); the 801 of the FY2023 report is a figure as of 2023-04-30.
- README and both verification reports: data vintage notice, and tier and confidence counts (tier 1: 119, tier 2: 65; confidence high 88, medium 112).

#### Limitations as of 2026-12-05

- Not verified at the primary source in this update: actual active-duty strength (the 2025 Defense Report PDF exceeded the fetch limit), Taiwan's combat aircraft and ship counts, the 2025 DoD report and IISS 2026 PRC figures, Hai Kun's first-dive date and delivery, actual annual drone output, FIPS 206 status, the Eastern Theater Command's own announcements of the 2025 drills, the 2025 espionage indictment count, the text of the 2025–2026 cable-protection amendments, the status of the Maanshan restart after the 2026 referendum, the status of the roughly US$14 billion arms package after October 2026, and the Yunlin and Hualien recount results.
- Chapters 4, 7, 14 and 16 have short update sections based on few sources; the flagship acceptance test "no figure older than 12 months" is not met for the PRC force-size rows.
- The earlier parity audit flagged 95 likely differences. The December 15 entry describes the subsequent migration.

## [1.0.1] - 2026-12-05

Stage 0 of the revision plan: fix what can be shown wrong, and make the validator report what it does and does not check. Everything listed below under the earlier "Unreleased" headings is first released in this version.

### Fixed

- Chapter 3: seven citations ([158], [159], [160]-[164]) pointed at small-modular-reactor and fusion references. They now cite new entries [203]-[209] in both languages: DoD China Military Power Report 2024, CSIS DF-17 profile, CRS Patriot report, Glide Phase Interceptor, Hsiung Sheng, Chiashan, civil defense shelter counts (the runway-tunnel and detection-time statements in the Chiashan paragraph are marked as not confirmed or as author judgment). The shelter count now reads as a range (about 90,000 to over 100,000) because official figures differ by year. The Patriot unit-cost figures (US$3-4 million per PAC-3) are still without a primary source: the sentence now says they are estimates, and the CRS report is cited only for the PAC-3 table row.
- Executive summary: the 90-day stockholding standard belongs to oil (IEA), not natural gas.
- Chapter 1: the PLA Navy exceeds the U.S. Navy in ship count, not total tonnage; corrected a Simplified Chinese character (峽).
- Chapter 4: the PLA Strategic Support Force was dissolved on 2024-04-19; QKD is no longer described as immune to jamming or as an ultimate solution.
- Chapter 7: Taiwan CDC became an administration under MOHW in 2013, not 2024.
- Chapter 9: the digital-asset reserve and stablecoin items now note that issuers and custodians can freeze assets; the cross-reference to the data-preservation section now says 9.4 (Chinese text); the Estonia KSI row no longer calls it a public blockchain.
- Chapter 12: NIST selected HQC on 2025-03-11; the RSA-2048 table row now cites Gidney and Ekerå (2019) and Gidney (2025) for the time estimate instead of Shor (1994), which remains cited for the algorithm itself.
- Chapter 13: GoLaxy documents are attributed to the Vanderbilt Institute of National Security (2025), with The Record cited for the 399-page count. The "over 5,000" Taiwanese targets figure could not be found in public sources and is marked as pending. The internet-usage figure now cites TWNIC and DataReportal.
- Chapter 15: two sentences whose citations only showed political or humanitarian contact (Argentina, Ukraine) now label the capability claim as the author's judgment and state the evidence; the 21st-Century Trade Initiative now cites USTR.
- Chapter 16: IAA is the International Academy of Astronautics (Chinese text).
- Chapter-count wording: sixteen domain chapters plus one synthesis chapter (README, both full texts including the central thesis, `CITATION.cff`, `CLAUDE.md`).
- Statistics: 16 date values rewritten to ISO 8601 (for example `Q3 2024` to `2024-07/2024-09`).

### Added

- Validator: numbered full-text citations `[n]` must have a reference entry in the same file and no number may be defined twice; statistics dates must be ISO 8601. Report-only findings: zh-TW/en reference parity, per-heading citation parity, never-cited references.
- `--write-parity-report` option and `docs/citation-parity-report.md` (the baseline to bring to zero).
- Data vintage notices in `README.md` and both verification reports; the scope of the citation checks and section 8.4 of both reports now state what is and is not machine-checked.
- `source-registry.json`: `archive_url` for 2 of the 15 `missing` URLs; `archive_checked` and a note for all 15 (no Wayback snapshot exists for the other 13).
- 20 new reference entries [203]-[222] in both full texts.

### Changed

- The scheduled live URL audit is report-only: it no longer enforces registry status and cannot fail the run; its output goes to the job summary.
- `CITATION.cff`: `version: 1.0.1`, `date-released: 2026-12-05`.
- Entry [187] now cites the Vanderbilt release instead of IORG.

### Known limitations

- GitHub disabled the workflow for inactivity; it needs to be re-enabled (`gh workflow enable`).
- zh-TW and en reference lists still differ (see `docs/citation-parity-report.md`).
- Whether a cited source supports its claim is not machine-checked.
- Statistics and prose have not been refreshed for developments after March 2026.

### Earlier changes, first released in 1.0.1 (2026-03-16 to 2026-07-07)


#### Added

- `docs/revision-plan.md` as the repository-level remediation roadmap
- AI collaboration disclosure expectations in `README.md`, `CONTRIBUTING.md`, and a PR template

#### Changed

- Statistics schema now distinguishes source traceability from evidence strength through `evidence_tier`, `claim_type`, `confidence_level`, and `verification_mode`
- Ch16 statistics file renamed to align with the current chapter title
- Bibliography chapter mappings refreshed from current per-chapter references to remove legacy supplement residue
- Validator extended to check evidence metadata, chapter tag residue, and canonical statistics filenames
- AI collaboration disclosure text now records `Claude Code (Opus 4)` and `Codex (GPT-5.4)` as concrete repository-assistance examples

- **Chapter 3 expansion: Missile Defense and Hardened Infrastructure** — Two new sections added to Asymmetric Defense chapter:
  - Section 3.5: Missile Defense and Hypersonic Threats — DF-17/DF-27 threat assessment, multi-layer defense architecture analysis (Tien Kung III, PAC-3), counter-hypersonic strategies (GPI, directed energy), detection and early warning, offensive counterforce
  - Section 3.6: Hardened Infrastructure and Underground Strategy — Chiashan AFB model, eastern strategic depth, underground munitions/fuel storage, decentralized command architecture, highway runway strips, civil defense shelter modernization (Swiss/Israeli models), critical infrastructure hardening standards
  - Three new policy recommendations (items 10-12) in renumbered Section 3.7
  - 7 new statistics (ch03-013 to ch03-019) and 7 new sources ([src-158] to [src-164])

#### Fixed

- Statistics schema regex pattern updated to remove obsolete S[0-9] alternative
- Stale "fourteen core domains" references updated to "sixteen" in full-text files
- Verification report source counts updated (169 sources, 200 data points)
- **Duplicate source IDs resolved**: Ch05 nuclear energy sources [src-056]–[src-060] renumbered to [src-165]–[src-169] to eliminate collision with Ch10 (Space) and Ch12 (Quantum) sources
- **Ch14 statistics ID gaps closed**: Renumbered ch14-004→003, ch14-005→004, ch14-006→005, ch14-008→006, ch14-009→007, ch14-010→008 (sequential ch14-001 to ch14-008)
- Source type breakdown tables in verification reports updated from 95-source totals to full 169-source categorization

#### Changed

- **Major chapter reordering and renumbering**: Restructured from 6 Parts to 7 Parts for improved narrative flow
  - Part IV: Resource Security & Biological Resilience (Ch5 Energy, Ch6 Food & Water, Ch7 Biological Security)
  - Part V: Communications & Economic Resilience (Ch8 Communications, Ch9 Financial, Ch10 Space)
  - Part VI: Technology & Intelligence (Ch11 AI, Ch12 Quantum, Ch13 Cognitive Defense, Ch14 Technology Ethics)
  - Part VII: International Strategy & Emerging Domains (Ch15 International, Ch16 Non-Traditional Security)
- **Chapter renumbering map**: Old Ch7→8, Ch8→9, Ch9→10, Ch10→11, Ch11→12, Ch12→13, Ch13→15, Ch14→16, Ch15→14, Ch16→7
- All statistics files, reference files, cross-chapter linkages, and section headers renumbered accordingly
- Biological Security (formerly Ch16) repositioned as Ch7, immediately after Ch6 Food & Water Security, reflecting strong agricultural bioterrorism linkage

#### Added

- **New Chapter 16: Biological Security** — Dedicated chapter covering biowarfare threats, CCP biological programs and strategic intent, COVID-19 origins analysis, agricultural bioterrorism (including Reedley CA unauthorized biolab), genetic modification as a security domain, synthetic biology dual-use risks, Taiwan's biological vulnerability assessment, pandemic preparedness and response architecture, and 11 policy recommendations across three time horizons. 9 sections (16.1–16.9).
- New ch16-biosecurity-stats.json with 10 statistics entries (ch16-001 to ch16-010)
- New ch16-references.md with 15 sources ([src-142] to [src-156])
- **New Chapter 15: Technology Ethics** — Covers six domains: genetic modification and genome engineering, synthetic biology and artificial life, brain-computer interfaces and consciousness engineering ethics, end-of-life ethics and euthanasia, surrogate motherhood and reproductive technology, and autonomous weapons and AI ethics in warfare. 9 sections (15.1–15.9) with 10 policy recommendations across three time horizons.
- **New Section 10.5: Brain-Computer Interfaces and Neurocognitive Technologies** — BCI technology landscape, military/defense applications, neurocognitive warfare as emerging threat, Taiwan's strategic positioning, and cross-chapter linkages.
- 5 new sections in Chapter 12: CCP Cognitive Warfare Supply Chain (12.2), Platform-Specific Infiltration Strategies (12.4), Economic Coercion as Cognitive Warfare (12.5), Institutional Infiltration and Co-optation (12.6), Cross-Chapter Linkages (12.10)
- 8 new policy recommendations in Chapter 12 (items 11–18: offensive intelligence, platform governance, economic defense, institutional protection)
- 3 new BCI policy recommendations in Chapter 10 (items 10, 11, 13)
- 10 new statistics entries in ch12-cognitive-statistics.json (ch12-011 to ch12-020: state-generated posts, V-Dem ranking, GoLaxy documents, AI deepfakes, NSB espionage cases, Meta CIB takedowns, OpenAI disruptions, targeting database, economic coercion incidents, four-layer command structure)
- 4 new statistics entries in ch10-ai-statistics.json (ch10-011 to ch10-014: BCI market size, DARPA N3 investment, Neuralink trials, global BCI patents)
- New ch15-ethics-stats.json with 10 statistics entries (ch15-001 to ch15-010)
- New ch15-references.md with 13 sources ([src-129] to [src-141])
- 9 new sources in ch12-references.md ([src-116] to [src-124])
- 4 new sources in ch10-references.md ([src-125] to [src-128])

#### Changed

- **Restructured Chapter 15 (Technology Ethics)**: Extracted biological content (Sections 15.2 Genetic Modification and 15.3 Synthetic Biology) to Chapter 16. Renumbered remaining sections (15.4→15.2 through 15.9→15.7). Updated title to "Consciousness Engineering, Reproductive Ethics, and Emerging Technology Governance". Updated policy recommendations and cross-chapter linkages.
- Statistics ch15-003 (CRISPR) and ch15-007 (cloning) moved to ch16-009 and ch16-010 respectively
- References [src-131], [src-134], [src-138] moved to Chapter 16 as [src-153], [src-154], [src-155]
- **Updated README.md**: Domain count from fifteen to sixteen, updated Ch15 description, added Ch16 row
- **Strengthened Chapter 12 (Cognitive Defense)**: Expanded from 6 sections (12.1–12.6) to 11 sections (12.1–12.11), integrating CCP cognitive warfare structural analysis including four-layer command structure, supply chain infrastructure, platform infiltration, economic coercion, and institutional co-optation
- **Renamed Chapter 12**: "Cognitive Defense" → "Cognitive Defense — CCP Cognitive Warfare, Deepfake Threats, and Social Trust Infrastructure"
- **Expanded Chapter 12 Section 12.1**: Added CCP four-layer command structure subsection (Party → Military → Enterprise → Shadow)
- **Expanded Chapter 12 Section 12.3** (formerly 12.2): Added 2024 Taiwan election AI interference case study
- **Renumbered Chapter 10**: Section 10.5 (Policy Recommendations) → 10.6 to accommodate new BCI section
- **Updated README.md**: Domain count from thirteen to fifteen, updated Ch12 description, added Ch15 row
- **Updated Executive Summary**: Revised Ch12 description and added Ch15 domain row in both languages
- **Updated cross-chapter linkages** in Ch14 to reference Ch15
- **Updated verification reports** (both languages) to reflect new chapter and data counts

#### Fixed

- Fixed ch12-references.md header (incorrectly stated "Chapter 11" instead of "Chapter 12")

#### Previous Changes

- **Reorganized Chapter 14**: Dissolved the catch-all "Forward Strategy" chapter; redistributed content to thematically appropriate locations
  - Controlled nuclear fusion (14.1) → Chapter 5, Section 5.5
  - Long-distance energy transmission (14.2) → Chapter 5, Section 5.6
  - National blockchain infrastructure (14.3) → Chapter 8, Section 8.5
  - UAP investigation (14.4) remains as standalone Chapter 14, renamed "Non-Traditional Security Threats"
- **Renamed Chapter 8**: "Financial Resilience" → "Financial and Digital Resilience" to reflect expanded blockchain coverage
- **Renamed Part VI**: "Society & International" → "Society, International, and Emerging Domains"; absorbed Chapter 14 (eliminated Part VII)
- **Updated Executive Summary**: Domain overview table now reflects all 14 chapters with accurate descriptions
- **Renumbered sections**: Ch5 (5.5→5.7, 5.6→5.8, 5.7→5.9) and Ch8 (8.5→8.6, 8.6→8.7) to accommodate new content

#### Fixed

- Corrected cross-chapter linkage labels in Chapters 2, 3, and 4 (wrong chapter numbers/names for Communications Resilience, Cognitive Defense, and International Linkages)
- Fixed satellite communications reference in Ch7 policy recommendations (pointed to Ch8 instead of Ch9)

#### Added

- 6 new policy recommendations in Chapter 5 (items 17-22: fusion funding, HVDC feasibility, international fusion R&D, superconducting cable pilot, commercial fusion participation, SBSP demonstration)
- 5 new policy recommendations in Chapter 8 (items 13-17: DID pilot, land registry pilot, post-quantum blockchain, strategy office, national blockchain deployment)
- 8 UAP-focused policy recommendations in Chapter 14 (across 3 time horizons)
- Cross-chapter linkage sections for new Ch5 and Ch8 content
- 7 new statistics entries in ch05-energy-stats.json (fusion and energy transmission data)
- 2 new statistics entries in ch08-financial-statistics.json (blockchain precedent data)
- Energy and blockchain source references added to ch05-references.md and ch08-references.md

## [1.0.0] - 2026-03-16

### Added

- Initial release of 12 chapters + 1 supplement covering Taiwan's multi-domain national strategy
- Complete bilingual content (正體中文 and English)
- Structured statistics data (JSON) with source citations for all chapters
- Historical timeline datasets (CSV)
- Cross-country comparison datasets (CSV)
- Master bibliography with 100+ annotated references
- Data verification reports (bilingual)
- JSON Schema for data validation

[Unreleased]: https://github.com/djchrisssssss/taiwan-national-strategy/compare/v1.1.2...HEAD
[1.1.2]: https://github.com/djchrisssssss/taiwan-national-strategy/compare/v1.1.1...v1.1.2
[1.1.1]: https://github.com/djchrisssssss/taiwan-national-strategy/compare/v1.1.0...v1.1.1
[1.1.0]: https://github.com/djchrisssssss/taiwan-national-strategy/compare/v1.0.1...v1.1.0
