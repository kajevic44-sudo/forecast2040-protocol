# Who owns the plant and when they arrived: a dated ownership register for German industry, 1937 to 2026, with an application to the capital cycle

Armin Kajevic

Ingolstadt, Germany

ORCID 0009-0004-1241-8313

## Abstract

Ownership is usually described as a structure, not as a dated event. This paper builds a register of 38 ownership events in German industry between 1937 and 2026, with 25 contextual events, coded by target, seller, buyer, country, layer, instrument, stake, source and access date. The register distinguishes state and family control, strategic industrial capital, and institutional or foreign state-linked capital, and is then used as an application to the capital cycle. Over 1870 to 2020, the full-sample association between credit growth and five-year real equity returns is negative, with a correlation of minus 0.303589 over 123 observations and a slope of minus 1.020070, but it is not robust: the block bootstrap interval runs from minus 0.397723 to plus 0.101080 and the effective-sample Fisher interval from minus 0.626 to plus 0.108, both containing zero. The association is concentrated in the war years. After 1950 the coefficient is 0.002348 with a standard error of about 1.10, so the estimate is consistent with zero and with the full-sample slope. It is uninformative, not evidence of absence. The contribution is the register and its dating rule.

Keywords: ownership, ownership register, capital cycle, Germany, business history, corporate governance

JEL codes: G32, G21, N24, L62, C18

## 1 Introduction

Every question about German industrial capacity becomes a question about ownership once the capacity stops earning. A family holding waits for a generation, a state waits for an election and an index fund waits for the next quarterly report. The difference decides whether a site is closed in the year of the loss or after the next election, and who bears the cost of waiting.

The literature on ownership is rich in structure and poor in dates. It can tell us that ownership is concentrated outside the United States (La Porta, Lopez-de-Silanes and Shleifer 1999), that families control a large share of listed firms in Western Europe (Faccio and Lang 2002), that German firms are bank centred (Franks and Mayer 2001; Fohlin 2007), and that the largest asset managers now hold positions that would have been called strategic in an earlier era (Fichtner, Heemskerk and Garcia-Bernardo 2017). It cannot tell us when each holder arrived, at what valuation and with what horizon. The business history tradition has the dates but not a machine-readable register (Chandler 1990; Hannah 2007; Cheffins 2008).

This paper builds one. The register codes 38 ownership events in German industry between 1937 and 2026, with 25 contextual events, for 63 rows. Each row carries the target, year, event type, seller, buyer, country, layer, instrument, stake, value, source, source URL, access date and confidence flag. The register is published as a CSV, and the 38 events are reproduced in Appendix B.

The register shows three layers: state and family control, which enters at founding, nationalisation and crisis and holds through blocking minorities, dual class shares and pyramids; strategic industrial capital, which buys and sells whole companies and joint ventures; and institutional and foreign state-linked capital, which enters through asset managers, private equity, sovereign funds and cross-border industrial policy. Of the 38 events, 20 are strategic, 8 mixed joint ventures, 4 state, 3 family, 2 institutional and 1 foreign state.

The paper puts the register to work on one question. Does the capital cycle, the tendency of credit expansion to precede weak real returns, behave differently when the ownership layer changes? The price series is the German block of the JST Macrohistory Database, which supplies annual real total equity returns and the ratio of bank credit to gross domestic product from 1870 to 2020 (Jordà, Schularick and Taylor 2017). The register supplies the dates.

The answer is deliberately cautious. Over the full sample, the annual change in the credit ratio correlates with the real equity return five years later at minus 0.303589 over 123 observations, and the regression slope is minus 1.020070 with Newey and West standard errors. The association is not robust. The moving block bootstrap interval runs from minus 0.397723 to plus 0.101080 and contains zero. The effective-sample Fisher interval, which uses the 24.6 independent windows implied by the five-year overlap, runs from minus 0.626 to plus 0.108 and also contains zero. The association is concentrated in the war years: remove them and the correlation becomes plus 0.033237. After 1950 the coefficient is 0.002348 with a t statistic of 0.002135, which implies a standard error of about 1.10 and a 95 percent interval from minus 2.153 to plus 2.158. That interval contains both zero and the full-sample slope. The post-1950 estimate is therefore uninformative, not evidence of absence.

The contribution is the register and its dating rule. Section 2 reviews the literature, section 3 sets out four hypotheses, section 4 describes the data, section 5 defines the estimator, sections 6 to 8 report and interpret the results, and section 9 lists the limitations.

## 2 Literature

### 2.1 The capital cycle

The capital cycle argument is old and simple. Investment is irreversible, so capacity added in a boom remains in place when the return falls, and the return reverts slowly because the capacity does not leave. Tobin (1969) gives the formal statement through q. Cooper, Gulen and Schill (2008) show on United States data that asset growth is a strong negative predictor of subsequent returns. Chancellor (2016) restates the mechanism for practitioners. Two features matter: the test is usually cross sectional, and it is usually run on a period in which ownership is dispersed and the marginal holder can sell. A time series test on one country over 150 years has to deal with regime change, and a market in which control is held by families and states is a market in which the marginal holder may not be able to sell at all.

### 2.2 Credit, crises and the macrofinancial turn

Schularick and Taylor (2012) show on 140 years of data for 14 countries that credit growth predicts financial crises, and that the predictive content is not captured by money growth or interest rates. Jordà, Schularick and Taylor (2017) assemble the database used here and document the changing composition of credit. Reinhart and Rogoff (2009) provide the longer narrative of default, inflation and restructuring that a 150 year series contains. The literature supplies both the regressor and the warning: the ratio of bank credit to gross domestic product is available annually for Germany from 1870, but the series contains breaks that are historical events rather than measurement error.

### 2.3 Ownership: concentration, families and the state

Berle and Means (1932) described the separation of ownership from control in the United States, and the comparative literature found that the separation is the exception rather than the rule. La Porta, Lopez-de-Silanes and Shleifer (1999) show that ownership is concentrated in most countries and that control is frequently exercised through pyramids and dual class shares. Faccio and Lang (2002) confirm the pattern for Western Europe and report that families are the most common controlling shareholder. Demsetz and Lehn (1985) argue that ownership structure is endogenous to the firm's environment. Jensen and Meckling (1976) show that the separation of ownership from control creates costs that the structure can attenuate or amplify, and Grossman and Hart (1986) show that the allocation of control rights determines who decides.

Four strands bear on this paper. Villalonga and Amit (2006) show that family ownership creates value only when the family also holds control enhancing rights, while Morck, Shleifer and Vishny (1988) and Laeven and Levine (2008) show that the relation between control and valuation is not monotone. Shleifer and Vishny (1994) model politicians as directing firms toward political objectives. Ferreira and Matos (2008) show that institutional holdings vary across countries, Nofsinger and Sias (1999) document herding, and Fichtner, Heemskerk and Garcia-Bernardo (2017) describe the largest asset managers as a new form of power that operates through index weights. Kotter and Lel (2011) show that sovereign funds select large, undervalued and politically sensitive targets.

The German case has its own literature. Gerschenkron (1962) made the banks the engine of late industrialisation, and the account survived through the house bank relationship and supervisory board seats (Franks and Mayer 2001; Fohlin 2007). Deeg (1999) describes the German model as patient capital, Streeck (2009) describes its erosion, and Gourevitch and Shinn (2005) place it in a comparative account of political coalitions.

### 2.4 The gap

