---
name: motion-kit
description: Build a niche promo (any industry: restaurant, clinic, real-estate, fitness, SaaS, construction…) fast from a JSON spec with the studio's Motion Kit, plus matching SFX. Use when the owner wants a short vertical/square/landscape motion ad and no bespoke concept is needed, or as the starting point for one.
---
1. Read `toolkit/README.md` and the niche theme playbook (`toolkit/themes/<niche>.json`).
2. Brief first (`templates/brief.md`), then write a spec (copy from `toolkit/specs/`).
3. `python3 toolkit/build.py spec.json outdir` → `check` → `snapshot` → LOOK → fix → `render` (background).
4. Sound: events JSON → `python3 tools/sound/auto_sfx.py`; measure with `tools/audio_qa.py`; gate with `evals/run_gate.sh`.
5. Log lessons in memory. Client brand data only from `memory/brands/`.
