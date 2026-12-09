"""Reusable SVG components. Each returns SVG markup (and alt text where the README needs it)."""
import json
import math
import random
from datetime import date, timedelta
from pathlib import Path

from .github import streaks
from .motifs import motif
from .svg import circle, doc, icon, line, measure, n, panel, path, rect, text, wrap
from .tokens import C, FONTS, HEAT, PAD, W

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
    h = 320
    rng = random.Random(77)
    layers = [(196, 30, "#2a2836", "#6f66a8"), (212, 32, "#222030", "#5a5290"), (232, 28, "#1a1824", "#463f78"),
              (254, 22, "#121119", "#383266"), (274, 16, "#0c0b11", "#2c2752"), (296, 10, "#060609", "#211d3e")]
    defs = (
        '<defs>'
        '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050508"/>'
        '<stop offset=".55" stop-color="#14131c"/><stop offset=".78" stop-color="#2a2150"/><stop offset="1" stop-color="#17142a"/></linearGradient>'
        '<radialGradient id="halo"><stop offset="0" stop-color="#cfc6ff" stop-opacity=".22"/><stop offset="1" stop-color="#cfc6ff" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="fog" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f5fd0" stop-opacity="0"/>'
        '<stop offset=".5" stop-color="#6f5fd0" stop-opacity=".22"/><stop offset="1" stop-color="#6f5fd0" stop-opacity="0"/></linearGradient>'
        '<radialGradient id="lamp"><stop offset="0" stop-color="#cfc6ff"/><stop offset="1" stop-color="#a99aff" stop-opacity="0"/></radialGradient>'
        '<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" '
        'numOctaves="2" seed="3" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .09 0"/></filter>'
        '</defs>')
    b = f'<rect width="{W}" height="{h}" fill="url(#sky)"/>'
    b += "".join(circle(rng.uniform(8, W - 8), rng.uniform(8, 170), rng.choice((.6, .8, 1.1)), "#ffffff",
                        opacity=round(rng.uniform(.12, .5), 2)) for _ in range(85))
    mx, my = 752, 66
    b += circle(mx, my, 70, "url(#halo)") + circle(mx, my, 15, "#ece8ff", opacity=.95) + circle(mx + 5, my - 2, 12, "#14131c", opacity=.12)
    b += circle(mx, my, 27, "none", "accent", .8, "2 4", .55)
    figure_x = 168
    for i, (base, amp, fill, rim) in enumerate(layers):
        y_at = _ridge(rng, base, amp)
        ys = [(x, round(y_at(x))) for x in range(0, W + 9, 8)]
        b += f'<path d="M0,{h} ' + " ".join(f"L{x},{y}" for x, y in ys) + f' L{W},{h} Z" fill="{fill}"/>'
        b += f'<path d="M0,{ys[0][1]} ' + " ".join(f"L{x},{y}" for x, y in ys[1:]) + f'" fill="none" stroke="{rim}" stroke-opacity=".5" stroke-width="1"/>'
        if i == 0:   # distant lights on the far ridge
            for lx in (96, 232, 410, 548, 603, 790):
                b += circle(lx, round(y_at(lx)) + 3, 1.1, "#ece8ff", opacity=.85)
        if i == 1:
            b += f'<rect y="{base + 4}" width="{W}" height="54" fill="url(#fog)"/>'
        if i == 3:
            gy = round(y_at(figure_x))
            b += (f'<circle cx="{figure_x + 7}" cy="{gy - 21}" r="12" fill="url(#lamp)" opacity=".55"/>'
                  f'<g transform="translate({figure_x},{gy})" fill="#040406" stroke="#040406"><circle cx="0" cy="-17" r="2.4" stroke="none"/>'
                  '<path d="M-3.4 0L-2.4-13h4.8L3.4 0z" stroke="none"/><path d="M7-21V1" stroke-width="1.1"/><path d="M-2 -11L5-12" stroke-width="1.1"/></g>'
                  f'<circle cx="{figure_x + 7}" cy="{gy - 21}" r="2.1" fill="{C["accent"]}"/>')
    b += (f'<text x="{W / 2}" y="132" font-family="{FONTS["serif"]}" font-size="50" fill="{C["ink"]}" text-anchor="middle" '
          f'letter-spacing=".5">Welcome to <tspan font-style="italic" fill="{C["accent"]}">Nomad\u2019s</tspan> GitHub</text>')
    b += text(W / 2, 166, p["tagline"], 13, "muted", "mono", anchor="middle", spacing=3) + line(W / 2 - 22, 184, W / 2 + 22, 184, "accent", 1, opacity=.7)
    b += text(PAD, 44, "</>", 15, "accent", "mono")
    b += text(PAD, h - 16, "field journal / vol. 01", 10.5, "dim", "mono", spacing=1.2)
    b += text(W - PAD, h - 16, p["github_username"], 10.5, "dim", "mono", anchor="end", spacing=1.2)
    for x in range(PAD + 150, W - PAD - 150, 25):
        b += line(x, h - 14, x, h - (18 if (x - PAD) % 100 == 50 else 16), "dim", 1, opacity=.5)
    for x, y, dx, dy in ((14, 14, 1, 1), (W - 14, 14, -1, 1), (14, h - 14, 1, -1), (W - 14, h - 14, -1, -1)):
        b += path(f"M{x + 10 * dx},{y}H{x}V{y + 10 * dy}", "none", "muted", 1, .4)
    b += f'<rect width="{W}" height="{h}" filter="url(#grain)"/>' + rect(.5, .5, W - 1, h - 1, "none", "line")
    return doc(W, h, b, "Welcome to Nomad\u2019s GitHub",
               "A night landscape in layered ridgelines under a pale moon, with a violet horizon glow, a few distant lights, "
               "faint stars, and a lone traveller carrying a small violet lantern.", defs)


