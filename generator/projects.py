"""Project entries. Each layout has its own composition and artwork, within one design system."""
import math
import random

from .art import STYLE, cube, stars
from .svg import circle, doc, line, mixc, n, panel, path, rect, text, wrap
from .tokens import C, FONTS, PAD

SIZES = {"feature": (830, 430), "half": (408, 320), "wide": (498, 250), "narrow": (316, 250)}
WIDTH_PCT = {"feature": 100, "half": 49.2, "wide": 60, "narrow": 38}


def _meta(meta):
    bits = []
    if meta.get("language"):
        bits.append(meta["language"].lower())
    if meta.get("stars") is not None:
        bits.append(f"\u2605 {meta['stars']}")
    if meta.get("forks"):
        bits.append(f"{meta['forks']} forks")
    if meta.get("pushed"):
        bits.append(f"pushed {meta['pushed']}")
    return bits


def _footer_line(x, y, bits, colr="blue", fill="dim", size=11):
    if not bits:
        return ""
    return circle(x + 3, y - 4, 2.8, colr) + text(x + 14, y, "  \u00b7  ".join(bits), size, fill, "mono")


def _num(x, y, i, size, colr="accent", op=.55):
    return text(x, y, f"{i:02d}", size, "none", "serif", stroke=colr, sw=1.2, opacity=op)


# ------------------------------------------------------------ feature
def feature(i, p, meta):
    w, h = SIZES["feature"]
    defs = (STYLE + '<defs><radialGradient id="a"><stop offset="0" stop-color="#7a49f0" stop-opacity=".5"/><stop offset="1" stop-color="#7a49f0" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3fb8ff" stop-opacity="0"/><stop offset="1" stop-color="#3fb8ff" stop-opacity=".35"/></linearGradient></defs>')
    b = '<ellipse cx="610" cy="190" rx="300" ry="230" fill="url(#a)"/>'
    # perspective floor
    horizon = 300
    for k in range(-8, 9):
        b += line(610 + k * 22, horizon, 610 + k * 70, h, "blue", 1, opacity=.25)
    for k in range(1, 7):
        yy = horizon + (k / 6) ** 1.8 * (h - horizon)
        b += line(0, yy, w, yy, "blue", 1, opacity=.2)
    b += stars(random.Random(21), 40, w, 6, 280, twinkle=6, base=(.1, .45))
    b += cube(610, 180, 92) + cube(745, 98, 26, 20, -30)
    b += _num(PAD - 4, 112, i, 120, "accent", .5)
    b += text(PAD + 4, 150, p["kicker"].upper(), 11.5, "blue", "mono", spacing=2.6)
    b += text(PAD, 232, p["repo"], 92, "ink", "serif", italic=True, spacing=-2)
    for k, ln in enumerate(wrap(p["description"], 360, 17, "sans")[:4]):
        b += text(PAD + 4, 272 + k * 25, ln, 17, "text", "sans")
    b += _footer_line(PAD + 4, h - 32, _meta(meta), "blue", "muted", 12)
    b += text(w - PAD, h - 32, "view source \u2197", 12, "accent2", "mono", anchor="end", spacing=1.4)
    alt = f'{p["repo"]} \u2014 {p["kicker"]}. {p["description"]}'
    return panel(w, h, b, p["repo"], alt, defs), alt


# ------------------------------------------------------------ half: chess
def _echostar(p, meta, i):
    w, h = SIZES["half"]
    b = '<ellipse cx="290" cy="240" rx="200" ry="100" fill="#7a49f0" opacity=".16"/>'
    sq = 24
    ox, oy = 290, 190
    cells = ""
    for r in range(8):
        for c in range(8):
            x, y = (c - r) * sq * .5 * 1.0, (c + r) * sq * .25
            pts = [(0, 0), (sq / 2, sq / 4), (0, sq / 2), (-sq / 2, sq / 4)]
            d = "M" + " L".join(f"{n(ox + x + px)},{n(oy + y + py)}" for px, py in pts) + "Z"
            colr = mixc("#1a1240", C["accent"], .55) if (r + c) % 2 else "#0e0b22"
            cells += f'<path d="{d}" fill="{colr}" stroke="#2a2350" stroke-width=".6"/>'

    def at(c, r):
        return ox + (c - r) * sq * .5, oy + (c + r) * sq * .25 + sq / 4
    route = [(1, 6), (2, 4), (4, 5), (5, 3), (7, 4)]
    d = "M" + " L".join(f"{n(at(c, r)[0])},{n(at(c, r)[1])}" for c, r in route)
    cells += path(d, "none", "blue", 5, .25) + path(d, "none", "blue", 1.6)
    for k, (c, r) in enumerate(route):
        x, y = at(c, r)
        cells += circle(x, y, 3.2 if k < len(route) - 1 else 5, "ink" if k < len(route) - 1 else "accent")
    b += cells
    b += _num(w - 112, 100, i, 76, "blue", .35)
    b += text(PAD, 36, p["kicker"].upper(), 10, "blue", "mono", spacing=2)
    b += text(PAD, 100, p["repo"], 46, "ink", "serif")
    for k, ln in enumerate(wrap(p["description"], 250, 14.5, "sans")[:4]):
        b += text(PAD, 132 + k * 21, ln, 14.5, "text", "sans")
    b += _footer_line(PAD, h - 24, _meta(meta))
    return b


