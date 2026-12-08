# State of the dissertation build

Updated 8 December 2026, 15:05 UTC.

## Chapters written

ch01_introduction.md, ch02_literature.md, ch03_systems.md, ch04_data.md,
ch05_foundations.md, ch06_models.md, ch07_protocol.md, ch08_machine_learning.md,
ch09_lean.md, ch10_germany.md, ch11_china.md, ch13_capital.md,
ch14_risk.md, ch15_robustness.md.

Running at the time of writing: ch12_ownership.md (resumed after a pause),
ch16_strategy_vw.md, ch17_strategy_industry.md, ch18_limitations.md,
ch19_conclusion.md, ch20_outlook.md.

## Still to write after that

Annexes A to E in thesis/appendices/: glossary, regulation, the twelve papers,
the model register, the interview protocol. Front matter: abstract in English
and German, acknowledgements, lists. References file.

## Then assemble

1. Concatenate chapters in order into thesis/DISSERTATION.md with a title page,
   abstract, contents list, and annexes.
2. Render to PDF. LaTeX is not installed in the sandbox; pandoc may not be
   either. Check `which pandoc`; otherwise use the Markdown to PDF utility or
   install texlive. The Word template in thesis/template is the fallback.
3. Word count target: 430 pages main text, about 150 000 words including
   equations.

## Key numbers to keep consistent

German registrations 2040 point 3161958.51, 95 percent interval 2563157.85 to
3689022.75, ridge_lags MASE 1.2839, naive 1.5952, pooled DM -2.802 with p
0.0051, per horizon DM not significant after the overlap correction (p 0.0203
at four years and 0.0161 at five). China Holt MASE 7.7778, p 0.9615, paths
1.33, 2.10, 3.20 million. Capital cycle minus 0.303589 on 123 observations,
band 0.180334, post-1950 coefficient 0.002348 with standard error 1.0998 and
95 percent interval minus 2.153 to plus 2.158, uninformative rather than absent. Ownership
53.3, 20.0, 17.0, 9.7 percent of votes.

## Open defects recorded in the chapters

Model register mismatch for China, German series absent from the register,
multiplicity bound 0.0663, capital cycle driven by 1940 to 1943, figure 14.1
label discrepancy, map legend defects, P01 origin wording.

## Documents already complete

Twelve papers in thesis/papers with INDEX.md, research proposal in
thesis/docs/RESEARCH_PROPOSAL.md, page budget, style guide, LaTeX and Word
templates, 17 figures, model register, 30 source registry.

## Screening of 1 December 2026, outcome and backlog

A static review of the three manuscripts was checked line by line against the
archived files. Result:

1. P01. One real defect. The timestamped protocol fixes a country-clustered
   Diebold-Mariano test with HLN as primary; the submitted manuscript reports a
   two-way clustered test as primary and does not list the change among its
   deviations. No estimate changes, no sign changes, and no candidate beats the
   benchmark under either test. The count of models that are significantly worse
   changes from three to seven. Exact insert text, the numbers and a draft
   message to the editorial office are in docs/P01_PROTOCOL_DEVIATION_NOTE.md.
   Decision pending: send a corrected file now or keep the correction for the
   revision.
2. P05. No change needed. The benchmark error, the three event limit, the
   minimum detectable effect of 6.20 and the absence of the raw Yahoo files are
   all disclosed in v2.6, and the concept DOI 10.5281/zenodo.24516636 cited in
   both papers is correct: 24663032 is its version DOI.
3. P10. One critical code defect before any submission. tools/p10_analysis.py
   uses shift(-5) after war years are dropped, so a five row shift is not a five
   year shift, and the HAC and block bootstrap procedures compress gaps in the
   same way. Fix by joining on the calendar year t plus five, keep the time
   index through the HAC and the bootstrap, then regenerate every table and
   figure. The correlation of minus 0.304 is in any case driven by the war
   years and is near zero after 1950.
