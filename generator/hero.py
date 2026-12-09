"""The hero banner: a surreal night world with the title set into the scene."""
import math
import random

from .art import STYLE, stars
from .svg import circle, line, n, path, rect, text
from .tokens import C, FONTS, W

H = 430


def _ridge(rng, base, amp, big=130, small=30):
    coarse = [rng.uniform(-1, 1) for _ in range(W // big + 3)]
    fine = [rng.uniform(-1, 1) for _ in range(W // small + 3)]

    def mix(arr, step, x):
        i = x / step
        a, t = int(i), i - int(i)
        t = (1 - math.cos(t * math.pi)) / 2
        return arr[a] * (1 - t) + arr[a + 1] * t

    return lambda x: base + amp * (0.8 * mix(coarse, big, x) + 0.2 * mix(fine, small, x))


def banner(p):
    rng = random.Random(11)
    defs = (
        STYLE + '<defs>'
        '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#04030b"/>'
        '<stop offset=".42" stop-color="#150a38"/><stop offset=".72" stop-color="#4a2096"/><stop offset="1" stop-color="#1c0f3e"/></linearGradient>'
        '<radialGradient id="halo"><stop offset="0" stop-color="#8f6bff" stop-opacity=".55"/><stop offset=".45" stop-color="#3fb8ff" stop-opacity=".14"/>'
        '<stop offset="1" stop-color="#8f6bff" stop-opacity="0"/></radialGradient>'
        '<radialGradient id="moon" cx=".38" cy=".35"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#e3d6ff"/><stop offset="1" stop-color="#a58bff"/></radialGradient>'
        '<linearGradient id="beam" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#3fb8ff" stop-opacity=".55"/><stop offset="1" stop-color="#3fb8ff" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="fog" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a49f0" stop-opacity="0"/>'
        '<stop offset=".5" stop-color="#7a49f0" stop-opacity=".35"/><stop offset="1" stop-color="#7a49f0" stop-opacity="0"/></linearGradient>'
        '<linearGradient id="title" gradientUnits="userSpaceOnUse" x1="40" y1="0" x2="400" y2="0"><stop offset="0" stop-color="#ffffff"/>'
        '<stop offset=".55" stop-color="#d8c7ff"/><stop offset="1" stop-color="#8f6bff"/></linearGradient>'
        '<radialGradient id="lamp"><stop offset="0" stop-color="#bfe9ff"/><stop offset="1" stop-color="#3fb8ff" stop-opacity="0"/></radialGradient>'
        '<filter id="blur" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>'
        '<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2"/></filter>'
        '<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="5" stitchTiles="stitch"/>'
        '<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .09 0"/></filter>'
        '</defs>')
    b = f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    b += stars(rng, 120, W, 8, 250, twinkle=16)

    # constellation, top-left, with quiet chart annotations
    pts = [(86, 70), (140, 104), (206, 84), (262, 126), (330, 96), (378, 58)]
    b += path("M" + " L".join(f"{x},{y}" for x, y in pts), "none", "accent2", 1, .45, extra='stroke-dasharray="2 4"')
    for i, (x, y) in enumerate(pts):
        b += circle(x, y, 2.2, "#ffffff") + circle(x, y, 6, "none", C["accent2"], .8, opacity=.35)
    b += circle(262, 126, 13, "none", C["blue"], 1) + line(262, 106, 262, 146, "blue", 1, opacity=.5) + line(242, 126, 282, 126, "blue", 1, opacity=.5)
    b += text(284, 146, "\u03b1 22h 14m  \u03b4 +19.4\u00b0", 9.5, "blue", "mono", spacing=.8)
    b += text(40, 42, "FIELD CHART N\u00b001", 10, "accent2", "mono", spacing=2.4)

    # moon, halo and orbits
    mx, my = 650, 128
    b += circle(mx, my, 210, "url(#halo)")
    for rx, ry, colr, dur, r in ((150, 38, C["blue"], 26, 4.4), (210, 60, C["accent2"], 44, 3.2)):
        d = f"M{-rx},0a{rx},{ry} 0 1,0 {2 * rx},0a{rx},{ry} 0 1,0 {-2 * rx},0"
        b += (f'<g transform="translate({mx},{my}) rotate(-16)"><path d="{d}" fill="none" stroke="{colr}" stroke-opacity=".6" stroke-width="1" stroke-dasharray="3 6"/>'
              f'<circle r="{r}" fill="{colr}"><animateMotion dur="{dur}s" repeatCount="indefinite" path="{d}"/></circle></g>')
    b += circle(mx, my, 50, "url(#moon)")
    for cx_, cy_, r in ((636, 112, 8), (664, 140, 11), (650, 104, 4)):
        b += circle(cx_, cy_, r, "#8f6bff", opacity=.22)
    b += text(mx, my + 92, "I \u00b7 II", 9, "dim", "mono", anchor="middle", spacing=2)

    # strange structure: a tall ring with a beam, and a few drifting shards
    gx, gy = 318, 160
    b += f'<rect x="{gx - 1}" y="{gy - 160}" width="2" height="160" fill="url(#beam)"/>'
    b += f'<ellipse cx="{gx}" cy="{gy}" rx="30" ry="76" fill="none" stroke="{C["blue"]}" stroke-width="5" opacity=".5" filter="url(#blur)"/>'
    b += f'<ellipse cx="{gx}" cy="{gy}" rx="30" ry="76" fill="none" stroke="#bfe9ff" stroke-width="1.6"/>'
    b += f'<ellipse cx="{gx}" cy="{gy}" rx="19" ry="52" fill="none" stroke="{C["blue"]}" stroke-width="1" opacity=".6"/>'
    for sx, sy, sz in ((296, 70, 7), (346, 40, 5), (330, 104, 4)):
        b += f'<path d="M{sx},{sy - sz}L{sx + sz * .7},{sy}L{sx},{sy + sz}L{sx - sz * .7},{sy}Z" fill="none" stroke="{C["accent2"]}" stroke-width="1"/>'

    # ridges; the title sits between the middle and the near ridges
    layers = [(246, 34, "#2c1668", "#9d6bff"), (264, 34, "#1f1050", "#7a49f0"), (288, 26, "#150b38", "#5b3fd0"),
              (338, 16, "#0c0721", "#3a2a98"), (376, 12, "#05040b", "#2a2260")]
    for i, (base, amp, fill, rim) in enumerate(layers):
        y_at = _ridge(rng, base, amp)
        ys = [(x, round(y_at(x))) for x in range(0, W + 9, 8)]
        pts_s = " ".join(f"L{x},{y}" for x, y in ys)
        b += f'<path d="M0,{H} {pts_s} L{W},{H} Z" fill="{fill}"/>'
        b += f'<path d="M{ys[0][0]},{ys[0][1]} ' + " ".join(f"L{x},{y}" for x, y in ys[1:]) + f'" fill="none" stroke="{rim}" stroke-opacity=".55" stroke-width="1"/>'
        if i == 1:
            b += f'<rect y="{base + 4}" width="{W}" height="60" fill="url(#fog)"/>'
        if i == 2:
            tx, ty = 772, round(y_at(772))
            b += (f'<circle class="pulse" cx="{tx + 8}" cy="{ty - 22}" r="14" fill="url(#lamp)"/>'
                  f'<g transform="translate({tx},{ty})" fill="#04030a" stroke="#04030a"><circle cy="-18" r="2.5" stroke="none"/>'
                  '<path d="M-3.6 0L-2.5-14h5L3.6 0z" stroke="none"/><path d="M8-23V1" stroke-width="1.2"/></g>'
                  f'<circle cx="{tx + 8}" cy="{ty - 22}" r="2.2" fill="#e8f7ff"/>')
        if i == 2:
            # title: set into the scene, in front of the middle ridges, behind the near ones
            b += text(44, 226, "WELCOME TO", 12, "accent2", "mono", spacing=6) + line(190, 222, 268, 222, "accent2", 1, opacity=.6)
            ts = f'font-family="{FONTS["serif"]}" font-size="88" x="42" y="304" textLength="690" lengthAdjust="spacingAndGlyphs"'
            b += (f'<text {ts} fill="#8f6bff" opacity=".55" filter="url(#blur)" font-style="italic">Nomad\u2019s<tspan dx="22" font-style="normal">GitHub</tspan></text>'
                  f'<text {ts}><tspan fill="url(#title)" font-style="italic">Nomad\u2019s</tspan>'
                  f'<tspan dx="22" fill="none" stroke="#f6f3ff" stroke-width="1.5" stroke-linejoin="round">GitHub</tspan></text>')

    # chart ruler along the bottom edge and corner marks
    for x in range(0, W + 1, 20):
        b += line(x, H, x, H - (10 if x % 100 == 0 else 5), "accent2", 1, opacity=.5)
        if x % 100 == 0 and 0 < x < W:
            b += text(x + 3, H - 12, f"{x:03d}", 8.5, "accent2", "mono", opacity=.6)
    b += text(W - 40, 42, "VOL. 01", 10, "accent2", "mono", anchor="end", spacing=2.4)
    b += text(40, H - 34, "</>", 15, "accent2", "mono") + text(W - 40, H - 34, p["github_username"], 11, "accent2", "mono", anchor="end", spacing=1.6)
    b += f'<rect width="{W}" height="{H}" filter="url(#grain)"/>' + rect(.5, .5, W - 1, H - 1, "none", "line")
    from .svg import doc
    return doc(W, H, b, "Welcome to Nomad\u2019s GitHub",
               "A surreal violet night: a pale moon with two orbiting planets, a constellation chart, a tall glowing ring with a beam of "
               "blue light, layered ridges, and a lone traveller with a lantern. The title is set into the landscape.", defs)
