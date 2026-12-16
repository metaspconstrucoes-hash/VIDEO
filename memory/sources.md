# Sources the owner provided (2026-12-15)

Every link resolved (short link → real destination) and where it lives in this repo.
Short links on go.nicksaraev.com carry UTM tags; the destinations below are the clean targets.

| As given | Resolves to | What it is | In this repo |
| --- | --- | --- | --- |
| go.nicksaraev.com/cinematic-skill | github.com/Moh4696/cinematic-skill | Narrated cinematic documentaries drawn entirely in code (Skia/Python), one continuous camera over a designed world; VO-timed stamps, counters, maps; SFX + captions | `.claude/skills/cinematic-film`, `toolbox/cinematic-skill.md` |
| go.nicksaraev.com/openmontage | github.com/OpenMontageInc/OpenMontage | Open-source agentic video production system (research → script → assets → edit → compose), Backlot storyboard, 40+ skills, many providers. AGPL-3.0 | 17 skills vendored, `toolbox/openmontage.md` |
| go.nicksaraev.com/remotion | github.com/remotion-dev/remotion | Make videos with React; official agent skills | 14 `remotion-*` skills, `toolbox/remotion.md` |
| go.nicksaraev.com/earshot-video-editor · /earshot-edit-video · /ig-earshot | github.com/Leonxlnx/earshot | Sound effects for coding agents: 922 designs, recipes, listening model, MCP. MIT | `.claude/skills/earshot`, `.claude/skills/real-sound`, `toolbox/earshot.md` |
| go.nicksaraev.com/videolingo | github.com/Huanshere/VideoLingo | Netflix-grade subtitle cutting, translation, alignment and dubbing. Apache-2.0 | `toolbox/videolingo.md` |
| github.com/NiazMorshed2007/reanimate | (same) | Reverse-engineer any animation frame by frame, rebuild it, prove it matches. MIT | `.claude/skills/reanimate`, `toolbox/reanimate.md` |
| go.nicksaraev.com/hyperframes-edit-video | github.com/heygen-com/hyperframes | HeyGen's HTML → deterministic MP4 framework + agent skills. Apache-2.0 | 15 skills vendored, `toolbox/hyperframes.md` |
| go.nicksaraev.com/ffmpeg-skill | github.com/kajisho5/ffmpeg-skill | Agent skill wrapping FFmpeg: cut, reframe, captions, loudness, platform exports, checks. MIT | `.claude/skills/ffmpeg-skill`, `toolbox/ffmpeg-skill.md` |
| go.nicksaraev.com/autoclip-edit-video | github.com/zhouxiaoka/autoclip | Long video/URL → highlight clips, covers, captions, publish packs (Chinese-first). MIT | `.claude/skills/autoclip`, `.claude/skills/template-cloner`, `toolbox/autoclip.md` |
| go.nicksaraev.com/motion-skills | github.com/iart-ai/motion-skills | 10 motion-graphics skills (principles, art direction, explainers, charts, lower thirds…). MIT | 10 skills vendored, `toolbox/motion-skills.md` |
| go.nicksaraev.com/ig-3-sfx-api | api.openverse.org/v1/ | Openverse API: search CC-licensed / public-domain audio (and images) | `toolbox/openverse.md`, `tools/openverse_sfx.py` |
| go.nicksaraev.com/ig-3-sfx-skills | github.com/Clipwing/skills/tree/edbefcb…/skills/real-sfx | Real recorded SFX placed on exact frames; ships 78 CC0 UI sounds | `.claude/skills/real-sfx` (+ `hyperframes-to-after-effects`) |
| go.nicksaraev.com/ig-prompt-motion-motionvideo | motionvideo.xyz | Gallery of AI-made motion videos with prompts; Moves; MCP | `prompts/motionvideo/` (free tier only) |
| go.nicksaraev.com/ig-prompt-motion-awesome-opus5 | github.com/yihui-dev/awesome-opus5-5-videos | 703 prompts behind viral code-made videos. MIT | `prompts/awesome-opus5-5/` |

Notes
- Earshot was listed three times (three short links, same repo).
- "Openverse API" and "Real SFX" are the two halves of the "3 SFX" set: free search + real recordings.

| 2026-12-16 | Owner's brain repo `metaspconstrucoes-hash/METASP_0` (branch claude/relaxed-feynman-tsdcbp) + reference video (owner upload, 41.8 s promo) + its transcript | read; rules noted in contacts.md; study in projects/ref-highlevel-events-001/ (video not stored). Skill "reverse engineer flyer" NOT found in any reachable repo (errors.md). |

## 2026-12-16 — research prompt
- prompts/research/perplexity-sound-design-pro.md: ready-to-paste prompt; the owner will bring back the answer to training/inbox/.

## 2026-12-16 — Perplexity answer #1 (sound design) + reference script
- training/inbox/sound-research-2026-12-16-perplexity-1.md (answer, partial; marked V/D/U in knowledge/06 §10), training/inbox/perplexity_sound_ref_mix.py (re-run by the agent, numbers reproduced), tools/sound/synth_lib.py (extracted library). Binaries on Drive: see training/DRIVE.md.
- Research prompt #2 (Anthropic/Claude Code resources): prompts/research/perplexity-anthropic-resources.md.

## 2026-12-16 — YouTube list + Perplexity #2
- training/inbox/youtube-links-2026-12-16.md (14 links, inaccessible here); prompts/research/manus-video-study.md (paste to Manus). training/inbox/anthropic-resources-2026-12-16-perplexity-2.md (partial; distilled into knowledge/14-claude-code-agent-craft.md). Vendored Anthropic skills (Apache-2.0, per-skill checked): vendor/manifest.json id anthropic-skills.
- 2026-12-16: training/inbox/anthropic-resources-2026-12-16-perplexity-4.md (hooks/memory/settings docs, context-engineering post, licences GSAP/Remotion/Mixkit/Freesound); tools/audio_qa.py (Perplexity script, tested).
