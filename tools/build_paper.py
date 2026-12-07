"""Build one paper from Markdown to HTML and PDF.

The stylesheet is taken from the existing HTML build of the same paper, so the
new PDF is typographically identical to the archived one. If no HTML exists,
the dissertation stylesheet in tools/render_pdf.py is used.

Usage:
    thesis/.venv/bin/python tools/build_paper.py papers/P10_full.md
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

from katex_preprocess import render_math

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "papers" / "build"
KATEX = ROOT / "tools" / "render" / "node_modules" / "katex" / "dist" / "katex.min.css"


def style_block(source: Path) -> str:
    if source.exists():
        text = source.read_text(encoding="utf-8")
        match = re.search(r"<style>.*?</style>", text, flags=re.S)
        if match:
            return match.group(0)
    # A paper that has never been built has no HTML of its own. Reuse the
    # dissertation paper stylesheet from the most recent build so that every
    # manuscript in the programme looks the same.
    for fallback in (BUILD / "P10_full.html", BUILD / "P01_full.html"):
        if fallback.exists():
            text = fallback.read_text(encoding="utf-8")
            match = re.search(r"<style>.*?</style>", text, flags=re.S)
            if match:
                return match.group(0)
    raise SystemExit(f"no style block found in {source} and no fallback available")


def title_of(md: Path) -> str:
    for line in md.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return md.stem


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("usage: build_paper.py <paper.md>")
    md = Path(sys.argv[1]).resolve()
    stem = md.stem
    html = BUILD / f"{stem}.html"
    pdf = BUILD / f"{stem}.pdf"
    # Pandoc renders the metadata title as the document title, and the first
    # markdown heading would print it a second time. Build from a copy without
    # that heading so the title appears once.
    lines = render_math(md.read_text(encoding="utf-8")).splitlines(True)
    for i, line in enumerate(lines):
        if line.startswith("# "):
            lines.pop(i)
            break
    body = md.with_name(f"{stem}_body.md")
    body.write_text("".join(lines), encoding="utf-8")
    header = BUILD / f"_{stem}_head.html"
    header.write_text(
        f'<link rel="stylesheet" href="file://{KATEX}">\n' + style_block(html),
        encoding="utf-8",
    )
    subprocess.run(
        [
            "pandoc",
            str(body),
            "-f",
            "markdown",
            "-t",
            "html5",
            "--standalone",
            "--metadata",
            f"title={title_of(md)}",
            "--include-in-header",
            str(header),
            "-o",
            str(html),
        ],
        check=True,
    )
    # The markdown refers to figures as ../figures/name.png. Pandoc keeps the
    # relative path, and weasyprint resolves it against papers/build, where the
    # file does not exist. Rewrite every image source to an absolute file URL.
    text = html.read_text(encoding="utf-8")
    text = re.sub(
        r'src="(\.\./)+figures/([^"]+)"',
        lambda m: f'src="file://{ROOT / "figures" / m.group(2)}"',
        text,
    )
    html.write_text(text, encoding="utf-8")
    body.unlink(missing_ok=True)
    subprocess.run(["weasyprint", str(html), str(pdf)], check=True)
    print(f"{md.name} -> {html.name} -> {pdf.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
