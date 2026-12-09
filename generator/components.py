"""Section components: headings, social buttons, about, technologies, statistics, footer."""
import json
import random
from datetime import date, timedelta
from pathlib import Path

from .art import STYLE, defs_sun, orbit_system, stars
from .github import streaks
from .svg import circle, doc, icon, line, measure, mixc, n, panel, path, rect, text, wrap
from .tokens import C, FONTS, HEAT, PAD, W

ICONS = json.loads((Path(__file__).resolve().parent.parent / "config" / "icons.json").read_text())


# ---------------------------------------------------------------- headings
def heading(idx, title, total):
    h = 104
    tw = measure(title, 42, "serif") + 8
    b = rect(0, 0, W, h, "bg")
    b += text(W / 2, 98, f"{idx:02d}", 128, "none", "serif", anchor="middle", stroke="accent", sw=1.2, opacity=.4)
    b += line(0, 56, W / 2 - tw / 2 - 28, 56, "line") + line(W / 2 + tw / 2 + 28, 56, W, 56, "line")
    b += circle(W / 2 - tw / 2 - 28, 56, 3, "accent") + circle(W / 2 + tw / 2 + 28, 56, 3, "blue")
    b += text(W / 2, 70, title, 42, "ink", "serif", anchor="middle", italic=True)
    b += text(2, 50, f"\u00a7 {idx:02d}", 11, "accent2", "mono", spacing=1.6) + text(W - 2, 50, f"/ {total:02d}", 11, "accent2", "mono", anchor="end", spacing=1.6)
    return doc(W, h, b, title)


# ---------------------------------------------------------------- social buttons
def _glyph(slug, colr):
    if slug == "email":
        return (f'<g fill="none" stroke="{colr}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
                '<rect x="2.5" y="5" width="19" height="14" rx="1.5"/><path d="M3 6.5l9 6.8 9-6.8"/></g>')
    if slug == "replicka":
        return f'<g fill="none" stroke="{colr}" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 010 18z" fill="{colr}"/></g>'
    if slug.startswith("vigilante"):
        return (f'<g fill="none" stroke="{colr}" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9.5"/>'
                '<ellipse cx="12" cy="12" rx="4.2" ry="9.5"/><path d="M2.5 12h19M4 7.2h16M4 16.8h16"/></g>')
    return f'<path d="{ICONS[slug]}" fill="{colr}"/>' if slug in ICONS else ""


def social(name, i=0):
    slug = "".join(ch for ch in name.lower() if ch.isalnum() or ch == ".")
    label = name.upper()
    colr = (C["accent"], C["blue"])[i % 2]
    w = int(16 + 17 + 10 + measure(label, 11.5, "mono", 1.4) + 18)
    b = rect(.5, .5, w - 1, 37, "raised", "#3b3178") + rect(0, 37, w, 2, colr)
    b += f'<g transform="translate(16,10.5) scale({17 / 24})">{_glyph(slug, C["accent2"])}</g>'
    b += text(43, 24.5, label, 11.5, "ink", "mono", 600, spacing=1.4)
    return w, doc(w, 40, b, name)


# ---------------------------------------------------------------- about
def about(p):
    colw = 540
    keyword = {"small,": ("accent2", True), "weird": ("blue", True)}
    lines = wrap(p["lead"], colw, 50, "serif")
    b = ""
    y = 126
    for ln in lines:
        spans = ""
        for word in ln.split():
            if word.startswith("half-finished"):
                spans += f'<tspan fill="none" stroke="{C["ink"]}" stroke-width="1.4" stroke-linejoin="round">{word}</tspan> '
            elif word in keyword:
                colr, it = keyword[word]
                spans += f'<tspan fill="{C[colr]}" font-style="italic">{word}</tspan> '
            else:
                spans += f'<tspan fill="{C["ink"]}">{word}</tspan> '
        b += f'<text x="{PAD + 8}" y="{y}" font-family="{FONTS["serif"]}" font-size="50" letter-spacing="-.5">{spans.strip()}</text>'
        y += 58
    b += text(PAD + 8, 66, "ABOUT / NOMAD", 11, "accent", "mono", spacing=3) + line(PAD + 130, 62, PAD + 200, 62, "accent", 1, opacity=.6)
    y += 8
    for ln in wrap(p["bio"], colw, 16, "sans"):
        b += text(PAD + 8, y, ln, 16, "text", "sans")
        y += 26
    rows = [("working on", p["status"]["working_on"]), ("learning", p["status"]["learning"]),
            ("ask me about", p["status"]["ask_me_about"]), ("based in", p["status"]["based_in"].lower())]
    sy = y + 44
    h = sy + 96
    cw = (W - 2 * PAD) / 4
    b += line(PAD, sy - 24, W - PAD, sy - 24, "line")
    for i, (k, v) in enumerate(rows):
        x = PAD + i * cw + (0 if i == 0 else 16)
        if i:
            b += line(PAD + i * cw, sy - 10, PAD + i * cw, sy + 54, "soft")
        b += circle(x + 3, sy + 3, 2.6, (C["accent"], C["blue"])[i % 2]) + text(x + 14, sy + 7, k.upper(), 10.5, "muted", "mono", spacing=1.6)
        for j, ln in enumerate(wrap(v, cw - 40, 15.5, "serif")[:2]):
            b += text(x, sy + 34 + j * 20, ln, 15.5, "ink", "serif", italic=True)
    art = (f'<clipPath id="cl"><rect x="0" y="0" width="{W - 1}" height="{h - 1}"/></clipPath>'
           f'<g clip-path="url(#cl)">{orbit_system(700, 210, 1.2)}</g>')
    art += text(W - PAD, 66, "fig. 01 \u2014 orbit", 10, "dim", "mono", anchor="end", spacing=1.6)
    art += stars(random.Random(8), 40, W, 10, h - 120, twinkle=6, base=(.1, .45))
    desc = f'{p["lead"]} {p["bio"]} ' + "; ".join(f"{k}: {v}" for k, v in rows) + "."
    return panel(W, h, art + b, f"About {p['name']}", desc, STYLE + "<defs>" + defs_sun() + "</defs>"), desc


