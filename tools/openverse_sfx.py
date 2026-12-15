#!/usr/bin/env python3
"""Search and download CC-licensed / public-domain audio from the Openverse API (api.openverse.org).

  python3 tools/openverse_sfx.py search "door slam" [--commercial] [--license cc0,pdm,by] [-n 10]
  python3 tools/openverse_sfx.py get <id> --out projects/x/assets/audio/sfx/

`get` saves the file and a sidecar <name>.licence.json with title, creator, licence, licence URL,
source page and the attribution text. Append that to the project's credits.md.

Anonymous access works with a low rate limit. For heavier use, register an app at
https://api.openverse.org/v1/#tag/auth and export OPENVERSE_TOKEN (environment secret, never in git).
Default filter is commercial-use licences only (CC0, PDM, BY): ads are commercial.

Field notes (tested 2026-12-15, see memory/errors.md):
- Anonymous limit is tight: throttled (HTTP 429, ~7 h wait) after a handful of calls. Search few, well-worded
  queries; `get` reuses cached search results so it costs no API call.
- `--category sound_effect` returns 0 for Freesound items (their category is null). Leave it off.
- Files are served from the provider (mostly cdn.freesound.org), which must be on the network allow-list.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.openverse.org/v1"
CACHE = Path.home() / ".cache" / "video-agent" / "openverse.json"  # search results, so `get` needs no API call
UA = "video-agent/1.0 (+openverse client)"


def call(path: str, params: dict | None = None) -> dict:
    url = f"{API}{path}" + ("?" + urllib.parse.urlencode(params) if params else "")
    headers = {"User-Agent": UA}
    if os.environ.get("OPENVERSE_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['OPENVERSE_TOKEN']}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
        return json.load(r)


def search(q: str, licenses: str, n: int, category: str | None) -> None:
    params = {"q": q, "page_size": n, "license": licenses}
    if category:
        params["category"] = category
    d = call("/audio/", params)
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    cache.update({it["id"]: it for it in d.get("results", [])})
    CACHE.write_text(json.dumps(cache))
    print(f"{d.get('result_count', 0)} results for '{q}' (licences: {licenses})\n")
    for it in d.get("results", []):
        dur = (it.get("duration") or 0) / 1000
        print(f"{it['id']}  {dur:6.1f}s  {it.get('license', '?'):<5} {it.get('filetype') or '?':<5} "
              f"{(it.get('title') or '')[:60]}  — {it.get('creator') or '?'}  [{it.get('source')}]")


def get(item_id: str, out: Path) -> None:
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    it = cache.get(item_id) or call(f"/audio/{item_id}/")
    out.mkdir(parents=True, exist_ok=True)
    ext = it.get("filetype") or Path(urllib.parse.urlparse(it["url"]).path).suffix.lstrip(".") or "mp3"
    name = re.sub(r"[^a-z0-9]+", "-", (it.get("title") or item_id).lower()).strip("-")[:50] or item_id
    dest = out / f"{name}.{ext}"
    req = urllib.request.Request(it["url"], headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r, open(dest, "wb") as f:
        f.write(r.read())
    meta = {k: it.get(k) for k in ("id", "title", "creator", "creator_url", "license", "license_version",
                                     "license_url", "foreign_landing_url", "source", "provider",
                                     "attribution", "url", "duration")}
    (out / f"{name}.licence.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    print(f"saved {dest}\nlicence: {it.get('license')} {it.get('license_version') or ''}\n"
          f"attribution: {it.get('attribution')}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("query")
    s.add_argument("--license", default="cc0,pdm,by", help="comma list (default cc0,pdm,by)")
    s.add_argument("--category", help="sound_effect, music, podcast, audiobook, news, pronunciation")
    s.add_argument("-n", type=int, default=10)
    g = sub.add_parser("get")
    g.add_argument("id")
    g.add_argument("--out", type=Path, default=Path("."))
    a = ap.parse_args()
    try:
        search(a.query, a.license, a.n, a.category) if a.cmd == "search" else get(a.id, a.out)
    except urllib.error.HTTPError as e:
        sys.exit(f"Openverse HTTP {e.code}: {e.read()[:300]!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