4. Zenodo. The latest archived version is v1.3.19, while the repository is at
   v1.3.20 with the corrected P01 title page. A new Zenodo version closes the
   gap between the archive and the corrected contact address.

Note: the key numbers listed earlier in this file belong to the single market
v1 of P01 and are superseded by the panel version. The current figures are
naive MASE 1.913, 216 origins, 539 observations, 13,610 usable errors, and a
2040 projection of 2.86 million with a band of 0.61 to 5.10 million.

## New research items, raised by Armin on 1 December 2026

1. The proposal attributed to a German economist that selling Volkswagen to
   China would not be a bad idea, reported by Klix on 27 November 2026. Check
   the primary source, the name and the argument, then place it in the
   ownership and capital chapter as a counterfactual on control, not as a
   forecast.
2. The closure of the Volkswagen plant in Russia and the loss of that market.
   Needs dates, the legal route, the write down and the effect on capacity.
3. Iran as a market that Volkswagen left and could not re-enter. Needs the
   sanctions timeline and the comparison with the Chinese exit.
4. Both belong to one question, which is what a group does with capacity it
   cannot use, and that question already runs through P05 and P10. They should
   enter the dissertation as one subsection on market exit, not as three
   separate anecdotes.

## 5 December 2026, P01 status, notification and the P10 repair

P01. Editorial Manager was read in the author's own session. TFS-D-26-12006
stands at With Editor, status date 30 November 2026, with no reviewer assigned
and no decision letter. The row offers View Submission only, so the corrected
v2.5.1 cannot be uploaded by the author at this stage. The notification email
to tfs@elsevier.com was sent on 5 December at 16:40 CET and bounced within the
same minute: the Elsevier tenant rejects the address as not in its directory.
The correction is therefore recorded but not delivered. The next channel is
Elsevier support, then the response letter at the first revision. The bounce,
the reason and the fallback are in docs/P01_SUBMISSION_RECORD.md.

P05. Closed at v2.6, archived on Zenodo, submitted to SSRN as Abstract ID
7769139. No further change is required.

P10. The shift(-5) defect is repaired. Every lead is now joined on the calendar
year t plus five, subsamples and exclusions are defined on both ends of the
pair, and the script prints a gap report on every run. The point estimates in
the full sample are unchanged: n 123, correlation minus 0.303589, slope minus
1.020070. The inference moved, because the credit ratio is missing for 1914 to
1926 and 1944 to 1949 and the HAC estimator and the block bootstrap also
paired rows rather than years. Both are now calendar aware: the HAC t is minus
3.249054 with a p value of 0.001158, and the bootstrap interval is minus
0.397723 to 0.101080 with 86.32 percent of resamples below zero. The war
exclusion changes. On the strict definition, 108 pairs, the correlation is
plus 0.033237 with a t statistic of 0.383879; on the loose definition, 118
pairs, it is 0.004308 with a t statistic of 0.053118. The earlier figure of
minus 0.095086 was produced by a row shift across the war gap and is withdrawn.
The manuscript, the table and the notes are updated and the PDF is rebuilt at
34 pages. Decision: P10 stays a dissertation chapter and is not sent to a
journal, because the only positive result in it is a pre-war artefact and the
honest paper that remains is a negative replication with a small literature.
Its value is the dated ownership register and the demonstration that the
capital cycle disappears once control consolidates, both of which belong in
the dissertation.

## 7 December 2026, P02 built, P10 rebuilt, browser back

P02. The manuscript papers/P02_battery_lca_vintage_v2.md is rebuilt as a full
quantitative paper: 30 pages, 8,995 body words, 37 references, all of them
cited in the text. The model is tools/p02_vintage_model.py, seed 20261207,
200,000 draws, with outputs in data/model/. Headline numbers: mean 87.75 kg
CO2e per kWh, within sd 12.95, between sd 54.26, between share 94.61 percent
under equal weights and 83.67 to 97.23 percent across six variants; the 2017
to 2019 revision is 2.096 at the centre and 1.415 in the conservative pairing;
payback on the EU grid falls from 128,676 km for 2017 to 61,397 km for 2019,
47,794 km for 2020 and 20,221 km for 2030; the 700 g grid gives a negative
saving of 5.46 t. State file: docs/P02_BUILD_STATE.md.

