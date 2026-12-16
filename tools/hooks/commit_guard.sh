#!/usr/bin/env bash
# PreToolUse(Bash) hook: block `git commit` when staged files include media/raw-audio/secrets. Exit 2 = block, stderr goes back to the agent.
# Draft from Perplexity #2 (2026-12-16), tested by the agent (see tools/hooks/test_hooks.sh).
cmd=$(cat | python3 -c 'import sys,json; print(json.load(sys.stdin).get("tool_input",{}).get("command",""))' 2>/dev/null)
echo "$cmd" | grep -Eq '(^|[;&| ])git( -c [^ ]+)* commit' || exit 0
root=$(git rev-parse --show-toplevel 2>/dev/null) || exit 0
bad=$(git -C "$root" diff --cached --name-only --diff-filter=AM | grep -Ei '\.(mp4|mov|wav|m4a|aac|flac)$|(^|/)\.env($|\.)|id_rsa|\.pem$|\.key$|secret' | grep -v -E '^(memory|knowledge|playbooks|templates|\.claude/skills/[^/]+/(assets|references))/' )
[ -n "$bad" ] && { echo "BLOCKED by commit_guard: staged forbidden files (media/raw audio/secrets stay out of git; use Drive, see training/DRIVE.md):" >&2; echo "$bad" >&2; exit 2; }
exit 0