# ---------------------------------------------------------------- technologies
GROUP_COLORS = (C["accent"], C["blue"], C["accent2"], C["ink"])


def technologies(p):
    groups = p["skills"]
    cw = (W - 2 * PAD) / len(groups)
    h = 40 + 34 + 126 + 29 * 2 + 22 + 38 * max(len(g['items']) for g in groups) + 40
    b = stars(random.Random(2), 36, W, 8, h - 8, twinkle=5, base=(.08, .35))
    for gi, g in enumerate(groups):
        colr = GROUP_COLORS[gi % len(GROUP_COLORS)]
        x = PAD + gi * cw + 10
        y0 = 40 + (34 if gi % 2 else 0)
        b += text(x - 4, y0 + 78, f"{gi + 1:02d}", 86, "none", "serif", stroke=colr, sw=1.1, opacity=.5)
        for lnum, ln in enumerate(wrap(g["title"], cw - 28, 25, "serif")):
            b += text(x, y0 + 126 + lnum * 29, ln, 25, colr, "serif", italic=True)
        ty = y0 + 126 + len(wrap(g["title"], cw - 28, 25, "serif")) * 29
        b += line(x, ty - 12, x + cw - 40, ty - 12, colr, 1, opacity=.6)
        for ii, (name, slug) in enumerate(g["items"]):
            yy = ty + 22 + ii * 38
            if slug in ICONS:
                b += icon(ICONS[slug], x, yy - 15, 20, colr)
            else:
                b += circle(x + 10, yy - 5, 4, "none", colr, 1.6)
            b += text(x + 32, yy, name, 16, "ink", "mono")
        if gi:
            b += line(PAD + gi * cw - 6, 48, PAD + gi * cw - 6, h - 48, "soft")
    b += text(PAD + 2 * cw + 10, h - 50, "not a complete list", 11, "dim", "mono", spacing=1.2)
    desc = "Technologies by group: " + "; ".join(f"{g['title']}: " + ", ".join(i[0] for i in g["items"]) for g in groups) + "."
    return panel(W, h, b, "Technologies", desc, STYLE), desc


