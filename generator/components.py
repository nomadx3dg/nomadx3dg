"""Reusable SVG components. Each returns (title, description, svg) data via doc()/panel()."""
import json
import math
import random
from datetime import date, timedelta
from pathlib import Path

from .github import streaks
from .motifs import motif
from .svg import (circle, doc, icon, line, measure, n, panel, path, rect, text, wrap)
from .tokens import C, HEAT, PAD, W

ICONS = json.loads((Path(__file__).resolve().parent.parent / "config" / "icons.json").read_text())


# ---------------------------------------------------------------- hero banner
def _ridge(rng, base, amp, big=120, small=28):
    coarse = [rng.uniform(-1, 1) for _ in range(W // big + 3)]
    fine = [rng.uniform(-1, 1) for _ in range(W // small + 3)]

    def mix(arr, step, x):
        i = x / step
        a, t = int(i), i - int(i)
        t = (1 - math.cos(t * math.pi)) / 2
        return arr[a] * (1 - t) + arr[a + 1] * t

    return lambda x: base + amp * (0.8 * mix(coarse, big, x) + 0.2 * mix(fine, small, x))


def banner(p):
    h = 300
    rng = random.Random(77)
    layers = [(190, 30, "#2a2932"), (208, 32, "#201f27"), (230, 28, "#17161c"), (252, 20, "#0e0e11"), (277, 12, "#070708")]
    defs = (
        '<defs>'
        '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#060608"/>'
        '<stop offset=".7" stop-color="#34333d"/></linearGradient>'
        '<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffffff" stop-opacity=".16"/>'
        '<stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="fog" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2932" stop-opacity="0"/>'
        '<stop offset=".5" stop-color="#2a2932" stop-opacity=".45"/><stop offset="1" stop-color="#2a2932" stop-opacity="0"/></linearGradient>'
        '<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" '
        'numOctaves="2" seed="3" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .1 0"/></filter>'
        '</defs>')
    b = f'<rect width="{W}" height="{h}" fill="url(#sky)"/>'
    b += "".join(circle(rng.uniform(10, W - 10), rng.uniform(10, 150), rng.choice((.6, .8, 1.1)),
                        "#ffffff", opacity=round(rng.uniform(.12, .5), 2)) for _ in range(70))
    b += circle(706, 64, 120, "url(#glow)") + circle(706, 64, 21, "#e6e3ed", opacity=.93)
    figure_x = 168
    for i, (base, amp, fill) in enumerate(layers):
        y_at = _ridge(rng, base, amp)
        pts = " ".join(f"L{x},{round(y_at(x))}" for x in range(0, W + 9, 8))
        b += f'<path d="M0,{h} {pts} L{W},{h} Z" fill="{fill}"/>'
        if i == 1:
            b += f'<rect x="0" y="{base + 6}" width="{W}" height="52" fill="url(#fog)"/>'
        if i == 3:
            gy = round(y_at(figure_x))
            b += (f'<g transform="translate({figure_x},{gy})" fill="#050506" stroke="#050506">'
                  '<circle cx="0" cy="-17" r="2.4" stroke="none"/><path d="M-3.4 0L-2.4-13h4.8L3.4 0z" stroke="none"/>'
                  '<path d="M7-21V1" stroke-width="1.1"/><path d="M-2 -11L5-12" stroke-width="1.1"/></g>'
                  f'<circle cx="{figure_x + 7}" cy="{gy - 21}" r="2.2" fill="{C["accent"]}"/>')
    b += f'<text x="{W / 2}" y="130" font-family="{_f("serif")}" font-size="44" fill="{C["ink"]}" text-anchor="middle" letter-spacing=".5">Welcome to <tspan font-style="italic">Nomad\u2019s</tspan> GitHub</text>'
    b += text(W / 2, 162, p["tagline"], 13, "muted", "mono", anchor="middle", spacing=2.5)
    b += text(PAD, 44, "</>", 15, "muted", "mono", opacity=.9)
    b += text(PAD, h - 16, "field journal / vol. 01", 11, "dim", "mono", spacing=1.2)
    b += text(W - PAD, h - 16, p["github_username"], 11, "dim", "mono", anchor="end", spacing=1.2)
    for x, y, dx, dy in ((14, 14, 1, 1), (W - 14, 14, -1, 1), (14, h - 14, 1, -1), (W - 14, h - 14, -1, -1)):
        b += path(f"M{x + 10 * dx},{y}H{x}V{y + 10 * dy}", "none", "muted", 1, .45)
    b += f'<rect width="{W}" height="{h}" filter="url(#grain)"/>'
    b += rect(0.5, 0.5, W - 1, h - 1, "none", "line")
    return doc(W, h, b, "Welcome to Nomad\u2019s GitHub",
               "A monochrome night landscape: layered mountain ridges under a pale moon, a lone traveller "
               "with a small violet lantern on a near ridge, and a few faint stars.", defs)


def _f(name):
    from .tokens import FONTS
    return FONTS[name]


# ---------------------------------------------------------------- headings
def heading(idx, title):
    h, cy = 48, 24
    tw = measure(title, 24, "serif") + 8
    b = rect(0, 0, W, h, "bg") + text(2, cy + 4, f"{idx:02d}", 12, "accent", "mono", spacing=1)
    b += line(34, cy, W / 2 - tw / 2 - 22, cy) + line(W / 2 + tw / 2 + 22, cy, W, cy)
    b += text(W / 2, cy + 8, title, 24, "ink", "serif", anchor="middle")
    return doc(W, h, b, title)


# ---------------------------------------------------------------- social buttons
def _glyph(slug):
    if slug == "email":
        return (f'<g fill="none" stroke="{C["ink"]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
                '<rect x="2.5" y="5" width="19" height="14" rx="1.5"/><path d="M3 6.5l9 6.8 9-6.8"/></g>')
    if slug == "replicka":
        return (f'<g fill="none" stroke="{C["ink"]}" stroke-width="1.8"><circle cx="12" cy="12" r="9"/>'
                f'<path d="M12 3a9 9 0 010 18z" fill="{C["ink"]}"/></g>')
    if slug.startswith("vigilante"):
        return (f'<g fill="none" stroke="{C["ink"]}" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9.5"/>'
                '<ellipse cx="12" cy="12" rx="4.2" ry="9.5"/><path d="M2.5 12h19M4 7.2h16M4 16.8h16"/></g>')
    return f'<path d="{ICONS[slug]}" fill="{C["ink"]}"/>' if slug in ICONS else ""


def social(name):
    slug = "".join(ch for ch in name.lower() if ch.isalnum() or ch == ".")
    label = name.upper()
    w = int(14 + 16 + 9 + measure(label, 11.5, "mono", 1.2) + 16)
    b = rect(0.5, 0.5, w - 1, 35, "panel", "line")
    b += f'<g transform="translate(14,10) scale({16 / 24})">{_glyph(slug)}</g>'
    b += text(39, 22.5, label, 11.5, "ink", "mono", spacing=1.2)
    return w, doc(w, 36, b, name)


# ---------------------------------------------------------------- about
def _plate(w, h):
    """A small wayfinding chart: rings, ticks, a route of points and one marked position."""
    rng = random.Random(5)
    cx, cy = w / 2, h / 2 - 8
    r = min(w, h) / 2 - 34
    b = circle(cx, cy, r, "none", "line") + circle(cx, cy, r * .66, "none", "line", 1, "2 5")
    b += circle(cx, cy, r * .33, "none", "line")
    b += line(cx - r - 10, cy, cx + r + 10, cy, "line") + line(cx, cy - r - 10, cx, cy + r + 10, "line")
    for deg in range(0, 360, 15):
        a = math.radians(deg)
        t = 7 if deg % 90 == 0 else 4
        b += line(cx + r * math.cos(a), cy + r * math.sin(a), cx + (r + t) * math.cos(a), cy + (r + t) * math.sin(a), "dim")
    pts = []
    for k in range(6):
        a = rng.uniform(0, 2 * math.pi)
        d = rng.uniform(.25, .9) * r
        pts.append((cx + d * math.cos(a), cy + d * math.sin(a)))
    pts.sort(key=lambda q: math.atan2(q[1] - cy, q[0] - cx))
    b += path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts), "none", "dim", 1, extra='stroke-dasharray="3 4"')
    b += "".join(circle(x, y, 2.4, "ink") for x, y in pts[:-1])
    b += circle(*pts[-1], 4.5, "none", "accent") + circle(*pts[-1], 1.8, "accent")
    b += text(w / 2, h - 16, "fig. 01 \u2014 wayfinding", 10.5, "dim", "mono", anchor="middle", spacing=1)
    return b


def about(p):
    colw = 500
    lead = wrap(p["lead"], colw, 26, "serif")
    bio = wrap(p["bio"], colw, 16, "sans")
    rows = [("working on", p["status"]["working_on"]), ("learning", p["status"]["learning"]),
            ("ask me about", p["status"]["ask_me_about"]), ("based in", p["status"]["based_in"].lower())]
    y = 64
    b = ""
    for ln in lead:
        b += text(PAD, y, ln, 26, "ink", "serif", italic=True)
        y += 34
    y += 8
    for ln in bio:
        b += text(PAD, y, ln, 16, "muted", "sans")
        y += 26
    y += 18
    for k, v in rows:
        b += line(PAD, y - 17, PAD + colw, y - 17, "soft")
        b += text(PAD, y, k.upper(), 11, "dim", "mono", spacing=1.2) + text(PAD + 150, y, v, 14, "ink", "mono")
        y += 32
    h = y - 8
    pw = 214
    px = W - PAD - pw
    b += rect(px + .5, PAD + .5, pw - 1, h - 2 * PAD - 1, "raised", "line")
    b += f'<g transform="translate({px},{PAD})">{_plate(pw, h - 2 * PAD)}</g>'
    desc = f'{p["lead"]} {p["bio"]} ' + "; ".join(f"{k}: {v}" for k, v in rows) + "."
    return panel(W, h, b, f"About {p['name']}", desc), desc


# ---------------------------------------------------------------- technologies
def _badge(name, slug, x, y):
    iw = 14 + 7 if slug in ICONS else 0
    w = 16 + iw + measure(name, 12, "mono") + 16
    b = rect(x + .5, y + .5, w - 1, 27, "raised", "line", rx=14)
    if iw:
        b += icon(ICONS[slug], x + 14, y + 7, 14, "muted")
    b += text(x + 14 + iw, y + 18.5, name, 12, "ink", "mono")
    return b, w


def technologies(p):
    groups = (("LANGUAGES", p["skills"]["languages"]), ("TOOLS", p["skills"]["tools"]))
    left, y = 170, PAD
    b = ""
    for gi, (label, items) in enumerate(groups):
        if gi:
            b += line(PAD, y - 12, W - PAD, y - 12, "soft")
        b += text(PAD, y + 18.5, label, 11, "dim", "mono", spacing=1.2)
        x = left
        for name, slug in items:
            piece, w = _badge(name, slug, x, y)
            if x + w > W - PAD and x > left:
                x, y = left, y + 38
                piece, w = _badge(name, slug, x, y)
            b += piece
            x += w + 8
        y += 38 + 14
    h = y - 14 + PAD - 10
    names = ", ".join(f"{k.title()}: " + ", ".join(i[0] for i in v) for k, v in
                      (("languages", p["skills"]["languages"]), ("tools", p["skills"]["tools"])))
    return panel(W, h, b, "Technologies", names), names


# ---------------------------------------------------------------- projects
def project(i, p, meta):
    h = 196
    pw, ph = 176, h - 48
    px = W - PAD - pw
    tx = 112
    b = text(PAD, 70, f"{i:02d}", 40, "dim", "serif")
    b += text(tx, 40, p["kicker"].upper(), 11, "muted", "mono", spacing=1.2)
    b += text(tx, 72, p["repo"], 28, "ink", "serif")
    b += text(px - 24, 40, "\u2197", 15, "accent", "mono", anchor="end")
    lines = wrap(p["description"], px - tx - 28, 15, "sans")[:3]
    for k, ln in enumerate(lines):
        b += text(tx, 100 + k * 21, ln, 15, "muted", "sans")
    bits = []
    if meta.get("language"):
        bits.append(meta["language"].lower())
    if meta.get("stars") is not None:
        bits.append(f"\u2605 {meta['stars']}")
    if meta.get("forks"):
        bits.append(f"{meta['forks']} forks")
    if meta.get("pushed"):
        bits.append(f"pushed {meta['pushed']}")
    if bits:
        b += circle(tx + 3, h - 30, 2.6, "accent") + text(tx + 14, h - 26, "  \u00b7  ".join(bits), 11.5, "dim", "mono")
    b += rect(px + .5, 24.5, pw - 1, ph - 1, "raised", "line")
    b += f'<g transform="translate({px},24)">{motif(p["repo"], pw, ph)}</g>'
    alt = f'{p["repo"]} \u2014 {p["kicker"]}. {p["description"]}'
    if bits:
        alt += " (" + ", ".join(bits) + ")"
    return panel(W, h, b, p["repo"], alt), alt


# ---------------------------------------------------------------- statistics
def stats(s):
    h = 112
    cells = (("repositories", "repos"), ("stars", "stars"), ("public commits", "commits"),
             ("pull requests", "prs"), ("issues", "issues"))
    cw = W / len(cells)
    b = ""
    parts = []
    for i, (label, key) in enumerate(cells):
        x = i * cw
        v = s.get(key)
        if i:
            b += line(x, 24, x, h - 24, "soft")
        b += text(x + 26, 64, "\u2014" if v is None else f"{v:,}", 38, "dim" if v is None else "ink", "serif")
        b += text(x + 26, 88, label.upper(), 10.5, "muted", "mono", spacing=1.2)
        parts.append(f"{label}: {'unavailable' if v is None else v}")
    alt = "Public GitHub statistics \u2014 " + ", ".join(parts) + "."
    return panel(W, h, b, "GitHub statistics", alt), alt


def heatmap(calendar):
    h = 214
    end = max(date.fromisoformat(d) for d in calendar) if calendar else date.today()
    start = end - timedelta(days=364)
    start -= timedelta(days=(start.weekday() + 1) % 7)       # back to the Sunday that opens the week
    weeks = (end - start).days // 7 + 1
    pitch, cell = 14, 11
    x0 = (W - weeks * pitch + (pitch - cell)) / 2
    y0 = 78
    window = {d: c for d, c in calendar.items() if start <= date.fromisoformat(d) <= end}
    peak = max(list(window.values()) + [1])
    total = sum(window.values())
    cur, best = streaks(window)
    b = text(PAD, 40, "CONTRIBUTIONS", 11, "muted", "mono", spacing=1.4)
    b += text(W - PAD, 40, f"{total} in the past year  \u00b7  longest streak {best}d", 11.5, "dim", "mono", anchor="end")
    months = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
    last_month, last_x = None, -99
    for wi in range(weeks):
        x = x0 + wi * pitch
        first = start + timedelta(days=7 * wi)
        if first.month != last_month and x - last_x >= 38:
            b += text(x, 64, months[first.month - 1], 9.5, "dim", "mono")
            last_x = x
        last_month = first.month
        for di in range(7):
            d = first + timedelta(days=di)
            if d > end:
                break
            c = window.get(d.isoformat(), 0)
            lvl = 0 if c == 0 else min(4, max(1, -(-4 * c // peak)))
            b += (f'<rect x="{n(x)}" y="{y0 + di * pitch}" width="{cell}" height="{cell}" fill="{HEAT[lvl]}">'
                  f'<title>{d.isoformat()}: {c}</title></rect>')
    ly = y0 + 7 * pitch + 12
    lx = W - PAD
    b += text(lx, ly + 9, "more", 10, "dim", "mono", anchor="end")
    for i, colr in enumerate(reversed(HEAT)):
        b += rect(lx - 40 - i * 15, ly, cell, cell, colr)
    b += text(lx - 40 - 4 * 15 - 8, ly + 9, "less", 10, "dim", "mono", anchor="end")
    alt = f"Contribution heatmap for the past year: {total} contributions, longest streak {best} days."
    return panel(W, h, b, "Contribution activity", alt), alt


# ---------------------------------------------------------------- footer
def footer(p):
    h = 104
    b = rect(0, 0, W, h, "bg") + line(0, 20, W, 20, "line") + rect(W / 2 - 3, 17, 6, 6, "accent")
    b += text(W / 2, 66, p["footer"], 28, "ink", "serif", anchor="middle", italic=True)
    b += text(W / 2, 90, f"{p['github_username']}  \u00b7  field journal", 10.5, "dim", "mono", anchor="middle", spacing=1.4)
    return doc(W, h, b, p["footer"])
