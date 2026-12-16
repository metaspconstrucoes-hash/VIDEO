---
name: sound-design-recipes
description: Mixing, loudness, ducking, SFX layering and sync recipes verified by measurement, because the agent cannot hear. Use for any task that produces or edits audio in a video (VO, music, SFX, sonic logo), or when the owner says the sound is bad.
---
# Sound design recipes
1. Read `knowledge/06-sound-design-mix.md` §9–10 and `knowledge/15-…` §C (11 tutor-stated rules). Tools: `tools/sound/` (synth_lib), `templates/voiceover-film/` (mix_film.py, master.sh), `tools/audio_qa.py`, `tools/hooks/loudness_gate.sh`.
2. Build: VO first (clauses timed from audio), music drop on the first verb, duck 9 dB, SFX per cue (≥ +3 dB over bed, cap −8/−6 dB), layered hits (3–5 layers, −5 dB steps), swish peak at transition midpoint, 200–800 ms silence before reveals, pitch/time variation across repeats (≥ 3 variants).
3. Measure, never assume: `python3 tools/audio_qa.py out.mp4 --platform reels` → PASS required; loudness −14 ±1 LUFS, TP ≤ −1; re-measure after AAC. Spectrogram PNG for hiss/clip; phone-speaker check (mono, 300 Hz HP).
4. Known weak spots (Phase 1 targets): riser too bright (centroid 10.5 kHz), logo 333 Hz too low for phones, masking vs real VO untested; real-audio measurement of reference videos pending (needs owner's computer).
5. Log to memory; licences to credits.md; never commit raw licensed audio.
