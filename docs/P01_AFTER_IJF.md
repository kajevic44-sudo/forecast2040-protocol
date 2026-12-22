# P01 after the International Journal of Forecasting, 23 December 2026

## What the decision is

A desk rejection by the Editor-in-Chief, Pierre Pinson, dated 22 December 2026, manuscript IJF-D-26-02134. No referee was involved. The letter explains the decision with the state of the market rather than with the paper: submissions have at least doubled since the summer, the journal already had a 40 per cent year-on-year increase, it publishes 100 to 150 papers a year, much of what arrives is AI assisted, and AI assisted work tends to ask narrow questions. The contribution and the quality are judged insufficient for consideration.

## What the decision is not

It is not a finding about the method. The letter does not mention the rolling origin design, the machine checked split, the Monte Carlo study, the conformal intervals or the benchmark result. It does not allege an error, a contradiction or a gap in the evidence. The paper was not read against the code.

It is also not a judgement that the result is wrong. The result, that the naive benchmark is hard to beat on this panel, is exactly the kind of finding the forecasting literature has produced repeatedly since the M4 and M5 competitions. The editor did not dispute it. He disputed whether it matters enough.

## Why the paper read as narrow

Three reasons, in the order an editor would meet them.

The title announces a protocol, not a question. A reader learns what the paper does before learning why the answer changes a decision.

The abstract leads with the machinery and the negative result. A negative result about one panel, stated as a scoreboard, reads as a technical exercise. The editor's phrase about narrow questions is aimed at exactly this shape.

The application is treated as a test bed. Car demand is the setting, not the subject, so the paper does not claim to change how anyone forecasts anything outside the panel. That is honest, and it is also why the significance is easy to doubt.

## What has to change

The revision is an argument, not an estimator. Four moves, in order of importance.

One, lead with the decision. Long horizon car demand drives capacity, tooling and battery supply commitments that are sunk for a decade. The question is not which model wins a table but how much modelling complexity is justified when the cost of being wrong is asymmetric. A planner who adopts a complex model on the strength of a single market result loses money; the paper shows the size of that loss in the only units that matter, forecast error at horizons that matter for investment.

Two, make the transferable claim explicit. The paper's finding is a rule for practice: pre-register the protocol, keep the naive benchmark in the candidate set, report intervals that cover at or above nominal, and treat single market gains as unproven until they survive a panel. That rule applies to any long horizon demand series with short samples, not only to cars. State it in the abstract in one sentence.

Three, give the negative result a price. Add a decision loss section: for a capacity decision with asymmetric costs, compute the cost of choosing the complex model when the benchmark is true and the cost of the reverse, using the panel errors already estimated. This converts a statistical tie into an economic statement, which is what an editor means by significance.

Four, cut the scaffolding. The Lean material, the formal verification and the protocol detail move to an appendix or a companion data note. The main text keeps the question, the design in one page, the result, the decision loss and the limits. A 43 page manuscript that spends a third of its length on infrastructure invites the judgement that the infrastructure is the contribution.

## Title

Current: The benchmark is hard to beat on this panel: a time-stamped protocol with a machine-checked split for long-horizon car demand.

Candidate: How much forecasting model does a car maker need? Benchmark first evidence from seventeen markets and thirty five years.

The candidate states the question, the evidence and the audience. It also drops the word protocol from the title, which is what made the paper look procedural.

## Where it goes

First choice, Journal of Forecasting, Wiley. It is the journal that publishes exactly this kind of comparison, it has no aversion to negative results, and its readership understands the M competition literature without explanation. The editor's objection about narrowness is easier to answer there because the methodological claim is the subject rather than a trespass.

Second choice, Transportation Research Part A. It takes demand modelling with policy relevance and would accept the car market as the subject rather than the setting. The revision would need one section on transport policy implications.

Third choice, Omega. Only if the decision loss section is strong, because Omega wants a decision contribution and will judge the paper on that section alone.

Not recommended: Energy Economics, because the paper does not model the powertrain transition, and a referee there would ask for it. Not recommended: another Elsevier transfer, because the suggested list is assembled by an algorithm and contains no forecasting journal.

## What not to do

Do not add estimators. The paper already carries a Monte Carlo study, a panel, conformal intervals, a Lean formalisation and a full replication package. Adding a Bayesian model or a neural benchmark would confirm the editor's diagnosis rather than answer it.

Do not resubmit the same text elsewhere. The next editor will read the same abstract and reach the same conclusion.

Do not remove the limitations. They are the reason the paper is credible. The revision makes the limitations shorter, not softer.

## Sequence

1. Rewrite title, abstract and introduction around the decision and the transferable rule.
2. Add the decision loss section with numbers from the existing panel errors.
3. Move the protocol, Lean and formal material to an appendix.
4. Re-render, re-check every number against the code, and update the Zenodo version.
5. Submit to Journal of Forecasting with a cover letter that names the IJF decision and answers it in one paragraph.

The dissertation sentence that describes P01 as under review at the International Journal of Forecasting has to be changed in the same pass. It becomes: desk rejected at the International Journal of Forecasting in December 2026, revised for resubmission.