# ------------------------------------------------------------ half: bytes
def _unprompted(p, meta, i):
    w, h = SIZES["half"]
    rng = random.Random(9)
    b = '<ellipse cx="200" cy="260" rx="240" ry="90" fill="#3fb8ff" opacity=".08"/>'
    cols, rows, cw, rh = 11, 3, 33, 22
    x0, y0 = PAD, 214
    for r in range(rows):
        for c in range(cols):
            x, y = x0 + c * cw, y0 + r * rh
            if r == 0 and c < 5:
                b += text(x, y, ("4e", "6f", "6d", "61", "64")[c], 14, "blue", "mono", 600)
            elif r == 0 and c == 5:
                b += f'<text class="pulse" x="{x}" y="{y}" font-family="{FONTS["mono"]}" font-size="14" font-weight="700" fill="{C["accent"]}">??</text>'
            else:
                b += text(x, y, f"{rng.randrange(256):02x}", 14, "accent2", "mono", opacity=round(max(.08, .5 - r * .13 - c * .02), 2))
    b += text(x0, y0 + rows * rh + 8, "bytes in \u2192 next byte out", 10, "dim", "mono", spacing=1.2)
    b += _num(w - 104, 100, i, 76, "accent", .35)
    b += text(PAD, 36, p["kicker"].upper(), 10, "accent2", "mono", spacing=2)
    b += text(PAD, 98, p["repo"], 38, "ink", "serif")
    for k, ln in enumerate(wrap(p["description"], 340, 14.5, "sans")[:3]):
        b += text(PAD, 128 + k * 21, ln, 14.5, "text", "sans")
    b += _footer_line(PAD, h - 16, _meta(meta), "accent")
    return b


# ------------------------------------------------------------ wide: replicka
def _replicka(p, meta, i):
    w, h = SIZES["wide"]
    b = f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="url(#rep)"/>'
    marks = [("circle", C["accent"]), ("cross", C["blue"]), ("square", C["accent2"]), ("tri", C["ink"]), ("target", C["accent"])]
    x0, y, g, r = 60, 168, 94, 22
    for k, (kind, colr) in enumerate(marks):
        x = x0 + k * g
        if kind == "circle":
            b += circle(x, y, r, "none", colr, 2)
        elif kind == "cross":
            b += path(f"M{x - r},{y - r}L{x + r},{y + r}M{x + r},{y - r}L{x - r},{y + r}", "none", colr, 2)
        elif kind == "square":
            b += rect(x - r, y - r, 2 * r, 2 * r, "none", colr, 2)
        elif kind == "tri":
            b += path(f"M{x},{y - r}L{x + r},{y + r}L{x - r},{y + r}Z", "none", colr, 2)
        else:
            b += circle(x, y, r, "none", colr, 2) + circle(x, y, 6, colr)
    b += text(PAD, 44, p["kicker"].upper(), 10, "accent2", "mono", spacing=2)
    b += text(PAD, 92, p["repo"], 46, "ink", "serif", italic=True)
    for k, ln in enumerate(wrap(p["description"], 330, 14.5, "sans")[:2]):
        b += text(PAD, 118 + k * 21, ln, 14.5, "text", "sans")
    b += text(PAD, h - 40, "curiosity \u00b7 philosophy \u00b7 programming \u00b7 drawing \u00b7 inventing", 9.5, "dim", "mono", spacing=1.2)
    b += _footer_line(PAD, h - 18, _meta(meta), "accent2")
    return b


# ------------------------------------------------------------ narrow: poster
def _vigilante(p, meta, i):
    w, h = SIZES["narrow"]
    dark = "#07060d"
    b = f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="url(#poster)"/>'
    b += text(24, 38, "vigilante.web \u2197", 12, dark, "mono", 700, spacing=1)
    for k, (word, it) in enumerate((("build", False), ("something", False), ("different.", True))):
        b += text(24, 86 + k * 40, word, 38, dark, "serif", italic=it, spacing=-1)
    for k, ln in enumerate(wrap(p["description"], w - 48, 12, "sans")[:3]):
        b += text(24, 196 + k * 16, ln, 12, dark, "sans", opacity=.85)
    b += text(w - 24, 38, f"{i:02d}", 12, dark, "mono", 700, anchor="end")
    return b


MOTIF = {"echostar": _echostar, "unprompted-ai": _unprompted, "replicka": _replicka, "vigilante.web": _vigilante}
LAYOUT_DEFAULT = _unprompted


def card(i, p, meta):
    role = p.get("layout", "half")
    if role == "feature":
        return feature(i, p, meta)
    w, h = SIZES[role]
    body = MOTIF.get(p["repo"].lower(), LAYOUT_DEFAULT)(p, meta, i)
    defs = (STYLE + '<defs><linearGradient id="rep" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1b1048"/><stop offset="1" stop-color="#0b0a15"/></linearGradient>'
            '<linearGradient id="poster" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c9b0ff"/><stop offset=".55" stop-color="#9d6bff"/>'
            '<stop offset="1" stop-color="#3fb8ff"/></linearGradient></defs>')
    alt = f'{p["repo"]} \u2014 {p["kicker"]}. {p["description"]}'
    bits = _meta(meta)
    if bits:
        alt += " (" + ", ".join(bits) + ")"
    return panel(w, h, body, p["repo"], alt, defs), alt
