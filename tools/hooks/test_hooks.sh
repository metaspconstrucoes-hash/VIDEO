#!/usr/bin/env bash
# Self-test of the hooks (run from repo root).
set -u; ok=1
t(){ if [ "$2" = "$3" ]; then echo "PASS $1"; else echo "FAIL $1 (got $3, want $2)"; ok=0; fi; }
tmp=$(mktemp -d); cd "$tmp"; git init -q . ; echo x > a.txt; touch b.mp4; git add a.txt b.mp4
echo '{"tool_input":{"command":"git commit -m x"}}' | bash "$OLDPWD/tools/hooks/commit_guard.sh" 2>/dev/null; t "blocks staged mp4" 2 $?
git reset -q b.mp4; echo '{"tool_input":{"command":"git commit -m x"}}' | bash "$OLDPWD/tools/hooks/commit_guard.sh" 2>/dev/null; t "allows clean commit" 0 $?
echo '{"tool_input":{"command":"ls -la"}}' | bash "$OLDPWD/tools/hooks/commit_guard.sh" 2>/dev/null; t "ignores other commands" 0 $?
cd "$OLDPWD"; rm -rf "$tmp"; bash tools/hooks/loudness_gate.sh projects/metasp-film-002/out/metasp-film-002_keren_9x16_small.mp4 >/dev/null 2>&1; t "loudness gate passes film 002" 0 $?
[ $ok = 1 ] && echo ALL PASS
