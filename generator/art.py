"""Shared art helpers: star fields, motion styles, shaded cube, orbital system."""
import math
import random

from .svg import circle, line, mixc, n, path, text
from .tokens import C

# Motion is optional: it plays where the viewer allows it and is off for reduced-motion.
STYLE = ('<style>@keyframes tw{0%,100%{opacity:.15}50%{opacity:1}}@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}'
         '.tw{animation:tw 5s ease-in-out infinite}.pulse{animation:pulse 2.4s ease-in-out infinite}'
         '@media (prefers-reduced-motion:reduce){.tw,.pulse{animation:none}}</style>')


def stars(rng, count, w, ymin, ymax, twinkle=12, base=(.15, .55)):
    out = ""
    for i in range(count):
        x, y, r = rng.uniform(6, w - 6), rng.uniform(ymin, ymax), rng.choice((.6, .8, 1.1, 1.4))
        colr = rng.choice(("#ffffff", "#ffffff", C["accent2"], C["blue"]))
        if i < twinkle:
            out += (f'<circle class="tw" style="animation-delay:{rng.uniform(0, 5):.1f}s" cx="{n(x)}" cy="{n(y)}" r="{r}" fill="{colr}"/>')
        else:
            out += circle(x, y, r, colr, opacity=round(rng.uniform(*base), 2))
    return out


def cube(cx, cy, s, ay=38, ax=-26, hot=0.0):
    """A solid cube lit from above-left, as a terminal renderer would shade it."""
    ay, ax = math.radians(ay), math.radians(ax)

    def proj(x, y, z):
        x1, z1 = x * math.cos(ay) + z * math.sin(ay), -x * math.sin(ay) + z * math.cos(ay)
        y1, z2 = y * math.cos(ax) - z1 * math.sin(ax), y * math.sin(ax) + z1 * math.cos(ax)
        return x1, y1, z2

    light = (-.45, -.8, .4)
    ln = math.sqrt(sum(v * v for v in light))
    faces = []
    for axis in range(3):
        for sign in (-1, 1):
            quad = []
            for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                pt = [0, 0, 0]
                pt[axis] = sign
                pt[(axis + 1) % 3], pt[(axis + 2) % 3] = u, v
                quad.append(proj(*pt))
            nrm = [0, 0, 0]
            nrm[axis] = sign
            nx, ny, nz = proj(*nrm)
            bright = max(0.0, (nx * light[0] + ny * light[1] + nz * light[2]) / ln)
            faces.append((sum(q[2] for q in quad) / 4, quad, bright))
    out = ""
    for depth, quad, b in sorted(faces, key=lambda f: f[0]):
        if depth < 0:       # back faces stay hidden behind the near ones
            continue
        fill = mixc("#1b1146", C["accent"], min(1, b * 1.15)) if b < .75 else mixc(C["accent"], C["blue"], (b - .75) * 3)
        pts = " ".join(f"{n(cx + q[0] * s)},{n(cy + q[1] * s)}" for q in quad)
        out += f'<polygon points="{pts}" fill="{fill}" stroke="{C["accent2"]}" stroke-opacity=".55" stroke-width="1" stroke-linejoin="round"/>'
    return out


def orbit_system(cx, cy, scale=1.0, seed=3):
    """Sun, tilted rings, planets and a dust spiral: used in the About artwork."""
    rng = random.Random(seed)
    b = (f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(150 * scale)}" fill="url(#sun-halo)"/>')
    # golden-angle dust spiral
    for i in range(170):
        a = i * 2.39996
        r = (6 + i * 0.95) * scale
        x, y = cx + r * math.cos(a), cy + r * math.sin(a) * .62
        k = i / 170
        b += circle(x, y, (.6 + 1.5 * (1 - k)) * scale, mixc(C["accent2"], C["blue"], k), opacity=round(.9 - .6 * k, 2))
    for i, (rx, ry, rot, colr, dash) in enumerate(((70, 26, -22, C["blue"], "2 5"), (112, 44, -22, C["accent"], None), (152, 62, -22, C["accent2"], "1 6"))):
        b += (f'<ellipse cx="{n(cx)}" cy="{n(cy)}" rx="{n(rx * scale)}" ry="{n(ry * scale)}" fill="none" stroke="{colr}" '
              f'stroke-opacity=".6" stroke-width="1"{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""} transform="rotate({rot} {n(cx)} {n(cy)})"/>')
    b += f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(30 * scale)}" fill="url(#sun)"/>'
    for rx, ry, a0, colr, r in ((112, 44, 40, C["blue"], 5), (152, 62, 200, C["accent2"], 3.4), (70, 26, 300, C["ink"], 2.6)):
        a = math.radians(a0)
        x, y = rx * scale * math.cos(a), ry * scale * math.sin(a)
        rot = math.radians(-22)
        px, py = cx + x * math.cos(rot) - y * math.sin(rot), cy + x * math.sin(rot) + y * math.cos(rot)
        b += circle(px, py, r * scale, colr)
    return b


def defs_sun():
    return ('<radialGradient id="sun-halo"><stop offset="0" stop-color="#9d6bff" stop-opacity=".45"/>'
            '<stop offset=".5" stop-color="#4b2fb0" stop-opacity=".16"/><stop offset="1" stop-color="#9d6bff" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="sun" cx=".35" cy=".35"><stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#c9b0ff"/>'
            '<stop offset="1" stop-color="#7a49f0"/></radialGradient>')
