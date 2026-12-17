> **New chat? Open [START-HERE.md](START-HERE.md) first.**

# VIDEO — the Video Agent's studio

A Claude Code workspace that turns Claude into **the Video Agent**: a senior video maker and ad specialist
with a toolbox of 69 skills, a written craft knowledge base, 1,764 reference prompts, tested tools, and a
memory that keeps contacts, errors, lessons and preferences across sessions.

Open this repo in Claude Code (CLI, desktop, web) and ask for a video. `CLAUDE.md` loads the doctrine;
the `video-director` skill runs the job.

```
"Video agent: 15-second Reels ad for <brand>, PT-BR, goal = WhatsApp leads for the new launch."
"Turn this interview (link) into 5 shorts with captions."
"Make a 60 s documentary about the history of our company from these photos."
"Dub this video into English and Spanish."
"Make it move like the hero on https://…"
```

## Start here (any person or agent)
1. Read `CLAUDE.md`, `ROADMAP.md`, `memory/MEMORY.md`.
2. `bash tools/setup.sh check`, then open `projects/metasp-film-002/` (reference film) and `playbooks/voiceover-led-film.md`.
3. Run the parity test in `ROADMAP.md` before trusting yourself on a new job.

## Map

| Path | What |
| --- | --- |
| `ROADMAP.md` | Phases, current training target, the parity test a new agent must pass |
| `training/` | Owner's training inbox + the rules for ingesting it |
| `CLAUDE.md` | Who the agent is, directives, routing table, pipeline, quality bar, memory protocol |
| `memory/` | Long-term memory: preferences, errors, lessons, contacts, brands, decisions, training log, sources |
| `knowledge/` | The craft: ad strategy, scripting, cinematography, editing, motion, sound, colour, type, platforms, AI, QC, legal, glossary |
| `playbooks/` | Step-by-step routes per job type (performance ad, UGC, launch, explainer, documentary, real estate, repurpose, dubbing, clone, sound) |
| `toolbox/` | One page per provided tool + the decision matrix (`toolbox/INDEX.md`) |
| `.claude/skills/` | 72 vendored skills (incl. 7 Anthropic: skill-creator, frontend-design, canvas-design, algorithmic-art, slack-gif-creator, theme-factory, webapp-testing; HyperFrames, Remotion, ffmpeg-skill, Cinematic, earshot, Real SFX, reanimate, iArt motion, AutoClip, OpenMontage set) + 5 of our own (`video-*`, `voiceover-film`) |
| `library/` | Vendored reference material (OpenMontage craft guides and pipelines, VideoLingo API, Cinematic prompt) |
| `prompts/` | `research/` (ready-to-paste research prompts for the owner), awesome-opus5 (703) + MotionVideo gallery (1,061) + 120 Moves; `tools/prompt_search.py` |
| `templates/` | Brief, script, shot list, credits, brand kit, `voiceover-film/` (scripts that turn a voice take into a finished film) |
| `tools/` | `new_project.py`, `qc.py`, `openverse_sfx.py`, `prompt_search.py`, `fetch_motionvideo.py`, `vendor_sync.py`, `setup.sh` |
| `projects/` | One folder per job (brief, script, credits, log, sources; renders are git-ignored) |
| `vendor/` | `manifest.json` (what is vendored from where) and `lock.json` (pinned commits) |

## Setup

```bash
bash tools/setup.sh check        # what's installed, which API keys are present (names only)
bash tools/setup.sh cinematic    # skia + espeak-ng for cinematic-film
bash tools/setup.sh earshot      # offline SFX synthesis
npx hyperframes --version        # HyperFrames CLI (Node 22+)
```
Paid providers (ElevenLabs, HeyGen, fal, Gemini, BFL) need API keys added as **environment secrets** in the
cloud environment settings — never in files.

## Keeping the vendored tools current

```bash
python3 tools/vendor_sync.py --check   # what changed upstream
python3 tools/vendor_sync.py           # re-sync everything (review the diff, then commit)
python3 tools/fetch_motionvideo.py     # refresh the MotionVideo gallery snapshot
```

## Licences

Our own files: owner's. Vendored material keeps its upstream licence (see each skill's `SOURCE.md`):
MIT (most), Apache-2.0 (HyperFrames, VideoLingo), AGPL-3.0 (OpenMontage), Remotion License (company licence
above 3 employees), Clipwing (no licence file — private use). MotionVideo Pro prompts are deliberately not included.

| `toolkit/` | Motion Kit: spec→HyperFrames builder, 12 niche themes, kit.js, fonts (see toolkit/README.md) |
| `tools/sound/sfx_kit.py`, `auto_sfx.py` | layered SFX library + event-timeline placer |
