# P10 version 3.0 release note

## Record

Title: Who owns the plant and when they arrived: a dated ownership register for German industry, 1937 to 2026, with an application to the capital cycle

Author: Armin Kajevic, ORCID 0009-0004-1241-8313

Version: 3.0

Publication date: 8 December 2026

DOI: 10.5281/zenodo.24976665

Concept DOI: 10.5281/zenodo.24937832

Record: https://zenodo.org/records/24976665

Licence: Creative Commons Attribution 4.0 International

Supersedes: version 2.0, DOI 10.5281/zenodo.24937833, record 24937833, published 7 December 2026.

## Files

P10_v3.0.pdf, 30 pages, 235,994 bytes, MD5 655fd4232fa056fdd11942e8b1dc6f82, SHA256 869733fc876e814ca424064e091aecacd8e61d6720c7bce98eb7acc0e0ca3a18.

P10_v3.0_support.zip, 436,818 bytes, MD5 e02eea9fbb417215644f9cf54e5ed7a1, SHA256 c5a1d0fb6bfdeb15b3c9d78b0892b3ee77985353cf8373df4d5b866e0185d305.

The support package has 21 files: the manuscript source and PDF, the register in three CSV files, the coding note, the Appendix B table, four scripts, the two input series, five output files and the figure. It contains README.md and SHA256SUMS. It contains no review files, no backup files and no model names.

## What changed

1. The title is rebuilt around the register and the application. The old title described ownership layers and the capital cycle in German industry from 1870 to 2020. The new title names the dated register for 1937 to 2026 and the application to the capital cycle.

2. The register is rebuilt at the level of the event. The full file has 63 rows and 18 columns: 38 ownership events and 25 context or duplicate rows. The 38 events are reproduced in Appendix B. The ownership and context subsets are separate files.

3. The register distinguishes six layers: state, family, strategic, mixed, institutional and foreign state. The layer counts are 4, 3, 20, 8, 2 and 1. It distinguishes five control instruments: common shares, blocking minority, dual class shares, pyramid and joint venture contract.

4. The post-1950 result is corrected. The old text treated the null as evidence that the relation is absent after 1950. The new text reports the coefficient 0.002348, the t statistic 0.002135, the implied standard error 1.0998 and the 95 percent interval minus 2.153 to plus 2.158. The interval contains zero and the full-sample slope. The estimate is described as uninformative, not as evidence of absence.

5. The full-sample result is reported with three measures. The correlation is minus 0.303589 over 123 pairs, the slope is minus 1.020070 and the HAC t statistic is minus 3.249054. The moving block bootstrap interval is minus 0.397723 to plus 0.101080. The effective-sample Fisher interval is minus 0.626 to plus 0.108. Both intervals contain zero, and the paper says so.

6. Appendix B is rebuilt as a six-column table with fixed column widths. It reproduces all 38 ownership events, repeats the header when the table crosses a page and does not cut off the right edge.

7. The reference list is sorted and checked. Pearson (1895) and Spearman (1904) are separate entries, and Kajevic (2026) is a separate entry. Every reference is cited in the text. The list has 38 entries.

8. The main body is 8,557 words, within the 6,000 to 9,000 word target. The PDF has 30 pages, including the appendices, the declaration and the references.

## Reproduction

The scripts were run on a clean copy of the archive. They reproduced the three register CSV files, the Appendix B table, the three output tables and the summary JSON byte for byte. The commands are:

    python3 -m venv .venv
    .venv/bin/pip install numpy pandas scipy matplotlib
    .venv/bin/python tools/build_p10_register.py
    .venv/bin/python tools/p10_analysis.py
    .venv/bin/python tools/figures_capital.py
    .venv/bin/python tools/fig_p10_ownership.py

## Citation

Kajevic, Armin. 2026. "Who Owns the Plant and When They Arrived: A Dated Ownership Register for German Industry, 1937 to 2026, with an Application to the Capital Cycle." Working paper, version 3.0. Zenodo. https://doi.org/10.5281/zenodo.24976665.

The concept DOI 10.5281/zenodo.24937832 resolves to the latest version.