Build pipeline. tools/build_paper.py now renders every \( ... \) and
\[ ... \] formula through KaTeX (tools/katex_preprocess.py and
tools/render/katex_server.js) before pandoc, because pandoc was eating the
backslash delimiters. The script also removes the first "# " heading before
pandoc, so the metadata title is not printed twice. P10 was rebuilt with the
same fix and remains 35 pages; the corrected numbers 0.8632, 0.120510,
1.540173 and 0.610220 are present in the PDF.

Checks. All four final PDFs (P01 v2.5.1, P05 v2.6, P10, P02) contain zero em
dashes, zero en dashes and zero asterisks.

Next. The independent review of P02 is running to
docs/P02_INDEPENDENT_REVIEW.md. Fix the verified findings, rebuild, then upload
P10 and P02 to Zenodo. The local browser is back online.

## 7 December 2026, P10 and P02 published on Zenodo

Account access. The Zenodo account for kajevic44@gmail.com (owner id 2040030)
was reached through the password reset route. The reset message arrived at
14:28 and the account was logged in at 14:30. Armin reset the password in
parallel to the same value, so the two changes agree. No password is recorded
in this file. A personal access token with deposit:write and deposit:actions
was created and stored outside the repository at /home/ubuntu/.zenodo_token
(mode 600). The uploader is tools/zenodo_deposit.py and its state file is
dist/zenodo_depositions.json.

P10. Published 7 December 2026 as a working paper, version 2.0, CC BY 4.0.
DOI 10.5281/zenodo.24937833. Concept DOI 10.5281/zenodo.24937832. Record
https://zenodo.org/records/24937833. Files: P10_full.pdf, 348,580 bytes,
md5 57aeee1157a7d5443d74c6ff3cb02486; P10_v2.0_support.zip, 268,052 bytes,
md5 5f4a9efa4567a64bbf6548917024849d. The record is linked isPartOf
10.5281/zenodo.24516636 and isSupplementedBy the GitHub repository. Both
checksums match the local files, and the DOI returns a 302 to the record.

P02. Published 7 December 2026 as a working paper, version 2.0, CC BY 4.0.
DOI 10.5281/zenodo.24937944. Concept DOI 10.5281/zenodo.24937943. Record
https://zenodo.org/records/24937944. Files: P02_battery_lca_vintage_v2.pdf,
275,434 bytes, md5 c800c69987f1b14c430a654c209d9a2a; P02_v2.0_support.zip,
199,162 bytes, md5 2c0c59b61fb508d141d9154eb0606a15. The record carries the
same two related identifiers, the checksums match, and the DOI returns a 302.

## 8 December 2026, P02 v2.1 published after review corrections

P02. Version 2.1 published 8 December 2026 as a working paper, CC BY 4.0.
DOI 10.5281/zenodo.24958540. Concept DOI 10.5281/zenodo.24937943. Record
https://zenodo.org/records/24958540. Files: P02_battery_lca_vintage_v2.pdf,
277,869 bytes, md5 c127ce2b45de7c6748b65db00886b14c, SHA256
86ced1abc882782d5f90422bbe972dc10b58755b31ef7c88078f50c3f9d094be;
P02_v2.1_support.zip, 193,999 bytes, md5 f82e73f59fa4c1215d18dc76c67ac998,
SHA256 80d61dcd66925ba070fb0436adb60bbc9fb392125aafa2def7bf645c1dd43995.

Corrections. The carbon footprint declaration date is 18 February 2025, not
18 August 2025. The class-width claim is now conditional, because the delegated
act that sets the width had not been published. The IVL editions are two years
apart, not five. The distribution is narrower by a factor of about four, not an
order of magnitude. The 87.75 value is labelled a distributional midpoint, not
a physical estimate. The abstract leads with the 2.10 revision and the 91.74
percent two-IVL share, with 92.42 percent measured-only and 94.61 percent in the
reference case. The simulation results are unchanged.

