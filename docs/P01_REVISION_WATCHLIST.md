# P01 revision watchlist

Manuscript IJF-D-26-02134 was submitted on 13 December 2026 at 14:21 and the
files in `dist/submissions/` are the exact files that were uploaded. The
submitted record is not changed. The items below are corrections to apply at the
first revision, or earlier if the editorial office agrees to replace a file.

## 1. The abstract overstates the conformal coverage

The submitted abstract says that split conformal intervals "restore honest
coverage" and that "an honest corridor is much wider than the published one".
The body reports the opposite direction of error. Table 8 gives empirical
coverage of 0.953 at a nominal level of 0.90, and the German-only calibration
gives 0.333 at six origins. An interval that covers 95.3 per cent when 90 per
cent was promised is conservative, not honest, and a reviewer who reads the
abstract against Table 8 will see the contradiction.

Replacement for the abstract sentence:

"Split conformal intervals, calibrated by horizon, cover at or above their
nominal level on held-out origins."

Replacement for the closing sentence:

"The lesson for practice is that single-market wins are fragile and that the
defensible corridor is much wider than the published one."

The word honest is used correctly elsewhere in the paper, where it describes a
weaker claim rather than a coverage rate. Those uses stay.

## 2. The first version is visible through the anonymity

The phrase "the first version of this study" appears in the introduction and in
Section 6. It does not name the author, but it points to a public Zenodo release
that can be found by title. The cover letter discloses the earlier version to
the editor, which is the right place for it. In the manuscript, replace the
phrase with "an earlier single-market evaluation" at each occurrence.

## 3. Cover letter and title page

The cover letter cites 1.913, 1.969 and 2.028 and a gain between 18.5 and 19.5
per cent. These agree with the body. The title page carries ORCID
0009-0004-1241-8313 and the Outlook address, which are the identifiers used in
P02, P05 and the CV. No change is needed unless the abstract sentence above is
replaced, in which case the cover letter summary should follow it.

## 4. Open checks

The journal guide for authors has not been checked for word limit, highlights
and reference style, because the manuscript was submitted before the check was
made. The editor will apply the journal format at revision. The archive scripts
have not been run on a clean machine for this version; the reproduction check
is recorded in the repository and should be repeated before the revision is
uploaded.

## 5. The 2040 corridor is pooled, not a German interval

The manuscript says that pooling is what makes the German corridor valid, and
the abstract calls the band an honest corridor. The body also reports that the
German-only calibration covers two of six origins, 0.333, against 0.953 for the
pooled quantile. A pooled interval that covers 95.3 per cent on the panel does
not thereby cover 90 per cent for Germany, and the text should not imply that it
does.

Required change. Rename the object throughout as a pooled, empirically
calibrated scenario corridor applied to Germany. Add one sentence after the
coverage table: the interval has no German-specific conformal guarantee, the
German-only calibration covers two of six origins, and the pooled band is used
because the German-only quantile is estimated on eight origins and is not
stable. Remove the sentence that says pooling makes the German corridor valid
and replace it with the weaker statement that pooling is the only calibration
the sample supports.

## 6. Fourteen origins in the simulation, fifteen in the panel

The panel has fifteen evaluation origins, 2005 to 2019, and the cluster-robust
variance uses fourteen degrees of freedom, which is correct for fifteen year
clusters. Section 7.2 describes a simulation with seventeen countries, fourteen
origins and five horizons, which gives 1,190 cells per replication. The two
numbers differ, and the manuscript does not explain why.

This is not an error in the results, but it is an unexplained inconsistency in
the one section that carries the inferential claim. At revision, state the
reason for the fourteen origin levels in the simulation, and state explicitly
that the simulation is a calibration of the dependence structure rather than a
replication of the panel. If the fourteen levels are a coding choice rather than
a design choice, say so and report the size with fifteen levels as a check.

## 7. Items that are already addressed

The published winner and the re-implemented winner are already separated in
Section 6.2. The text states that the published first-version winner was the
ridge on lagged growth at 1.284, that the re-implementation gives 1.360 and
moves the autoregression to first, and that the ridge is 24 per cent worse than
the benchmark on the panel. The comparison that follows uses the winner of the
re-estimated set and says so. No change is needed beyond keeping the paragraph
in the revision.

The conclusion already says that no candidate is shown to beat the benchmark on
this sample, and the model confidence set is described as a statement about the
resolving power of the sample. The phrase hard to beat in the title is
defended in the text by the three separate statements: first on mean scaled
error, not significantly better after Holm, and three candidates significantly
worse. No change is needed.

The divergence rule is disclosed as a post hoc addition, and the common-sample
check already exists. At revision, move the common-sample table next to the main
table rather than leaving it among the robustness checks, so that a reader sees
the two samples side by side.
