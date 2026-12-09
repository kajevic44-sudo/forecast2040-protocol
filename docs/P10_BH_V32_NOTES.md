# P10 Business History conversion: notes on P10_BH_v32.md

Working notes for the Business History (Taylor and Francis) submission version of P10. Source file: `papers/P10_v32.md` (12,782 words). Output file: `papers/P10_BH_v32.md`.

## Word count

`wc -w papers/P10_BH_v32.md` = **9,628 words**. This includes the title, abstract, keywords, JEL line, all nine tables, the figure caption, the two footnotes, the back matter and the reference list. The target band was 9,300 to 9,700.

Abstract counted separately: **149 words** (limit 150).

## What was cut

Figures are measured section by section on the two files, so they are gross reductions. New text added in conversion (in-text citations that replace footnote citations, the retained sensitivity table, two sentences on supplemental material) adds about 370 words back, which is why the gross figures below sum to more than the net reduction.

| Element | P10_v32 | P10_BH_v32 | Words saved |
|:--|--:|--:|--:|
| Abstract, keywords and JEL | 369 | 173 | 196 |
| 1 Introduction | 678 | 517 | 161 |
| 2 Literature | 686 | 587 | 99 |
| 3 Framework and hypotheses | 486 | 434 | 52 |
| 4 Data | 1,301 | 1,168 | 133 |
| 5 Method | 1,105 | 1,071 | 34 |
| 6 Results | 2,892 | 2,456 | 436 |
| 7 Robustness | 739 | 599 | 140 |
| 8 Discussion | 878 | 570 | 308 |
| 9 Limitations | 389 | 308 | 81 |
| 10 Conclusion | 338 | 307 | 31 |
| Data availability | 194 | 131 | 63 |
| Code availability | 79 | 65 | 14 |
| Appendix A, reproduction steps | 408 | 0 | 408 |
| Appendix A2, sensitivity appendix | 186 | 0 | 186 |
| Appendix B, 40-event register | 692 | 0 | 692 |
| Declaration of generative AI | 122 | 88 | 34 |
| References | 1,209 | 1,131 | 78 |
| Footnote definitions | 437 | 59 | 378 |
| **Gross reduction** | | | **3,526** |
| Text added in conversion | | | 372 |
| **Net reduction** | 12,782 | 9,628 | **3,154** |

The order of cuts followed the brief. Appendix B went first, then the literature review was compressed with every source retained, then sections 7 and 8 were compressed where they restated results, then repetition between the introduction, discussion and conclusion was removed. The data section, the estimator definitions in section 5, the robustness table and the limitations were kept.

Where Appendix B went: the table is gone from the manuscript and is described in one sentence in section 4.2 and one sentence in Data availability, both stating that the full 40-event register with announcement, agreement and completion dates and transaction status is supplied as supplemental online material and deposited in the public repository.

Where Appendix A2 went: the HAC lag and block-length sensitivity table is retained in full as Table 9 in section 7, so no robustness result was lost. Only the appendix heading and its standalone note were removed; the note survives as the note under Table 9.

## References

Before: **38 entries**. After: **53 entries**.

Deleted two: Efron and Tibshirani (1993), which was never cited in the text; and Kajevic (2026), the author's own working paper, which was cited only in the forecasting paragraph that was cut because it identified the author.

Added seventeen: the corporate, regulatory and press sources that previously lived in the eleven Chicago footnotes (Audi Group, European Commission, Everllence, Porsche AG twice, Porsche Automobil Holding SE three times, UST, Volkswagen Group seven times, Volvo Cars). Volkswagen AG (2025) was already in the list and is now cited in section 6.7.

Every one of the 53 entries is cited at least once in the text, and every in-text citation has an entry. Checked by script, not by eye.

## Footnotes removed and where the content went

Eleven Chicago footnotes became APA in-text citations. The two new footnotes are the only ones left.

