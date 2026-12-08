#!/usr/bin/env python3
"""Build P10 version 3.1 from the version 3.0 manuscript.

The revision replaces the withdrawn n_eff = 123/5 correction, the Fisher
interval and the power calculation with calendar-aware HAC lag sensitivity and
a moving-block-bootstrap block-length sensitivity. All numbers come from
data/model/p10_revision_review/p10_revision_summary.json, produced by
tools/p10_reanalysis_revised.py on the frozen JST extract.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "papers" / "P10_full.md"
DST = ROOT / "papers" / "P10_v31.md"

text = SRC.read_text(encoding="utf-8")
lines = text.split("\n")


def replace_line(prefix: str, new: str) -> None:
    hits = [i for i, line in enumerate(lines) if line.startswith(prefix)]
    if len(hits) != 1:
        raise SystemExit(f"prefix {prefix!r} matched {len(hits)} lines")
    lines[hits[0]] = new


replace_line(
    "# Who owns the plant",
    "# Ownership transitions in the German automotive industry, 1937 to 2026: a dated event register and an exploratory capital-cycle application",
)

replace_line(
    "Ownership is usually described as a structure",
    "Ownership is usually described as a structure, not as a dated event. This paper constructs a dated register of 38 ownership events involving German automotive companies and selected direct comparators between 1937 and 2026, alongside 25 contextual or duplicate records. Each event is coded by target, year, event type, seller, buyer, country, ownership layer, control instrument, stake, disclosed value, source, source URL, access date and confidence flag. The register is a purposive historical dataset, not a census of German industry.",
)

# Insert the second abstract paragraph after the first.
idx = [i for i, line in enumerate(lines) if line.startswith("Ownership is usually described")][0]
lines.insert(
    idx + 1,
    "",
)
lines.insert(
    idx + 2,
    "The paper also presents an exploratory macro-financial application using annual German equity returns and the bank-credit-to-GDP ratio from the JST Macrohistory Database for 1870 to 2020. The primary specification relates the annual change in the credit ratio in year t to the single-year real total equity return in year t plus five. The full-sample association is negative, with a Pearson correlation of minus 0.303589 and a slope of minus 1.020070 over 123 matched pairs, but it is not robust: HAC p values range from 0.022685 at one lag to 0.000157 at ten lags, while moving-block-bootstrap intervals for the correlation contain zero at every block length from 5 to 20 calendar years. The association is concentrated in the two war windows; excluding actual war years leaves 108 pairs and a correlation of plus 0.033237, and excluding the broader macro-data disruption windows leaves 113 pairs and a correlation of plus 0.009595. The post-1950 coefficient is 0.002348 with a standard error of 1.099777, an uninformative estimate.",
)
lines.insert(
    idx + 3,
    "",
)
lines.insert(
    idx + 4,
    "At Volkswagen, three named voting blocks hold 90.3 percent of votes at 31 December 2025. Because the residual is an aggregated free-float category rather than one beneficial owner, the Herfindahl index is reported as a bound from 0.352989 to 0.362398, with an implied 2.76 to 2.83 effective owners. The primary contribution is the dated register and its coding rules; the capital-cycle analysis is a separate exploratory application.",
)

replace_line(
    "Keywords: ownership, ownership register",
    "Keywords: ownership transitions; German automotive industry; corporate control; business history; capital cycle; event register; reproducibility",
)

replace_line(
    "This paper builds one. The register codes 38",
    "This paper builds one. The register codes 38 ownership events in the German automotive industry and selected direct comparators between 1937 and 2026, with 25 contextual events, for 63 rows. Each row carries the target, year, event type, seller, buyer, country, layer, instrument, stake, value, source, source URL, access date and confidence flag. The register records company-level ownership and control events, not legal title to individual plants or sites. It is published as a CSV, and the 38 events are reproduced in Appendix B.",
)

replace_line(
    "The answer is deliberately cautious.",
    "The answer is deliberately cautious. Over the full sample, the annual change in the credit ratio correlates with the single-year real equity return five years later at minus 0.303589 over 123 matched pairs, and the regression slope is minus 1.020070 with Newey and West standard errors. The association is not robust. The HAC p value ranges from 0.022685 at one lag to 0.000157 at ten lags, while moving-block-bootstrap intervals for the correlation contain zero at every block length from 5 to 20 calendar years. The association is concentrated in the two war windows: excluding actual war years, 1914 to 1918 and 1939 to 1945, leaves 108 pairs and a correlation of plus 0.033237, and excluding the broader macro-data disruption windows, 1914 to 1926 and 1944 to 1949, leaves 113 pairs and a correlation of plus 0.009595. After 1950 the coefficient is 0.002348 with a standard error of 1.099777, an interval that contains both zero and the full-sample slope. The post-1950 estimate is uninformative, not evidence of absence.",
)

replace_line(
    "H1, the register.",
    "H1, the register. Ownership events cluster at founding, crises and regulatory breaks, and the layer composition shifts from state and family holders to strategic, institutional and foreign state-linked holders after 1980. The hypothesis is descriptive: it is supported if the event dates cluster in the crisis windows and if the post-1980 share of strategic, institutional and foreign state-linked events exceeds the pre-1980 share in the coded register, not by a statistical test.",
)

replace_line(
    "H2, the instrument.",
    "H2, the instrument. Control instruments, defined as a blocking minority, dual class shares, a pyramid or a joint venture contract, are concentrated in the state, family and mixed layers, while strategic and institutional holders rely more on common shares. The hypothesis is descriptive: it is supported if the share of control instruments is higher in the state, family and mixed layers than in the strategic and institutional layers in the coded cases.",
)

replace_line(
    "H3, the capital cycle application.",
    "H3, the capital cycle application. The annual change in the credit ratio correlates negatively with the single-year real equity return five years later, but the association is not robust to the choice of HAC lag or to the block length of the bootstrap, and the post-1950 estimate is too imprecise to identify the relation. The hypothesis is supported if the full-sample correlation is negative and the post-1950 confidence interval contains both zero and the full-sample slope.",
)

# Section 5.1
replace_line(
    "Let c sub t be the ratio",
    "Let c sub t be the ratio of bank credit to gross domestic product in calendar year t, and r sub t the real total equity return in the same year. The regressor is the annual change",
)
replace_line(
    "Δc sub t = c sub t minus",
    "Δc sub t = c sub t minus c sub t minus 1",
)
replace_line(
    "and the target at horizon k",
    "and the target at horizon k is the single-year return in calendar year t plus k, r sub t plus k. For k equal to five, the target is the return observed in year t plus five, not the cumulative return over years t plus one to t plus five. The paper uses the single-year version because it avoids mechanically overlapping annual returns in the dependent variable. The cumulative version is not used.",
)
replace_line(
    "The correlation at horizon k is the Pearson",
    "The correlation at horizon k is the Pearson (1895) correlation over all pairs for which both variables are observed,",
)
replace_line(
    "ρ(k) = corr",
    "ρ(k) = corr(Δc sub t, r sub t plus k)",
)
replace_line(
    "and because the pairs overlap when k",
    "and the count of pairs is reported with a band of two divided by the square root of the count. The band is a screening device that assumes independent observations, not a test, and it is not used to correct the sample size. Because the credit series contains historical gaps, every pair is matched by calendar year: a missing year is not bridged by shifting rows.",
)

# Section 5.2
replace_line(
    "and the standard error of β",
    "and the standard error of β is computed with the Newey and West (1987) estimator using a Bartlett kernel with five calendar-year lags. Pairs enter a lag term only when their calendar years differ by the relevant lag, because the credit series is not complete. The t statistic is β divided by its standard error, and the p value is two sided. The R squared is reported as a measure of fit, not importance, because a small R squared is what a predictive regression on a volatile return series should produce.",
)
replace_line(
    "The second inference is a moving block bootstrap.",
    "The second inference is a moving block bootstrap. The pairs are resampled in contiguous calendar-year blocks of 5, 10, 15 and 20 years, 5,000 resamples are drawn for each block length, and the correlation and the slope are recomputed in each. Blocks preserve dependence between adjacent years. The seed is fixed at 20261208. The block-length sensitivity is descriptive: it shows how the interval changes with the assumption, and it does not turn one country's history into a random sample.",
)
replace_line(
    "The third inference is the Spearman",
    "The third inference is the Spearman (1904) rank correlation, which does not depend on the linear scale and is therefore insensitive to the 1923 value.",
)

# Section 5.3
replace_line(
    "The subsamples are the full sample",
    "The subsamples are the full sample, the pre-1914 period, the actual war years, the interwar period, the post-1950 period and the post-1980 period. The 1950 and 1980 splits were chosen after the first pass through the data, because the register shows the consolidation of control in the 1960s and 1970s and because the credit series changes regime after the war. They are therefore post hoc, not pre-registered, and the paper labels them as such.",
)
replace_line(
    "The war exclusion has two definitions.",
    "The war exclusion has two distinct definitions. The actual war years are 1914 to 1918 and 1939 to 1945. The broader macro-data disruption windows are 1914 to 1926 and 1944 to 1949, which include hyperinflation, reconstruction and currency disruption rather than only years of active war. A pair is removed when either the start year t or the outcome year t plus five falls in the interval. The two definitions produce 108 and 113 pairs. The five-year horizon is the main horizon because the capital cycle literature uses a five-year window; the other horizons from minus five to plus five are reported as a lag profile. Table 2 lists the exclusions.",
)

replace_line(
    "<tr><td>No war, both ends</td>",
    '<tr><td>Actual war years excluded</td><td style="text-align: right">108</td><td style="text-align: right">0.033237</td><td style="text-align: right">0.084701</td><td style="text-align: right">0.241602</td><td style="text-align: right">0.383879</td></tr>',
)
replace_line(
    "<tr><td>No war, dated rows</td>",
    '<tr><td>Broad disruption excluded</td><td style="text-align: right">113</td><td style="text-align: right">0.009595</td><td style="text-align: right">0.044737</td><td style="text-align: right">0.066505</td><td style="text-align: right">0.114519</td></tr>',
)

replace_line(
    "The 1923 hyperinflation year is excluded",
    "The 1923 hyperinflation year is excluded from every statement about a central tendency, because the real return is undefined in levels. The 1923 row in the table is identical to the full sample because 1923 does not enter the five year pairs: the credit ratio is missing from 1914 to 1926. The war years are excluded in the two variants defined above. No other observation is excluded.",
)

# Section 5.5
replace_line(
    "Stability is described with a rolling window of 40 years",
    "Stability is described with a 40-calendar-year rolling window, long enough to contain a full cycle and short enough to move. A window is retained only when at least 20 matched pairs are available, and the number of usable pairs is reported for each window. The minimum, maximum, median and share of negative windows are reported; the windows are not used to select a subsample, and overlapping windows are not independent observations.",
)

# Section 5.6
replace_line(
    "The concentration of voting rights at Volkswagen",
    "The concentration of voting rights at Volkswagen is measured with the Herfindahl (1950) index",
)
replace_line(
    "where s sub i is the share of votes",
    "where s sub i is the share of votes held by holder i, and with the effective number of owners,",
)
replace_line(
    "N sub eff = 1 divided by H",
    "N sub eff = 1 divided by H",
)
replace_line(
    "which is the number of equal sized owners",
    "which is the number of equal sized owners that would produce the same concentration. Because the free float is reported as one aggregate rather than as beneficial owners, the index is computed as a bound: the lower limit treats the 9.7 percent as dispersed across many small holders, and the upper limit treats it as one block. The thresholds in H4 are fixed at 0.25 for H and 4 for N sub eff, and they are conventional rather than derived.",
)

# Section 6.2
replace_line(
    "The slope is minus 1.020070.",
    "The slope is minus 1.020070. A rise of one percentage point in the credit ratio is associated with a real return five years later that is 1.02 percentage points lower, and the regressor accounts for 9.22 percent of the variance of that return. The fit is modest, and the sign and size are those the capital cycle predicts.",
)
replace_line(
    "The bootstrap is less comfortable than the t statistic.",
    "The bootstrap is less comfortable than the t statistic. At a block length of 5 calendar years the correlation interval runs from minus 0.404849 to 0.074373; at 10 years from minus 0.395841 to 0.098241; at 15 years from minus 0.371617 to 0.121369; and at 20 years from minus 0.258737 to 0.122857. Every interval contains zero, and the share of resamples below zero falls from 88.88 percent to 83.28 percent as the block lengthens. The difference from the HAC p value arises because the block bootstrap does not assume that 123 overlapping pairs are 123 independent draws.",
)

replace_line(
    "| Bootstrap interval, 2.5 percent |",
    "| Bootstrap interval, 2.5 percent, 5-year blocks | -0.404849 |",
)
replace_line(
    "| Bootstrap interval, 97.5 percent |",
    "| Bootstrap interval, 97.5 percent, 5-year blocks | 0.074373 |",
)
replace_line(
    "| Share of resamples below zero |",
    "| Share of resamples below zero, 5-year blocks | 0.8888 |",
)
replace_line(
    "| Block length in years |",
    "| Block lengths in calendar years | 5, 10, 15 and 20 |\n| Correlation interval, 10-year blocks | -0.395841 to 0.098241 |\n| Correlation interval, 15-year blocks | -0.371617 to 0.121369 |\n| Correlation interval, 20-year blocks | -0.258737 to 0.122857 |\n| Share of resamples below zero, 10-year blocks | 0.8676 |\n| Share of resamples below zero, 15-year blocks | 0.8530 |\n| Share of resamples below zero, 20-year blocks | 0.8328 |\n| Seed | 20261208 |",
)

# Section 6.3
replace_line(
    "The full-sample result is not robust.",
    "The full-sample result is not robust. The HAC p value moves from 0.022685 at one lag to 0.003549 at three, 0.001158 at five and 0.000157 at ten. The moving block bootstrap puts the five-year correlation between minus 0.404849 and 0.074373 at a block length of 5 years, between minus 0.395841 and 0.098241 at 10 years, between minus 0.371617 and 0.121369 at 15 years, and between minus 0.258737 and 0.122857 at 20 years. Every interval contains zero, and the rank correlation of minus 0.055680 is close to zero. The HAC p value of 0.001158 is therefore one reading among several, not a consensus. The effective-sample Fisher interval and the n_eff = 123/5 correction are withdrawn: the dependent variable is a single annual return in t plus 5, so the pairs do not contain five overlapping annual returns by construction.",
)

# Table 5: add post-1980 row after the full-sample row.
replace_line(
    "| 1870 to 2020 | 123 | -0.303589 | -1.020070 |",
    "| 1870 to 2020 | 123 | -0.303589 | -1.020070 |\n| 1980 to 2020 | 36 | -0.191260 | -1.535405 |",
)

replace_line(
    "The subsample results are more informative",
    "The subsample results are more informative about timing than about significance. Excluding actual war years leaves 108 pairs and a correlation of plus 0.033237 with a t statistic of 0.383879. Excluding the broader macro-data disruption windows leaves 113 pairs and a correlation of plus 0.009595 with a t statistic of 0.114519. The post-1950 sample leaves 65 pairs and a correlation of 0.000255, with an R squared of zero to six decimals. The post-1980 sample leaves 36 pairs, a correlation of minus 0.191260 and a slope of minus 1.535405 with a HAC standard error of 1.045146 and a p value of 0.141811. The pre-war window contains 37 pairs. The subsample counts are small, and no subsample is treated as an independent replication.",
)

replace_line(
    "The post-1950 regression is the critical case.",
    "The post-1950 regression is the critical case. The coefficient is 0.002348 with a t statistic of 0.002135, which implies a standard error of 1.099777. The 95 percent interval runs from minus 2.153 to plus 2.158. The full-sample slope of minus 1.020070 lies inside that interval. The post-1950 estimate is therefore consistent with zero and with the full-sample effect. It is uninformative, not evidence of absence. H3 is supported in the sense that the full-sample association is negative and the post-1950 interval contains both zero and the full-sample slope. It does not establish a disappearance.",
)

# Section 6.5
replace_line(
    "A 40 year rolling window produces 84 estimates.",
    "A 40-calendar-year rolling window produces 103 estimates, each based on at least 20 matched pairs. The median is minus 0.198154, the minimum is minus 0.627222, the maximum is 0.267768, and 78.64 percent of the windows are negative. The first window covers 1870 to 1909 and the windows run to the end of the sample. The distribution is not the distribution of a spurious relation around zero: most windows are negative, and the positive windows are concentrated in the periods that the subsample table identifies. The sign is persistent and the magnitude is not.",
)

# Section 6.7
replace_line(
    "The Volkswagen concentration measure is the one company-level statistic.",
    "The Volkswagen concentration measure is the one company-level statistic. At 31 December 2025, the voting rights are held by Porsche SE (53.3 percent), Lower Saxony (20.0 percent), Qatar (17.0 percent) and the free float (9.7 percent). Because the free float is an aggregate rather than one beneficial owner, the Herfindahl index is a bound: 0.352989 if the residual is fully dispersed, and 0.362398 if it is treated as one block. The implied effective number of owners runs from 2.76 to 2.83. The number is descriptive. It establishes that the marginal holder at Volkswagen is not a portfolio investor, and that a fall in the share price cannot by itself change control. Whether that structure causes the attenuation of the capital cycle is a question that one company and one year cannot answer.",
)

replace_line(
    "| Volkswagen, 2025 | 0.362398 | 2.76 |",
    "| Volkswagen, 2025 | 0.352989 to 0.362398 | 2.76 to 2.83 |",
)

# Section 7.1
replace_line(
    "The war exclusion has two definitions, strict and loose,",
    "The war exclusion has two definitions, actual war years and broader macro-data disruption windows, and the results are reported for both. Excluding actual war years leaves 108 pairs and a correlation of plus 0.033237 with a t statistic of 0.383879. Excluding the broader windows leaves 113 pairs and a correlation of plus 0.009595 with a t statistic of 0.114519. Both move the correlation toward zero.",
)
replace_line(
    "The 1950 split, the war exclusion and the five-year horizon",
    "The 1950 split, the 1980 split, the exclusion windows and the five-year horizon were chosen after the first pass through the data. They are therefore post hoc. The paper states the number of specifications: two exclusion definitions, two sample splits, five horizons, four HAC lag lengths and four bootstrap block lengths. It reports the full set in Tables 2, 4 and A2 and does not select the specification that produces the strongest result. The sign of the full-sample association is stable and its significance is not.",
)

# Section 7.2
replace_line(
    "The independent band in Table 3 assumes",
    "The independent band in Table 3 assumes that 123 observations are 123 independent draws. They are not, because the five-year windows overlap. The block bootstrap addresses the dependence directly and returns an interval that contains zero at every block length. The Newey and West standard error also allows for the overlap and nevertheless returns a t statistic of minus 3.249054 at five lags, which is larger than the bootstrap would suggest. The two procedures disagree because they make different assumptions: the HAC estimator assumes that dependence dies out within the chosen lag and that residuals are stationary, while the bootstrap assumes that blocks of a given length are exchangeable. Neither assumption is obviously right for a series with two wars and a hyperinflation.",
)
replace_line(
    "The paper reports both.",
    "The paper reports both. A reader who believes the HAC assumptions should take the t statistic, a reader who believes the block assumptions should take the interval, and a reader who believes neither should take the rank correlation, which is minus 0.055680 and close to zero. The conclusion uses the more conservative reading.",
)

# Section 7.4
replace_line(
    "### 7.4 Power, effective sample size",
    "### 7.4 Dependence and the withdrawn effective-sample correction",
)
replace_line(
    "The standard error in Table 4 is corrected",
    "The standard error in Table 4 is corrected for autocorrelation, but the sample size behind it is not independent. Five-year windows that start one year apart share four years of calendar time. The earlier version of this paper divided 123 pairs by five and treated the result as 24.6 independent windows, then applied a Fisher interval and a power calculation to that number. The correction is withdrawn. The dependent variable is a single annual return in calendar year t plus five, not a cumulative return over five years, so the pairs do not mechanically contain five overlapping annual returns. Dividing by five understates the information in the series for this estimand.",
)
replace_line(
    "With 24.6 independent windows,",
    "Dependence is handled instead in two ways. The Newey and West covariance uses calendar-year lags, with sensitivity reported at 1, 3, 5 and 10 lags. The moving block bootstrap resamples contiguous calendar-year blocks of 5, 10, 15 and 20 years and reports percentile intervals for both the correlation and the slope. The HAC p value ranges from 0.022685 to 0.000157, and every bootstrap interval contains zero. The disagreement between the two procedures is reported rather than resolved. No Fisher interval and no minimum detectable effect are reported, because both were derived from the withdrawn correction.",
)
replace_line(
    "The minimum correlation that the design can detect",
    "The sensitivity table in Appendix A reports the HAC lag profile and the block-length profile in full, so that a reader can see how the interval changes with the assumption rather than reading a single corrected sample size.",
)

# Section 8.2
replace_line(
    "The capital cycle is a pre-war phenomenon",
    "The capital cycle is a pre-war phenomenon in this sample. The full-sample association is negative, but it is carried by the war years, when the credit ratio moved by tens of percentage points and the real return was dominated by inflation and reconstruction. Remove the actual war years and the correlation is close to zero. Restrict the sample to the years after 1950 and the coefficient is 0.002348 with a standard error of 1.099777. The estimate is consistent with zero and with the full-sample slope. It does not identify the relation.",
)
replace_line(
    "The second is that the post-1950 period",
    "The second is that the post-1950 period is too stable and too short to identify the relation. The standard deviation of the credit change is smaller after 1950, and a smaller regressor with a smaller dependent variable produces a smaller correlation without any change in the mechanism. The rolling window evidence, in which 78.64 percent of the 40-calendar-year windows are negative, is consistent with a relation that is present but weak. The full-sample Pearson result may also be a war-period artefact, because every bootstrap interval contains zero and the rank correlation is minus 0.055680.",
)

# Limitations third paragraph
replace_line(
    "The third is the overlap.",
    "The third is dependence. The five-year windows overlap by four years, so the 123 pairs are not 123 independent observations. The Newey and West covariance and the moving block bootstrap are the response, and their disagreement is reported. The earlier effective-sample correction, which divided 123 by five and applied a Fisher interval and a power calculation, is withdrawn because the dependent variable is a single annual return rather than a five-year cumulative return. The subsample for 1914 to 1948 contains 16 observations, so the conclusion that the full-sample result comes from that period rests on a correlation computed on 16 points.",
)

# Conclusion
replace_line(
    "The capital cycle gives the register a price",
    "The capital cycle gives the register a price, and the price is visible only in the period before the ownership structure consolidated. Over the full sample, a rise of one percentage point in the ratio of bank credit to gross domestic product is associated with a real equity return five years later that is 1.02 percentage points lower, with a correlation of minus 0.303589 and an R squared of 0.092166. But the association is not robust: every block-bootstrap interval contains zero, the HAC p value moves with the lag length, and the association is concentrated in the two war windows. After 1950 the coefficient is 0.002348 with a standard error of 1.099777, which is consistent with zero and with the full-sample slope. The paper does not claim that the cycle is absent. It claims that the post-1950 relation is not identified.",
)

# Appendix A5 and A9
replace_line(
    "A5. Resample the pairs in blocks of ten years",
    "A5. Resample the pairs in contiguous calendar-year blocks of 5, 10, 15 and 20 years, 5,000 times for each block length, with the seed fixed at 20261208, and report the 2.5 and 97.5 percentiles for the correlation and the slope plus the share of resamples below zero.",
)
replace_line(
    "A9. The power calculation in section 7.4",
    "A9. The HAC lag sensitivity and the block-length sensitivity in Table A2 are produced by the revised P10 script. It writes the summary JSON and the accompanying CSV files to the revision folder. It does not reproduce the withdrawn effective-sample Fisher interval or the minimum detectable effect, because the dependent variable is a single annual return in t plus 5.",
)

# Data availability: update release tag and add revision outputs.
old_da = [i for i, line in enumerate(lines) if line.startswith("The German macrohistory extract is stored")][0]
lines[old_da] = lines[old_da].replace("tagged v1.3.21", "tagged v1.3.24")
lines[old_da] = lines[old_da] + " The revision outputs are in `data/model/p10_revision_review/`, including `p10_revision_summary.json`, the HAC lag sensitivity, the block-length sensitivity and the 40-calendar-year rolling windows."

# Insert Appendix A2 table before Appendix B.
app_b = [i for i, line in enumerate(lines) if line.startswith("## Appendix B.")][0]
table = """## Appendix A2. HAC and block-bootstrap sensitivity

