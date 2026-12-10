#!/usr/bin/env python3
"""One-off helper: subset font files to the glyphs the graphics use, as small woff2 files in fonts/.

Needs fonttools and brotli (pip install fonttools brotli); the generator itself needs neither.
    python scripts/subset_fonts.py FAMILY WEIGHT path/to/font.(woff2|ttf|otf)
Output is fonts/<family>-<weight>.woff2, which the generator embeds into each SVG that uses it.
"""
import subprocess
import sys
from pathlib import Path

# Basic Latin plus the punctuation and symbols used in the copy.
UNICODES = "U+0020-007E,U+00A0,U+00B0,U+00B7,U+00D7,U+2013,U+2014,U+2018,U+2019,U+201C,U+201D,U+2026,U+2116,U+2192,U+2197,U+2605"

if __name__ == "__main__":
    family, weight, src = sys.argv[1:4]
    out = Path(__file__).resolve().parent.parent / "fonts" / f"{family}-{weight}.woff2"
    out.parent.mkdir(exist_ok=True)
    subprocess.run(["pyftsubset", src, f"--unicodes={UNICODES}", "--flavor=woff2", f"--output-file={out}",
                    "--layout-features=kern,liga,calt,tnum", "--no-hinting"], check=True)
    print(out, out.stat().st_size, "bytes")
