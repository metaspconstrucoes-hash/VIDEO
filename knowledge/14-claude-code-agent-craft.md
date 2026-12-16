# 14 — Craft of the agent itself (Claude Code best practice, distilled)
Sources: `training/inbox/anthropic-resources-2026-12-16-perplexity-2.md` (Perplexity; primary docs: code.claude.com best-practices & hooks-guide; Anthropic engineering post on Agent Skills). Labels: **V** verified by us, **S** from the cited primary doc via Perplexity, **D** default.

## CLAUDE.md
- Only what Claude can't find in the repo or would waste time rediscovering; commands that verify work; misleading places; decisions not in code; things corrected twice (S).
- Keep short (< 200 lines recommended) (S). **Ours:** CLAUDE.md is ~150 lines — protect that: new procedures go to skills/playbooks, not CLAUDE.md. Path-scoped rules → `.claude/rules/*.md` with `paths:` frontmatter (S). Personal prefs → `CLAUDE.local.md` gitignored (S).
- If an instruction is ignored: the file is too long, or the rule has no exceptions and belongs in a hook (S) — hence `tools/hooks/commit_guard.sh` (V, tested).
## Skills
- Frontmatter `name` + `description` (what + when) only required; progressive disclosure: description (always loaded) → SKILL.md body → linked files (S). Bundle scripts for deterministic work; say run vs read.
- Evaluation-first: run the agent on representative tasks, find where it struggles, write the skill, watch trajectories, refine the description. Capture successful approaches back into the skill (S). Our promotion rule (lesson held 3× → skill) matches.
- Audit third-party skills before vendoring (scripts, deps, network). Vendored from Anthropic (Apache-2.0, checked per skill): skill-creator, frontend-design, canvas-design, algorithmic-art, slack-gif-creator, theme-factory, webapp-testing → `.claude/skills/` (V). Use `skill-creator` when authoring/evaluating our own skills.
- Side-effect skills: `disable-model-invocation: true` (S).
## Hooks (V: tested in `tools/hooks/test_hooks.sh`)
SessionStart prints ROADMAP + memory index; PreToolUse(Bash) blocks `git commit` of media/raw audio/secrets (exit 2 → stderr returns to the agent); `loudness_gate.sh` is the delivery gate (−12…−16 LUFS, ≤ −1 dBTP). Don't hook every Bash call with heavy checks.
## Context hygiene (S)
Many MCP servers cost context even unused; use `/doctor` to prune; compaction keeps summary — so durable state must be in files (our rule: nothing lives only in chat).
## Senses the agent lacks (D, ours)
Claude can't hear: QA audio by measurement (ebur128 numbers, spectrogram PNGs, per-cue audibility), motion by contact sheets and sampled position-vs-time curves (`tools/reverse`). No Anthropic source found for this; it is our method.
## Open items (not yet researched — next Perplexity round)
Other Claude Code docs pages (subagents, MCP, plugins, headless, cloud sessions), Anthropic engineering posts (context engineering, writing tools, multi-agent research), prompting guides, cookbooks/courses, MCP reference servers, Anthropic brand/sound/motion assets (reference only, never imitate), community video/audio skills.
