#!/usr/bin/env python3
"""Create a production folder: projects/<slug>/ with brief, script, shot list, credits, log.

  python3 tools/new_project.py metasp-launch-15s [--brand metasp] [--title "Launch ad"]
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIRS = ["assets/footage", "assets/images", "assets/audio/vo", "assets/audio/music", "assets/audio/sfx",
        "assets/fonts", "build", "out", "qc", "captions", "refs"]
FILES = {"brief.md": "brief.md", "script.md": "script.md", "shotlist.md": "shotlist.md",
         "credits.md": "credits.md"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--brand", default="")
    ap.add_argument("--title", default="")
    a = ap.parse_args()
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", a.slug):
        sys.exit("slug: lowercase letters, digits and hyphens only")
    p = ROOT / "projects" / a.slug
    if p.exists():
        sys.exit(f"{p} already exists: read its log.md and continue there")
    for d in DIRS:
        (p / d).mkdir(parents=True, exist_ok=True)
        (p / d / ".gitkeep").touch()
    today = dt.date.today().isoformat()
    for dst, tpl in FILES.items():
        text = (ROOT / "templates" / tpl).read_text()
        text = text.replace("{{SLUG}}", a.slug).replace("{{DATE}}", today).replace("{{BRAND}}", a.brand)
        text = text.replace("{{TITLE}}", a.title or a.slug)
        (p / dst).write_text(text)
    (p / "log.md").write_text(
        f"# {a.title or a.slug} — production log\n\n"
        f"Brand: {a.brand or '—'} · created {today}\n\n"
        "State of the job, newest first. Every session: read this first, append before you stop.\n\n"
        "| Date | Stage | What happened / decided | Next |\n| --- | --- | --- | --- |\n"
        f"| {today} | brief | Project created | Fill brief.md, get Gate A |\n")
    if a.brand and not (ROOT / "memory" / "brands" / f"{a.brand}.md").exists():
        shutil.copy(ROOT / "templates" / "brand-kit.md", ROOT / "memory" / "brands" / f"{a.brand}.md")
        print(f"created memory/brands/{a.brand}.md from the template: fill it from real brand sources")
    print(f"created {p.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
