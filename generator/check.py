"""Validate the generated profile: python -m generator.check (exits non-zero on any problem)."""
import compileall
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []


def fail(msg):
    errors.append(msg)
    print("FAIL", msg)


def check_svgs():
    files = sorted((ROOT / "assets").glob("*.svg"))
    if not files:
        fail("no SVGs in assets/")
    for f in files:
        try:
            root = ET.fromstring(f.read_text(encoding="utf-8"))
        except ET.ParseError as e:
            fail(f"{f.name}: not valid XML ({e})")
            continue
        tags = {el.tag.split("}")[-1] for el in root.iter()}
        if root.tag.split("}")[-1] != "svg" or not root.get("viewBox"):
            fail(f"{f.name}: missing <svg viewBox>")
        if "title" not in tags:
            fail(f"{f.name}: no <title> (accessibility)")
        if tags & {"script", "foreignObject", "image"}:
            fail(f"{f.name}: contains script/foreignObject/image")
        raw = f.read_text(encoding="utf-8")
        if re.search(r"(?:href|url\()\s*=?\s*[\"']?https?:", raw):
            fail(f"{f.name}: references an external resource")
    print(f"svg: {len(files)} files checked")


def check_readme():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    srcs = re.findall(r'src="([^"]+)"', text)
    for s in srcs:
        path, _, query = s.partition("?")
        f = ROOT / path
        if not f.is_file():
            fail(f"README image missing: {path}")
            continue
        want = hashlib.md5(f.read_bytes()).hexdigest()[:8]
        if query != f"v={want}":
            fail(f"README image {path} has a stale cache hash (run the generator)")
    for m in re.finditer(r'<img [^>]*>', text):
        if 'alt="' not in m.group(0):
            fail("README <img> without alt text")
    links = re.findall(r'href="([^"]+)"', text)
    cfg = json.loads((ROOT / "config" / "profile.json").read_text())
    allowed = set(cfg["links"].values()) | {f"https://github.com/{cfg['github_username']}/{p['repo']}" for p in cfg["projects"]}
    for l in links:
        if l not in allowed:
            fail(f"README link not in config: {l}")
    on_disk = {p.name for p in (ROOT / "assets").glob("*.svg")}
    used = {Path(s.partition("?")[0]).name for s in srcs}
    if on_disk - used:
        fail(f"unreferenced assets: {sorted(on_disk - used)}")
    print(f"readme: {len(srcs)} images, {len(links)} links checked")


def check_obsolete():
    pattern = re.compile(r"pixel[ -]?wall|paint(?:\.py|\.yml|-btn)|canvas(?:\.py|\.json)|paint:", re.I)
    hits = 0
    for f in ROOT.rglob("*"):
        if (not f.is_file() or ".git" in f.parts or "__pycache__" in f.parts or f.name == "check.py"):
            continue
        try:
            body = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for m in pattern.finditer(body):
            hits += 1
            fail(f"obsolete reference in {f.relative_to(ROOT)}: {m.group(0)}")
    print(f"obsolete references: {hits}")


def check_python():
    if not compileall.compile_dir(str(ROOT / "generator"), quiet=1):
        fail("python compile errors")
    print("python: compiled")


if __name__ == "__main__":
    check_python()
    check_svgs()
    check_readme()
    check_obsolete()
    sys.exit(1 if errors else 0)
