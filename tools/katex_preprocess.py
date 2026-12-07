"""Render LaTeX math in a manuscript to KaTeX HTML before pandoc.

Pandoc treats the backslash delimiters as escaped brackets, so formulas written
as \\( ... \\) or \\[ ... \\] are mangled before they reach the PDF. This module
replaces each formula with the HTML that KaTeX produces, which WeasyPrint can
set with the KaTeX stylesheet that the build already links.
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NODE = ROOT / "tools" / "render" / "katex_server.js"

PATTERN = re.compile(r"\\\[(.*?)\\\]|\\\((.*?)\\\)", re.S)


def render_math(text: str) -> str:
    items: list[dict] = []

    def collect(match: re.Match) -> str:
        display = match.group(1) is not None
        tex = match.group(1) if display else match.group(2)
        items.append({"tex": tex.strip(), "display": display})
        return f"@@MATH{len(items) - 1}@@"

    masked = PATTERN.sub(collect, text)
    if not items:
        return text
    result = subprocess.run(
        ["node", str(NODE)],
        input=json.dumps(items),
        text=True,
        capture_output=True,
        check=True,
    )
    rendered = json.loads(result.stdout)
    for i, html in enumerate(rendered):
        masked = masked.replace(f"@@MATH{i}@@", html)
    return masked
