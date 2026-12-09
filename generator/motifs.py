"""Project thumbnails: one restrained drawing per project, plus a generic fallback.

Each motif draws inside a (w x h) plate at the origin and returns SVG markup.
"""
import math
import random

from .svg import circle, line, mixc, n, path, rect, text
from .tokens import C


def _cube(cx, cy, s, ay=38, ax=-26):
    ay, ax = math.radians(ay), math.radians(ax)

    def proj(x, y, z):
        x1, z1 = x * math.cos(ay) + z * math.sin(ay), -x * math.sin(ay) + z * math.cos(ay)
        y1, z2 = y * math.cos(ax) - z1 * math.sin(ax), y * math.sin(ax) + z1 * math.cos(ax)
        return x1, y1, z2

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
            bright = max(0.0, (-.45 * nx - .8 * ny + .4 * nz) / 1.0)
            faces.append((sum(q[2] for q in quad) / 4, quad, bright))
    out = ""
    for depth, quad, b in sorted(faces, key=lambda f: f[0]):
        if depth < 0:
            continue
        fill = mixc("#1c1a2a", C["accent"], min(1, b) * .8)
        pts = " ".join(f"{n(cx + q[0] * s)},{n(cy + q[1] * s)}" for q in quad)
        out += f'<polygon points="{pts}" fill="{fill}" stroke="{C["ink"]}" stroke-opacity=".35" stroke-linejoin="round"/>'
    return out


def cubicle(w, h):
    s = min(w, h) * .26
    out = f'<ellipse cx="{n(w / 2)}" cy="{n(h / 2 + s * 1.45)}" rx="{n(s * 1.3)}" ry="{n(s * .3)}" fill="#000" opacity=".35"/>'
    for k in range(1, 4):
        out += line(10, h - 14 - k * 9, w - 10, h - 14 - k * 9, "soft", 1)
    return out + _cube(w / 2, h / 2 - 2, s) + text(10, 16, "x y z", 9, "dim", "mono", spacing=1.5)


def echostar(w, h):
    sq = min(w / 9.2, h / 5.6)
    ox, oy = w / 2, h / 2 - sq * 2.7
    out = ""
    for r in range(8):
        for c in range(8):
            x, y = (c - r) * sq * .5, (c + r) * sq * .25
            pts = [(0, 0), (sq / 2, sq / 4), (0, sq / 2), (-sq / 2, sq / 4)]
            d = "M" + " L".join(f"{n(ox + x + a)},{n(oy + y + b)}" for a, b in pts) + "Z"
            out += f'<path d="{d}" fill="{mixc("#18181f", C["accent"], .38) if (r + c) % 2 else "#0f0f14"}" stroke="{C["line"]}" stroke-width=".6"/>'

    def at(c, r):
        return ox + (c - r) * sq * .5, oy + (c + r) * sq * .25 + sq / 4
    route = [(1, 6), (2, 4), (4, 5), (5, 3), (7, 4)]
    d = "M" + " L".join(f"{n(at(c, r)[0])},{n(at(c, r)[1])}" for c, r in route)
    out += path(d, "none", "ink", 1.2, .8)
    for k, (c, r) in enumerate(route):
        x, y = at(c, r)
        out += circle(x, y, 2.4 if k < len(route) - 1 else 4, "ink" if k < len(route) - 1 else "accent")
    return out + text(10, 16, "a\u2013h", 9, "dim", "mono", spacing=1.5)


def unprompted(w, h):
    rng = random.Random(9)
    out, x0, y0, cw, rh = "", 14, h / 2 - 22, 25, 21
    for r in range(3):
        for c in range(5):
            x, y = x0 + c * cw, y0 + r * rh
            if r == 0:
                out += text(x, y, ("4e", "6f", "6d", "61", "64")[c], 13, "ink", "mono", 600)
            else:
                out += text(x, y, f"{rng.randrange(256):02x}", 13, "muted", "mono", opacity=round(.5 - r * .2, 2))
    out += text(x0 + 5 * cw, y0, "??", 13, "accent", "mono", 700)
    out += line(x0, y0 + 9, w - 16, y0 + 9, "soft") + text(16, 16, "bytes in \u2192 next byte out", 9, "dim", "mono", spacing=1)
    return out + text(16, h - 12, "N o m a d", 9, "dim", "mono", spacing=2)


def replicka(w, h):
    out = ""
    for k in range(1, 5):
        out += line(0, k * h / 5, w, k * h / 5, "soft") + line(k * w / 5, 0, k * w / 5, h, "soft")
    r, gap = 9, w / 5.6
    y, x = h / 2, w / 2 - gap * 2
    out += circle(x, y, r, "none", "muted", 1.4)
    out += path(f"M{n(x + gap - r)},{n(y - r)}L{n(x + gap + r)},{n(y + r)}M{n(x + gap + r)},{n(y - r)}L{n(x + gap - r)},{n(y + r)}", "none", "muted", 1.4)
    out += rect(x + 2 * gap - r, y - r, 2 * r, 2 * r, "none", "muted", 1.4)
    out += path(f"M{n(x + 3 * gap)},{n(y - r)}L{n(x + 3 * gap + r)},{n(y + r)}L{n(x + 3 * gap - r)},{n(y + r)}Z", "none", "muted", 1.4)
    out += circle(x + 4 * gap, y, r, "none", "accent", 1.4) + circle(x + 4 * gap, y, 2.6, "accent")
    return out + text(10, 16, "grid / marks", 9, "dim", "mono", spacing=1.2)


def vigilante(w, h):
    x, y = 22, h / 2 - 14
    out = text(x, y, "build", 22, "ink", "serif") + text(x + 18, y + 26, "something", 22, "ink", "serif")
    out += text(x + 4, y + 52, "different.", 22, "accent", "serif", italic=True)
    return out + line(x + 4, y + 60, x + 100, y + 60, "accent", 1, opacity=.6)


def generic(w, h):
    return circle(w / 2, h / 2, 26, "none", "muted", 1, "2 4") + circle(w / 2, h / 2, 3, "accent")


MOTIFS = {"cubicle": cubicle, "echostar": echostar, "unprompted-ai": unprompted,
          "replicka": replicka, "vigilante.web": vigilante}


def motif(repo, w, h):
    return MOTIFS.get(repo.lower(), generic)(w, h)
