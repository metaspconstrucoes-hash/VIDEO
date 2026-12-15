#!/usr/bin/env python3
"""Snapshot the FREE parts of motionvideo.xyz into prompts/motionvideo/.

What it takes (all from the public, agent-facing API listed in https://motionvideo.xyz/llms.txt):
  - /api/catalog/   every gallery video with the creator's own prompt (free), model, stack, colours
  - /api/moves/     public fields of every Move (name, family, summary, good-for). NO prompts.

What it never takes: Move prompts and Template prompts. Those are MotionVideo Pro, and the
terms forbid redistributing them in bulk. Do not invent a Move's prompt either: describe the move
from its public fields, or use the MCP (https://mcp.motionvideo.xyz/mcp) with the user's own plan.

Credit the creator and link the source video whenever a gallery prompt is reused.

Usage: python3 tools/fetch_motionvideo.py
"""
from __future__ import annotations

import collections
import datetime as dt
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "prompts" / "motionvideo"
BASE = "https://motionvideo.xyz"
UA = {"User-Agent": "video-agent/1.0 (personal prompt library)"}


def get(path: str):
    with urllib.request.urlopen(urllib.request.Request(BASE + path, headers=UA), timeout=120) as r:
        return json.load(r)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    cat = get("/api/catalog/")
    keep = ("slug", "title", "date", "contentTags", "promptShared", "handle", "creatorName", "prompt",
            "skill", "skillUrl", "skillInstall", "description", "model", "effort", "stack", "iterations", "colors", "width", "height", "tweetUrl",
            "video", "poster")
    videos = [{k: v[k] for k in keep if k in v} for v in cat["videos"]]
    (OUT / "catalog.json").write_text(json.dumps(
        {"source": BASE + "/api/catalog/", "fetched": dt.date.today().isoformat(),
         "importedAt": cat.get("importedAt"), "videos": videos}, ensure_ascii=False, indent=1))

    moves = get("/api/moves/")
    (OUT / "moves-public.json").write_text(json.dumps(moves, ensure_ascii=False, indent=1))

    # Human/agent-readable index, grouped by content tag.
    by_tag: dict[str, list] = collections.defaultdict(list)
    for v in videos:
        for t in v.get("contentTags") or ["untagged"]:
            by_tag[t].append(v)
    lines = [
        "# MotionVideo gallery prompts (free tier snapshot)", "",
        f"Fetched {dt.date.today().isoformat()} from {BASE}/api/catalog/ by tools/fetch_motionvideo.py. "
        f"{len(videos)} videos. Each prompt belongs to its creator: credit @handle and link the video when you reuse it.",
        "Move and Template prompts are MotionVideo Pro and are deliberately NOT here.", "",
    ]
    for tag in sorted(by_tag, key=lambda t: -len(by_tag[t])):
        lines += [f"## {tag} ({len(by_tag[tag])})", ""]
        for v in sorted(by_tag[tag], key=lambda x: x.get("date", ""), reverse=True):
            p = (v.get("prompt") or "").strip()
            if not p:
                continue
            meta = " · ".join(str(x) for x in (v.get("model"), v.get("effort"),
                              ", ".join(v.get("stack") or []) if isinstance(v.get("stack"), list) else v.get("stack"),
                              f"{v.get('width')}x{v.get('height')}") if x)
            lines += [f"### {v.get('title')} — @{v.get('handle')}", f"<sub>{meta} · {v.get('tweetUrl') or ''} · slug `{v['slug']}`</sub>", "",
                      "```text", p, "```", ""]
    (OUT / "GALLERY.md").write_text("\n".join(lines))

    mv = moves.get("moves", moves) if isinstance(moves, dict) else moves
    ml = ["# MotionVideo Moves — public vocabulary", "",
          "Named motion-design techniques (public fields only). Use the NAMES and explanations as shared vocabulary in briefs. "
          "The copy-ready prompts are Pro: never invent them.", ""]
    fam: dict[str, list] = collections.defaultdict(list)
    for m in mv if isinstance(mv, list) else []:
        fam[str(m.get("family") or m.get("familySlug") or "other")].append(m)
    for f in sorted(fam):
        ml += [f"## {f}", ""]
        for m in fam[f]:
            good = ", ".join(m.get("goodFor") or m.get("good_for") or [])
            aka = ", ".join(m.get("aka") or [])
            ml += [f"### {m.get('name')}", f"<sub>slug `{m.get('slug')}`" + (f" · aka {aka}" if aka else "") + "</sub>", "",
                   f"**{m.get('summary') or ''}**", ""]
            if m.get("body"):
                ml += [m["body"].strip(), ""]
            if good:
                ml += [f"_Good for: {good}_", ""]
    (OUT / "MOVES.md").write_text("\n".join(ml))
    print(f"{len(videos)} videos, {sum(len(x) for x in fam.values())} moves -> {OUT}")


if __name__ == "__main__":
    main()
