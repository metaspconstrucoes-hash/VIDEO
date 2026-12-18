# tools/sound — sound-design code (Phase 1 workbench)
- `synth_lib.py` — deterministic synthesis (impact, whoosh, riser, click, logo bell), 4-band ducking under VO, mono-safe widener, ffmpeg loudness probe.
  Source: Perplexity reference script, verified by re-running it (identical measurements). Original + the demo audio: `training/inbox/` and Drive (see `training/DRIVE.md`).
- Planned: `mask_check.py` (STFT band audibility of every cue vs the VO), `variations.py` (pitch/time/gain round-robin), `key_detect.py`, `stems.py`, `sonic_logo.py`.

## Added 2026-12-18 (P1 promo)
- `bed.py` — deterministic synthesised music beds (`warm` pads+plucks 60 bpm, `pulse` minimal 92 bpm, `drive` 108 bpm) with a built-in VO-region dip. Scratch-grade; swap for licensed music when wanted.
- `mix_vo.sh PIC VO BED SFX OUT [BED_DB]` — final mix: VO lead (HPF 70, 2.5:1 comp, +1.5 dB @3 kHz), bed sidechain-ducked by the voice (4:1), SFX bus, loudnorm -14 LUFS / TP -1.5, AAC muxed onto the picture. Verified on a stand-in 20 s voice only (real VO of the promo still to arrive).
- Per-project cue lists: `projects/p1-promo-casa-catalogo/make_sound.py` (cues sit on picture events; riser ends on the beat, impact on the brand line, ding when the CTA pill lands).
