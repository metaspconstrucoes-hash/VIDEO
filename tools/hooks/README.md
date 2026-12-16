# tools/hooks
Enabled in `.claude/settings.json`: `session_start.sh` (prints ROADMAP head + memory index) and `commit_guard.sh` (blocks `git commit` with staged media/raw audio/secrets).
`loudness_gate.sh [file]` = delivery gate (−12…−16 LUFS, ≤ −1 dBTP) — run it before sending a file; not wired as a hook (a hook on every Bash call is noisy).
`test_hooks.sh` = self-test. Origin: Perplexity #2 drafts (training/inbox/anthropic-resources-…), rewritten and tested by the agent (the draft's jq/loudnorm parsing was replaced by ebur128 + python).
Docs: https://code.claude.com/docs/en/hooks-guide (exit 2 = block; stderr is fed back to the agent).

Also: `tools/audio_qa.py` (full audio measurement, PASS/FAIL JSON) and `evals/run_gate.sh` (QC + audio QA + loudness). Perplexity suggests a `Stop` hook running audio_qa (exit 2 blocks) — not enabled: only useful when a delivery is in progress; run the gate manually.