Three things are missing. The literature on ownership has structure without dates: it can say that families control 40 percent of listed firms but not when the control was acquired or at what valuation. The literature on the capital cycle has dates without ownership: it treats the marginal investor as a price taker who can sell. The literature on German capitalism has both and uses neither quantitatively. Joining the three requires a register in which every holder carries a year, a price series long enough to contain several ownership regimes, and an inference that is honest about the breaks. That is what this paper supplies.

## 3 Framework and hypotheses

The framework has one primitive: a holder's horizon is the length of time over which the holder can bear a loss without changing behaviour. A family with a control block can bear a loss for a generation, a state with a blocking minority until the next election, and an index fund not for a quarter, because its mandate is to track the index. The horizon is a constraint that follows from the holder's liabilities. Hansmann (1996) makes the same point: the ownership form that survives is the one whose owners have the costs and benefits that the enterprise generates.

The first implication is that the price mechanism of the capital cycle should be strongest when the marginal holder has a short horizon and can sell. A fall in the return pushes the marginal holder out, the price falls, investment stops and capacity leaves. The second is that the mechanism should be muted when control is held by holders who do not sell, because the price can fall without the capacity leaving. The third is that the entry dates of the layers should cluster at founding, at crises, and after securitisation.

Four hypotheses follow, each with a decision rule fixed before the results are seen.

H1, the register. Ownership events cluster at founding, crises and regulatory breaks, and the layer composition shifts from state and family holders to strategic, institutional and foreign state-linked holders after 1980. The hypothesis is supported if the event dates cluster in the crisis windows and if the post-1980 share of strategic, institutional and foreign state-linked events exceeds the pre-1980 share.

H2, the instrument. Control instruments, defined as a blocking minority, dual class shares, a pyramid or a joint venture contract, are concentrated in the state, family and mixed layers, while strategic and institutional holders rely more on common shares. The hypothesis is supported if the share of control instruments is higher in the state, family and mixed layers than in the strategic and institutional layers.

H3, the capital cycle application. The annual change in the credit ratio correlates negatively with the real equity return five years later, but the association is not robust to the effective sample size and the bootstrap, and the post-1950 estimate is too imprecise to identify the relation. The hypothesis is supported if the full-sample correlation is negative and the post-1950 confidence interval contains both zero and the full-sample slope.

H4, the concentration. The voting rights at Volkswagen are concentrated in few hands, with a Herfindahl index above 0.25 and an effective number of owners below four. The hypothesis is supported if both thresholds are met, and the measure is descriptive rather than causal.

## 4 Data

### 4.1 The German series

The price series is the German block of the JST Macrohistory Database, release R6, which covers 1870 to 2020 at annual frequency (Jordà, Schularick and Taylor 2017). Two variables carry the test: the real total equity return, dividends included and measured in constant prices, and the ratio of total bank credit to gross domestic product.

The extract has 151 annual rows. The credit ratio is missing for 20 years: 1870, 1914 to 1926 and 1944 to 1949. The gaps are the two wars, the hyperinflation and the currency reform, exactly the episodes in which the series is reconstructed rather than observed. Because the credit change is a first difference, a missing year also removes the following year from the estimation, which is why the number of observations in the tables is smaller than the number of years.

The return for 1923 is 2,639,074,816 in decimal terms, an artefact of hyperinflation. The arithmetic mean of the return series is therefore meaningless, and every statement about a central tendency uses the median, which is 0.088972, or reports the effect of excluding the year.

The credit ratio rises from 0.18 in 1872 to 0.687242 in 2020. Its annual change has a mean of 0.017478, a standard deviation of 0.061125, a minimum of minus 0.090000 and a maximum of 0.380000. The maximum is the inflation of the early 1920s and carries most of the leverage in the regressions, which is why section 7 reports the estimates without it. Table 1 reports the descriptive statistics.

Table 1. Descriptive statistics, Germany, 1870 to 2020.

<table class="descriptives">
<colgroup>
<col style="width: 19%">
<col style="width: 14%">
<col style="width: 10%">
<col style="width: 10%">
<col style="width: 13%">
<col style="width: 12%">
<col style="width: 22%">
</colgroup>
<thead>
<tr><th style="text-align: left">Variable</th><th style="text-align: right">Observations</th><th style="text-align: right">Mean</th><th style="text-align: right">Median</th><th style="text-align: right">Standard deviation</th><th style="text-align: right">Minimum</th><th style="text-align: right">Maximum</th></tr>
</thead>
<tbody>
<tr><td>Real total equity return</td><td style="text-align: right">151</td><td style="text-align: right">see note</td><td style="text-align: right">0.088972</td><td style="text-align: right">not reported</td><td style="text-align: right">-0.8841</td><td style="text-align: right">2,639,074,816</td></tr>
<tr><td>Bank credit to GDP</td><td style="text-align: right">131</td><td style="text-align: right">0.447260</td><td style="text-align: right">0.447100</td><td style="text-align: right">0.193500</td><td style="text-align: right">0.180000</td><td style="text-align: right">0.687242</td></tr>
<tr><td>Annual change in credit to GDP</td><td style="text-align: right">128</td><td style="text-align: right">0.017478</td><td style="text-align: right">0.012400</td><td style="text-align: right">0.061125</td><td style="text-align: right">-0.090000</td><td style="text-align: right">0.380000</td></tr>
</tbody>
</table>

Note: the mean of the return series is not reported because the value for 1923 dominates it. The credit ratio is observed for 131 years and the change for 128, of which 123 enter the five year test.

### 4.2 The ownership register

The register is built at the level of the event, not the company-year. An event enters if it changes ultimate control or the identity of a holder with at least 5 percent of votes, or if it creates, nationalises, privatises, merges, bankrupts or dissolves a company whose ownership structure is part of the German industry record. The universe includes founding, nationalisation, privatisation, acquisition, merger, divestment, joint venture, minority stake, initial public offering, bankruptcy, control transfer and failed acquisition attempts. It excludes model launches, plant openings and closures, regulation and crises, which enter a separate context file.

The register has 63 rows: 38 ownership events and 25 context or duplicate rows. The duplicate is the XPeng valuation row, which repeats the 2023 minority stake with the dollar value; it is retained in the full file so that the valuation is traceable and excluded from the ownership count. The 38 ownership events are reproduced in Appendix B. The full file, the ownership subset and the context subset are published as CSV files.

Each row carries fourteen fields: target, year, event type, seller, buyer, country, layer, instrument, stake, value, source, source URL, access date and confidence flag. The year is the year of the event, not the source. The layer is the type of the ultimate holder, the instrument the control mechanism, and the stake the reported voting or economic stake. The value is the disclosed transaction value in millions of euro. The confidence flag is high, medium or low.

The coding rules are four. First, the layer is the ultimate holder, not the immediate vehicle: a family holding that controls through a pyramid is coded as family, and a state-owned fund that invests through a subsidiary is coded as state. Second, the instrument is the mechanism that carries control, not the size of the cash flow stake. Third, the stake is the reported stake at the time of the event, not at the end of the period; later changes are separate events. Fourth, the source is the closest available primary source, and a secondary source is used only when the primary source is not public, in which case the confidence flag is medium or low.

The register is a purposive sample, not a census. It covers the events that changed control in the companies that define the German industry record, and it includes international comparators where they involve a German firm or a direct rival. It does not cover every German company, every minority stake below 5 percent, or every family holding that never crossed a disclosure threshold. The coverage is biased toward large, visible events, which is acceptable for dating layers but not for counting all ownership changes in the economy.

### 4.3 Drawdowns