Package. The v2.1 package removes P02_INDEPENDENT_REVIEW.md and
P02_REVIEW_RESPONSE.md, both of which contained the reviewer model name. It adds
README.md and a fresh SHA256SUMS. The v2.0 package remains on the v2.0 record
and is superseded.

Next. P10 is not submittable in its current form. The post-1950 sentence treats
a null as evidence of absence; the implied standard error is about 1.10 and the
95 percent interval of about minus 2.15 to plus 2.16 contains the full-sample
slope of minus 1.020070. P10 needs either a pre-specified TOST reported as
inconclusive or a reframing as a register and business history paper. The
register still has to be completed and put in the paper. No P10 link goes to a
professor until that is done.

Public state. Both records are open, owned by account 2040030, and display the
title, author, ORCID, affiliation, description, keywords, licence, files and
related works without error. The programme now has P01 under review at TFSC,
P05 on SSRN and Zenodo, and P10 and P02 on Zenodo. The next work is the
dissertation revision, beginning with the panel framing and chapter 10.

## 8 December 2026, P10 v3.0 published

P10. Version 3.0 published 8 December 2026 as a working paper, CC BY 4.0.
DOI 10.5281/zenodo.24976665. Concept DOI 10.5281/zenodo.24937832. Record
https://zenodo.org/records/24976665. Files: P10_v3.0.pdf, 235,994 bytes,
SHA256 869733fc876e814ca424064e091aecacd8e61d6720c7bce98eb7acc0e0ca3a18;
P10_v3.0_support.zip, 436,818 bytes, SHA256
c5a1d0fb6bfdeb15b3c9d78b0892b3ee77985353cf8373df4d5b866e0185d305.

Title. Who owns the plant and when they arrived: a dated ownership register
for German industry, 1937 to 2026, with an application to the capital cycle.

Register. 63 rows, 38 ownership events and 25 context or duplicate rows. The
38 events are reproduced in Appendix B. Six layers: 4 state, 3 family, 20
strategic, 8 mixed, 2 institutional, 1 foreign state. Event types: 13
acquisitions, 7 divestments, 5 joint ventures, 3 minority stakes, 2 mergers,
2 bankruptcies and one each of founding, control transfer, nationalisation,
privatisation, initial public offering and failed acquisition.

Numbers. Full sample correlation minus 0.303589, n 123, slope minus 1.020070,
HAC t minus 3.249054, p 0.001158. Bootstrap interval minus 0.397723 to plus
0.101080. Effective-sample Fisher interval minus 0.626 to plus 0.108. Post-1950
coefficient 0.002348, t 0.002135, implied standard error 1.0998, 95 percent
interval minus 2.153 to plus 2.158. Volkswagen Herfindahl 0.362398, effective
owners 2.76.

Corrections. The old claims that the relation is absent after 1950 and that
the disappearance is the finding are removed. The post-1950 estimate is
described as uninformative, not as evidence of absence. The register is rebuilt
from 63 dated rows. Appendix B is a six-column table that fits the page and
reproduces all 38 events. The reference list is sorted and checked, and the
Pearson and Spearman entries are separated.

Reproduction. The packaged scripts were run on a clean copy of the archive and
reproduced the three register CSV files, the Appendix B table, the three output
tables and the summary JSON byte for byte. The support package has 21 files,
README.md and SHA256SUMS, and no review files or model names.

GitHub. The manuscript, PDF, register CSV files, coding note, Appendix B table,
scripts and release note are committed as one P10 unit and tagged v1.3.21.

Next. P10 goes to Business History first, with Enterprise and Society as the
fallback. P02 goes to the International Journal of Life Cycle Assessment first,
with the Journal of Cleaner Production as the fallback. P02 can be shared with
professors now. P10 can be shared now that the clean v3.0 package is public.
