# Audio master — metasp-reels-001

Rebuild everything: `bash build_audio.sh` (fetch → mix → master → measure). Raw sources (`src/`),
`soundtrack_raw.wav` and `soundtrack.wav` are gitignored: the Mixkit licences forbid redistributing the
items on their own, and a music-dominant WAV is too close to that. The rendered film is the licensed use.

## Doctrine applied
- Real recordings only (Mixkit SFX + one Mixkit music track). Nothing synthesised. Each cue in `cues.json`
  is tied to a visible cause (see `cue_report.md` for where every file lands).
- Music is the clock: 121.0 BPM, beat 0.49588 s, from a low-band kick-envelope fit (librosa's tracker had
  124 ms of drift — rejected). Drop on bar 8 (15.868 s) = logo lights; kick drops out at beat 30
  (14.876 s) = breakdown/stillness; music cut on bar 11 (21.819 s) = button.
- Audibility measured, not guessed: every SFX's 30 ms-window energy was compared with the music in the
  same window; masked cues were raised (+3 to +13 dB) until they sat ≥ 3 dB over the bed at their onset.

## Master chain (AAC-safe, v2)
`lowpass 18 k → upsample 192 kHz → alimiter ceiling 0.708 (−3 dBTP) → soxr back to 48 kHz → PCM 24`.
Why: HyperFrames encodes AAC and, if the AAC true peak exceeds −1 dBTP, lowers the WHOLE mix
(`audio_lowered`, cost Training 001 7 dB). Oversampled limiting at −3 dBTP leaves room for codec overshoot.

## Two codec traps found on this job
1. **AAC first-frame overshoot.** A full-level transient in AAC's first frame overshoots ≈ +4 dB even on the
   untouched music. Fix: `offset` 0.066667 s (2 frames) of pre-roll in `cues.json`; the picture uses the
   same T0 (hook slams at 2/30 s; frames 0–1 already show the claim, so nothing is lost sound-off).
2. **Head-cut click.** Trimming a file before its sync point leaves a step the encoder rings on (+2 dBTP at
   16.6 s). Fix: 3 ms fade on any head cut (`place()` in mix.py).

## Measurements
| Stage | Integrated | True peak | LRA |
| --- | --- | --- | --- |
| soundtrack.wav | −14.02 LUFS | −2.99 dBTP | 2.1 LU |
| AAC pre-roll test 128 / 192 / 256 k | — | −1.50 / −2.35 / −2.58 dBTP | — |
| Delivered MP4 (qc.py) | −14.1 LUFS | −2.1 dBTP | 2.0 LU |

Limiter gain reduction: median 0.06 dB, p95 2.3 dB (transparent). Render log: no `audio_lowered`.
Sync check on the MP4 (steepest energy rise vs. expected): hook hit 0.067/0.067, drop 15.935/15.936,
button 21.886/21.884 s.
