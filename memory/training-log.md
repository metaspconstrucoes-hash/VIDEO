# Training log — testing the agent's limits

Format: **date — test** · Goal · What was built · Result (numbers, QC) · Score /10 with reasons · Next.
Scores are honest. A failure written down is worth more than a success claimed.

## 2026-12-15 — Training 001 · Alicerce 15 s Reels (fictional construction brand)
- **Goal:** prove the full pipeline end to end on code-made motion: brief → script → build (HyperFrames)
  → original sound design (earshot) → master → render → QC → retro. No paid APIs, no stock.
- **Built:** 5 scenes (hook crack / problem strike-through / blueprint solution / app-proof stamp / end card),
  one current direction (LEFT), cut-the-curve seams, inverse-zoom arrival; 120 BPM synthesised bed and
  20+ placed SFX, deterministic (`assets/make_audio.py`).
- **Result:** `hyperframes check` exit 0 (only the intentional crack-over-text warnings). qc.py on the MP4:
  PASS with warnings — h264 High yuv420p BT.709, 1080×1920 30 fps CFR, 15.000 s, −14.7 LUFS, −1.2 dBTP,
  faststart; remaining freezes are intended read holds (≤ 0.8 s) + pre-climax stillness + end-card hold.
- **Bugs found by my own process:** renderer cut audio 7 dB (AAC overshoot) → master chain v2; qc.py black
  false positive → threshold fixed; 7 safe-zone violations, a 1.2 s CTA, a stamp covering the 100 %
  figure, 1.6 s of dead air in the hook — all caught by check/QC/looking, all fixed before delivery.
- **Score: 6.5/10.** Technically clean and on-doctrine. Held back by: no VO and no real music (synth bed
  only, sounds "demo"); layouts top-heavy — the bottom ~40 % of the frame is empty in most scenes;
  type-only storytelling (no product, no people, no real footage); not yet seen by the owner (Gates A–C skipped
  because this was a self-run training).
- **Next:** Training 002 = same brief with VO (ElevenLabs key needed) + licensed music + real construction
  footage, and a vertical-composition pass (use the whole 9:16 frame); A/B two hooks.