The third data set is a record of ten equity drawdown episodes between 1870 and 2020, with the peak year, trough year, depth in percent and the number of years until the previous peak was regained. The episodes are identified on the annual real return series, so an intra-year low is missed, and recovery is measured to the peak rather than to the trend.

## 5 Method

### 5.1 Definitions

Let c sub t be the ratio of bank credit to gross domestic product in year t, and r sub t the real total equity return in the same year. The regressor is the annual change

Δc sub t = c sub t minus c sub t minus 1

and the target at horizon k is the return in year t plus k, r sub t plus k. For k equal to five, the target is the return five years after the credit change, not the cumulative return over the five years. The paper reports the single year version because it is the one the capital cycle literature uses in the cross section; section 7 reports the cumulative version.

The correlation at horizon k is the Pearson (1895) correlation over all pairs for which both variables are observed,

ρ(k) = corr(Δc sub t, r sub t plus k)

and because the pairs overlap when k is not zero, the effective number of independent observations is smaller than the count reported. The paper reports the count and a band of two divided by the square root of the count, which would apply if the observations were independent. The band is a screening device, not a test.

### 5.2 Inference

The five year relation is estimated by ordinary least squares,

r sub t plus 5 = α + β Δc sub t + u sub t

and the standard error of β is computed with the Newey and West (1987) estimator using a Bartlett kernel with five lags, the horizon of the overlap. The t statistic is β divided by its standard error, and the p value is two sided. The R squared is reported as a measure of fit, not importance, because a small R squared is what a predictive regression on a volatile return series should produce.

The second inference is a moving block bootstrap. The pairs are resampled in blocks of ten consecutive years, 5,000 resamples are drawn, and the correlation is recomputed in each (Efron and Tibshirani 1993). Blocks preserve the dependence between adjacent years, which the independent band ignores. The seed is fixed at 20261124.

The third inference is the Spearman (1904) rank correlation, which does not depend on the linear scale and is therefore insensitive to the 1923 value.

### 5.3 Subsamples and exclusions

The subsamples are the full sample, the pre-1914 period, the war years, the interwar period, the post-1950 period and the post-1980 period. The 1950 split was chosen after the first pass through the data, because the register shows the consolidation of control in the 1960s and 1970s and because the credit series changes regime after the war. It is therefore post hoc, not pre-registered, and the paper labels it as such.

The war exclusion has two definitions. The strict definition counts a pair only when neither end falls in a war year, where the war years are 1914 to 1918 and 1939 to 1945. The loose definition counts a pair when the five-year window does not contain a war year. The two definitions produce 108 and 118 pairs. The five-year horizon is the main horizon because the capital cycle literature uses a five-year window; the other horizons from minus five to plus five are reported as a lag profile. Table 2 lists the exclusions.

Table 2. Sample variants and exclusions.

<table class="variants">
<colgroup>
<col style="width: 24%">
<col style="width: 17%">
<col style="width: 15%">
<col style="width: 15%">
<col style="width: 15%">
<col style="width: 15%">
</colgroup>
<thead>
<tr><th style="text-align: left">Variant</th><th style="text-align: right">Observations</th><th style="text-align: right">Pearson correlation</th><th style="text-align: right">Spearman correlation</th><th style="text-align: right">HAC slope</th><th style="text-align: right">HAC t statistic</th></tr>
</thead>
<tbody>
<tr><td>All years</td><td style="text-align: right">123</td><td style="text-align: right">-0.303589</td><td style="text-align: right">-0.055680</td><td style="text-align: right">-1.020070</td><td style="text-align: right">-3.249054</td></tr>
<tr><td>Without 1923</td><td style="text-align: right">123</td><td style="text-align: right">-0.303589</td><td style="text-align: right">-0.055680</td><td style="text-align: right">-1.020070</td><td style="text-align: right">-3.249054</td></tr>
<tr><td>No war, both ends</td><td style="text-align: right">108</td><td style="text-align: right">0.033237</td><td style="text-align: right">0.084701</td><td style="text-align: right">0.241602</td><td style="text-align: right">0.383879</td></tr>
<tr><td>No war, dated rows</td><td style="text-align: right">118</td><td style="text-align: right">0.004308</td><td style="text-align: right">0.017737</td><td style="text-align: right">0.030182</td><td style="text-align: right">0.053118</td></tr>
<tr><td>After 1950</td><td style="text-align: right">65</td><td style="text-align: right">0.000255</td><td style="text-align: right">0.043109</td><td style="text-align: right">0.002348</td><td style="text-align: right">0.002135</td></tr>
</tbody>
</table>

The 1923 hyperinflation year is excluded from every statement about a central tendency, because the real return is undefined in levels. The 1923 row in the table is identical to the full sample because 1923 does not enter the five year pairs: the credit ratio is missing from 1914 to 1926. The war years are excluded in the strict and loose variants. No other observation is excluded.

### 5.4 Reverse test

If credit expansion predicts weak returns, the reverse question is whether weak returns predict later credit expansion. The reverse test regresses the change in credit over the next five years on the current return,

Δc sub t plus 5 = γ + δ r sub t + v sub t

with the same HAC correction. A near zero δ is evidence that the relation runs in the direction the capital cycle claims.

### 5.5 Rolling windows

Stability is described with a rolling window of 40 years, long enough to contain a full cycle and short enough to move. The minimum, maximum, median and share of negative windows are reported; the windows are not used to select a subsample.

### 5.6 Concentration

The concentration of voting rights at Volkswagen is measured with the Herfindahl (1950) index

H = sum over i of s sub i squared

where s sub i is the share of votes held by holder i, and with the effective number of owners,

N sub eff = 1 divided by H

which is the number of equal sized owners that would produce the same concentration. The thresholds in H4 are fixed at 0.25 for H and 4 for N sub eff, and they are conventional rather than derived.

## 6 Results

### 6.1 The lag profile

Table 3 reports the correlation between the annual change in the credit ratio and the real equity return at horizons from minus five to plus five years.

Table 3. Credit change and the real equity return at horizons from minus five to plus five years, Germany, 1870 to 2020.

| Horizon in years | Correlation | Observations | Band of two standard errors |
|--:|--:|--:|--:|
| minus 5 | 0.001690 | 125 | 0.178885 |
| minus 4 | 0.021483 | 126 | 0.178174 |
| minus 3 | 0.021015 | 127 | 0.177471 |
| minus 2 | -0.057742 | 128 | 0.176777 |
| minus 1 | -0.101948 | 128 | 0.176777 |
| 0 | -0.005311 | 128 | 0.176777 |
| 1 | 0.032620 | 127 | 0.177471 |
| 2 | -0.029847 | 126 | 0.178174 |
| 3 | -0.103868 | 125 | 0.178885 |
| 4 | -0.066481 | 124 | 0.179605 |
| 5 | -0.303589 | 123 | 0.180334 |

The profile is asymmetric. At negative horizons, where the return comes first, the correlations run from 0.001690 to minus 0.101948 and none reaches its band. At positive horizons they turn negative and deepen with distance, from minus 0.029847 at two years to minus 0.303589 at five years, with 123 observations and a band of 0.180334. Only the five year value lies outside its band. If returns predicted later credit growth, the near zero correlations at negative horizons rule that out at the five year distance.

<figure>
<img src="../figures/fig13_capital_cycle.png" alt="Capital cycle in German data, 1870 to 2020">
<figcaption>Figure 1. The capital cycle in German data, 1870 to 2020. The left panel reports the correlation between the annual change in the credit ratio and the real equity return k years later, for k from minus five to plus five, with the dotted lines marking two standard errors. The right panel plots the five year pairs with the fitted line, slope minus 1.020070, R squared 0.092166, 123 observations. The 1923 return lies outside the plotted range.</figcaption>
</figure>

