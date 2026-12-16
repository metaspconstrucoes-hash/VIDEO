# tools/sound — sound-design code (Phase 1 workbench)
- `synth_lib.py` — deterministic synthesis (impact, whoosh, riser, click, logo bell), 4-band ducking under VO, mono-safe widener, ffmpeg loudness probe.
  Source: Perplexity reference script, verified by re-running it (identical measurements). Original + the demo audio: `training/inbox/` and Drive (see `training/DRIVE.md`).
- Planned: `mask_check.py` (STFT band audibility of every cue vs the VO), `variations.py` (pitch/time/gain round-robin), `key_detect.py`, `stems.py`, `sonic_logo.py`.
