# Check of the external review of P10 and P02, 7 December 2026

## Scope

The external review ranked P02 above P10 for immediate submission and
described P10 as the more original idea with a fragile central result. This
note checks that review against the manuscripts, the ownership register and
the support packages. It does not repeat the review. It records where the
review is right, where it is incomplete, and what has to be fixed before either
paper is sent to a journal.

## Verdict

The ranking is right. P02 is the paper to send first. The reasoning behind the
ranking is incomplete, because the reviewer read the PDFs and not the data
files. The main weakness of P10 is not the fragility of the capital cycle. It
is that the ownership register, which is the original contribution, is not in
the paper, is not in English in the working file, and codes more than ownership
events. The main weakness of P02 is not the four vintages as such. It is that
the four vintages come from two sources and one of them is a projection.

Note added 8 December 2026: the Claude review below changes one point in this
verdict. The capital cycle section cannot stay as it is, because its central
sentence treats a null result as evidence of absence. The ranking of the two
papers is unchanged, but the reason P10 has to wait is now statistical as well
as archival.

## P02

The review is right on the substance.

1. The paper has one idea and states it in the title: the date travels with the
   number. The estimate is treated as a dated object, not as a constant.
2. The method is transparent. The law of total variance is decomposed with
   200,000 Monte Carlo draws, seed 20261207, and the code and outputs are in
   the support package.
3. The regulation hook is real. The paper connects the estimate to the carbon
   footprint declaration, the performance class and the battery passport of
   Regulation (EU) 2023/1542.
4. The headline is memorable. The between-vintage share is 94.61 percent under
   equal weights and between 83.67 and 97.23 percent across six variants. The
   2017 to 2019 revision is a factor of 2.10 at the centre and 1.42 in the
   conservative pairing.
5. The limitation is stated. Section 10 says that four vintages are enough to
   estimate a between component but are not a sample of the literature, and
   that the claim is about the IVL lineage and the four vintages, not about the
   literature as a whole.

The review is incomplete on two points.

1. The four vintages are two sources: the 2017 and 2019 IVL editions and the
   2020 measurement and 2030 projection of Xu et al. (2022). The cleanest
   comparison is the two-IVL pair, which gives 91.74 percent. That is the
   number a referee will trust most, and it should be brought forward in the
   abstract or the introduction, not left in the robustness section.
2. The 2030 value is a scenario, not a measurement. The paper says so in the
   limitations and runs the decomposition without it, but the reference case
   still gives it a weight. A referee at a top LCA journal will ask for a
   measured 2030 vintage or for the projection to be moved out of the reference
   case. For a mid-tier journal the current treatment is defensible because the
   without-projection variant is reported.

The review gives P02 8.5 out of 10 and says an editor would send it to review
without much thinking. That is too optimistic without a journal target. P02 is
a strong candidate for Journal of Cleaner Production, Resources, Conservation
and Recycling, Sustainable Production and Consumption, or the International
Journal of Life Cycle Assessment. It is not yet a Nature Sustainability or
Environmental Science and Technology paper, because the source set is two
studies and the strongest comparison is one institute's two editions.

## P10

The review is right that P10 is the more original idea and that the capital
cycle result is fragile. The numbers are exact: the full sample gives minus
0.303589 on 123 pairs, the strict war exclusion gives plus 0.033237, and the
post-1950 sample gives 0.000255 on 65 pairs. The paper does not hide this. The
abstract calls the capital cycle a pre-war phenomenon, and section 8 argues
that the disappearance is the finding, not a failure.

The review is wrong to treat the capital cycle as the main result. The paper's
contribution is the ownership register and the mechanism that connects the date
of entry to the horizon over which capacity is defended. The capital cycle is
the price test. Judged as a capital cycle paper, P10 is a negative result with
37 pre-war pairs and about 7.4 independent windows. Judged as an ownership and
business history paper, it is a new register with a dated mechanism and a
negative test that is honestly reported.

The review praises the 63-event register without checking it. The register is
not in the PDF. The paper has eight tables, and none of them lists the 63
events. Table 7 is the Volkswagen voting structure at 31 December 2025. The
register is the file data/reference/oem_history.csv, and that file has four
problems.

1. It has 63 rows, but they are not all ownership events. The categories are
   acquisition 12, divestment 7, joint venture 6, crisis 6, plant opening 5,
   plant closing 5, restructuring 4, merger 3, model launch 3, regulation 3,
   initial public offering 2, bailout 2, minority stake 2, founding 1, state
   stake 1 and alliance 1. At most 36 rows are ownership events on a strict
   reading, and the count depends on how restructuring and plant closures are
   classified. The claim of 63 ownership events is not supported by the file.
