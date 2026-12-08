"""Small drawn motifs for project entries, one per project, plus a generic fallback.

Each motif draws inside a (w x h) plate at the origin and returns SVG markup.
"""
import math

from .svg import circle, line, path, rect, text, n


def cubicle(w, h):
    """A wireframe cube, as a terminal renderer would draw it."""
    cx, cy, s = w / 2, h / 2 + 2, 30
    ay, ax = math.radians(35), math.radians(-24)
    pts = []
    for x in (-1, 1):
        for y in (-1, 1):
            for z in (-1, 1):
                x1, z1 = x * math.cos(ay) + z * math.sin(ay), -x * math.sin(ay) + z * math.cos(ay)
                y1, z2 = y * math.cos(ax) - z1 * math.sin(ax), y * math.sin(ax) + z1 * math.cos(ax)
                pts.append(((x, y, z), cx + x1 * s, cy + y1 * s, z2))
    out = ""
    for i, a in enumerate(pts):
        for b in pts[i + 1:]:
            if sum(p != q for p, q in zip(a[0], b[0])) == 1:
                back = (a[3] + b[3]) / 2 < 0
                out += line(a[1], a[2], b[1], b[2], "dim" if back else "muted", 1,
                            "3 3" if back else None)
    return out + "".join(circle(p[1], p[2], 1.8, "ink" if p[3] >= 0 else "dim") for p in pts)


def echostar(w, h):
    """A strip of board with a knight's route marked on it."""
    cols, rows, sq = 8, 5, 18
    x0, y0 = (w - cols * sq) / 2, (h - rows * sq) / 2
    out = ""
    for r in range(rows):
        for c in range(cols):
            if (r + c) % 2 == 0:
                out += rect(x0 + c * sq, y0 + r * sq, sq, sq, "soft")
    out += rect(x0, y0, cols * sq, rows * sq, "none", "line")
    route = [(1, 3), (2, 1), (4, 2), (5, 0)]
    d = "M" + " L".join(f"{n(x0 + (c + .5) * sq)},{n(y0 + (r + .5) * sq)}" for c, r in route)
    out += path(d, "none", "muted", 1)
    for i, (c, r) in enumerate(route):
        out += circle(x0 + (c + .5) * sq, y0 + (r + .5) * sq, 2.6, "accent" if i == len(route) - 1 else "ink")
    return out


def unprompted(w, h):
    """Bytes in, next byte out: the hex of 'Nomad' and a question for the next one."""
    out, y = "", h / 2 - 12
    for i, b in enumerate(("4e", "6f", "6d", "61", "64")):
        out += text(w / 2 - 66 + i * 28, y, b, 13, "muted", "mono")
    out += line(w / 2 - 66, y + 12, w / 2 + 66, y + 12, "soft")
    out += text(w / 2 - 66, y + 36, "next", 11, "dim", "mono", spacing=1)
    out += text(w / 2 + 66 - 14, y + 36, "??", 13, "accent", "mono", 600, "end")
    return out


def replicka(w, h):
    """The five marks from the portfolio's ticker: circle, cross, square, triangle, target."""
    y, gap, r = h / 2, 28, 8
    x = w / 2 - gap * 2
    out = circle(x, y, r, "none", "muted")
    out += path(f"M{n(x + gap - r)},{n(y - r)}L{n(x + gap + r)},{n(y + r)}M{n(x + gap + r)},{n(y - r)}L{n(x + gap - r)},{n(y + r)}", "none", "muted")
    out += rect(x + 2 * gap - r, y - r, 2 * r, 2 * r, "none", "muted")
    out += path(f"M{n(x + 3 * gap)},{n(y - r)}L{n(x + 3 * gap + r)},{n(y + r)}L{n(x + 3 * gap - r)},{n(y + r)}Z", "none", "muted")
    out += circle(x + 4 * gap, y, r, "none", "muted") + circle(x + 4 * gap, y, 2, "accent")
    return out


def vigilante(w, h):
    """The site's own motto, set the way the site sets it."""
    x, y = w / 2 - 44, h / 2 - 16
    return (text(x, y, "build", 20, "ink", "serif") + text(x, y + 24, "something", 20, "ink", "serif")
            + text(x, y + 48, "different.", 20, "muted", "serif", italic=True))


def generic(w, h):
    return circle(w / 2, h / 2, 26, "none", "muted", 1, "2 4") + circle(w / 2, h / 2, 3, "accent")


MOTIFS = {"cubicle": cubicle, "echostar": echostar, "unprompted-ai": unprompted,
          "replicka": replicka, "vigilante.web": vigilante}


def motif(repo, w, h):
    return MOTIFS.get(repo.lower(), generic)(w, h)