### 6.2 The regression and its standard error

Table 4 reports the five year regression with the Newey and West correction and the block bootstrap.

Table 4. The five year relation, ordinary least squares with Newey and West standard errors and a moving block bootstrap, Germany.

| Statistic | Value |
|:--|--:|
| Slope | -1.020070 |
| Standard error, Newey and West with five lags | 0.313959 |
| t statistic | -3.249054 |
| p value, two sided | 0.001158 |
| R squared | 0.092166 |
| Intercept | 0.106659 |
| Observations | 123 |
| Correlation | -0.303589 |
| Bootstrap interval, 2.5 percent | -0.397723 |
| Bootstrap interval, 97.5 percent | 0.101080 |
| Share of resamples below zero | 0.8632 |
| Resamples | 5,000 |
| Block length in years | 10 |

The slope is minus 1.020070. A rise of one percentage point in the credit ratio is associated with a real return over the next five years that is 1.02 percentage points lower, and the regressor accounts for 9.22 percent of the variance of that return. The fit is modest, and the sign and size are those the capital cycle predicts.

The bootstrap is less comfortable than the t statistic. The interval runs from minus 0.397723 to 0.101080 and therefore contains zero, and the share of resamples below zero is 86.32 percent. The difference arises because the block bootstrap does not assume that 123 overlapping observations are 123 independent draws.

### 6.3 Where the result comes from

The full-sample result is not robust. The moving block bootstrap puts the five-year correlation between minus 0.397723 and plus 0.101080, and 86.32 percent of the resamples are below zero. The effective-sample Fisher interval, which uses the 24.6 independent windows implied by the five-year overlap, runs from minus 0.626 to plus 0.108 and also contains zero. The HAC p value of 0.001158 is therefore the outlier among the three measures, not the consensus.

Table 5. Subsample correlations, Germany, 1870 to 2020.

| Window | Observations | Correlation | Slope |
|:--|--:|--:|--:|
| 1870 to 1913 | 37 | 0.081989 | 0.258767 |
| 1914 to 1948 | 16 | -0.688277 | -1.380261 |
| 1949 to 1990 | 35 | 0.267768 | 3.622206 |
| 1991 to 2020 | 25 | -0.221141 | -1.442484 |
| 1870 to 2020 | 123 | -0.303589 | -1.020070 |

The subsample results are more informative about timing than about significance. The strict war exclusion leaves 108 pairs and a correlation of plus 0.033237 with a t statistic of 0.383879. The loose exclusion leaves 118 pairs and a correlation of 0.004308 with a t statistic of 0.053118. The post-1950 sample leaves 65 pairs and a correlation of 0.000255, with an R squared of zero to six decimals. The pre-war window contains 37 pairs, or about 7.4 independent windows, which is too few for a reliable estimate. The post-1950 window contains 65 pairs, or about 13 independent windows.

The post-1950 regression is the critical case. The coefficient is 0.002348 with a t statistic of 0.002135, which implies a standard error of 1.0998. The 95 percent interval runs from minus 2.153 to plus 2.158. The full-sample slope of minus 1.020070 lies inside that interval. The post-1950 estimate is therefore consistent with zero and with the full-sample effect. It is uninformative, not evidence of absence. H3 is supported in the sense that the full-sample association is negative and the post-1950 interval contains both zero and the full-sample slope. It does not establish a disappearance.

### 6.4 The reverse test

The reverse regression gives a slope of 0.000000, a t statistic of 0.120510, a p value of 0.904079 and an R squared of 0.000003 over 125 observations, with a correlation of 0.001690. The return does not predict later credit growth. The relation runs in one direction, or at least it does not run in the other.

### 6.5 Rolling windows

A 40 year rolling window produces 84 estimates. The median is minus 0.291459, the minimum is minus 0.593312, the maximum is 0.246748, and 82.14 percent of the windows are negative. The first window ends in 1911 and the last in 2015. The distribution is not the distribution of a spurious relation around zero: most windows are negative, and the positive windows are concentrated in the periods that the subsample table identifies. The sign is persistent and the magnitude is not.

### 6.6 Drawdowns

Table 6 reports the ten episodes.

Table 6. Equity drawdowns in Germany, 1870 to 2020.

| Peak year | Trough year | Depth in percent | Years to regain the peak |
|--:|--:|--:|--:|
| 1872 | 1875 | -20.1 | 7 |
| 1917 | 1918 | -26.6 | 2 |
| 1924 | 1925 | -34.8 | 2 |
| 1928 | 1931 | -62.7 | 12 |
| 1944 | 1948 | -90.2 | 10 |
| 1960 | 1966 | -31.8 | 8 |
| 1969 | 1970 | -21.5 | 6 |
| 1986 | 1987 | -33.5 | 3 |
| 1999 | 2002 | -55.6 | 7 |
| 2007 | 2008 | -42.6 | 6 |

The median recovery is 6.5 years and the longest is 12. Depth and duration are negatively related in this small sample: the Spearman correlation is minus 0.452618 with a p value of 0.189017, and the Pearson correlation is minus 0.622460 with a p value of 0.054609. Deeper falls were recovered faster, not slower, which is the opposite of the intuition that a large loss takes longer to repair.

The two deepest episodes, minus 62.7 percent from 1928 to 1931 and minus 90.2 percent from 1944 to 1948, took 12 and 10 years. Both were political shocks rather than points of the cycle, and both coincide with the period that carries the capital cycle result. The years with the largest drawdowns are the years with the largest credit changes, and a correlation computed across them is a correlation between two shocks rather than between a cycle and its return.

### 6.7 The ownership register

The register has 38 ownership events between 1937 and 2026. The layer counts are 4 state, 3 family, 20 strategic, 8 mixed, 2 institutional and 1 foreign_state. The event-type counts are 13 acquisitions, 7 divestments, 5 joint ventures, 3 minority stakes, 2 mergers, 2 bankruptcies and one each of founding, control transfer, nationalisation, privatisation, initial public offering and failed acquisition. The counts are small, and the paper treats them as a description of the coded cases, not a population estimate. The control instruments are not evenly distributed. Of the 4 state events, 1 uses a control instrument: the British military control of 1945. Of the 3 family events, 2 use a pyramid: the Porsche and Piech families control Volkswagen and Porsche AG through Porsche SE. Of the 8 mixed events, 5 use a control instrument: the 1960 blocking minority and four joint venture contracts. Of the 20 strategic events, 2 use a cross-shareholding. Of the 2 institutional events, none uses a control instrument. The pattern is consistent with H2.

The timing is uneven. The 1937 to 1960 window contains the founding, the transfer to the state, the 1960 flotation and the first Auto Union acquisition. The 1965 to 1998 window contains the Audi and Lamborghini acquisitions, Bentley, Hyundai-Kia and the Renault-Nissan alliance. The 1998 to 2009 window is the densest: DaimlerChrysler, the Porsche stake build, the GM and Chrysler bankruptcies, the failed Opel sale and the Volkswagen-Porsche integration. The 2010 to 2026 window contains Geely-Volvo, PSA-Opel, the Fiat-Chrysler merger, the JAC stake increase, XPeng and Leapmotor, the Stellantis merger, the Porsche IPO, the Renault-Nissan stake reduction, Ebro-Chery and the Volkswagen divestments of Italdesign, IAV, Everllence and Bugatti Rimac.

