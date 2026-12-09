# Dissertation version 3.3, legal correction to H3

9 December 2026. This version changes no data, no model and no forecast number. It corrects the statutory basis of the ownership argument, restates H3 accordingly, and fixes three presentation defects found in the same review.

## The error

Version 3.2 attributed the four fifths rule of the Volkswagen Law to section 4(2) and applied it to the relocation of a production site. The statute separates two decisions.

Section 4(2): the establishment or relocation of a production site requires the approval of the supervisory board by a majority of two thirds of its members. The board has twenty members, ten shareholder and ten employee representatives, and Lower Saxony appoints two of the ten shareholder seats. A two thirds majority is fourteen votes, so seven votes block it, and two seats decide nothing.

Section 4(3): a resolution of the general meeting for which the Stock Corporation Act requires three quarters of the capital represented requires more than four fifths of the capital represented. That is a different decision, taken by the shareholders, and it is where a 20.0 percent holding becomes absolute.

Sources: VWG section 4, buzer.de, version in force since 11 December 2008, accessed 9 December 2026; Volkswagen Group Annual Report 2025, Supervisory Board; just-auto, 10 September 2026, which reports that the 20 percent stake and two board seats give Lower Saxony a blocking minority because major decisions require more than 80 percent of shareholder approval.

## The consequence for H3

H3 as written took a relocation as its witness strategy. Its own falsification condition F3.3 says that H3 is false as stated if the binding constraint is co-determination, regulation or capital availability rather than the vote. Under the correct statute the binding constraint on a relocation is co-determination, so F3.3 fires.

The hypothesis is retained in a restated form. The witness moves from the plant decision to the qualified resolution, where section 4(3) does give the 20.0 percent holder a blocking position at any attendance. The restatement is anchored in the September 2026 record: the Premier of Lower Saxony told the state parliament that separating Volkswagen Passenger Cars, Volkswagen Commercial Vehicles and Components was not approved and would not have been possible with the state either, and the report states the 80 percent mechanism explicitly.

## What changed in the text

Chapter 1: the H3 statement adds section 4(3) to the feasibility set, the record paragraph is replaced with the September 2026 separation, and the verdict states that the original form fails F3.3 and the restatement is retained.

Chapter 16: the value test separates the plant decision, which is a two thirds board matter, from the financing, which is a qualified resolution. The falsification table row and the mitigation sentence are corrected.

Chapter 17: the state as shareholder now attributes the veto to section 4(3) and adds the board arithmetic of section 4(2).

Chapter 19: the conclusion, the implications and the policy paragraph are corrected, and the capacity table row now names both provisions.

Chapter 20: the switch on an equity issue is stated as the four fifths veto over qualified resolutions.

Reference list: one entry added, just-auto (2026), with the access date.

## Three further corrections

Annex D no longer calls the model register an audit trail. It says what chapter 7 proves: the register is a log with a good timestamp, and the audit trail is the schema proposed in section 7.6.

Table 1.4 now says that the page budget was a plan fixed before writing and that the realised manuscript is shorter, so the table cannot be read as a description of the document.

The capital cycle row is marked stale and not decision grade, in the text and in the table, instead of green.

## What did not change

The voting arithmetic, the 73.3 percent and the 1.7 point float slice, the Banzhaf ratio of 1.88, the attendance formula, the value test for the plant decision, the shadow price as the price of delay, and every forecast number.

## Rendered output

dist/DISSERTATION_v33.pdf, 229 pages, rendered with tools/render_pdf.py. No KaTeX error. The source of record is build/DISSERTATION_v33.md.

## Still open

The German series in chapter 10 still uses the version 1 implementation, with ridge at a scaled error of 1.2839 and a pooled p value of 0.0051. The paper under review at Technological Forecasting and Social Change uses the version 2.5 panel design, in which the German winner is the autoregression on levels and the pooled test is replaced by a clustered one. Chapter 10, the abstract and the conclusion must be re run and aligned before the dissertation is shown to a supervisor. That is the next task, and it is a re run, not an edit.