# ---------------------------------------------------------------- headings
NOTES = ("who", "toolbox", "work", "numbers")


def heading(idx, title):
    h, cy = 52, 26
    tw = measure(title, 24, "serif") + 8
    note = NOTES[idx - 1] if idx <= len(NOTES) else ""
    b = text(2, cy + 4, f"\u2116 {idx:02d}", 11.5, "accent", "mono", spacing=1.2)
    b += line(52, cy, W / 2 - tw / 2 - 22, cy) + line(W / 2 + tw / 2 + 22, cy, W - 52 - len(note) * 7, cy)
    b += rect(W / 2 - tw / 2 - 26, cy - 3, 6, 6, "accent") + rect(W / 2 + tw / 2 + 20, cy - 3, 6, 6, "none", "muted")
    b += text(W / 2, cy + 8, title, 24, "ink", "serif", anchor="middle")
    b += text(W - 2, cy + 4, f"/ {note}", 11, "dim", "mono", anchor="end", spacing=1.2)
    return doc(W, h, rect(0, 0, W, h, "bg") + b, title)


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


def social(name, i=0):
    slug = "".join(ch for ch in name.lower() if ch.isalnum() or ch == ".")
    label = name.upper()
    w = int(14 + 16 + 9 + measure(label, 11.5, "mono", 1.2) + 16)
    b = rect(.5, .5, w - 1, 35, "raised", "line") + rect(1, 33, 14, 2, "accent")
    b += f'<g transform="translate(14,10) scale({16 / 24})">{_glyph(slug)}</g>'
    b += text(39, 22.5, label, 11.5, "ink", "mono", spacing=1.2)
    return w, doc(w, 37, b, name)


