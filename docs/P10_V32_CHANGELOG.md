# P10 version 3.2 changelog

Version 3.1 to version 3.2, 9 December 2026. Every source below was accessed on 9 December 2026. The capital cycle data and the Volkswagen voting shares are unchanged.

## 1. Register schema

Old: 18 CSV columns, with no separate transaction dates, status or stake type. The paper described fourteen coding fields.

New: 23 CSV columns. Five fields added: `announcement_date`, `agreement_date`, `completion_date`, `transaction_status`, `stake_type`. Transaction status takes the values announced, signed, pending, completed or failed. Stake type takes the values common shares, common shares plus cash-settled options, state blocks, remaining shares, free float, administrative control, joint venture equity, cross-shareholding or undisclosed.

Affected files: `data/reference/oem_history.csv`, `data/reference/oem_history_ownership.csv`, `data/reference/oem_history_context.csv`, `tools/build_p10_register.py`, `docs/P10_REGISTER_TABLE.md`, section 4.2 and Appendix B of the paper.

## 2. Individual corrections

| Item | Old value in v3.1 | New value in v3.2 | Source and access date |
|:--|:--|:--|:--|
| Volkswagen 1937 | Layer state; event type founding; event "State founding"; stake 100 percent | Layer party; event type founding_subsidiary; event "German Labour Front founds Volkswagenwerk as a subsidiary"; stake 100 percent; completion 1937-05-28. Note: founded as Gesellschaft zur Vorbereitung des Deutschen Volkswagens mbH, DAF asset management company 380,000 of 480,000 Reichsmarks, renamed Volkswagenwerk GmbH on 16 September 1938 | https://www.volkswagen-group.com/en/history-15914 and https://www.volkswagen-group.com/en/volkswagen-chronicle-17351/1937-to-1945-founding-of-the-company-and-integration-into-the-war-economy-17354, accessed 9 December 2026 |
| Volkswagen 1945 | Layer state; instrument control; event type control_transfer; stake 100 percent; buyer British military government | Instrument trusteeship; event type trusteeship; stake blank; stake type administrative_control; completion 1945-06; country DE/GB. Note: confiscated under Control Council Law No. 52 and administered in trusteeship, no shares purchased | https://www.volkswagen-group.com/en/volkswagen-chronicle-17351/1945-to-1949-the-work-of-the-british-17355, accessed 9 December 2026 |
| Volkswagen 1949 | Event type nationalisation; instrument common_share; stake 100 percent; buyer "Lower Saxony and the federal state" | Event type trusteeship_transfer; instrument trusteeship; stake blank; stake type administrative_control; completion 1949-10-08; buyer "Federal Government (trustee), administration by Lower Saxony". Note: Ordinance 202, ownership left open until privatisation | https://www.volkswagen-group.com/en/volkswagen-chronicle-17351/1945-to-1949-the-work-of-the-british-17355, accessed 9 December 2026 |
| Volkswagen 1960 | Layer mixed; instrument blocking_minority; stake 60 percent; event "IPO and Volkswagen Law" | Layer mixed, now defined as a private majority with two state blocks; instrument statutory_blocking_minority; stake 40 percent; stake type state_blocks; completion 1960-08-22; event "Flotation: 60 percent private, 20 percent Federal Republic, 20 percent Lower Saxony". Note: 60 percent people's shares, 20 percent each for the Federal Republic and Lower Saxony, four-fifths threshold under the law of 21 July 1960 | https://www.volkswagen-group.com/en/volkswagen-chronicle-17351/1950-to-1960-internationalisation-and-mass-production-in-the-era-of-germanys-economic-miracle-17356; https://www.vwpress.co.uk/releases/1468; https://europa.eu/rapid/press-release_MEMO-11-826_en.htm, all accessed 9 December 2026 |
| Porsche 2008 | Stake 74 percent; event "Porsche raises its Volkswagen stake to 74 percent"; no stake type | Stake 42.6 percent; stake type common_shares_plus_cash_settled_options; event "Porsche reaches 42.6 percent of Volkswagen common shares plus options for 31.5 percent". Note: 31.5 percent cash-settled options, 74.1 percent economic exposure, no votes from the options | https://www.porsche-se.com/en/media/press-releases/detail/porsche-heads-for-domination-agreement-1, accessed 9 December 2026 |
| Porsche AG 2009 | One event in 2009: stake 100 percent; event "VW integrates Porsche AG" | Event 30: 49.9 percent acquired on 2009-12-07 for about EUR 3.9 billion, announced and agreed 2009-08-13, status completed | https://www.porsche-se.com/en/media/press-releases/detail/porsche-to-increase-sales-with-the-panamera-1 and https://www.volkswagen-group.com/en/the-history-of-the-brands-17668/the-history-of-porsche-17688, accessed 9 December 2026 |
| Porsche AG 2012 | No separate event | New event 64: remaining 50.1 percent acquired on 2012-08-01, announced 2012-07-04, status completed. Result: 100 percent ownership | https://www.porsche-se.com/en/media/press-releases/detail/porsche-se-and-volkswagen-ag-create-integrated-automotive-group-1 and https://www.volkswagen-group.com/en/the-history-of-the-brands-17668/the-history-of-porsche-17688, accessed 9 December 2026 |
| Geely and Volvo 2010 | Layer foreign_state; stake 100 percent | Layer foreign_private; stake 100 percent; announced and agreed 2010-03-28, completed 2010-08-02, status completed. Note: Zhejiang Geely Holding Group is a privately held group; purchase price USD 1.8 billion | https://www.volvocars.com/intl/media/press-releases/8538DA2146FD0F60/, accessed 9 December 2026 |
| Italdesign and UST | 2025 divestment, stake 90 percent, no dates or status, read as completed | Announced 2025-12-10, agreed 2025-12-10, completed 2026-08-31, status completed; stake blank, stake type undisclosed. Note: stake size and price not disclosed; Lamborghini retained a significant minority stake | https://www.audi.com/en/media-releases/audi-group-forms-strategic-partnership-ust-acquires-majority-stake-in-italdesign-16938 and https://www.ust.com/en/who-we-are/ust-newsroom/ust-and-italdesign-unite-design-engineering-and-ai-to-shape-the-future-of-mobility, accessed 9 December 2026 |
| IAV and Accenture | 2026 divestment, stake 70 percent, no dates or status, read as completed | Announced 2026-11-30, agreed 2026-11-30, completion blank, status signed; stake 70 percent, stake type common_shares. Note: subject to closing conditions and regulatory approval, not completed at 9 December 2026 | https://www.volkswagen-group.com/en/press-releases/volkswagen-group-and-accenture-to-form-ai-driven-engineering-joint-venture-20905, accessed 9 December 2026 |
| Everllence and Bain Capital | 2026 divestment, stake 51 percent, value 7,400 million euro, no dates or status, read as completed | Announced 2026-06-24, agreed 2026-06-24, completion blank, status signed; stake 51 percent, stake type common_shares. Note: closing still expected before the end of 2026 on 8 December 2026 | https://www.everllence.com/company/press-releases/details/2026/06/25/volkswagen-group-enters-into-exclusive-arrangement-with-bain-capital-for-sale-of-majority-stake-in-everllence and https://www.volkswagen-group.com/en/press-releases/volkswagen-group-accelerates-implementation-of-future-plan-and-raises-forecast-for-2026-20906, accessed 9 December 2026 |
| Bugatti Rimac | 2026 divestment, stake 45 percent, no dates or status, read as completed | Announced 2026-04-24, agreed 2026-04-24, completed 2026-09-09, status completed; stake 45 percent, stake type common_shares | https://newsroom.porsche.com/en/2026/company/porsche-bugatti-rimac-stakes-42221.html and https://newsroom.porsche.com/en/2026/company/porsche-completes-sale-of-bugatti-rimac-43231.html, accessed 9 December 2026 |
| Rimac Group 20.6 percent | Not in the register | New event 65: Porsche sells its 20.6 percent stake in Rimac Group to a consortium led by HOF Capital; announced and agreed 2026-04-24, completed 2026-09-09, status completed; layer institutional, stake type common_shares | https://newsroom.porsche.com/en/2026/company/porsche-bugatti-rimac-stakes-42221.html and https://newsroom.porsche.com/en/2026/company/porsche-completes-sale-of-bugatti-rimac-43231.html, accessed 9 December 2026 |

