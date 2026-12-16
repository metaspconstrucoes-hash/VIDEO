# Audio master — metasp-film-002 (per voice)
Rebuild: `python3 fetch.py` (in hf/assets/audio) → `python3 ../../../mix_film.py <voice>` → `bash ../../../master.sh <voice>` → `python3 ../../../build_film.py <voice>` → render.
Raw sources (`src/`), VO takes (`vo/*.wav`, the owner's ElevenLabs output) and every `soundtrack*.wav` are gitignored.
- VO is the clock: clause onsets/ends measured from the audio (timing.py, ±10 ms); words inside a clause are estimated (syllable weight snapped to envelope valleys, ±~0.1 s; no offline ASR was available).
- Music: Mixkit track 474 (121 BPM). Its drop (music time 15.868 s) is placed on the first verb ("Projectamos"); the kick-out (14.876 s) falls under "antes do primeiro tijolo"; ducked 9 dB under speech (attack 40 ms, release 400 ms, deterministic); music level = speech RMS −6 dB before ducking.
- SFX: real Mixkit recordings on the instant of each picture cause (cue_report_<voice>.md). Rule: ≥ +3 dB over the bed at the onset, capped at −8/−6 dB so effects never swamp the voice; cues that land on a spoken word stay below that (listed in the report).
- Master: static gain to ≈ −13.2 LUFS, lowpass 18 k → 192 kHz → alimiter −3 dBTP → soxr 48 k. No pre-roll needed (music fades in; no full-level transient at t=0).
## Measured (keren)
Master wav −14.2 LUFS / −3.0 dBFS peak / LRA 2.3 · delivered light MP4 (AAC): −14.4 LUFS, −2.2 dBTP, LRA 2.5 · no `audio_lowered`.