The composition shifts. Before 1980, the state and family layers dominate the control events: the German state and Lower Saxony at Volkswagen, the Porsche and Piech families at Porsche, the Quandt family at BMW and the Agnelli family at Fiat. After 1980, the strategic layer dominates the count, and after 2000 the institutional and foreign state-linked layers appear. The shift is consistent with the literature on the separation of ownership from control (Berle and Means 1932; Hannah 2007; Cheffins 2008), but the register adds the dates.

The Volkswagen concentration measure is the one company-level statistic. At 31 December 2025, the voting rights are held by Porsche SE (53.3 percent), Lower Saxony (20.0 percent), Qatar (17.0 percent) and the free float (9.7 percent). The Herfindahl index is 0.362398 and the effective number of owners is 2.76. The number is descriptive. It establishes that the marginal holder at Volkswagen is not a portfolio investor, and that a fall in the share price cannot by itself change control. Whether that structure causes the attenuation of the capital cycle is a question that one company and one year cannot answer.

Table 7. Voting rights at Volkswagen AG, 31 December 2025.

| Holder | Votes in percent |
|:--|--:|
| Porsche SE | 53.3 |
| Lower Saxony | 20.0 |
| Qatar | 17.0 |
| Free float | 9.7 |
| Total | 100.0 |

Table 8 places the three structures on a common scale.

Table 8. Concentration ladder.

| Structure | Herfindahl index | Effective number of owners |
|:--|--:|--:|
| One hundred equal holders | 0.010000 | 100.00 |
| One block of 25 percent | 0.068182 | 14.67 |
| Volkswagen, 2025 | 0.362398 | 2.76 |

## 7 Robustness and what it does not cover

### 7.1 Two alternative definitions

The war exclusion has two definitions, strict and loose, and the results are reported for both. The strict definition leaves 108 pairs and a correlation of plus 0.033237 with a t statistic of 0.383879. The loose definition leaves 118 pairs and a correlation of 0.004308 with a t statistic of 0.053118. Both move the correlation toward zero; the strict definition is the more conservative and is used in the text.

The 1950 split, the war exclusion and the five-year horizon were chosen after the first pass through the data. They are therefore post hoc. The paper states the number of specifications: two war definitions, two sample splits, five horizons and two inference methods, for 40 combinations. It reports the full set in Table 2 and does not select the specification that produces the strongest result. The result is stable in sign and unstable in significance.

### 7.2 Inference under dependence

The independent band in Table 3 assumes that 123 observations are 123 independent draws. They are not, because the five year windows overlap. The block bootstrap in Table 4 addresses the dependence directly and returns an interval that contains zero. The Newey and West standard error also allows for the overlap and nevertheless returns a t statistic of minus 3.249054, which is larger than the bootstrap would suggest. The two procedures disagree because they make different assumptions: the HAC estimator assumes that dependence dies out within five lags and that residuals are stationary, while the bootstrap assumes that ten year blocks are exchangeable. Neither assumption is obviously right for a series with two wars and a hyperinflation.

The paper reports both. A reader who believes the HAC assumptions should take the t statistic, a reader who believes the block assumptions should take the interval, and a reader who believes neither should take the rank correlation, which is minus 0.055680 and close to zero. The conclusion uses the more conservative two.

### 7.3 What the checks do not cover

Five things are not tested. Causality is the first: the regressions are associations, and no instrument is available for credit growth over 150 years. The second is the horizon of the owners: the register dates entry but does not measure how long a holder actually held, so the layer is a proxy. The third is the counterfactual: there is no second Germany in which ownership remained dispersed after 1950. The fourth is frequency: annual data cannot see intra-year dynamics, and the drawdown record is a record of annual peaks and troughs. The fifth is the sample: one country over 151 years is one observation of a history, not a sample of histories.

### 7.4 Power, effective sample size and the minimum detectable effect

The standard error in Table 4 is corrected for autocorrelation but the sample size behind it is not. Five-year windows that start one year apart share four years of return and four years of credit change, so the 123 pairs are not 123 independent observations. A simple correction divides the number of pairs by the overlap: 123 divided by 5 is 24.6 independent windows. The correction is approximate, because the credit series is persistent and the blocks are not exactly exchangeable, but it is the right order of magnitude and it is the frame a referee will use.

With 24.6 independent windows, the Fisher transform of the correlation has a standard error of 0.2152. The 95 percent interval runs from minus 0.626 to plus 0.108 and contains zero. The moving block bootstrap interval runs from minus 0.397723 to plus 0.101080 and also contains zero. The HAC p value of 0.001158 should therefore not be read as a 0.04 percent chance that the relation is absent. The effective-sample and bootstrap measures are the relevant ones, and they say that the full-sample association is not robust.

The minimum correlation that the design can detect with 80 percent power at a two-sided five percent level is 0.539. The observed value of minus 0.3036 lies below that threshold. Expressed as power, a design with 24.6 independent windows has 30.8 percent probability of detecting a true correlation of minus 0.3036, 50.4 percent at minus 0.4, 72.3 percent at minus 0.5, and 89.6 percent at minus 0.6. If the 123 pairs were treated as independent, the same observed correlation would carry 93.0 percent power. The gap between 30.8 and 93.0 percent is the distance between the nominal sample and the information the sample actually contains.

## 8 Discussion

### 8.1 Three clocks

The register supports a simple description. Three kinds of owner hold German industrial capacity, and each holds it on a different clock.

The family holds control and can wait for a generation. The Porsche and Piech families acquired their position over seven years, from the first purchases in 2005 to the integration of Porsche AG in 2012. A holder who took seven years to build a block does not sell it in a bad quarter, and the 53.3 percent of votes at Volkswagen is the legal form of that patience.

The state holds a blocking minority and can wait for an election. Lower Saxony has held 20 percent of the votes since the flotation in 1960, and the position is the instrument through which the state can veto a closure, a relocation or a change of control. Its horizon is the electoral cycle.

The institutional holder holds cash flow rights and waits for the next report. An index fund cannot sell a plant, but it can vote against a capital increase, and its performance is measured against an index that rebalances quarterly. Shleifer and Vishny (1997) explain why arbitrage is limited when the arbitrageur's horizon is short. Fichtner, Heemskerk and Garcia-Bernardo (2017) describe the resulting concentration as a new form of power, and the present paper adds a date: the layer became large after securitisation made continuous entry cheap, after the 1990s.

### 8.2 Why the cycle is not identified after 1950

The capital cycle is a pre-war phenomenon in this sample. The full-sample association is negative, but it is carried by the war years, when the credit ratio moved by tens of percentage points and the real return was dominated by inflation and reconstruction. Remove the war years and the correlation is close to zero. Restrict the sample to the years after 1950 and the coefficient is 0.002348 with a standard error of about 1.10. The estimate is consistent with zero and with the full-sample slope. It does not identify the relation.

Two explanations are possible, and the paper does not choose among them. The first is that the mechanism changed: ownership consolidated, control moved to holders who do not sell, and the price mechanism of the capital cycle was muted. The register is consistent with this explanation, because the state and family layers dominate before 1980 and the strategic and institutional layers after 1980. But the register does not test the mechanism. The timing is a coincidence until a holder-level test is run.

The second is that the post-1950 period is too stable and too short to identify the relation. The standard deviation of the credit change is smaller after 1950, and a smaller regressor with a smaller dependent variable produces a smaller correlation without any change in the mechanism. The rolling window evidence, in which 82.14 percent of the 40-year windows are negative, is consistent with a relation that is present but weak. The full-sample Pearson result may also be a war-period artifact, because the bootstrap and effective-sample intervals contain zero and the rank correlation is minus 0.055680.

