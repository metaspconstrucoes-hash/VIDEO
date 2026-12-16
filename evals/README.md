# evals — training curriculum with pass/fail gates
Origin: Perplexity #2 curriculum (design is its own, not from a source), adapted to our tools. Run a gate on any delivery: `bash evals/run_gate.sh <file.mp4> [reels|youtube|tiktok|broadcast]` (runs `tools/qc.py`, `tools/audio_qa.py`, loudness gate). A step passes only when its measurement passes; log the result in `memory/training-log.md`.
| # | Skill | Task | Pass (measured) |
|---|---|---|---|
| 1 | Easing literacy | same title, 3 easings | contact sheet + sampled position-vs-time curves differ as intended (`tools/reverse`) |
| 2 | Stagger/rhythm | 5-item list | inter-item delay variance < 20 ms |
| 3 | Transitions | 4 transitions | frame count = duration × fps, no black/dropped frames (`ffprobe`) |
| 4 | Typography/spacing | lower third | nothing clipped, min size per knowledge/08 |
| 5 | Loudness | normalise a VO | within ±1 LU of target, TP ≤ −1 dBTP (`audio_qa.py`) |
| 6 | Ducking | music under VO | music ≥ 9–10 dB lower during speech, per window |
| 7 | SFX sync | hits on beats | onset within ±1 frame of the visual event (swish peak at transition midpoint) |
| 8 | Spectrogram review | find/fix planted hiss + clip | second spectrogram clean, `audio_qa.py` PASS |
| 9 | Full 15 s ad | brief → delivery | steps 1–8 gates pass |
| 10 | Regression/clone | fresh clone of the repo reproduces step 9 | measurement reports match within tolerance |
Baseline already passed: film 002 ×3 voices (loudness/TP/QC). Steps 6–8 need new measurement code (ducking depth, onset-vs-event) — build as `tools/` scripts, then mark done here.
