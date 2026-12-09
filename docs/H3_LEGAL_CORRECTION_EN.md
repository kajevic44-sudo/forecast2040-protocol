# The Volkswagen Law and hypothesis H3: correction memo

Prepared 9 December 2026. Every statutory quotation below was read on the source page on that date. This memo fixes the wording before the dissertation is rebuilt.

## 1. The statute

Gesetz über die Überführung der Anteilsrechte an der Volkswagenwerk Gesellschaft mit beschränkter Haftung in private Hand, in the version of Article 1 of the Act of 8 December 2008 (BGBl. I p. 2369), in force 11 December 2008, last amended by Article 14c of 30 July 2009. Source: buzer.de, VWG section 4, accessed 9 December 2026.

Section 4(2): "Die Errichtung und die Verlegung von Produktionsstätten bedürfen der Zustimmung des Aufsichtsrats. Der Beschluß bedarf der Mehrheit von zwei Drittel der Mitglieder des Aufsichtsrats."

Section 4(3): "Beschlüsse der Hauptversammlung, für die nach dem Aktiengesetz eine Mehrheit erforderlich ist, die mindestens drei Viertel des bei der Beschlußfassung vertretenen Grundkapitals umfaßt, bedürfen einer Mehrheit von mehr als vier Fünftel des bei der Beschlußfassung vertretenen Grundkapitals der Gesellschaft."

In plain terms, the law separates two decisions. The plant decision, meaning the establishment or relocation of a production site, belongs to the supervisory board and needs two thirds of its members. The general meeting decision, where the Stock Corporation Act demands three quarters, needs more than four fifths of the capital represented, which is a separate and much higher bar.

The supervisory board has twenty members, ten shareholder representatives and ten employee representatives. Lower Saxony appoints two of the ten shareholder seats. A two thirds majority is fourteen votes, so seven votes block it. Two seats cannot block, and two seats cannot carry.

Sources for the board: Volkswagen Group Annual Report 2025, Supervisory Board page, accessed 9 December 2026; Reuters, 26 June 2026, which states that building or moving a plant needs a two thirds majority in the twenty strong supervisory board.

## 2. What the dissertation says

Four passages in the assembled manuscript attribute the four fifths rule to section 4(2) and apply it to relocation. The clearest is in chapter 17: the state's 20.0 percent "becomes a veto over relocation because section 4(2) of the Volkswagen Law subjects resolutions on the establishment or relocation of production facilities to a majority of more than four fifths of the capital represented." Chapter 16 draws the consequence: "The strategy requires a four fifths resolution, and the state at 20.0 percent blocks it at any attendance." Chapter 19 repeats it, and a table row in chapter 16 records the falsification test as "the voting record of a relocation".

The arithmetic is right. The attribution is wrong, and with it the mechanism.

## 3. What the correction does to H3

H3 as written in chapter 1 takes a relocation as its witness strategy and asks whether a value positive strategy can be infeasible at the verified weights. Its fourth falsification condition, F3.3, reads: if the binding constraint is co-determination, regulation or capital availability rather than the vote, H3 is false as stated.

Under the correct statute, the binding constraint on a relocation is co-determination. The plant decision is a supervisory board matter, the employee side holds ten of twenty seats, and the state's two seats are not pivotal. F3.3 therefore fires. H3 as stated is not retained.

This is not a reason to abandon the claim. The claim moves to the decision where the vote actually binds, which is the qualified resolution: a capital measure, a merger, a split or a structural separation. There the four fifths rule of section 4(3) gives a 20.0 percent holder a blocking position at any attendance, because 80 percent of the capital represented can never be reached without it. That is a real and unusual power, it is the one the register can measure, and it is the one the 2026 record shows being used.

The dissertation had already noticed the direction of travel. Chapter 20 says that if the pattern repeats, H3 needs restating in terms of form rather than fact. The correction completes that sentence.

## 4. Restated H3, ready to paste

H3. Ownership as a constraint on the instrument. Let I be the interval of the German projection, from 2563157.85 to 3689022.75, S(f) the set of strategies that are value positive when the projection ends at f in 2040, and F(w, tau) the set of strategies that can obtain the resolutions they require under the voting weights w = (0.533, 0.200, 0.170, 0.097), the thresholds tau in {0.50, 0.75}, a blocking minority at 0.25, and the four fifths rule of section 4(3) of the Volkswagen Law, which lowers the effective blocking minority on qualified resolutions to just over 0.20 at any attendance. H3 states that there is a strategy that is value positive at every point of the interval and infeasible at the verified weights,

$$ H_3:\quad \exists s\ \text{such that}\ \forall f\in I,\ s\in S(f)\ \text{and}\ s\notin F(w,\tau). \tag{1.6} $$

Two features matter. First, F does not depend on f: feasibility is a function of the weights, the thresholds and the statute, and no forecast enters it. Second, value positivity is required at every point of I, with the test applied at the bound least favourable to the strategy. The exclusion cannot be undone by moving the forecast inside the interval. That is the precise content of the claim that ownership binds strategy independently of the forecast.

The witness strategy is a structural separation of the group, not a relocation of a plant. A separation is a qualified resolution, the 20.0 percent holder blocks it at any attendance, and the value case for it rests on the capital market record rather than on the plant economics of chapter 16. The plant decision is treated separately: it is governed by section 4(2) and by co-determination, and chapter 16 prices the delay it causes without attributing that delay to the vote.