2. The event descriptions and several source labels are in Serbian. The paper
   and the supporting files are required to be in English.
3. The file has no layer column and no instrument column, although section 4.2
   says that each row carries the layer and the instrument.
4. Several sources are generic labels such as "Audi istorija" or "VW Group
   istorija brenda", without a URL or an access date. The rule for the project
   is that every source carries an access date.

The paper also says that the register is a working document rather than a
completed census, and that several positions are recorded as reported rather
than verified. That honesty is appropriate for a working paper. It is not
enough for a journal that will ask for the coding rules, the full event list
and the source for each row.

The review suggests adding France, Japan and Italy. That is the right direction
for a later version, but it is the wrong first step. The first step is to
finish the register: define what counts as an ownership event, translate the
rows into English, add the layer and the instrument, attach a source and an
access date to every row, and put the table in the paper or in a data appendix.
Adding countries before that would multiply the coding problem without fixing
the one that exists.

## The support packages

The public support packages contain the internal review files
P10_INDEPENDENT_REVIEW.md and P02_INDEPENDENT_REVIEW.md. Both files identify the
review model in their first lines. That is an AI trace in a public archive and
it conflicts with the rule that nothing may look AI-generated. The files have
to be removed from the packages and the packages have to be reissued. This is a
packaging defect, not a defect in the manuscripts.

The P10 package also does not contain data/reference/oem_history.csv or
docs/OWNERSHIP.md. A reader therefore cannot reproduce the 63-event claim from
the package. The P02 package contains the model, the outputs and the figures,
which is sufficient for its calculations.

## Recommendation

1. P02 goes first. Bring the two-IVL result of 91.74 percent into the
   introduction, keep the six variants, and choose a journal in the Journal of
   Cleaner Production, Resources, Conservation and Recycling, Sustainable
   Production and Consumption or International Journal of Life Cycle
   Assessment range. Do not send it to a top sustainability journal before the
   source set is widened.
2. P10 is revised before it is sent anywhere. The revision is a register
   revision, not a new econometric exercise: define the event universe, code
   the ownership events, translate the rows, add layer, instrument, source and
   access date, put the table in the paper, and update the count everywhere.
   The capital cycle section stays as it is, because it is already honest.
   This point is superseded by the Claude section below: the section is honest
   about the numbers but wrong about what a null result means.
3. The support packages are rebuilt without the internal review files. P02 can
   be reissued immediately. P10 should be reissued with the revised register,
   not before it.
4. The next version of P10 should decide whether it is a business history paper
   with a register, or a data paper for the register with the capital cycle as
   an application. The current manuscript tries to be both and is judged as a
   capital cycle paper, which is its weakest reading.

## Claude review, 8 December 2026

Claude read both PDFs and checked the arithmetic. It is harder on the
conclusions than the first review, and on the central P10 point it is right.
This section records what it found, what was verified in the files, and how
the recommendation changes.

### P02

Claude makes four valid points.

1. The between share is close to mechanical. The 2017 range ends at 200 and
   the 2019 range begins at 61, so the two ranges do not overlap. A high
   between share follows from that geometry. The 94.61 percent is a description
   of a large revision, not an independent discovery about the literature. The
   two-IVL variant of 91.74 percent is a cleaner subset, but it is the same
   estimator on the same non-overlapping pair, so it does not answer the
   tautology objection. The paper should lead with the size of the revision and
   the dating rule, not with the variance share as a discovery.
2. Four points are not a sample of editions. The four vintages are a
   declining trend, not a random draw from a population. A referee will ask for
   a regression on year or a learning curve, not a variance share across four
   points. The paper acknowledges that the claim is about the IVL lineage, but
   the presentation still reads as a general result.
3. The paper says the average of 150 and 61 has no physical sense, and then
   reports 87.75 as the mean of the four vintages. The mean mixes a 2017
   measurement with a 2030 projection. It is a distributional midpoint, not a
   physical estimate for 2026. The paper should either drop it from the
   headline or label it as a midpoint of the four ranges, not as the impact of
   a current battery.
4. The paper says the distribution is too narrow by an order of magnitude.
   The within standard deviation is 12.95 and the total is 55.79, a ratio of
   4.31. That is a factor of four, not ten. The sentence has to be corrected.

Three factual inconsistencies were verified.

1. The paper says the two IVL editions are five years apart. They are 2017 and
   2019, two years apart. The generic sentence about two studies measured five
   years apart is a hypothetical, but the sentence about the IVL pair is a
   factual error.