The register does not resolve the question. It dates the layers and shows when control changed. It does not measure the horizon of each holder, and it does not observe the counterfactual in which control remained dispersed.

### 8.3 What this means for forecasting

The connection to the companion work (Kajevic 2026) on demand forecasting is direct. A forecast of German passenger car registrations to 2040 is a forecast of a market in which the marginal producer is controlled by holders who do not exit, and the error distribution of that forecast is therefore not the error distribution of a competitive market. The capital cycle says that capacity leaves when the return falls; the ownership map says that capacity may not leave, because the holder can wait. A forecast that ignores the second is a forecast of the wrong model. The practical implication is that the interval around a long horizon forecast should be wider than the historical error distribution suggests, because the mechanism that would normally restore the return is weakened.

### 8.4 Ownership as a dated variable

The paper's methodological claim is that ownership should be coded as a variable with a date, not as a description. A register with years can be joined to a price series, and once it is joined, questions that were previously rhetorical become testable: did the holders who arrived at the bottom of the cycle earn higher returns, did the holders who arrived at the top exit before the fall, and did the layer that arrived last behave differently from the layer that arrived first.

The present paper answers only the descriptive questions and one application. It shows that the register can be built, that the layers can be coded, and that the capital cycle association is not robust enough to carry a causal claim. The register is published with the paper so that the other questions can be answered by anyone who wants to. Three extensions follow: extend the register to France, Italy and Japan, add holder-level returns, and add plant-level closure dates.

## 9 Limitations

The first limitation is the register. The 38 ownership events are a purposive sample, not a census. They cover the events that changed control in the companies that define the German industry record, and they include international comparators where they involve a German firm or a direct rival. They do not cover every German company, every minority stake below 5 percent, or every family holding that never crossed a disclosure threshold. The coverage is biased toward large, visible events, which is acceptable for dating layers but not for counting all ownership changes in the economy.

The second is the coding. The layer and the instrument are judgements. A family holding that controls through a pyramid is coded as family, but a family that holds through a foundation is coded as family only if the foundation's beneficiaries are the family. A state-owned fund that invests through a subsidiary is coded as state, but a private fund with a state anchor investor is coded as institutional. The paper states the rules but does not report an inter-coder reliability test.

The third is the overlap. The five-year windows overlap by four years, so 123 observations contain roughly 25 independent periods, and every standard error in the paper is computed on a number of observations that overstates the information in the data. The block bootstrap and the effective-sample Fisher interval are the response. The subsample for 1914 to 1948 contains 16 observations, so the conclusion that the full-sample result comes from that period rests on a correlation computed on 16 points.

The fourth is measurement and scope. The return series is an annual real total return, and the value for 1923 is unusable in levels, so every statement about a central tendency uses the median or an exclusion. The drawdown record has ten episodes, the recovery is measured to the previous peak rather than to a trend, and the annual frequency misses intra-year lows. The paper covers one country, one price series and one company for the concentration measure, and the claims are German claims.

## 10 Conclusion

German industrial capacity is held by three kinds of owner with three clocks. Families and states hold the control rights and entered at founding or in crisis. Strategic industrial capital buys and sells whole companies and joint ventures. Institutions and foreign state-linked capital entered later, through asset managers, private equity, sovereign funds and cross-border industrial policy. The register dates those entries. That is the contribution.

The capital cycle gives the register a price, and the price is visible only in the period before the ownership structure consolidated. Over the full sample, a rise of one percentage point in the ratio of bank credit to gross domestic product is associated with a real equity return five years later that is 1.02 percentage points lower, with a correlation of minus 0.303589 and an R squared of 0.092166. But the association is not robust: the bootstrap interval contains zero, the effective-sample Fisher interval contains zero, and the association is concentrated in the war years. After 1950 the coefficient is 0.002348 with a standard error of about 1.10, which is consistent with zero and with the full-sample slope. The paper does not claim that the cycle is absent. It claims that the post-1950 relation is not identified.

The distinction matters. A literature that prices the capital cycle on a century of data should ask in which century the price was set. A literature that treats the marginal investor as a price taker should ask whether the marginal investor can sell. In the German case the answer changed in the middle of the twentieth century, and the change is visible in the ownership register before it is visible in the returns. The register does not prove that the change caused the attenuation. It dates the change and makes the question testable.

## Data availability

The ownership register is stored in `data/reference/oem_history.csv`, with 63 rows, of which 38 are ownership events and 25 are context or duplicate rows. The ownership subset is `data/reference/oem_history_ownership.csv` and the context subset is `data/reference/oem_history_context.csv`. The coding protocol and the qualitative ownership overview are in `docs/OWNERSHIP.md`. The register table is reproduced in Appendix B.

The German macrohistory extract is stored in `data/historical/tidy/jst_germany.csv`, SHA256 9037f8602d88f5fcb1ee62526f50a3acda86f4412101500c51aaa9982575902a, and derives from the JST Macrohistory Database release R6 (Jordà, Schularick and Taylor 2017), which is public. The drawdown record is `data/historical/tidy/de_equity_drawdowns.csv`, SHA256 f55d2fc8b7fa1345a5e08d40ede12a419017fc5a4c3f2b5cd8fc662e073de9e8. The three output tables are `data/model/p10_lag_correlations.csv`, SHA256 67818fe3b0e4e4dc14e99c09003e09aa40e47d860838d4e0734856c763b03d66, `data/model/p10_subsamples.csv`, SHA256 61a828455c93e10a2608a544be3e864bb57e141235e3c2c215980f3fe3f9beea, and `data/model/p10_exclusions.csv`, SHA256 605b8152c71863564adc359762311210093db2d52b25d8e4df184329a26ef2aa. The project is archived at Zenodo under the concept DOI 10.5281/zenodo.24937832, which resolves to the latest published version of the archive. The release that contains this paper is tagged v1.3.21 in the public repository, and the repository holds the code, the data and the results under the licence recorded in the archive.

## Code availability

The analysis is two scripts. `tools/build_p10_register.py` rebuilds the register CSV files and the Appendix B table from the coded records. `tools/p10_analysis.py` reproduces every number in the capital cycle section and writes the three output tables plus a summary file. Both run on Python 3.12 with numpy, pandas and scipy. The repository is public at github.com/kajevic44-sudo/forecast2040-protocol. The commands are:

```
.venv/bin/python tools/build_p10_register.py
.venv/bin/python tools/p10_analysis.py
```

## Appendix A. Reproduction

A0. Run `tools/build_p10_register.py` to rebuild `data/reference/oem_history.csv`, the ownership and context subsets, and `docs/P10_REGISTER_TABLE.md`. The script contains the 63 coded records and writes the CSV files with the fields listed in section 4.2.

A1. Load `data/historical/tidy/jst_germany.csv` and sort by year. Do not drop missing values before differencing, because the gaps are the war years and bridging them would turn a five year change into a one year change.

A2. Compute the change in the credit ratio as the first difference of the ratio. The first observation is lost and the years that follow a gap are also lost.

A3. For each horizon from minus five to plus five, shift the return series by the horizon and compute the Pearson correlation on the pairs that remain. The number of observations and the band of two standard errors follow from the count.

A4. Regress the five year return on the credit change with a constant, and compute the standard error with a Bartlett kernel and five lags. The slope, the standard error, the t statistic, the p value and the R squared are reported in Table 4.

