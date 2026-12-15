# Lessons (proven)

Format: **date — technique** · Context · What worked (numbers) · Evidence (file/render). Newest first.
A lesson that holds 3 times gets promoted into a `video-*` skill.

## 2026-12-15 — Prompt length of viral code-made videos (measured)
- Context: 1,532 full prompts across awesome-opus5 + MotionVideo gallery.
- Finding: median 35 and 22 words; 57–72% are ≤ 40 words. Intent + constraints ("15-second", "showreel",
  "go all out") beat long specs; quality comes from iteration/review.
- Evidence: `python3 tools/prompt_search.py --stats` and the measurement in toolbox/awesome-opus5.md.

## 2026-12-15 — Seed lessons taken from the vendored doctrine (to be confirmed in our own renders)
- Cut-the-curve seams: partial travel ~12% of frame (≈230 px @1920), exit `power4.in` + entry
  `power4.out`, same distance/duration, cut mid-motion. (source: `.claude/skills/cut-the-curve`)
- Stage ground must be opaque (`#root{background:#000}`) or seams flash white. (source: `seam-craft`)
- Zoom-through blur: 10 px for text, 18–20 px for full-frame surfaces. (source: `cut-the-curve`)
- Dolly-in: 1.1–1.3× over 1.2–2.5 s, scale interpolated in log space. (source: MotionVideo Moves, public)