Table A2. HAC lag and block-length sensitivity for the five-year relation, Germany, 1870 to 2020.

| HAC lags in calendar years | HAC standard error | HAC t statistic | p value |
|--:|--:|--:|--:|
| 1 | 0.447656 | -2.278695 | 0.022685 |
| 3 | 0.349854 | -2.915702 | 0.003549 |
| 5 | 0.313959 | -3.249054 | 0.001158 |
| 10 | 0.269844 | -3.780222 | 0.000157 |

| Block length in calendar years | Correlation interval, 2.5 percent | Correlation interval, 97.5 percent | Share of resamples below zero |
|--:|--:|--:|--:|
| 5 | -0.404849 | 0.074373 | 0.8888 |
| 10 | -0.395841 | 0.098241 | 0.8676 |
| 15 | -0.371617 | 0.121369 | 0.8530 |
| 20 | -0.258737 | 0.122857 | 0.8328 |

Note: each block-length row uses 5,000 resamples with seed 20261208. The slope interval is reported in the replication files. The HAC covariance pairs observations by calendar year, so a missing year is not bridged by shifting rows. The table replaces the withdrawn effective-sample Fisher interval and the power calculation.

"""
lines[app_b:app_b] = table.split("\n")

DST.write_text("\n".join(lines), encoding="utf-8")
print("wrote", DST, len("\n".join(lines).split()), "words")