# ---------------------------------------------------------------- about
def _plate(w, h):
    """A wayfinding chart: rings, compass ticks, a faint star field and a marked route."""
    rng = random.Random(5)
    cx, cy = w / 2, h / 2 - 8
    r = min(w, h) / 2 - 36
    b = "".join(circle(rng.uniform(10, w - 10), rng.uniform(10, h - 28), .8, "#fff", opacity=round(rng.uniform(.1, .35), 2)) for _ in range(18))
    b += circle(cx, cy, r, "none", "line") + circle(cx, cy, r * .66, "none", "line", 1, "2 5") + circle(cx, cy, r * .33, "none", "line")
    b += path(f"M{n(cx - r)},{n(cy)}A{n(r)},{n(r)} 0 0 1 {n(cx)},{n(cy - r)}", "none", "deep", 1.6)
    b += line(cx - r - 10, cy, cx + r + 10, cy, "line") + line(cx, cy - r - 10, cx, cy + r + 10, "line")
    for deg in range(0, 360, 15):
        a = math.radians(deg)
        t = 7 if deg % 90 == 0 else 4
        b += line(cx + r * math.cos(a), cy + r * math.sin(a), cx + (r + t) * math.cos(a), cy + (r + t) * math.sin(a), "dim")
    for label, dx, dy in (("N", 0, -r - 16), ("E", r + 17, 4), ("S", 0, r + 24), ("W", -r - 17, 4)):
        b += text(cx + dx, cy + dy, label, 9, "dim", "mono", anchor="middle")
    pts = []
    for k in range(6):
        a, d = rng.uniform(0, 2 * math.pi), rng.uniform(.25, .9) * r
        pts.append((cx + d * math.cos(a), cy + d * math.sin(a)))
    pts.sort(key=lambda q: math.atan2(q[1] - cy, q[0] - cx))
    b += path("M" + " L".join(f"{n(x)},{n(y)}" for x, y in pts), "none", "dim", 1, extra='stroke-dasharray="3 4"')
    b += "".join(circle(x, y, 2.4, "ink") for x, y in pts[:-1])
    b += circle(*pts[-1], 5, "none", "accent") + circle(*pts[-1], 2, "accent")
    b += text(w / 2, h - 14, "fig. 01 \u2014 wayfinding", 10, "dim", "mono", anchor="middle", spacing=1)
    return b


def about(p):
    colw = 500
    lead = wrap(p["lead"], colw, 30, "serif")
    bio = wrap(p["bio"], colw, 16, "sans")
    rows = [("working on", p["status"]["working_on"]), ("learning", p["status"]["learning"]),
            ("ask me about", p["status"]["ask_me_about"]), ("based in", p["status"]["based_in"].lower())]
    y, b = 66, ""
    for ln in lead:
        spans = ""
        for word in ln.split():
            fill = f' fill="{C["accent"]}" font-style="italic"' if word == "weird" else ""
            spans += f"<tspan{fill}>{word}</tspan> "
        b += f'<text x="{PAD}" y="{y}" font-family="{FONTS["serif"]}" font-size="30" fill="{C["ink"]}" letter-spacing="-.2">{spans.strip()}</text>'
        y += 38
    b += rect(PAD, 24, 28, 2, "accent")
    y += 6
    for ln in bio:
        b += text(PAD, y, ln, 16, "muted", "sans")
        y += 26
    y += 18
    for k, v in rows:
        b += line(PAD, y - 17, PAD + colw, y - 17, "soft")
        b += rect(PAD, y - 7, 4, 4, "deep") + text(PAD + 14, y, k.upper(), 11, "dim", "mono", spacing=1.2) + text(PAD + 160, y, v, 14, "ink", "mono")
        y += 32
    h = y - 8
    pw = 214
    px = W - PAD - pw
    b += rect(px + .5, PAD + .5, pw - 1, h - 2 * PAD - 1, "raised", "line")
    b += f'<g transform="translate({px},{PAD})">{_plate(pw, h - 2 * PAD)}</g>'
    desc = f'{p["lead"]} {p["bio"]} ' + "; ".join(f"{k}: {v}" for k, v in rows) + "."
    return panel(W, h, b, f"About {p['name']}", desc), desc