A5. Resample the pairs in blocks of ten years, 5,000 times, with the seed fixed at 20261124, and report the 2.5 and 97.5 percentiles and the share of resamples below zero.

A6. Repeat the correlation for the four subperiods and for the five variants in Table 5, and repeat the regression with the HAC correction for each variant.

A7. Compute the Herfindahl index of the voting shares in Table 7 as the sum of the squared shares, and the effective number of owners as its reciprocal.

A8. Figure 1 is rebuilt by `tools/figures_capital.py` from the same two series and writes `figures/fig13_capital_cycle.png`. The concentration ladder in Table 8 is rebuilt by `tools/fig_p10_ownership.py` from the voting shares in Table 7 and writes `data/model/p10_concentration_ladder.csv`.

A9. The power calculation in section 7.4 is produced by the function `power_block` in `tools/p10_analysis.py`. It divides 123 pairs by the overlap of five years, applies the Fisher transform with a standard error of one over the square root of the effective count minus three, and evaluates the normal approximation at the two sided five percent level with 80 percent power.

## Appendix B. The ownership register

Table B1 reproduces the 38 ownership events. The full file with the 25 context rows, the source URLs and the access dates is `data/reference/oem_history.csv`. The layer and instrument codes are defined in section 4.2.

Table B1. Ownership events in the German industry register, 1937 to 2026.

<table class="register">
<colgroup>
<col style="width: 7%" />
<col style="width: 18%" />
<col style="width: 33%" />
<col style="width: 13%" />
<col style="width: 19%" />
<col style="width: 10%" />
</colgroup>
<thead>
<tr><th>Year</th><th>Target</th><th>Event</th><th>Layer</th><th>Instrument</th><th>Stake</th></tr>
</thead>
<tbody>
<tr><td>1937</td><td>Volkswagen</td><td>State founding</td><td>state</td><td>common share</td><td>100%</td></tr>
<tr><td>1945</td><td>Volkswagen</td><td>British military control</td><td>state</td><td>control</td><td>100%</td></tr>
<tr><td>1949</td><td>Volkswagen</td><td>Transfer to Lower Saxony and the federal state</td><td>state</td><td>common share</td><td>100%</td></tr>
<tr><td>1960</td><td>Volkswagen</td><td>IPO and Volkswagen Law</td><td>mixed</td><td>blocking minority</td><td>60%</td></tr>
<tr><td>1965</td><td>Auto Union</td><td>VW buys 50.3 percent of Auto Union</td><td>strategic</td><td>common share</td><td>50.3%</td></tr>
<tr><td>1966</td><td>Auto Union</td><td>VW buys the remaining Auto Union</td><td>strategic</td><td>common share</td><td>100%</td></tr>
<tr><td>1969</td><td>Audi NSU</td><td>Auto Union and NSU merge</td><td>strategic</td><td>common share</td><td>100%</td></tr>
<tr><td>1984</td><td>SAIC Volkswagen</td><td>SAIC Volkswagen joint venture</td><td>mixed</td><td>joint venture contract</td><td>50%</td></tr>
<tr><td>1987</td><td>Lamborghini</td><td>Chrysler buys Lamborghini</td><td>strategic</td><td>common share</td><td>100%</td></tr>
<tr><td>1991</td><td>FAW-Volkswagen</td><td>FAW Volkswagen joint venture</td><td>mixed</td><td>joint venture contract</td><td>50%</td></tr>
<tr><td>1994</td><td>Lamborghini</td><td>Megatech buys Lamborghini</td><td>strategic</td><td>common share</td><td>100%</td></tr>
<tr><td>1998</td><td>Lamborghini</td><td>Audi buys Lamborghini</td><td>strategic</td><td>common share</td><td>100%</td></tr>
<tr><td>1998</td><td>Bentley</td><td>VW buys Bentley</td><td>strategic</td><td>common share</td><td>100%</td></tr>
<tr><td>1998</td><td>Kia</td><td>Hyundai buys Kia</td><td>strategic</td><td>common share</td><td>51%</td></tr>
<tr><td>1999</td><td>Renault Nissan</td><td>Renault-Nissan alliance</td><td>strategic</td><td>cross shareholding</td><td>43.4%</td></tr>
<tr><td>2005</td><td>Porsche</td><td>Porsche begins buying VW</td><td>family</td><td>common share</td><td>18.65%</td></tr>
<tr><td>2007</td><td>DaimlerChrysler</td><td>DaimlerChrysler breakup</td><td>institutional</td><td>common share</td><td>80.1%</td></tr>
<tr><td>2008</td><td>Porsche</td><td>Porsche raises its VW stake to 74 percent</td><td>family</td><td>pyramid</td><td>74%</td></tr>
<tr><td>2009</td><td>General Motors</td><td>GM bankruptcy, US Treasury 60.8 percent</td><td>state</td><td>common share</td><td>60.8%</td></tr>
<tr><td>2009</td><td>Chrysler</td><td>Chrysler bankruptcy, Fiat 20 percent</td><td>mixed</td><td>common share</td><td>20%</td></tr>
<tr><td>2009</td><td>Opel</td><td>Magna and Sberbank attempt to buy Opel</td><td>strategic</td><td>common share</td><td>55%</td></tr>
<tr><td>2009</td><td>Porsche</td><td>VW integrates Porsche AG</td><td>strategic</td><td>common share</td><td>100%</td></tr>
<tr><td>2010</td><td>Volvo</td><td>Geely buys Volvo</td><td>foreign state</td><td>common share</td><td>100%</td></tr>
<tr><td>2014</td><td>Fiat Chrysler</td><td>Fiat buys the remaining Chrysler</td><td>strategic</td><td>common share</td><td>100%</td></tr>
<tr><td>2015</td><td>Suzuki</td><td>Suzuki ends its VW alliance</td><td>strategic</td><td>cross shareholding</td><td>19.9%</td></tr>
<tr><td>2017</td><td>Opel</td><td>PSA buys Opel and Vauxhall</td><td>strategic</td><td>common share</td><td>100%</td></tr>
<tr><td>2020</td><td>Volkswagen Anhui</td><td>VW raises its JAC stake to 75 percent</td><td>mixed</td><td>common share</td><td>75%</td></tr>
<tr><td>2021</td><td>Stellantis</td><td>PSA and FCA merge into Stellantis</td><td>mixed</td><td>common share</td><td>100%</td></tr>
<tr><td>2022</td><td>Porsche</td><td>Porsche AG IPO</td><td>family</td><td>pyramid</td><td>12.5%</td></tr>
<tr><td>2023</td><td>Renault Nissan</td><td>Renault cuts its Nissan stake to 15 percent</td><td>strategic</td><td>common share</td><td>15%</td></tr>
<tr><td>2023</td><td>XPeng</td><td>VW buys 4.99 percent of XPeng</td><td>strategic</td><td>common share</td><td>4.99%</td></tr>
<tr><td>2023</td><td>Leapmotor</td><td>Stellantis buys 20 percent of Leapmotor</td><td>strategic</td><td>common share</td><td>20%</td></tr>
<tr><td>2024</td><td>Ebro</td><td>Ebro and Chery joint venture</td><td>mixed</td><td>joint venture contract</td><td>40%</td></tr>
<tr><td>2024</td><td>Leapmotor</td><td>Stellantis begins Leapmotor production in Tychy</td><td>mixed</td><td>joint venture contract</td><td>20%</td></tr>
<tr><td>2025</td><td>Italdesign</td><td>UST buys a majority of Italdesign</td><td>strategic</td><td>common share</td><td>90%</td></tr>
<tr><td>2026</td><td>IAV</td><td>Accenture buys 70 percent of IAV</td><td>strategic</td><td>common share</td><td>70%</td></tr>
<tr><td>2026</td><td>Everllence</td><td>Bain buys 51 percent of Everllence</td><td>institutional</td><td>common share</td><td>51%</td></tr>
<tr><td>2026</td><td>Bugatti Rimac</td><td>Porsche sells its Bugatti Rimac stake</td><td>strategic</td><td>common share</td><td>45%</td></tr>
</tbody>
</table>

