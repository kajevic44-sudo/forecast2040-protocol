# Research statement

## Forecasting the German automotive industry and Volkswagen to 2040: a pre-registered protocol and its applications

Armin Kajevic, independent researcher, Ingolstadt. ORCID 0009-0004-1241-8313. armin.kajevic@outlook.de. 9 December 2026.

### The problem

The German automotive industry is making investment decisions of a size that only a few decades of demand can justify. A battery plant, a platform or a factory conversion is written off over ten to fifteen years, while the forecasts that justify it are usually a single number produced inside the firm that spends the money. When the number is wrong, the error is discovered after the capital is committed, and the forecast itself is rarely auditable. The same problem appears in the published literature: most long-horizon industry forecasts are not pre-registered, the model is often chosen after the backtest, and the information set used at each origin is described in prose rather than proved.

### The question

The dissertation asks whether a long-horizon forecast of the German automotive industry can be made accountable, in the sense that the selection rule is fixed before the evaluation, the information split is machine-checked, and every number can be reproduced from public code and data. It then asks what such a protocol implies for Volkswagen and for the industry around it, in capacity, ownership and regulation.

### The design

The core is a rolling-origin evaluation of thirteen forecasters on a panel of seventeen countries, with the selection rule fixed before the first origin is evaluated. The information split, meaning what is knowable at each origin, is written as a theorem in Lean 4 and checked by the proof assistant, so the claim that no future information enters the model is not a promise but a verified property. Forecast errors are evaluated with MASE and with Diebold-Mariano tests, and the intervals are empirical rather than assumed, because the errors are not exchangeable across horizons.

Three applications carry the protocol into substantive questions.

The first is demand. German passenger car registrations and Chinese deliveries are projected to 2040 under explicit scenarios, with the naive benchmark kept in the comparison rather than removed. The most robust finding is uncomfortable: on this panel no candidate is shown to beat the naive benchmark, and three candidates are significantly worse. The dissertation reports that result as the finding, not as a failure, and uses it to argue that the single-market forecasting literature overstates what a model can deliver.

The second is ownership. A dated register of 40 ownership and control events in the German automotive industry between 1937 and 2026 codes each event by layer, instrument, stake, announcement date, agreement date, completion date and transaction status. It corrects several claims in the existing record, including the status of Volkswagen in 1937, the trusteeship of 1945 and 1949, the flotation of 1960, the Porsche position in 2008 and the two step acquisition of Porsche AG. The register is applied to the capital cycle, where the association between credit growth and the equity return five years later is negative over the full sample but does not survive a block bootstrap, and is concentrated in the wartime and macro disruption windows. The negative result is reported as such.

The third is the firm in its market. An event study of three Volkswagen divestments, Italdesign, IAV and Everllence, uses a pre-specified design with the minimum detectable effect stated in advance, so that a null result is interpreted against the power of the test rather than as evidence of no effect. A companion paper on battery life cycle assessment shows that a seven-year-old impact estimate overstates current impact by about a factor of two, which matters because the regulation that governs the industry uses those estimates as if they were timeless.

### What the work contributes

Three things. A protocol that makes the information split auditable, which is unusual in forecasting and, as far as I know, not yet combined with pre-registration in an industry application. A dated ownership register that others can reuse, with coding rules and a public archive. And a set of results that are reported against the interest of the author, including a benchmark that cannot be beaten, a capital cycle association that fails its own robustness test, and an event study whose sample cannot support a strong claim.

### Where the work stands

Four papers from the programme exist as standalone articles. One was desk rejected at the International Journal of Forecasting in December 2026 and has been revised for the Journal of Forecasting, one was rejected at Journal of Cleaner Production and is being rebuilt for the International Journal of Life Cycle Assessment, one was desk rejected at Business History and is prepared for the European Review of Economic History, and one is published as a working paper on SSRN and archived on Zenodo. The dissertation itself is complete in structure, at 230 pages and twenty chapters, and is being aligned with the published versions of the papers. Code, data and every derived table are public, each with a hash.

### What I am looking for

A supervisor and an institution where this programme can be examined as a doctorate, preferably in a department that combines applied econometrics with industrial or business history, and preferably in the Netherlands, Belgium, Scandinavia, the United Kingdom or Ireland. I am willing to contribute as a guest lecturer without remuneration while the doctorate is prepared, on strategy, artificial intelligence strategy, the automotive industry, data science and the economics of the transition. I am not asking for funding for the research itself, which is complete, but for academic supervision and an examination.

### Why this fits a supervisor

The programme sits between three literatures that rarely meet: forecasting methodology, corporate ownership and industrial history. A supervisor with strength in any one of them can supervise the thesis, and the other two are already written and documented. The candidate has twenty years of industry experience, a master degree in mechanical engineering and a completed data science programme, and has published the code and the data rather than only the claims.

### Selected outputs

Kajevic, A. (2026). How much forecasting model does a car maker need? Benchmark-first evidence from seventeen European markets, 1991 to 2024. Working paper, version 3.0, https://doi.org/10.5281/zenodo.24516636.

Kajevic, A. (2026). The date travels with the number: vintage uncertainty in battery life cycle assessment and the carbon payback of electric vehicles. Rejected at Journal of Cleaner Production, JCLEPRO-D-26-42328, December 2026, in preparation for the International Journal of Life Cycle Assessment. https://doi.org/10.5281/zenodo.24982816

Kajevic, A. (2026). Ownership transitions in the German automotive industry, 1937 to 2026: a dated event register and an exploratory capital-cycle application. Manuscript under review, Business History, submission 269412792. https://doi.org/10.5281/zenodo.25017675

Kajevic, A. (2026). Pricing the sale of engineering businesses: an event study of the Volkswagen divestment programme, 2025 to 2026. SSRN working paper 7769139. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7769139