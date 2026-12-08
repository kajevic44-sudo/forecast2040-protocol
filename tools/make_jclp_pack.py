"""Build the Journal of Cleaner Production version of P02 from the working paper.

The title page and the cover letter are maintained by hand in docs/ and are not
regenerated here, so that editorial wording survives a rebuild of the manuscript.
"""
from pathlib import Path

ROOT = Path("/home/ubuntu/battery_phd/thesis")
SRC = ROOT / "papers" / "P02_battery_lca_vintage_v2.md"
PAPER = ROOT / "papers" / "P02_JCLP_manuscript.md"
HIGHLIGHTS_MD = ROOT / "docs" / "P02_JCLP_HIGHLIGHTS.md"

ABSTRACT = (
    "Published battery footprint estimates are reused long after the production systems and "
    "assumptions behind them have changed. This paper asks how much the reported ranges differ "
    "across dated source editions and what that difference does to a battery-production carbon "
    "payback calculation. Two source families are analysed separately rather than pooled as if "
    "they shared one boundary. The first is the IVL 2017 and 2019 series, expressed per kilowatt "
    "hour of battery capacity. The 2019 report states that the earlier range included about 15 "
    "kilograms of carbon dioxide equivalent per kilowatt hour from recycling, so an approximate "
    "subtraction is reported only as a boundary sensitivity. The second is the prospective model "
    "of Xu et al. (2022), which reports a modelled 2020 baseline and a 2050 scenario for cell "
    "production. Within and between components are calculated for each pair under an illustrative "
    "equal-weight, uniform-on-range assumption. The unadjusted IVL pair gives a between-source "
    "share of 91.74 percent. The recycling sensitivity reduces it to 88.58 percent, and the Xu 2020 "
    "and 2050 pair gives 70.51 percent. On a fixed 210 gram grid the midpoint battery-production "
    "payback is 128,676 kilometres for the IVL 2017 range, 61,397 for IVL 2019, 47,794 for the Xu "
    "2020 baseline and 20,221 for the Xu 2050 scenario. The percentages describe the selected "
    "mixtures, not a population variance, and the payback is not the Article 7 regulatory metric. "
    "The date, source and boundary should travel with the number, and the estimate should be "
    "refreshed when a new edition appears."
)

HIGHLIGHTS = [
    "Battery footprint values are dated and should be cited with their source.",
    "Between-source variance is 91.7 percent in the IVL pair.",
    "A recycling sensitivity reduces the IVL share to 88.6 percent.",
    "Payback falls from 128,676 km in 2017 to 61,397 km in 2019.",
    "A provenance and refresh rule is proposed for battery footprint values.",
]


def main():
    text = SRC.read_text(encoding="utf-8")
    start = text.index("## Abstract")
    kw = text.index("Keywords:", start)
    head = text[:start]
    tail = text[kw:]
    body = head + "## Abstract\n\n" + ABSTRACT + "\n\n" + tail
    marker = "## 1 Introduction"
    hl = "## Highlights\n\n" + "\n".join(f"- {h}" for h in HIGHLIGHTS) + "\n\n"
    body = body.replace(marker, hl + marker, 1)
    body = "\n".join(l for l in body.split("\n") if not l.startswith("Working paper, version"))
    vi = body.find("Version note.")
    if vi != -1:
        ve = body.find("\n\n", vi)
        body = body[:vi] + body[ve + 2:]
    body = body.replace("\\[", "$$").replace("\\]", "$$").replace("\\(", "$").replace("\\)", "$")
    body = body.replace("../figures/", "/home/ubuntu/battery_phd/thesis/figures/")
    PAPER.write_text(body, encoding="utf-8")
    HIGHLIGHTS_MD.write_text(
        "# Highlights\n\n" + "\n".join(f"- {h}" for h in HIGHLIGHTS) + "\n",
        encoding="utf-8",
    )
    print("abstract words", len(ABSTRACT.split()))
    for h in HIGHLIGHTS:
        print(len(h), h)
    print("paper words", len(body.split()))


if __name__ == "__main__":
    main()
