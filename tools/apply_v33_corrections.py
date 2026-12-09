"""Apply the version 3.3 corrections to the assembled dissertation.

The legal correction restates H3: the four fifths rule of section 4(3) of the
Volkswagen Law governs qualified resolutions of the general meeting, while the
plant decision is a supervisory board matter under section 4(2). Every
replacement below must occur exactly once, and the script stops if it does not.

Input   build/DISSERTATION_docx.md
Output  build/DISSERTATION_v33.md
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "build" / "DISSERTATION_docx.md"
OUT = ROOT / "build" / "DISSERTATION_v33.md"

REPLACEMENTS = [
    # Chapter 1, the hypothesis statement.
    (
        "H3. Ownership as a binding constraint. Let I be the interval of the German projection, from 2563157.85 to 3689022.75, S(f) the set of strategies that are value-positive when the projection ends at f in 2040, and F(w, tau) the set of strategies that can obtain the resolutions they require under the voting weights w = (0.533, 0.200, 0.170, 0.097) and the thresholds tau in {0.50, 0.75}, with a blocking minority at 0.20 and 0.25.",
        "H3. Ownership as a constraint on the instrument. Let I be the interval of the German projection, from 2563157.85 to 3689022.75, S(f) the set of strategies that are value-positive when the projection ends at f in 2040, and F(w, tau) the set of strategies that can obtain the resolutions they require under the voting weights w = (0.533, 0.200, 0.170, 0.097), the thresholds tau in {0.50, 0.75}, a blocking minority at 0.25, and the four fifths rule of section 4(3) of the Volkswagen Law, which lowers the effective blocking minority on a qualified resolution to just over 0.20 at any attendance.",
    ),
    (
        "Two features matter. First, F does not depend on f: feasibility is a function of the weights and thresholds, and no forecast enters it.",
        "Two features matter. First, F does not depend on f: feasibility is a function of the weights, the thresholds and the statute, and no forecast enters it.",
    ),
    (
        "Lower Saxony alone holds the statutory blocking minority at 20.0 percent. The constraint is therefore not a metaphor.",
        "Lower Saxony alone holds the statutory blocking minority at 20.0 percent, and on a qualified resolution the four fifths rule makes that position absolute at any attendance. The constraint is therefore not a metaphor.",
    ),
    # Chapter 1, the record paragraph.
    (
        "The record shows the constraint operating. In June 2026 a plant transaction was complicated by the position of the 17 percent holder, and the September 2026 workaround was a sale rather than a joint venture (Reuters, 17 June 2026; AutoNext, 7 September 2026). The episode is case evidence, not a statistical test.",
        "The record shows the constraint operating, and it shows which decision it operates on. In September 2026 the Premier of Lower Saxony told the state parliament that separating Volkswagen Passenger Cars, Volkswagen Commercial Vehicles and Components was not approved and would not have been possible with the state either, and the report of the session states the mechanism in one line: the 20 percent stake and the two board seats give the state a blocking minority because major decisions require more than 80 percent of shareholder approval (just-auto, 2026, accessed 9 December 2026). A plant decision runs through the supervisory board and the works council, where two of twenty seats decide nothing. A separation is a qualified resolution, and there the four fifths rule decides it. The episode is case evidence, not a statistical test.",
    ),
    # Chapter 1, the verdict.
    (
        "H3 is retained on the arithmetic and the documentary record; the value calculation for the full strategy set is in chapter 16. Table 1.2 summarises the three hypotheses and their status.",
        "H3 is retained in its restated form on the arithmetic and the 2026 record. The statement as first written took a relocation as its witness strategy, and it fails its own condition F3.3, because a relocation is a supervisory board decision under section 4(2) and the binding constraint on it is co-determination rather than the vote. The restatement moves the witness to the qualified resolution, where section 4(3) gives the 20.0 percent holder a blocking position at any attendance. The change is recorded in chapter 19, and the value calculation for the full strategy set is in chapter 16. Table 1.2 summarises the three hypotheses and their status.",
    ),
    # Chapter 16, the value test.
    (
        "The strategy requires a four fifths resolution, and the state at 20.0 percent blocks it at any attendance. The strategy is therefore value positive at every point of the interval and infeasible at the verified weights. H3 holds and the value test of F12.6 is met. The feasible version is a sale or a negotiated closure, which costs the shadow price.",
        "The strategy does not require a resolution of the general meeting. It requires a two thirds majority of the supervisory board under section 4(2) of the Volkswagen Law, which is fourteen of twenty votes, and the employee side holds ten of them, so the shareholder side needs four employee votes and the state's two seats can neither carry nor block the decision. The strategy is value positive at every point of the interval and infeasible at the verified weights, but the binding constraint is co-determination, which is the condition F3.3 and the reason H3 is restated in chapter 19. The value test of F12.6 is met on the plant decision, and the vote enters it only through the financing, where a capital measure is a qualified resolution and the state at 20.0 percent blocks it at any attendance. The feasible version of the strategy is a sale or a negotiated closure, which costs the shadow price.",
    ),
    # Chapter 16, the falsification table row.
    (
        "| The 20 percent is a veto over relocation | a reading of section 4(2) | the voting record of a relocation |",
        "| The 20 percent is a veto over qualified resolutions | a reading of section 4(3) as a plant decision | the supervisory board record, where two of twenty seats cannot block |",
    ),
    # Chapter 16, the mitigation.
    (
        "A relocation resolution under section 4(2) could carry a funded provision at the negotiated rate.",
        "A relocation decision in the supervisory board under section 4(2) could carry a funded provision at the negotiated rate.",
    ),
    # Chapter 17, the state as shareholder.
    (
        "As a shareholder it holds 20.0 percent of the votes, a position that becomes a veto over relocation because section 4(2) of the Volkswagen Law subjects resolutions on the establishment or relocation of production facilities to a majority of more than four fifths of the capital represented.",
        "As a shareholder it holds 20.0 percent of the votes, a position that becomes a veto over qualified resolutions because section 4(3) of the Volkswagen Law requires more than four fifths of the capital represented for any resolution for which the Stock Corporation Act demands three quarters. The plant decision is a different mechanism. Section 4(2) gives it to the supervisory board, where a two thirds majority of twenty members is fourteen votes, the employee side holds ten, and the state appoints two of the ten shareholder representatives, so the state can neither carry nor block a relocation on its own.",
    ),
    # Chapter 19, the conclusion.
    (
        "Lower Saxony alone holds the statutory blocking minority at 20.0 percent, and that position rests on the four-fifths rule of section 4(2) of the Volkswagen Law. At that quota the state vetoes any resolution while attendance is below a full meeting, and loses the veto with any issue it does not follow.",
        "Lower Saxony alone holds the statutory blocking minority at 20.0 percent, and that position rests on the four fifths rule of section 4(3) of the Volkswagen Law, which applies to qualified resolutions and not to the plant decision. At that quota the state vetoes a qualified resolution at any attendance, and loses the veto with any issue it does not follow. The plant decision sits in the supervisory board under section 4(2), where two of twenty seats cannot block a two thirds majority, so H3 as first written fails its own condition F3.3. The restated H3, stated in chapter 1 and supported by the September 2026 separation record, is retained.",
    ),
    # Chapter 19, the implications.
    (
        "The state's veto over a relocation rests on the four-fifths rule and disappears with any issue it does not follow.",
        "The state's veto rests on the four fifths rule of section 4(3), applies to the financing and to structural resolutions rather than to the plant decision, and disappears with any issue it does not follow.",
    ),
    # Chapter 19, the policy paragraph.
    (
        "Every Chinese path requires exit relative to 2019, and the four-fifths rule converts a closure into a negotiation, so a policy that counts a preserved plant as a success should count the delay as its cost.",
        "Every Chinese path requires exit relative to 2019, and co-determination together with the financing constraint converts a closure into a negotiation, so a policy that counts a preserved plant as a success should count the delay as its cost.",
    ),
    # Chapter 19, the capacity table row.
    (
        "Path arithmetic and section 4(2) of the Volkswagen Law",
        "Path arithmetic, section 4(2) for the plant decision and section 4(3) for the financing",
    ),
    # Chapter 20, the switches.
    (
        "An equity issue that takes the state below 20.0 percent lapses the four fifths veto.",
        "An equity issue that takes the state below 20.0 percent lapses the four fifths veto over qualified resolutions.",
    ),
    # Reference list.
    (
        "just-auto (2007) Germany: Brilliance crash test not brilliant. 22 June 2007.",
        "just-auto (2007) Germany: Brilliance crash test not brilliant. 22 June 2007.\n\njust-auto (2026). German state Lower Saxony opposes Volkswagen division spin-off plan. 10 September 2026. Accessed 9 December 2026.",
    ),
]


def main() -> None:
    text = SRC.read_text(encoding="utf-8")
    for index, (old, new) in enumerate(REPLACEMENTS, start=1):
        count = text.count(old)
        if count != 1:
            raise SystemExit(f"replacement {index} matched {count} times, not once")
        text = text.replace(old, new)
    OUT.write_text(text, encoding="utf-8")
    for bad in ("\u2013", "\u2014"):
        if bad in text:
            raise SystemExit("a long dash survived in the output")
    print(f"wrote {OUT} with {len(REPLACEMENTS)} replacements")


if __name__ == "__main__":
    main()