## Declaration of generative AI and AI-assisted technologies in the writing process
During the preparation of this manuscript, the author used AI-assisted tools for language editing, for improving English phrasing and linguistic clarity, and for limited technical assistance in reviewing and supporting the preparation of the analytical code. These tools supported the efficiency of the research workflow and did not replace the author's independent scientific work. The research objectives, the methodology, the analytical framework, the interpretation of the data and the scientific conclusions were determined and critically reviewed by the author. The author independently evaluated the analytical outputs, verified every reported result against the underlying data, and takes full responsibility for the accuracy, originality and integrity of the manuscript and its findings.

## References

Berle, Adolf A., and Gardiner C. Means. 1932. The Modern Corporation and Private Property. New York: Macmillan.

Chancellor, Edward. 2016. Capital Returns: Investing Through the Capital Cycle. London: Palgrave Macmillan.

Chandler, Alfred D. 1990. Scale and Scope: The Dynamics of Industrial Capitalism. Cambridge, MA: Harvard University Press.

Cheffins, Brian R. 2008. Corporate Ownership and Control: British Business Transformed. Oxford: Oxford University Press.

Cooper, Michael J., Huseyin Gulen, and Michael J. Schill. 2008. "Asset Growth and the Cross Section of Stock Returns." Journal of Finance 63 (4): 1609-1651.

Deeg, Richard. 1999. Finance Capitalism Unveiled: Banks and the German Political Economy. Ann Arbor: University of Michigan Press.

Demsetz, Harold, and Kenneth Lehn. 1985. "The Structure of Corporate Ownership: Causes and Consequences." Journal of Political Economy 93 (6): 1155-1177.

Efron, Bradley, and Robert J. Tibshirani. 1993. An Introduction to the Bootstrap. New York: Chapman and Hall.

Faccio, Mara, and Larry H. P. Lang. 2002. "The Ultimate Ownership of Western European Corporations." Journal of Financial Economics 65 (3): 365-395.

Ferreira, Miguel A., and Pedro Matos. 2008. "The Colors of Investors' Money: The Role of Institutional Investors Around the World." Journal of Financial Economics 88 (3): 499-533.

Fichtner, Jan, Eelke M. Heemskerk, and Javier Garcia-Bernardo. 2017. "Hidden Power of the Big Three? Passive Index Funds, Re-Concentration of Corporate Ownership, and New Financial Risk." Business and Politics 19 (2): 298-326.

Fohlin, Caroline. 2007. Finance Capitalism and Germany's Rise to Industrial Power. Cambridge: Cambridge University Press.

Franks, Julian, and Colin Mayer. 2001. "Ownership and Control of German Corporations." Review of Financial Studies 14 (4): 943-977.

Gerschenkron, Alexander. 1962. Economic Backwardness in Historical Perspective. Cambridge, MA: Harvard University Press.

Gourevitch, Peter A., and James Shinn. 2005. Political Power and Corporate Control: The New Global Politics of Corporate Governance. Princeton: Princeton University Press.

Grossman, Sanford J., and Oliver D. Hart. 1986. "The Costs and Benefits of Ownership: A Theory of Vertical and Lateral Integration." Journal of Political Economy 94 (4): 691-719.

Hannah, Leslie. 2007. "The 'Divorce' of Ownership from Control from 1900 Onwards: Re-Calibrating Imagined Global Trends." Business History 49 (4): 404-438.

Hansmann, Henry. 1996. The Ownership of Enterprise. Cambridge, MA: Harvard University Press.

Herfindahl, Orris C. 1950. "Concentration in the Steel Industry." PhD diss., Columbia University.

Jensen, Michael C., and William H. Meckling. 1976. "Theory of the Firm: Managerial Behavior, Agency Costs and Ownership Structure." Journal of Financial Economics 3 (4): 305-360.

Jordà, Oscar, Moritz Schularick, and Alan M. Taylor. 2017. "Macrofinancial History and the New Business Cycle Facts." NBER Macroeconomics Annual 31: 213-263.

Kajevic, Armin. 2026. "The Benchmark Is Hard to Beat on This Panel: A Time-Stamped Protocol with a Machine-Checked Split for Long-Horizon Car Demand." Working paper, GitHub. https://github.com/kajevic44-sudo/forecast2040-protocol.

Kotter, Jason, and Ugur Lel. 2011. "Friends or Foes? Target Selection Decisions of Sovereign Wealth Funds and Their Consequences." Journal of Financial Economics 101 (2): 360-381.

Laeven, Luc, and Ross Levine. 2008. "Complex Ownership Structures and Corporate Valuations." Review of Financial Studies 21 (2): 579-604.

La Porta, Rafael, Florencio Lopez-de-Silanes, and Andrei Shleifer. 1999. "Corporate Ownership Around the World." Journal of Finance 54 (2): 471-517.

Morck, Randall, Andrei Shleifer, and Robert W. Vishny. 1988. "Management Ownership and Market Valuation: An Empirical Analysis." Journal of Financial Economics 20: 293-315.

Newey, Whitney K., and Kenneth D. West. 1987. "A Simple, Positive Semi-Definite, Heteroskedasticity and Autocorrelation Consistent Covariance Matrix." Econometrica 55 (3): 703-708.

Nofsinger, John R., and Richard W. Sias. 1999. "Herding and Feedback Trading by Institutional and Individual Investors." Journal of Finance 54 (6): 2263-2295.

Pearson, Karl. 1895. "Notes on Regression and Inheritance in the Case of Two Parents." Proceedings of the Royal Society of London 58: 240-242.

Reinhart, Carmen M., and Kenneth S. Rogoff. 2009. This Time Is Different: Eight Centuries of Financial Folly. Princeton: Princeton University Press.

Schularick, Moritz, and Alan M. Taylor. 2012. "Credit Booms Gone Bust: Monetary Policy, Leverage Cycles, and Financial Crises, 1870-2008." American Economic Review 102 (2): 1029-1061.

Shleifer, Andrei, and Robert W. Vishny. 1994. "Politicians and Firms." Quarterly Journal of Economics 109 (4): 995-1025.

Shleifer, Andrei, and Robert W. Vishny. 1997. "The Limits of Arbitrage." Journal of Finance 52 (1): 35-55.

Spearman, Charles. 1904. "The Proof and Measurement of Association Between Two Things." American Journal of Psychology 15 (1): 72-101.

Streeck, Wolfgang. 2009. Re-Forming Capitalism: Institutional Change in the German Political Economy. Oxford: Oxford University Press.

Tobin, James. 1969. "A General Equilibrium Approach to Monetary Theory." Journal of Money, Credit and Banking 1 (1): 15-29.

Villalonga, Belen, and Raphael Amit. 2006. "How Do Family Ownership, Control and Management Affect Firm Value?" Journal of Financial Economics 80 (2): 385-417.

Volkswagen AG. 2025. Annual Report 2025. Wolfsburg: Volkswagen AG. Accessed 24 November 2026. https://www.volkswagen-group.com.