# ---------------------------------------------------------------- technologies
def _badge(name, slug, x, y, hi=False):
    iw = 14 + 7 if slug in ICONS else 0
    w = 16 + iw + measure(name, 12, "mono") + 16
    b = rect(x + .5, y + .5, w - 1, 27, "raised", "line", rx=14)
    if iw:
        b += icon(ICONS[slug], x + 14, y + 7, 14, "accent" if hi else "muted")
    b += text(x + 14 + iw, y + 18.5, name, 12, "ink", "mono")
    return b, w


def technologies(p):
    groups = p["skills"]
    left, y, b = 232, 26, ""
    for gi, g in enumerate(groups):
        if gi:
            b += line(PAD, y - 12, W - PAD, y - 12, "soft")
        b += rect(PAD, y + 9, 5, 5, "accent" if gi % 2 == 0 else "deep")
        b += text(PAD + 16, y + 18.5, g["title"].upper(), 11, "muted", "mono", spacing=1.2)
        b += text(PAD + 16, y + 34, f"{len(g['items']):02d} entries", 9.5, "dim", "mono", spacing=1)
        x = left
        for name, slug in g["items"]:
            piece, w = _badge(name, slug, x, y, hi=gi % 2 == 0)
            if x + w > W - PAD and x > left:
                x, y = left, y + 36
                piece, w = _badge(name, slug, x, y, hi=gi % 2 == 0)
            b += piece
            x += w + 8
        y += 36 + 14
    h = y - 14 + 26 - 10
    names = "; ".join(f"{g['title']}: " + ", ".join(i[0] for i in g["items"]) for g in groups)
    return panel(W, h, b, "Technologies", names), names


# ---------------------------------------------------------------- projects
def project(i, p, meta):
    feat = i == 1
    h = 224 if feat else 196
    pw, ph = (236, h - 48) if feat else (176, h - 48)
    px = W - PAD - pw
    tx = 112
    b = ""
    if feat:
        b += rect(0, 0, 4, h, "accent") + text(PAD, 74, f"{i:02d}", 46, "accent", "serif")
    else:
        b += text(PAD, 70, f"{i:02d}", 40, "dim", "serif")
    b += text(tx, 40, p["kicker"].upper(), 11, "accent" if feat else "muted", "mono", spacing=1.2)
    b += text(tx, 76 if feat else 72, p["repo"], 34 if feat else 28, "ink", "serif")
    b += text(px - 24, 40, "\u2197", 15, "accent", "mono", anchor="end")
    top = 108 if feat else 100
    for k, ln in enumerate(wrap(p["description"], px - tx - 32, 15.5 if feat else 15, "sans")[:3]):
        b += text(tx, top + k * 22, ln, 15.5 if feat else 15, "muted", "sans")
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
    tint = (("#1a1730", "#121218"), ("#16161d", "#121218"), ("#171526", "#121218"), ("#18181f", "#121218"), ("#1a1830", "#121218"))[(i - 1) % 5]
    gd = f'<linearGradient id="pt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{tint[0]}"/><stop offset="1" stop-color="{tint[1]}"/></linearGradient>'
    b += f'<rect x="{px + .5}" y="24.5" width="{pw - 1}" height="{ph - 1}" fill="url(#pt)" stroke="{C["line"]}"/>'
    b += f'<g transform="translate({px},24)">{motif(p["repo"], pw, ph)}</g>'
    alt = f'{p["repo"]} \u2014 {p["kicker"]}. {p["description"]}'
    if bits:
        alt += " (" + ", ".join(bits) + ")"
    return panel(W, h, b, p["repo"], alt, f"<defs>{gd}</defs>"), alt