## 3. Statistical wording

| Item | Old wording | New wording | Evidence |
|:--|:--|:--|:--|
| HAC and bootstrap | "HAC p values range from 0.022685 at one lag to 0.000157 at ten lags" presented as loss of robustness; "the HAC p value moves with the lag length" | Every reported HAC lag length (1, 3, 5, 10) gives a p value below 0.05, so the result is not sensitive to the 5 percent threshold within HAC. It is sensitive to the inference method, because every block-bootstrap interval contains zero at block lengths 5, 10, 15 and 20 | `data/model/p10_revision_review/p10_hac_lag_sensitivity.csv` and `data/model/p10_bootstrap_sensitivity.csv`, generated 9 December 2026 |
| Overlap | "Five-year windows that start one year apart share four years of calendar time"; "the five-year windows overlap by four years" | Removed. The dependent variable is a single annual return in calendar year t plus five, so the pairs do not contain five overlapping annual returns. Dependence is serial: the regressor and the return series are autocorrelated and adjacent pairs share calendar years | Estimator definition in section 5.1 and `tools/p10_analysis.py`, run 9 December 2026 |
| Pre-war claim | "The capital cycle is a pre-war phenomenon in this sample" | "The negative association is concentrated in the wartime and macro disruption windows" | Subsample table in section 6.4 and `data/model/p10_subsamples.csv`, generated 9 December 2026 |

## 4. Counts and tables that changed