At 31 December 2025 Porsche Automobil Holding SE held 53.3 percent of the votes, the State of Lower Saxony 20.0 percent, Qatar Holding LLC 17.0 percent and the free float 9.7 percent. The three blocks sum to 90.3 percent. The arithmetic assumes that all shares are represented. The largest two sum to 73.3 percent, which is 1.7 points below the 75 percent supermajority, so no two block coalition can pass a special resolution: the third block or at least 1.7 percent of the float is required. The smallest blocking coalition that excludes both Porsche and Lower Saxony is Qatar plus the entire float at 26.7 percent, which clears the 25 percent threshold, while Qatar alone at 17.0 percent does not. Lower Saxony alone holds the statutory blocking minority at 20.0 percent, and on a qualified resolution the four fifths rule makes that position absolute at any attendance. The constraint is therefore not a metaphor. It is a set of coalitions with a statutory floor.

The record shows the constraint operating, and it also shows which decision it operates on. In June 2026 a plant transaction was complicated by the position of the 17 percent holder, and the September 2026 workaround was a sale rather than a joint venture (Reuters, 17 June 2026; AutoNext, 7 September 2026). A plant decision is a board matter and a negotiation with the works council, and the state's two seats do not decide it. A separation is a shareholder matter, and there the 20.0 percent decides it. The episode is case evidence, not a statistical test.

The falsification conditions are four. F3.1: if every value positive strategy is implementable at the verified weights, H3 is false. F3.2: if the excluded set is empty at some point of I, the exclusion depends on the forecast and the independence claim is false. F3.3: if the binding constraint on the witness strategy is co-determination, regulation or capital availability rather than the vote, H3 is false as stated. F3.4: if the weights change, because a block crosses 25 percent, the float rises above 25 percent or a holder exits, the premise fails and the hypothesis must be re tested.

H3 is retained in its restated form on the arithmetic and the documentary record. The original statement, which took a relocation as the witness, fails F3.3, because a relocation is decided by the supervisory board under section 4(2) and constrained by co-determination, and the state's two of twenty seats cannot block it. The restatement moves the witness to the qualified resolution, where section 4(3) gives the 20.0 percent holder its blocking position. Chapter 19 records the change, and chapter 16 prices the delay that co-determination causes without attributing it to the vote. Table 1.2 summarises the three hypotheses and their status.

## 5. The nine passages that change

1. Chapter 16, value test. Replace the sentence "The strategy requires a four fifths resolution, and the state at 20.0 percent blocks it at any attendance." with: "The strategy does not require a resolution of the general meeting. It requires a two thirds majority of the supervisory board under section 4(2) of the Volkswagen Law, which is fourteen of twenty votes, and the employee side holds ten of them, so the shareholder side needs four employee votes and the state's two seats can neither carry nor block the decision. The strategy is value positive at every point of the interval and infeasible at the verified weights, but the binding constraint is co-determination, which is the condition F3.3 and the reason H3 is restated in chapter 19."
2. Chapter 16, value test, next sentence. Replace "H3 holds and the value test of F12.6 is met." with "The value test of F12.6 is met and H3 is carried in its restated form."
3. Chapter 16, table row. Replace "The 20 percent is a veto over relocation" and its test with "The 20 percent is a veto over qualified resolutions" and "the supervisory board record, where two of twenty seats cannot block a plant decision".
4. Chapter 16, mitigation. Replace "A relocation resolution under section 4(2)" with "A relocation decision in the supervisory board under section 4(2)".
5. Chapter 17, the state as shareholder. Replace the attribution sentence with the section 4(3) reading, add the board arithmetic, and keep the attendance formula, which is correct for qualified resolutions.
6. Chapter 19, conclusion. Replace "that position rests on the four-fifths rule of section 4(2)" with section 4(3), add that the plant decision sits in the board, and add that H3 as stated fails F3.3 and is retained in restated form.
7. Chapter 19, implications. Replace "The state's veto over a relocation rests on the four-fifths rule" with the qualified resolution reading.
8. Chapter 19, policy. Replace "the four-fifths rule converts a closure into a negotiation" with co-determination and the financing constraint as the two mechanisms.
9. Chapter 20, switches. Replace "lapses the four fifths veto" with "lapses the four fifths veto over qualified resolutions".

## 6. What does not change

The voting arithmetic, the coalition analysis, the 73.3 percent and the 1.7 point float slice, the Banzhaf ratio of 1.88, the attendance formula, the value test for the relocation as a plant decision, and the shadow price as the price of delay. The Osnabrück case stays, but as evidence about the plant decision, not about the vote.

The only number that needs a new label is the shadow price, which is currently described as the cost of the exclusion. It becomes the cost of the delay that co-determination imposes on a plant decision, which is what equation 16.9 actually prices.

## 7. One source to verify before the build

The restated H3 needs one factual anchor for the qualified resolution: a 2026 report that Lower Saxony opposed a structural separation of the group. A news report to that effect was seen on 10 September 2026 but has not been read at source. Either it is read and cited with an access date, or the witness strategy is stated as a class of qualified resolutions without a 2026 example. No unverified sentence enters the build.
