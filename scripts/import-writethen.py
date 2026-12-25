#!/usr/bin/env python3
"""Read what the site takes from WriteThen itself, at build time.

    scripts/import-writethen.py <writethen checkout> [site root]

- docs/features.md, the one table of what each platform can do, becomes data/features.json.
  The totals are counted here as docs/count-features does, never written down by hand.
- The pictures named in PICTURES come from the guide in each language of the site (GUIDES) into static/app/LANGUAGE,
  with their size and the description that guide gives them in data/pictures.json.
- mac/icon.svg becomes static/favicon.svg.
"""

import html
import json
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path

STATUSES = ("yes", "part", "no", "-")
PICTURES = ("window", "classic", "tabs", "table", "note")
GUIDES = {"en": "docs/guide", "nl": "docs/guide/nl"}
REPO = "https://github.com/Oele/writethen"


def features(text, commit):
    platforms, sections, current = None, [], None
    before = ""
    for n, line in enumerate(text.splitlines(), 1):
        first, before = not before.startswith("|"), line
        if line.startswith("## "):
            current = {"title": line[3:].strip(), "rows": []}
            sections.append(current)
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().removeprefix("|").removesuffix("|").split("|")]
        if first:
            if cells[0] != "Feature" or cells[-1] != "Note" or platforms not in (None, cells[1:-1]):
                sys.exit(f"docs/features.md:{n}: not the head of a feature table")
            platforms = cells[1:-1]
            continue
        if all(c and not c.strip("-:") for c in cells):
            continue
        if current is None or len(cells) != len(platforms) + 2 or not cells[0]:
            sys.exit(f"docs/features.md:{n}: a row that does not fit the table")
        if any(s not in STATUSES for s in cells[1:-1]):
            sys.exit(f"docs/features.md:{n}: a status that is not one of {', '.join(STATUSES)}")
        # Links in a note are relative to docs/ in the repository.
        def link(m):
            path = (Path("docs") / m.group(1)).as_posix()
            while re.search(r"[^/]+/\.\./", path):
                path = re.sub(r"[^/]+/\.\./", "", path, count=1)
            return f"]({REPO}/blob/{commit}/{path})"
        note = re.sub(r"\]\((?!https?:)([^)#]+)(?:#[^)]*)?\)", link, cells[-1])
        current["rows"].append({"feature": cells[0], "status": cells[1:-1], "note": note})
    sections = [s for s in sections if s["rows"]]
    if not sections:
        sys.exit("docs/features.md: no feature table found")
    return platforms, sections


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    site = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parent.parent
    git = ["git", "-C", str(src), "log", "-1"]
    commit = subprocess.check_output(git + ["--format=%H"], text=True).strip()
    date = subprocess.check_output(git + ["--format=%cs"], text=True).strip()

    platforms, sections = features((src / "docs/features.md").read_text(encoding="utf-8"), commit)
    totals = []
    for i, platform in enumerate(platforms):
        found = [r["status"][i] for s in sections for r in s["rows"]]
        yes, part, no = (found.count(s) for s in ("yes", "part", "no"))
        applies = yes + part + no
        # Rounded down, so that 100% means that nothing is missing.
        totals.append({"platform": platform, "yes": yes, "part": part, "no": no, "applies": applies,
                       "percent": (200 * yes + 100 * part) // (2 * applies)})
    data = {"platforms": platforms, "totals": totals, "sections": sections, "commit": commit[:7], "commit_date": date,
            "source_url": f"{REPO}/blob/{commit}/docs/features.md"}
    (site / "data").mkdir(exist_ok=True)
    (site / "data/features.json").write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")

    pictures = {}
    for language, folder in GUIDES.items():
        guide = "\n".join(p.read_text(encoding="utf-8") for p in sorted((src / folder).glob("*.html")))
        app = site / "static/app" / language
        app.mkdir(parents=True, exist_ok=True)
        pictures[language] = {}
        for name in PICTURES:
            file = src / folder / f"pictures/{name}.png"
            head = file.read_bytes()[:24]
            if head[:8] != b"\x89PNG\r\n\x1a\n":
                sys.exit(f"{file}: not a PNG file")
            alt = re.search(rf'<img src="pictures/{name}\.png"[^>]*\balt="([^"]+)"', guide)
            if not alt:
                sys.exit(f"{folder}: no description of {name}.png")
            width, height = struct.unpack(">II", head[16:24])
            pictures[language][name] = {"width": width // 2, "height": height // 2, "alt": html.unescape(alt.group(1))}
            shutil.copyfile(file, app / file.name)
    (site / "data/pictures.json").write_text(json.dumps(pictures, indent=1, ensure_ascii=False), encoding="utf-8")
    shutil.copyfile(src / "mac/icon.svg", site / "static/favicon.svg")
    print(f"WriteThen {commit[:7]}: {sum(len(s['rows']) for s in sections)} features; "
          + ", ".join(f"{t['platform']} {t['percent']}%" for t in totals) + f"; {len(PICTURES)} pictures in {', '.join(pictures)}")


if __name__ == "__main__":
    main()
