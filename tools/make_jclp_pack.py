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
    "Battery life cycle assessment values are quoted for years after publication. "
    "This paper treats the estimate as a dated object and asks how much of the uncertainty "
    "in the cradle-to-gate carbon footprint per kilowatt hour lies between editions rather than within one, "
    "and how much is methodological. Three measured editions with a "
    "harmonised boundary are assembled: the 2017 and 2019 IVL editions and the 2020 measurement of Xu et al. "
    "(2022). The 2050 scenario from the same study is reported separately and is not treated as a measurement. "
    "A law of total variance decomposition with 200,000 Monte Carlo draws separates the within-edition and "
    "between-edition components. The 2017 to 2019 revision moves the central value by a factor of 2.10 and the "
    "conservative endpoint pairing by 1.42, more than a 10 percent recycling credit and more than the width of "
    "either published range. For the three measured editions the midpoint is 107.83 kilograms of carbon dioxide "
    "equivalent per kilowatt hour, with a within-edition standard deviation of 13.77 and a between-edition "
    "standard deviation of 48.09; the between share is 92.42 percent, and 91.74 percent on the two-IVL pair. "
    "Adding the 2050 scenario gives 94.61 percent and a midpoint of 87.75. The battery-production carbon payback "
    "of a 75 kilowatt hour pack on an EU average grid falls from 128,676 kilometres for 2017 to 61,397 for 2019 "
    "and 47,794 for 2020. The paper connects the result to the carbon footprint declaration and the battery "
    "passport of Regulation (EU) 2023/1542 and proposes a refresh rule."
)

HIGHLIGHTS = [
    "Battery LCA values are dated objects, and age carries most of the uncertainty.",
    "Between-edition variance is 92.4 percent in the three measured editions.",
    "The 2017 to 2019 IVL revision moves the carbon footprint by a factor of 2.10.",
    "Battery-production payback falls from 128,676 km in 2017 to 47,794 km in 2020.",
    "A vintage refresh rule is proposed for the EU battery passport and class limits.",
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