# ---------------------------------------------------------------- statistics
def stats(s):
    h = 360
    defs = ('<defs><linearGradient id="big" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/>'
            '<stop offset=".5" stop-color="#c9b0ff"/><stop offset="1" stop-color="#3fb8ff"/></linearGradient>'
            '<radialGradient id="g"><stop offset="0" stop-color="#9d6bff" stop-opacity=".35"/><stop offset="1" stop-color="#9d6bff" stop-opacity="0"/></radialGradient></defs>')
    commits = s.get("commits")
    b = '<ellipse cx="230" cy="190" rx="260" ry="170" fill="url(#g)"/>'
    b += text(PAD + 8, 58, "PUBLIC COMMITS", 11, "accent2", "mono", spacing=3)
    b += text(PAD, 238, "\u2014" if commits is None else f"{commits:,}", 190, "url(#big)" if commits is not None else "dim", "serif", italic=True, spacing=-4)
    b += text(PAD + 8, 282, "on public repositories, all time", 14, "muted", "serif", italic=True)
    b += line(470, 40, 470, h - 40, "line")
    cells = (("repositories", "repos", C["accent2"]), ("stars", "stars", C["blue"]),
             ("pull requests", "prs", C["ink"]), ("issues", "issues", C["accent"]))
    parts = [f"public commits: {'unavailable' if commits is None else commits}"]
    for i, (label, key, colr) in enumerate(cells):
        x, y = 510 + (i % 2) * 160, 120 + (i // 2) * 120
        v = s.get(key)
        b += text(x, y + 38, "\u2014" if v is None else f"{v:,}", 76, colr if v is not None else "dim", "serif")
        b += text(x + 2, y + 62, label.upper(), 10.5, "muted", "mono", spacing=1.8)
        parts.append(f"{label}: {'unavailable' if v is None else v}")
    alt = "Public GitHub statistics \u2014 " + ", ".join(parts) + "."
    return panel(W, h, b, "GitHub statistics", alt, defs), alt


def heatmap(calendar):
    h = 252
    end = max(date.fromisoformat(d) for d in calendar) if calendar else date.today()
    start = end - timedelta(days=364)
    start -= timedelta(days=(start.weekday() + 1) % 7)
    weeks = (end - start).days // 7 + 1
    pitch = 14
    x0 = (W - weeks * pitch) / 2 + pitch / 2
    y0 = 96
    window = {d: c for d, c in calendar.items() if start <= date.fromisoformat(d) <= end}
    peak = max(list(window.values()) + [1])
    total = sum(window.values())
    _, best = streaks(window)
    peak_day = max(window, key=window.get) if any(window.values()) else None
    b = text(PAD, 44, "CONTRIBUTIONS \u00b7 THE PAST YEAR AS A STAR MAP", 11, "accent2", "mono", spacing=2.4)
    b += text(W - PAD, 44, f"{total} contributions \u00b7 longest streak {best}d", 11.5, "muted", "mono", anchor="end")
    pos, active = {}, []
    months = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
    last_month, last_x = None, -99
    for wi in range(weeks):
        first = start + timedelta(days=7 * wi)
        x = x0 + wi * pitch
        if first.month != last_month and x - last_x >= 40:
            b += text(x - 6, 76, months[first.month - 1], 9.5, "dim", "mono")
            last_x = x
        last_month = first.month
        for di in range(7):
            d = first + timedelta(days=di)
            if d > end:
                break
            c = window.get(d.isoformat(), 0)
            lvl = 0 if c == 0 else min(4, max(1, -(-4 * c // peak)))
            pos[d] = (x, y0 + di * pitch, lvl, c)
            if c:
                active.append(d)
    links = ""
    for a, nxt in zip(active, active[1:]):
        if (nxt - a).days <= 2:
            links += line(pos[a][0], pos[a][1], pos[nxt][0], pos[nxt][1], "accent", .8, opacity=.45)
    dots = ""
    for d, (x, y, lvl, c) in pos.items():
        if lvl == 0:
            dots += circle(x, y, 1.3, HEAT[0])
        else:
            r = (2.6, 3.4, 4.2, 5)[lvl - 1]
            dots += circle(x, y, r + 5, HEAT[lvl], opacity=.18) + circle(x, y, r, HEAT[lvl])
    b += links + dots
    ly = y0 + 7 * pitch + 20
    if peak_day:
        px, py, _, pc = pos[date.fromisoformat(peak_day)]
        b += circle(px, py, 11, "none", "blue", 1) + text(px - 18, py + 3.5, f"peak \u00b7 {pc}", 10, "blue", "mono", anchor="end", spacing=1)
    lx = W - PAD
    b += text(lx, ly + 8, "bright", 10, "dim", "mono", anchor="end")
    for i, colr in enumerate(reversed(HEAT)):
        b += circle(lx - 48 - i * 16, ly + 5, (5, 4.2, 3.4, 2.6, 1.3)[i], colr)
    b += text(lx - 48 - 4 * 16 - 14, ly + 8, "quiet", 10, "dim", "mono", anchor="end")
    alt = f"Contribution star map for the past year: {total} contributions, longest streak {best} days."
    return panel(W, h, b, "Contribution activity", alt), alt


# ---------------------------------------------------------------- footer
def footer(p):
    h = 250
    defs = ('<defs><linearGradient id="ft" gradientUnits="userSpaceOnUse" x1="180" y1="0" x2="650" y2="0"><stop offset="0" stop-color="#ffffff"/>'
            '<stop offset=".5" stop-color="#c9b0ff"/><stop offset="1" stop-color="#3fb8ff"/></linearGradient></defs>')
    b = rect(0, 0, W, h, "bg") + stars(random.Random(4), 60, W, 4, h - 40, twinkle=8, base=(.1, .5))
    b += path("M30,214 C 220,120 520,260 800,90", "none", "accent", 1.4, .8, extra='stroke-dasharray="2 7"')
    b += circle(30, 214, 4, "accent") + circle(800, 90, 4, "blue") + circle(800, 90, 11, "none", "blue", 1, opacity=.5)
    b += path("M792,84 L800,90 L791,95", "none", "blue", 1.4)
    b += text(W / 2, 128, p["footer"], 68, "url(#ft)", "serif", anchor="middle", italic=True, spacing=-1)
    b += text(W / 2, 168, f"{p['github_username']}  \u00b7  field journal  \u00b7  vol. 01", 11, "muted", "mono", anchor="middle", spacing=2.4)
    return doc(W, h, b, p["footer"], "", defs)
