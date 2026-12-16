# Perplexity answer #2 — Anthropic / Claude Code resources (partial) — 2026-12-16
Prompt: `prompts/research/perplexity-anthropic-resources.md`. Pasted by the owner. Perplexity says it verified: Claude Code docs (best practices, hooks guide), `anthropics/skills`, the Agent Skills engineering post, Remotion/HyperFrames/awesome-claude-code entries; the rest is NOT VERIFIED. Hook snippets and vendoring commands were drafts (agent has since tested/rewritten the hooks and ran the vendoring: see tools/hooks, vendor/manifest.json "anthropic-skills", commit c82f95bc).
Agent verification 2026-12-16: cloned anthropics/skills @ c82f95bc; the 7 skills we vendored each ship an Apache-2.0 LICENSE.txt (checked). docx/pdf/pptx/xlsx NOT vendored (README/per-skill terms unclear). brand-guidelines not vendored (Anthropic branding: reference only).

## 1. Ranked items
| # | Name | URL | Type | Licence / vendoring | What to take | Priority |
|---|---|---|---|---|---|---|
| 1 | Best practices for Claude Code | https://code.claude.com/docs/en/best-practices | doc | distil, don't copy | CLAUDE.md, skills, hooks, verification rules (sec. 2) | P0 |
| 2 | Automate actions with hooks | https://code.claude.com/docs/en/hooks-guide | doc | same | hook patterns + settings.json schema | P0 |
| 3 | Equipping agents with Agent Skills (Oct 16 2025; >12 months old) | https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills | blog | same | progressive disclosure, evaluation-first authoring, security audit | P0 |
| 4 | anthropics/skills | https://github.com/anthropics/skills | repo | README: many skills Apache 2.0; check each LICENSE | skill-creator, frontend-design, canvas-design, algorithmic-art, slack-gif-creator, theme-factory, webapp-testing | P0 |
| 5 | Agent Skills specification | spec/ in the repo + agentskills.io | spec | not checked | frontmatter/format rules | P1 |
| 6 | Remotion Agent Skills (remotion-dev/skills) | https://www.remotion.dev/docs/agents/skills | skill (3rd party) | NOT VERIFIED; Remotion licence has company-size terms | current Remotion best practice | P0 if Remotion |
| 7 | Remotion Claude Code plugin | https://github.com/remotion-dev/claude-code-plugin | plugin | NOT VERIFIED | remotion-create skill | P1 |
| 8 | HyperFrames skill (HeyGen) | https://github.com/heygen-com/hyperframes | skill (3rd party) | NOT VERIFIED; listed at https://claude.com/marketplace/plugins/hyperframes | composition contract, GSAP, captions, audio-reactive | P0 (already vendored by us) |
| 9 | awesome-claude-code | https://github.com/hesreallyhim/awesome-claude-code | list (community) | LICENSE exists, type not read; ~60k stars | discovery only | P2 |

anthropics/skills contents (~209k stars): academy-guide, algorithmic-art, brand-guidelines, canvas-design, claude-api, discernment-nudge, doc-coauthoring, docx, frontend-design, internal-comms, mcp-builder, pdf, pptx, skill-creator, slack-gif-creator, theme-factory, web-artifacts-builder, webapp-testing, xlsx. No audio/sound skill exists in the repo. Plugin marketplace: `/plugin marketplace add anthropics/skills` then `/plugin install example-skills@anthropic-agent-skills`.

## 2. CLAUDE.md checklist (13 rules, all from code.claude.com/docs/en/best-practices)
1 Write only what Claude can't find by reading the repo or would waste time rediscovering. 2 Before adding a line ask: could Claude find it in code, would it look? If both yes, omit. 3 Include exact verification commands (render, QC, loudness). 4 Include places the repo misleads (legacy patterns, folders that look unused). 5 Include decisions not in the repo and anything corrected twice. 6 Keep it short (memory guide: < 200 lines). 7 `/init` for a first draft then delete lines. 8 `/doctor` (and `/doctor prompt-audit`) for cut suggestions / contradictions. 9 Personal prefs in CLAUDE.local.md, gitignored. 10 If a line is ignored don't add emphasis: file too long, or the rule can't have exceptions and belongs in a hook. 11 Scope rules with `.claude/rules/*.md` + `paths:` frontmatter. 12 Procedures go in skills (cost only name+description until used). 13 Side-effect skills get `disable-model-invocation: true`; delete hooks that only enforce preferences.
Anti-patterns: long procedures in CLAUDE.md; repeating what code shows; many connected MCP servers (tool names/instructions load even when unused).

