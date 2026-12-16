#!/usr/bin/env bash
# SessionStart hook: put the roadmap head + memory index into context so no session starts blind.
cd "$(git rev-parse --show-toplevel 2>/dev/null || echo .)" || exit 0
echo "== ROADMAP.md (head) =="; sed -n 1,25p ROADMAP.md
echo; echo "== memory/MEMORY.md =="; sed -n 1,30p memory/MEMORY.md
echo; echo "Rule: nothing lives only in chat -> repo (text) / Drive folder (binaries, training/DRIVE.md)."
