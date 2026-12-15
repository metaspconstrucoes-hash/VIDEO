# Cinematic Skill — narrated films drawn in code

- Source: github.com/Moh4696/cinematic-skill (MIT, by exploraX). Skill: `cinematic-film`. Prompt: `library/cinematic-skill/PROMPT.md`.
- What: one continuous camera over one designed world (cork wall, studio, blueprint, night) — photos, torn
  clippings, typeset documents, cards, distressed type, rolling counters, stamps, highlighter swipes, red
  string, maps with routes. Every event lands on the narrator's word (`doc.W(line, "word")`). Synthesised SFX,
  optional score, four caption styles + SRT. Rendered with Skia in Python: deterministic, re-times itself to a new voice.
- Pipeline: story (beat table + chronology lint, approval) → scratch voice (say/espeak-ng) → final VO by
  sections → images (Wikimedia Commons with licences, or own photos/AI stills; `credits.md` auto) → scene.py →
  review stills/contact strips → SFX + mix (ducked, loudness-normalised) → parallel render → captions.
- Gates: beat table, look, 30 s draft.
- Install: `pip install -r .claude/skills/cinematic-film/../../requirements.txt` is NOT vendored — use
  `bash tools/setup.sh cinematic` (skia-python, numpy, pillow, scipy). Needs ffmpeg (present) and espeak-ng for scratch VO.
- Example: `scripts/new_project.py ~/wright --example` → the 92 s Wright brothers film (~6 min @1080p on 16 GB).
- Network: Wikimedia Commons (`commons.wikimedia.org`, `upload.wikimedia.org`) must be allowed to fetch archive photos.
