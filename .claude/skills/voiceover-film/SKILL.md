---
name: voiceover-film
description: Build a voice-over-led vertical motion film (Reels/TikTok/Shorts, 30–60 s) from a narrator audio file — measure clause/word timing from the audio, generate a HyperFrames composition where every picture event is cut to the voice, mix VO + ducked licensed music + real SFX, master AAC-safe, render, QC. Also builds several voice variants (A/B) from one design. Use whenever the owner supplies or asks for voice-over (ElevenLabs, Fish, human) and wants a motion/photo film, or says "make N videos, one per voice".
---

# voiceover-film

Operational summary of `playbooks/voiceover-led-film.md`. Read that playbook and `templates/voiceover-film/README.md` first.

1. New project (`tools/new_project.py`), brief + script split into clauses (`clauses.json`). Copy `templates/voiceover-film/*` scripts into the project root; fonts/photos/logo into `hf/assets/`.
2. For each voice: checksum the upload → 48 kHz mono wav in `hf/assets/audio/vo/` → `python3 timing.py <voice>` → read the clause table.
3. `python3 build_film.py <voice>` → `python3 mix_film.py <voice>` → `bash master.sh <voice>` → `python3 build_film.py <voice>`.
4. `check` → `snapshot` (LOOK: centred, large, safe, nothing overlapping) → render (background) → `audio_lowered` = 0 → light encode → `tools/qc.py`.
5. Deliver the `_small.mp4` (≈ 7 MB) with honest numbers; log, memory, commit/push.

Rules: audio is the clock (never trust pasted timestamps) · one hero object per beat entering from below · centred layout, big type ·
real photos, no decorative blocks · every SFX has a visible cause · never fake a voice that was not supplied · raw licensed audio never committed.
When the design must change, edit `film_template.html` (content) — keep `timing.py`/`mix_film.py`/`master.sh` mechanics unless a measured problem says otherwise.