2. The paper says the published class widths are narrower than the revision,
   and elsewhere that the delegated acts that set the boundaries were not
   published. The two statements cannot both be true. Article 7(2) of
   Regulation (EU) 2023/1542 leaves the number of classes and the width of each
   class to a delegated act, and Annex II point 8 only sets the principle that
   the width should reflect the distribution of declared values. At the time of
   writing there was no published width to compare with the revision. The
   correct statement is conditional: if the class width is smaller than the
   revision, a product can be reclassified when the estimate is refreshed.
3. The carbon footprint declaration date is wrong. The paper says 18 August
   2025. Article 7(1)(a) says 18 February 2025, or 12 months after the
   delegated or implementing act, whichever is later, for electric vehicle
   batteries. The performance class label date of 18 August 2026 and the
   battery passport date of 18 February 2027 are correct. This is a factual
   error that a referee in the battery field will catch immediately.

The P02 conclusion is salvageable. The paper is a short empirical note on the
size of a revision and the rule that the date travels with the number. It is
not a general theory of LCA uncertainty. The target remains a mid-tier LCA or
cleaner production journal.

### P10

Claude found the most serious error in either paper. The manuscript says:

"A coefficient of 0.002348 with a t statistic of 0.002135 is not weak evidence
of a relation; it is evidence of no relation, and that distinction survives the
power correction because it does not depend on rejecting a null."

That sentence is wrong. With a coefficient of 0.002348 and a t statistic of
0.002135, the implied standard error is about 1.10. A 95 percent interval runs
from about minus 2.15 to plus 2.16. The full-sample slope of minus 1.020070
lies inside that interval. The post-1950 estimate is therefore consistent with
the full-sample effect and with zero. It is uninformative, not evidence of
absence. A failure to reject a null is not evidence for the null, especially
when the standard error is larger than the effect being tested.

This matters because the abstract and the conclusion say the capital cycle is
"absent" after 1950. The data do not support that word. The correct statement
is that the full-sample correlation is driven by the war years, and that after
1950 the estimate is close to zero but too imprecise to rule out an
economically meaningful relation. The paper can say the cycle is not
identified after 1950. It cannot say the cycle is absent.

The fix is one of two paths.

1. Add a pre-specified equivalence test (TOST) with a bound that is
   economically meaningful, for example a correlation of minus 0.3 or minus
   0.5. If the confidence interval excludes the bound, the paper can claim
   equivalence to zero. If it does not, the paper must report the result as
   inconclusive. With a standard error of about 1.1, the interval will not
   exclude a bound of minus 0.3 or minus 0.5. The result will be
   "inconclusive," not "absent."
2. Reframe the paper as a data and business history paper. The register is the
   contribution. The capital cycle is a cautionary application that shows why
   a dated ownership variable is needed and why a macro correlation without
   ownership data cannot identify the mechanism. In that framing, the
   post-1950 null is a limitation, not a headline.

Claude is also right that ownership does not enter any test. The register dates
the entry of each layer and computes the Volkswagen voting concentration, but
the capital cycle regression uses aggregate credit and returns. The sentence
that the ownership map supplies the mechanism is a timing coincidence, not an
identified channel. The paper says this in section 8.4, but the abstract and
the title still promise more than the test delivers.

The sample splits and the five-year horizon are post hoc. The paper should
label them as such and report the number of specifications tried. The 1950
split is the most consequential, because the whole conclusion depends on it.

### What changes in the recommendation

The earlier recommendation said the capital cycle section could stay as it is.
That is no longer true. P10 cannot be sent to a journal with the sentence
"evidence of no relation." The paper has to be revised in one of the two ways
above before it is sent anywhere.

The revised order is:

1. P02 first, after the corrections in this note. The target is a mid-tier LCA
   or cleaner production journal. The paper is a short empirical note, not a
   general theory.
2. P10 is not submitted in its current form. Revise the post-1950 claim, label
   the post hoc splits, and decide whether the paper is a register paper or a
   capital cycle paper. If it stays a capital cycle paper, add the TOST and
   report the result as inconclusive. If it becomes a register paper, the
   capital cycle becomes an application and the title and abstract have to
   change.
3. The register still has to be finished before P10 goes anywhere: define the
   ownership event, translate the rows, add layer, instrument, source and
   access date, put the table in the paper, and update the count everywhere.
4. The support packages still contain the internal review files with the model
   name. They have to be rebuilt before any link is sent to a professor or an
   editor.

The ranking is unchanged. P02 is the paper to send first. But the reason is
not only that P02 is easier. It is that P10's central sentence is not
statistically defensible, and a referee who checks the standard error will
find it.