# ---------------------------------------------------------------- statistics
def stats(s):
    h = 134
    cells = (("repositories", "repos"), ("stars", "stars"), ("public commits", "commits"),
             ("pull requests", "prs"), ("issues", "issues"))
    cw = W / len(cells)
    b, parts = "", []
    for i, (label, key) in enumerate(cells):
        x = i * cw
        v = s.get(key)
        hi = key == "commits" and v is not None
        if i:
            b += line(x, 24, x, h - 24, "soft")
        b += rect(x + 26, 30, 16, 2, "accent" if hi else "line")
        b += text(x + 26, 80, "\u2014" if v is None else f"{v:,}", 50, "accent" if hi else ("dim" if v is None else "ink"), "serif")
        b += text(x + 26, 106, label.upper(), 10.5, "muted", "mono", spacing=1.2)
        parts.append(f"{label}: {'unavailable' if v is None else v}")
    alt = "Public GitHub statistics \u2014 " + ", ".join(parts) + "."
    return panel(W, h, b, "GitHub statistics", alt), alt


def heatmap(calendar):
    h = 228
    end = max(date.fromisoformat(d) for d in calendar) if calendar else date.today()
    start = end - timedelta(days=364)
    start -= timedelta(days=(start.weekday() + 1) % 7)
    weeks = (end - start).days // 7 + 1
    pitch, cell = 14, 11
    x0 = (W - weeks * pitch + (pitch - cell)) / 2 + 6
    y0 = 78
    window = {d: c for d, c in calendar.items() if start <= date.fromisoformat(d) <= end}
    peak = max(list(window.values()) + [1])
    total = sum(window.values())
    _, best = streaks(window)
    b = text(PAD, 40, "CONTRIBUTIONS", 11, "muted", "mono", spacing=1.4) + rect(PAD, 48, 16, 1.5, "accent")
    b += text(W - PAD, 40, f"{total} in the past year  \u00b7  longest streak {best}d", 11.5, "muted", "mono", anchor="end")
    for di, lab in ((1, "M"), (3, "W"), (5, "F")):
        b += text(PAD + 2, y0 + di * pitch + 9, lab, 9, "dim", "mono")
    months = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
    last_month, last_x = None, -99
    peak_pos = None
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
            b += f'<rect x="{n(x)}" y="{y0 + di * pitch}" width="{cell}" height="{cell}" rx="2" fill="{HEAT[lvl]}"><title>{d.isoformat()}: {c}</title></rect>'
            if c == peak and peak_pos is None and c > 0:
                peak_pos = (x, y0 + di * pitch, c)
    if peak_pos:
        px, py, pc = peak_pos
        b += line(px - 12, py + 5, px - 34, py + 5, "accent", 1, opacity=.7) + text(px - 38, py + 8, f"peak {pc}", 9.5, "accent", "mono", anchor="end")
    ly = y0 + 7 * pitch + 14
    lx = W - PAD
    b += text(lx, ly + 9, "more", 10, "dim", "mono", anchor="end")
    for i, colr in enumerate(reversed(HEAT)):
        b += rect(lx - 40 - i * 15, ly, cell, cell, colr, rx=2)
    b += text(lx - 40 - 4 * 15 - 8, ly + 9, "less", 10, "dim", "mono", anchor="end")
    alt = f"Contribution heatmap for the past year: {total} contributions, longest streak {best} days."
    return panel(W, h, b, "Contribution activity", alt), alt


# ---------------------------------------------------------------- footer
def footer(p):
    h = 112
    b = rect(0, 0, W, h, "bg") + line(0, 22, W / 2 - 14, 22, "line") + line(W / 2 + 14, 22, W, 22, "line")
    b += path(f"M{W / 2},15L{W / 2 + 7},22L{W / 2},29L{W / 2 - 7},22Z", "none", "accent", 1.2)
    b += text(W / 2, 72, p["footer"], 28, "ink", "serif", anchor="middle", italic=True)
    b += text(W / 2, 96, f"{p['github_username']}  \u00b7  end of entry", 10.5, "dim", "mono", anchor="middle", spacing=1.4)
    return doc(W, h, b, p["footer"])
