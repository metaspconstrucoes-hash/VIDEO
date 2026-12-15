# Real SFX (Clipwing) — real recordings on exact frames

- Source: github.com/Clipwing/skills → `skills/real-sfx` (pinned commit edbefcb). No LICENSE file upstream:
  private use as an installed skill only; do not redistribute. Also vendored: `hyperframes-to-after-effects`.
- What: finds the moments (cue list, synth script, HyperFrames composition, screen recording regions, or the
  picture), picks and processes real sounds from your libraries + 78 bundled CC0 UI sounds, places them on the
  exact frame at matched level, keeps music/VO, removes baked-in synth layers, outputs new MP4 + SFX WAV + cue
  report + self-critique scoreboard.
- Config: `.claude/skills/real-sfx/config.json` (library paths). Bring a sorted library of whooshes, hits,
  risers, pops, chimes, keystrokes, foley, ambiences for best results.
