"""Assemble the P02 v2.2 support package and its SHA256 manifest."""
import hashlib
import shutil
import subprocess
from pathlib import Path

ROOT = Path("/home/ubuntu/battery_phd/thesis")
PKG = ROOT / "dist" / "pkg_p02"
VERSION = "2.3"

README = f"""# The date travels with the number, version {VERSION}

Support package for the manuscript "The date travels with the number: vintage
uncertainty in battery life cycle assessment and the carbon payback of electric
vehicles", version {VERSION}, 8 December 2026, by Armin Kajevic.

## Contents

- `P02_battery_lca_vintage_v2.md`: manuscript source in Markdown.
- `P02_v{VERSION}.pdf`: typeset manuscript.
- `P02_v{VERSION}.docx`: Word version of the manuscript.
- `figures/`: the three figures used in the manuscript.
- `tools/p02_vintage_model.py`: variance decomposition, Monte Carlo, payback and
  robustness.
- `tools/p02_figures.py`: figure generation.
- `data/`: model outputs, including the summary JSON, the vintage table, the
  payback table, the recycling table and the two robustness files.
- `docs/P02_V23_CHANGELOG.md`: what changed from version 2.1 and why.
- `SHA256SUMS`: checksums for every file except itself.

## Reproduction

Requires Python 3.11 or later with numpy, pandas and matplotlib.

```
python3 tools/p02_vintage_model.py
python3 tools/p02_figures.py
```

The first command writes the JSON and CSV files to `data/`, the second writes
the figures to `figures/`. The Monte Carlo uses 200,000 draws and a fixed seed,
so the outputs are deterministic.

## Data

All inputs are published ranges taken from the 2017 and 2019 IVL editions and
from Xu et al. (2022), Resources, Conservation and Recycling 187: 106606. The
ranges and their sources are listed in Table 1 of the manuscript. No proprietary
database is used.

## Licence

Code under the MIT licence, text and figures under CC BY 4.0.
"""


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if PKG.exists():
        shutil.rmtree(PKG)
    for sub in ("figures", "tools", "data", "docs"):
        (PKG / sub).mkdir(parents=True, exist_ok=True)

    shutil.copy2(ROOT / "papers" / "P02_battery_lca_vintage_v2.md", PKG / "P02_battery_lca_vintage_v2.md")
    shutil.copy2(ROOT / "dist" / f"P02_v{VERSION}.pdf", PKG / f"P02_v{VERSION}.pdf")
    shutil.copy2(ROOT / "dist" / f"P02_v{VERSION}.docx", PKG / f"P02_v{VERSION}.docx")
    for name in ("p02_vintages.png", "p02_variance.png", "p02_payback.png"):
        shutil.copy2(ROOT / "figures" / name, PKG / "figures" / name)
    for name in ("p02_vintage_model.py", "p02_figures.py"):
        shutil.copy2(ROOT / "tools" / name, PKG / "tools" / name)
    for name in ("p02_summary.json", "p02_vintages.csv", "p02_payback_by_vintage.csv",
                 "p02_payback_scenarios.csv", "p02_pairwise_decomposition.csv",
                 "p02_robustness_variants.csv", "p02_source_ranges_corrected.csv"):
        shutil.copy2(ROOT / "data" / "model" / name, PKG / "data" / name)
    shutil.copy2(ROOT / "docs" / "P02_V22_CHANGELOG.md", PKG / "docs" / "P02_V22_CHANGELOG.md")
    (PKG / "README.md").write_text(README, encoding="utf-8")

    lines = []
    for path in sorted(PKG.rglob("*")):
        if path.is_file() and path.name != "SHA256SUMS":
            lines.append(f"{sha256(path)}  {path.relative_to(PKG).as_posix()}")
    (PKG / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8")

    zip_path = ROOT / "dist" / f"P02_v{VERSION}_support.zip"
    if zip_path.exists():
        zip_path.unlink()
    subprocess.run(["zip", "-qr", str(zip_path), "pkg_p02"], cwd=ROOT / "dist", check=True)
    print("files", len(lines))
    print("zip", zip_path, zip_path.stat().st_size)


if __name__ == "__main__":
    main()
