# ROADMAP — how this agent grows

The goal: anyone who clones this repo and gives it to a capable agent gets **at least** Phase-0 quality, and the repo keeps
compounding. Every phase ends with an acceptance test, a training-log entry and promoted lessons (3× proven → skill).

## Phase 0 — Foundation + first premium film  ✅ (2026-12)
Built: doctrine (`CLAUDE.md`), memory, 13 knowledge chapters, playbooks, 66 skills, tools, reverse-engineering method
(`knowledge/13`), voice-over-led film pipeline (`playbooks/voiceover-led-film.md`, `templates/voiceover-film/`, skill `voiceover-film`).
Reference deliverables: `projects/metasp-reels-001` (23 s music-led), `projects/metasp-film-002` (38 s, 3 voices). Owner verdict: "I like it".
Known gaps carried into Phase 1: **sound design is not premium**; motion vocabulary is still narrow (cards, chips, wave captions, one push-in).

### Parity test (any new agent must pass before claiming Phase-0 ability)
Given only this repo + a script + an ElevenLabs mp3: produce a 9:16 film where (1) clause onsets match the audio within 50 ms,
(2) layout is centred and large on a phone, (3) `qc.py` PASS at −14 ±1 LUFS, ≤ −1 dBTP, no `audio_lowered`, (4) every SFX has a visible cause
and a row in `cue_report`, (5) frames were LOOKED at (snapshots in `qc/`), (6) memory/log updated, (7) nothing licensed committed.

## Phase 1 — Motion design + sound design training  ▶ NOW
Owner is preparing a motion-design training pack (put it in `training/inbox/`, see `training/README.md`) and wants a far better sound.
Workstreams:
1. **Sound (priority).** Research how top studios (Apple, Google…) design sound for product/launch films: use `prompts/research/perplexity-sound-design-pro.md`,
   file the answer in `training/inbox/sound-research-<date>.md`, then distil into `knowledge/06-sound-design-mix.md` (recipes with numbers),
   `toolbox/` (sources, licences), and an upgraded `mix_film.py` (layered impacts, risers, tonal consistency, sidechain by band, sonic logo, stems, LUFS/peak per platform).
   Success metric: blind A/B by the owner vs film 002 audio + objective report (masked cues = 0, spectral balance, no repeated sample within 10 s, stems exported).
2. **Motion vocabulary.** Ingest the owner's pack with the `reverse-any-video` method (`knowledge/13`): measure, don't guess. Output = reusable moves in
   `prompts/motionvideo/MOVES.md`-style cards + a bigger `film_template.html` scene library (kinetic type, 3D tilt, shape morphs, charts, masks, parallax).
3. **Real footage / presenter variants** (stills only so far).
4. **Forced alignment** for true word timing (needs owner-approved model hosts, see `memory/errors.md`).

## Phase 2 — Scale (not started)
Brand kits for several clients, batch variants (aspect × length × language × hook), localisation, a review UI, CI for `qc.py`.

## Rules for every phase
Strategy before pixels · audio is the clock · measure, look, then claim · log what teaches · never commit secrets or licensed raw audio ·
owner feedback is a tip about taste, not a literal instruction: produce the best result.

## Phase 1 log — 2026-12-16
- Done: hooks (`tools/hooks/`, `.claude/settings.json`, tested), 7 Anthropic skills vendored, `knowledge/14-claude-code-agent-craft.md`, Perplexity #1/#2 ingested.
- Waiting on owner: Manus results for the 14 YouTube videos (`prompts/research/manus-video-study.md`) → `training/inbox/`. Then distil into knowledge/05 + 06 and upgrade `mix_film.py`.
- 2026-12-16: Manus study ingested (training/inbox/youtube-study-2026-12-16, knowledge/15). Deferred until owner has computer: yt-dlp download → Drive → measure real audio/frames. Now: build templates/motion + sound upgrades from V-labelled rules.
- 2026-12-16: repo made self-starting (START-HERE.md, REBUILD.md, rules, evals, recipe skills, audio_qa). Main synced. End-of-session checklist: commit, push branch, fast-forward main.