| Removed | Content | Now cited as |
|:--|:--|:--|
| 1 | Volkswagen Group, History; Volkswagen Chronicle, 1937 to 1945 | (Volkswagen Group, n.d.-a, n.d.-c) at the 1937 founding |
| 2 | Volkswagen Chronicle, 1945 to 1949 | (Volkswagen Group, n.d.-c) at the 1945 confiscation |
| 3 | Ibid.; Volkswagen Group press release, 2019 | (Volkswagen Group, 2019) at the 1949 handover |
| 4 | Volkswagen Chronicle, 1950 to 1960; Volkswagen Group, 50 years of the Volkswagen share, 2011; European Commission MEMO/11/826 | (European Commission, 2011; Volkswagen Group, 2011, n.d.-c) at the 1960 flotation |
| 5 | Porsche SE, domination agreement, 2008 | (Porsche Automobil Holding SE, 2008) at the October 2008 stake |
| 6 | Porsche SE, 2009 and 2012; Volkswagen Group, history of Porsche | (Porsche Automobil Holding SE, 2009, 2012; Volkswagen Group, n.d.-b) at the 49.9 and 50.1 percent purchases |
| 7 | Volvo Cars, completion of the Geely acquisition, 2010 | (Volvo Cars, 2010) at the Geely coding |
| 8 | Audi Group, 2025; UST, 2026 | (Audi Group, 2025; UST, 2026) at Italdesign |
| 9 | Volkswagen Group and Accenture, 2026 | (Volkswagen Group, 2026b) at IAV |
| 10 | Everllence, 2026; Volkswagen Group, 2026 | (Everllence, 2026; Volkswagen Group, 2026a) at Everllence |
| 11 | Porsche AG, sale and completion, 2026 | (Porsche AG, 2026a, 2026b) at Bugatti Rimac and Rimac Group |

Footnotes kept, both factual caveats that would break the sentence if placed in it:

1. The 1937 Reichsmark figures are the initial capital as recorded in the company chronicle, not deflated and not comparable with the euro values in later rows.
2. Where a source records only the year of a transaction, the register stores the year in the completion field and leaves the announcement and agreement fields blank.

## Judgement calls and what did not convert cleanly

Journal DOIs are absent. The input carried none, and none were invented here, because a fabricated DOI is worse than an omitted one. APA 7 allows omission where no DOI is assigned, but the author should add verified DOIs before submission.

Three Volkswagen Chronicle chapters were consolidated into a single website entry, `Volkswagen Group (n.d.-c). Volkswagen Chronicle`, because the citations are to a site section rather than to a quotable passage. The individual chapter URLs remain in the register's source URL field. Undated corporate pages use `n.d.` with letter suffixes; the letters follow APA ordering by title.

Two published titles keep their original United States spelling (`Behavior` in Jensen and Meckling, `Colors` in Ferreira and Matos) because reference titles are reproduced as published. All prose is British.

The withdrawn effective-sample correction is now one sentence in section 7.2 saying that no Fisher interval and no minimum detectable effect are reported, and why. The figure of 24.6 independent windows is gone with the correction itself, since the paper withdraws it.

Appendix A's nine reproduction steps were removed and replaced by the two script names in Code availability. If the editor wants the step list, it is in the earlier file.

Section 7 is titled `Robustness`, as the structure requires, rather than `Robustness and what it does not cover`. The subsection 7.4 on dependence was folded into 7.2 to avoid restating section 6.3.

The input's summary figure of 90.3 percent for the three named voting blocks at Volkswagen is retained in section 6.7, although the abstract now reports the individual stakes instead, for space.

Anonymisation: the name, city, ORCID, version line, both Zenodo DOIs, the GitHub URL and the self-citation are gone. The register and code are referred to as the public repository, and both availability statements use the generic wording. The declaration of generative AI names no person.

No other file in the repository was modified, `papers/P10_v32.md` was not touched, and nothing was committed to git.