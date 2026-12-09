"""Small SVG helpers. Components compose these and return complete SVG documents."""
from xml.sax.saxutils import escape

from .tokens import ADV, C, FONTS


def n(v):
    """Compact number formatting, so regenerated files stay byte-stable and small."""
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


def col(c):
    return C.get(c, c)


def measure(s, size, font="sans", spacing=0.0):
    return len(s) * (size * ADV[font] + spacing)


def wrap(s, width, size, font="sans"):
    lines, cur = [], ""
    for word in s.split():
        trial = f"{cur} {word}".strip()
        if cur and measure(trial, size, font) > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


def mixc(a, b, k):
    """Blend hex colour a toward b."""
    pa = [int(a.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    pb = [int(b.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{round(x + (y - x) * k):02x}" for x, y in zip(pa, pb))


def text(x, y, s, size=14, fill="ink", font="sans", weight=400, anchor="start",
         italic=False, spacing=0, opacity=None):
    a = (f'x="{n(x)}" y="{n(y)}" font-family="{FONTS[font]}" font-size="{n(size)}" fill="{col(fill)}"')
    if weight != 400:
        a += f' font-weight="{weight}"'
    if anchor != "start":
        a += f' text-anchor="{anchor}"'
    if italic:
        a += ' font-style="italic"'
    if spacing:
        a += f' letter-spacing="{n(spacing)}"'
    if opacity is not None:
        a += f' opacity="{opacity}"'
    return f"<text {a}>{escape(str(s))}</text>"


def rect(x, y, w, h, fill="none", stroke=None, sw=1, rx=0, opacity=None):
    a = f'x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" fill="{col(fill)}"'
    if stroke:
        a += f' stroke="{col(stroke)}" stroke-width="{n(sw)}"'
    if rx:
        a += f' rx="{n(rx)}"'
    if opacity is not None:
        a += f' opacity="{opacity}"'
    return f"<rect {a}/>"


def line(x1, y1, x2, y2, stroke="line", sw=1, dash=None, opacity=None):
    a = f'x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" stroke="{col(stroke)}" stroke-width="{n(sw)}"'
    if dash:
        a += f' stroke-dasharray="{dash}"'
    if opacity is not None:
        a += f' opacity="{opacity}"'
    return f"<line {a}/>"


def circle(cx, cy, r, fill="none", stroke=None, sw=1, dash=None, opacity=None):
    a = f'cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}" fill="{col(fill)}"'
    if stroke:
        a += f' stroke="{col(stroke)}" stroke-width="{n(sw)}"'
    if dash:
        a += f' stroke-dasharray="{dash}"'
    if opacity is not None:
        a += f' opacity="{opacity}"'
    return f"<circle {a}/>"


def path(d, fill="none", stroke=None, sw=1, opacity=None, extra=""):
    a = f'd="{d}" fill="{col(fill)}"'
    if stroke:
        a += f' stroke="{col(stroke)}" stroke-width="{n(sw)}" stroke-linecap="round" stroke-linejoin="round"'
    if opacity is not None:
        a += f' opacity="{opacity}"'
    return f"<path {a} {extra}/>".replace(" />", "/>")


def icon(d, x, y, size, fill="ink"):
    """A 24x24 icon path scaled to `size`."""
    return f'<path transform="translate({n(x)},{n(y)}) scale({n(size / 24)})" d="{d}" fill="{col(fill)}"/>'


def doc(w, h, body, title, desc="", defs=""):
    ids = 't d' if desc else 't'
    d = f'<desc id="d">{escape(desc)}</desc>' if desc else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-labelledby="{ids}"><title id="t">{escape(title)}</title>{d}{defs}{body}</svg>')


DOTS = ('<pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".7" fill="#ffffff" opacity=".07"/></pattern>')


def panel(w, h, body, title, desc="", defs=""):
    """Bordered panel with a very faint dot texture."""
    frame = rect(0.5, 0.5, w - 1, h - 1, "panel", "line") + f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="url(#dots)"/>'
    return doc(w, h, frame + body, title, desc, f"<defs>{DOTS}</defs>" + defs)