## 3. Skill authoring rules
Frontmatter requires only `name` (lowercase-hyphens) and `description` (what + when). Name+description load at startup (level 1); SKILL.md body = level 2; linked files = level 3+. Split large SKILL.md into referenced files; keep mutually exclusive contexts apart. Bundle scripts for deterministic work; say whether Claude should run or read them. Start from evaluation: run the agent on representative tasks, find struggles, then write the skill; watch trajectories; ask Claude to capture its own successful approaches. Audit third-party skills (scripts, deps, network calls). Not verified: size limits, other frontmatter fields (e.g. allowed-tools).

## 4. Hooks (drafts; agent has tested replacements in tools/hooks/)
Hook format: `hooks` object, event keys (PreToolUse, PostToolUse, SessionStart, PreCompact, Stop), `matcher`, `type: command`; exit 2 blocks and feeds stderr back (confirm at https://code.claude.com/docs/en/hooks). Native alternative: permission deny rules; deterministic enforcement = hooks, deny rules or managed settings.

## 5. Vendoring plan (draft)
git clone --depth 1 https://github.com/anthropics/skills vendor/anthropic-skills; copy skill-creator frontend-design canvas-design algorithmic-art slack-gif-creator theme-factory webapp-testing into .claude/skills/; keep LICENSE; record SHA in manifest; `npx remotion skills add`; `npx skills add heygen-com/hyperframes`. SOURCE.md = URL, SHA, date, licence, local edits.

## 6. Training curriculum (10 steps, Perplexity's design)
1 Easing literacy (3 easings, sampled position-vs-time) · 2 Stagger/rhythm (inter-item delay variance < 20 ms) · 3 Transition set (no black/dropped frames: frame count = duration×fps) · 4 Typography/spacing (nothing clipped, min size) · 5 Loudness (±1 LU, ≤ −1 dBTP) · 6 Ducking (music ≥ 10 dB lower during speech per window) · 7 SFX sync (onsets within ±1 frame) · 8 Spectrogram review (find/fix planted hiss and clip) · 9 Full 15 s ad passing 1–8 · 10 Regression: fresh clone reproduces step 9 (report hashes within tolerance).

## 7. Not verified / not found
Not reached: other Claude Code docs pages (skills, subagents, MCP, plugins, headless, cloud sessions); other engineering posts (context engineering, writing tools, multi-agent research, long-running harnesses, Building effective agents); prompting guides/Prompt Library/system prompts; anthropics/claude-code, cookbooks, quickstarts, courses, Skilljar; modelcontextprotocol reference servers; Anthropic brand/sound/motion assets and interviews (sonic logo/UI sounds: NOT FOUND/not searched, assume no reuse); MCP servers for ElevenLabs/Figma; community video/audio/ffmpeg/Manim/Lottie/GSAP skills. Audio QA by measurement: no source found (loudnorm JSON, spectrogram PNG, contact sheets = own approach). Licences for Remotion/HyperFrames/awesome-claude-code UNVERIFIED. Possible contradiction on docx/pdf/pptx/xlsx licences.

## 8. Target repo tree
CLAUDE.md (<200 lines) · CLAUDE.local.md (gitignored) · ROADMAP.md (SessionStart) · .mcp.json (minimal) · .claude/{settings.json (hooks+permissions), rules/ (audio.md, motion.md), skills/} · memory/ · knowledge/ · playbooks/ · tools/ (contact_sheet, loudness, mix) · tools/hooks/ · templates/ · vendor/ (manifest + SOURCE.md) · evals/ (curriculum tasks with pass/fail scripts) · out/ (gitignored).

## Sources
https://code.claude.com/docs/en/hooks-guide · https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills · https://github.com/anthropics/skills · https://www.remotion.dev/docs/agents/skills · https://github.com/remotion-dev/claude-code-plugin · https://claude.com/marketplace/plugins/hyperframes · https://github.com/hesreallyhim/awesome-claude-code · https://code.claude.com/docs/en/best-practices · https://hyperframes.mintlify.app/prompting/overview.md
