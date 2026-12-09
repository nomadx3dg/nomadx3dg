"""Build README.md and assets/*.svg from config/profile.json plus GitHub data."""
import hashlib
import html
import json
import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from . import components as c
from . import hero, projects as pj
from .github import refresh

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
SOCIAL_ORDER = ("GitHub", "Replicka", "vigilante.web", "TikTok", "Email")
SECTIONS = ("About me", "Technologies", "Selected projects", "GitHub statistics")


def write_asset(name, svg):
    """Validate, then replace atomically, so a bug can never leave a corrupt graphic behind."""
    ET.fromstring(svg)
    ASSETS.mkdir(exist_ok=True)
    tmp = ASSETS / f".{name}.tmp"
    tmp.write_text(svg, encoding="utf-8")
    os.replace(tmp, ASSETS / name)


def img(name, alt, **attrs):
    v = hashlib.md5((ASSETS / name).read_bytes()).hexdigest()[:8]     # busts GitHub's image cache
    extra = "".join(f' {k}="{v_}"' for k, v_ in attrs.items())
    return f'<img src="assets/{name}?v={v}"{extra} alt="{html.escape(alt, quote=True)}" />'


def main():
    p = json.loads((ROOT / "config" / "profile.json").read_text())
    user = p["github_username"]
    snap = refresh(user)
    emitted = {}

    def add(name, svg):
        write_asset(name, svg)
        emitted[name] = None

    # --- graphics
    banner_svg = hero.banner(p)
    add("banner.svg", banner_svg)
    for i, title in enumerate(SECTIONS, 1):
        add(f"heading-{i}.svg", c.heading(i, title, len(SECTIONS)))
    socials = []
    for k, label in enumerate(SOCIAL_ORDER):
        if p["links"].get(label):
            _, svg = c.social(label, k)
            slug = "".join(ch for ch in label.lower() if ch.isalnum())
            add(f"social-{slug}.svg", svg)
            socials.append((label, slug, p["links"][label]))
    about_svg, about_alt = c.about(p)
    add("about.svg", about_svg)
    tech_svg, tech_alt = c.technologies(p)
    add("technologies.svg", tech_svg)
    projects = []
    for i, proj in enumerate(p["projects"], 1):
        meta = next((v for k, v in snap["repos"].items() if k.lower() == proj["repo"].lower()), {})
        svg, alt = pj.card(i, proj, meta)
        add(f"project-{i}.svg", svg)
        projects.append((i, proj["repo"], alt, proj.get("layout", "half")))
    stats_svg, stats_alt = c.stats(snap["stats"])
    add("stats.svg", stats_svg)
    heat_svg, heat_alt = c.heatmap(snap["calendar"])
    add("heatmap.svg", heat_svg)
    add("footer.svg", c.footer(p))

    for f in ASSETS.glob("*.svg"):                                    # drop graphics no longer produced
        if f.name not in emitted:
            f.unlink()

    # --- README
    L = ['<div align="center">', "",
         img("banner.svg", "Welcome to Nomad\u2019s GitHub. A monochrome night landscape of layered mountain ridges "
             "under a pale moon, with a lone traveller carrying a small violet lantern.", width="100%"), "",
         "&nbsp;".join(f'<a href="{html.escape(url, quote=True)}">{img(f"social-{slug}.svg", label, height="36")}</a>'
                       for label, slug, url in socials), "", "</div>", ""]
    L += [img("heading-1.svg", SECTIONS[0], width="100%"), "", img("about.svg", about_alt, width="100%"), "",
          img("heading-2.svg", SECTIONS[1], width="100%"), "", img("technologies.svg", tech_alt, width="100%"), "",
          img("heading-3.svg", SECTIONS[2], width="100%"), ""]
    rows, row, used = [], [], 0.0
    for item in projects:                              # pack projects into rows by layout width
        pct = pj.WIDTH_PCT[item[3]]
        if row and used + pct > 99.5:
            rows.append(row)
            row, used = [], 0.0
        row.append(item)
        used += pct
    if row:
        rows.append(row)
    for row in rows:
        cells = [f'<a href="https://github.com/{user}/{html.escape(repo, quote=True)}">'
                 f'{img(f"project-{i}.svg", alt, width=f"{pj.WIDTH_PCT[role]}%")}</a>' for i, repo, alt, role in row]
        L += [" ".join(cells), ""]
    L += [img("heading-4.svg", SECTIONS[3], width="100%"), "", img("stats.svg", stats_alt, width="100%"), "",
          img("heatmap.svg", heat_alt, width="100%"), "",
          img("footer.svg", p["footer"], width="100%"), "",
          '<div align="center">', "",
          "<sub>" + " \u00b7 ".join(f"<a href=\"{html.escape(u, quote=True)}\">{html.escape(l.lower())}</a>"
                                    for l, _, u in socials) + "</sub>", "", "</div>", ""]
    (ROOT / "README.md").write_text("\n".join(L), encoding="utf-8")
    ok = all(snap["stats"].get(k) is not None for k in ("repos", "stars", "commits", "prs", "issues"))
    print("built", len(emitted), "graphics |", "stats complete" if ok else "stats partly unavailable",
          "|", "calendar" if snap["calendar"] else "no calendar")


if __name__ == "__main__":
    sys.exit(main())
