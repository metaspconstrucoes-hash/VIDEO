#!/usr/bin/env python3
"""Pull every upstream source in vendor/manifest.json and copy its skills into .claude/skills/.

Usage:
  python3 tools/vendor_sync.py                 # sync everything
  python3 tools/vendor_sync.py --only earshot  # sync one source (by id)
  python3 tools/vendor_sync.py --src-dir DIR   # reuse existing clones in DIR (named owner_repo)
  python3 tools/vendor_sync.py --check         # report upstream commit vs vendored commit, change nothing

Each copied skill gets a SOURCE.md (repo, commit, licence, date) and the upstream LICENSE.
vendor/lock.json records the commit of every source, so an update is a reviewable diff.
Never edit a vendored skill in place: write overrides in memory/ or in a skill of our own
(.claude/skills/video-*). A re-sync overwrites vendored folders.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "vendor" / "manifest.json"
LOCK = ROOT / "vendor" / "lock.json"
SKILLS = ROOT / ".claude" / "skills"
IGNORE = shutil.ignore_patterns(".git", "node_modules", "__pycache__", ".DS_Store", "*.pyc")


def run(cmd: list[str], cwd: Path | None = None) -> str:
    return subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def clone(repo: str, dest: Path, sparse: list[str] | None) -> None:
    url = f"https://github.com/{repo}"
    if sparse:
        run(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--sparse", url, str(dest)])
        run(["git", "sparse-checkout", "set", *sparse], cwd=dest)
    else:
        run(["git", "clone", "-q", "--depth", "1", "--filter=blob:limit=20m", url, str(dest)])


def find_license(src_root: Path) -> Path | None:
    for name in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING"):
        p = src_root / name
        if p.is_file():
            return p
    return None


def copy_skill(src_root: Path, entry: dict, meta: dict, commit: str) -> str:
    src = (src_root / entry["src"]).resolve()
    dest = SKILLS / entry["dest"]
    if dest.exists():
        shutil.rmtree(dest)
    if entry.get("only"):
        dest.mkdir(parents=True)
        for item in entry["only"]:
            s = src / item
            if s.is_dir():
                shutil.copytree(s, dest / item, ignore=IGNORE)
            elif s.is_file():
                shutil.copy2(s, dest / item)
    else:
        shutil.copytree(src, dest, ignore=IGNORE)
    lic = find_license(src_root)
    if lic and not any((dest / n).exists() for n in ("LICENSE", "LICENSE.md", "LICENSE.txt")):
        shutil.copy2(lic, dest / ("UPSTREAM_" + lic.name))
    (dest / "SOURCE.md").write_text(
        f"# Source\n\n"
        f"- Upstream: https://github.com/{meta['repo']}/tree/{commit}/{entry['src'].strip('./')}\n"
        f"- Commit: `{commit}`\n"
        f"- Licence: {meta['license']}\n"
        f"- Reached from: {meta.get('link', '')}\n"
        f"- Vendored: {dt.date.today().isoformat()} by tools/vendor_sync.py\n\n"
        f"Vendored copy. Do not edit here: a re-sync overwrites it. Put corrections in "
        f"memory/lessons.md or in a video-* skill of our own.\n"
    )
    return entry["dest"]


def copy_extra(src_root: Path, entry: dict) -> str:
    src = src_root / entry["src"]
    dest = ROOT / entry["dest"]
    if dest.exists():
        shutil.rmtree(dest) if dest.is_dir() else dest.unlink()
    dest.parent.mkdir(parents=True, exist_ok=True)
    if src.is_dir():
        shutil.copytree(src, dest, ignore=IGNORE)
    else:
        shutil.copy2(src, dest)
    return entry["dest"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", action="append", help="source id(s) to sync")
    ap.add_argument("--src-dir", type=Path, help="directory with existing clones named owner_repo")
    ap.add_argument("--check", action="store_true", help="compare upstream HEAD with lock.json, change nothing")
    args = ap.parse_args()

    manifest = json.loads(MANIFEST.read_text())
    lock = json.loads(LOCK.read_text()) if LOCK.exists() else {}
    SKILLS.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="vendor-") as tmp:
        for meta in manifest["repos"]:
            if args.only and meta["id"] not in args.only:
                continue
            if args.check:
                head = run(["git", "ls-remote", f"https://github.com/{meta['repo']}", "HEAD"]).split()[0]
                old = lock.get(meta["id"], {}).get("commit")
                print(f"{meta['id']:<24} {'up to date' if head == old else f'UPDATE {str(old)[:8]} -> {head[:8]}'}")
                continue
            local = args.src_dir / meta["repo"].replace("/", "_") if args.src_dir else None
            src_root = local if local and local.exists() else Path(tmp) / meta["id"]
            if not src_root.exists():
                print(f"cloning {meta['repo']} ...", flush=True)
                clone(meta["repo"], src_root, meta.get("sparse"))
            commit = run(["git", "rev-parse", "HEAD"], cwd=src_root)
            done = [copy_skill(src_root, e, meta, commit) for e in meta.get("skills", [])]
            done += [copy_extra(src_root, e) for e in meta.get("copy", [])]
            lock[meta["id"]] = {"repo": meta["repo"], "commit": commit,
                                "synced": dt.date.today().isoformat(), "items": done}
            print(f"{meta['id']:<24} {commit[:8]}  {len(done)} item(s)")

    if not args.check:
        LOCK.write_text(json.dumps(lock, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