| Quantity | v3.1 | v3.2 |
|:--|--:|--:|
| Rows in the register | 63 | 65 |
| Ownership and control events | 38 | 40 |
| Context or duplicate rows | 25 | 25 |
| Strategic layer | 20 | 21 |
| Mixed layer | 8 | 8 |
| State layer | 4 | 3 |
| Family layer | 3 | 3 |
| Institutional layer | 2 | 3 |
| Party layer | 0 | 1 |
| Foreign state layer | 1 | 0 |
| Foreign private layer | 0 | 1 |
| Acquisitions | 13 | 14 |
| Divestments | 7 | 8 |
| Joint ventures | 5 | 5 |
| Minority stakes | 3 | 3 |
| Mergers | 2 | 2 |
| Bankruptcies | 2 | 2 |
| Founding | 1 | 0 |
| Subsidiary founding | 0 | 1 |
| Control transfer | 1 | 0 |
| Trusteeship | 0 | 1 |
| Trusteeship transfer | 0 | 1 |
| Nationalisation | 1 | 0 |
| Privatisation | 1 | 1 |
| Initial public offering | 1 | 1 |
| Failed acquisition | 1 | 1 |
| Common share instrument | 28 | 29 |
| Joint venture contract | 4 | 4 |
| Cross-shareholding | 2 | 2 |
| Pyramid | 2 | 2 |
| Control instrument | 1 | 0 |
| Blocking minority | 1 | 0 |
| Statutory blocking minority | 0 | 1 |
| Trusteeship instrument | 0 | 2 |
| State events using a control instrument | 1 of 4 | 2 of 3 |
| Strategic events using a control instrument | 0 of 20 | 0 of 21 |
| Institutional events using a control instrument | 0 of 2 | 0 of 3 |
| Completed events | not coded | 37 |
| Signed events | not coded | 2 |
| Failed events | not coded | 1 |
| Share of strategic, institutional and foreign private events before 1980 | not reported | 3 of 7, 42.9 percent |
| Share of strategic, institutional and foreign private events from 1980 | not reported | 22 of 33, 66.7 percent |

Unchanged: the Volkswagen Herfindahl bound 0.352989 to 0.362398, the top-three voting share 90.3 percent, the effective number of owners 2.76 to 2.83, all capital cycle coefficients, standard errors, p values, subsample correlations and rolling window statistics.

## 5. Code and reproducibility changes

- `tools/build_p10_register.py` now writes the 23-field schema, the corrected records and the two Appendix B tables in `docs/P10_REGISTER_TABLE.md`.
- `tools/p10_analysis.py` now computes the register counts and writes `data/model/p10_register_summary.csv`; it writes the block-length sensitivity to `data/model/p10_bootstrap_sensitivity.csv`; the block bootstrap now uses the seed convention 20261208 plus the block length, so the script reproduces Table A2 exactly.
- The rolling correlation in `tools/p10_analysis.py` now uses 40 calendar-year windows rather than 40 complete-case rows. It reproduces the 103 windows, median minus 0.198154, minimum minus 0.627222, maximum 0.267768 and 78.64 percent negative share reported in section 6.5. The last window ends in 2015, not in 2020, and the text now says so.
- The withdrawn `power_block` function and its output were removed from `tools/p10_analysis.py`, because the manuscript reports no Fisher interval and no minimum detectable effect.
- The SHA256 hashes of `p10_lag_correlations.csv`, `p10_subsamples.csv` and `p10_exclusions.csv` are unchanged, because the capital cycle inputs did not change.

## 6. Not verified or left open

- Italdesign stake percentage. No source gives a figure. Audi says "majority stake", Lamborghini "significant stake", and Audi states that the investment value and contract details were not disclosed. The v3.1 figure of 90 percent is not supported by any source found and is replaced by a blank stake with stake type "undisclosed". The 31 August 2026 completion date comes from a trade press report (AutoNext, 31 August 2026); UST's own completion release is dated 7 September 2026. The register uses 31 August 2026 with a note.
- Everllence agreement date. Volkswagen's 8 December 2026 release states that the agreement with Bain Capital was announced on 24 June 2026; the Everllence release is dated 25 June 2026. The register records 24 June 2026 as both announcement and agreement date, which is the date Volkswagen gives for the announced agreement, not a separately documented signature date.
- Porsche SE 2009 release date. The source is cited as December 2009 rather than a specific day, because the release date was not re-verified to the day in this revision.
- Volkswagen 1960 completion date 22 August 1960 is the date of entry in the Commercial Register as Volkswagenwerk AG given in the Volkswagen chronicle. The first trading date, 7 April 1961, is recorded in the notes.
- `docs/OWNERSHIP.md` still describes the v3.1 layer counts and the fourteen-field schema. It was not updated in this revision and should be aligned before submission.
- The Declaration of generative AI and AI-assisted technologies section was retained unchanged from v3.1. It does not name any assistant or model.