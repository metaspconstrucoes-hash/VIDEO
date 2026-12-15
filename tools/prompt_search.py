#!/usr/bin/env python3
"""Search every prompt library in prompts/ at once.

  python3 tools/prompt_search.py "launch video" [--category motion] [--tech gsap] [-n 10] [--full]
  python3 tools/prompt_search.py --stats

Sources: prompts/awesome-opus5-5/videos.json (703) and prompts/motionvideo/catalog.json (1,061).
Ranking: all query words must appear (title + prompt + tags); complete, most detailed prompts first.
Always credit the creator (@handle + link) when a prompt is reused.
"""
from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load() -> list[dict]:
    rows = []
    a = ROOT / "prompts" / "awesome-opus5-5" / "videos.json"
    if a.exists():
        for v in json.loads(a.read_text()):
            rows.append({"src": "awesome-opus5", "title": v.get("slug"), "handle": v.get("author"),
                         "category": v.get("category") or "", "tech": " ".join(v.get("tech_tags") or []),
                         "prompt": v.get("prompt") or "", "partial": v.get("prompt_partial"),
                         "url": v.get("post_url"), "watch": v.get("skillry_url")})
    m = ROOT / "prompts" / "motionvideo" / "catalog.json"
    if m.exists():
        for v in json.loads(m.read_text())["videos"]:
            stack = v.get("stack")
            rows.append({"src": "motionvideo", "title": v.get("title"), "handle": v.get("handle"),
                         "category": " ".join(v.get("contentTags") or []),
                         "tech": " ".join(stack) if isinstance(stack, list) else (stack or ""),
                         "prompt": v.get("prompt") or "", "partial": not v.get("promptShared", True),
                         "url": v.get("tweetUrl"), "watch": f"https://motionvideo.xyz/videos/{v.get('slug')}",
                         "model": v.get("model")})
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="?", default="")
    ap.add_argument("--category")
    ap.add_argument("--tech")
    ap.add_argument("-n", type=int, default=10)
    ap.add_argument("--full", action="store_true", help="print whole prompts")
    ap.add_argument("--stats", action="store_true")
    a = ap.parse_args()
    rows = load()
    if a.stats:
        print(f"{len(rows)} prompts")
        for k in ("src", "category"):
            c = collections.Counter(w for r in rows for w in r[k].split())
            print(k, c.most_common(20))
        return
    words = a.query.lower().split()
    hits = []
    for r in rows:
        if not r["prompt"]:
            continue
        hay = " ".join([r["title"] or "", r["prompt"], r["category"], r["tech"]]).lower()
        if all(w in hay for w in words) and (not a.category or a.category in r["category"].lower()) \
                and (not a.tech or a.tech.lower() in r["tech"].lower()):
            hits.append(r)
    hits.sort(key=lambda r: (bool(r["partial"]), -len(r["prompt"])))
    print(f"{len(hits)} match(es)\n")
    for r in hits[: a.n]:
        p = r["prompt"] if a.full else (r["prompt"][:400] + ("…" if len(r["prompt"]) > 400 else ""))
        print(f"── {r['title']} · @{r['handle']} · {r['src']} · {r['category']} · {r['tech']}")
        print(f"   {r['url']}  watch: {r['watch']}")
        print("   " + p.replace("\n", "\n   ") + "\n")


if __name__ == "__main__":
    main()
