# 13 — Reverse-engineering a reference video (method + the language it taught)

Use when the owner supplies a video to learn from ("reverse engineer this"). Rights: study only; never commit the
source, frames at full size or its audio; rebuild with the client's own content, logo and licensed sound.

## Method (what worked, Reverse 001)
1. Probe (size, fps, CFR, frames, loudness). Extract **every frame**.
2. **Cuts first**: frame-difference spikes + histogram distance; then LOOK at ±3 frames around each (hidden blur frames, white-outs, 1-frame vanishes).
3. **Contact sheets** every 0.5 s (then denser where things move). Name the shots and map them to the narration.
4. **Measure motion, don't eyeball it**: camera = SIFT homography chain; objects = anchor-frame ROI tracked both ways; cursor = colour key;
   text = pixel statistics per word/line. Fit easing (family + duration), not a single curve.
5. **Audio**: loudness, beat-grid from the kick envelope, section changes, large HF transients on cut frames; note which sync the picture.
6. **Validate** (overlays, reconstruction PSNR vs baseline, CSS matrix3d round-trip). Record confidence per item ([M]/[V]/[I]/[?]).
7. Write the dossier (`projects/ref-<slug>/REVERSE.md`) + machine-readable `analysis/`. Tools: `tools/reverse/`.

## What Reverse 001 (software-feature promo, 41.8 s) taught — reusable rules
* One UI object per shot, hero centred at 40–55 % height, lower third left to glow. Entrances from **below**, `power2.out` 0.33–0.45 s
  (small) / `power3.out` 0.5–0.65 s (large), 100–220 px travel. Camera pushes on 3D screens: `power2.inOut` 0.9 s (1.0→1.8×) or `power2.in`
  dive. Nothing static > 0.3 s: land, then drift in the entry direction.
* A **cursor performs each action** (arc paths, ease-in-out, 0.1–0.6 s dwell, reaction on the dwell's last frame).
* **Word-wave highlight** (pale mint, ~3 letters wide) moves through the spoken line; active line 100 %, others 30 %.
* Cuts are narration-driven, hidden by 1–2 frames of directional blur, with the SFX on the cut frame (≤ 0.1 s before);
  **music sections** (kick enters, chord stabs) are aligned to the biggest cuts even though cuts are not on the beat.
* Ground = rotating light gradient (~1 turn / 10 s) over navy, light from the bottom; ground swaps are transitions.
* Loudness −14.3 LUFS, TP −0.4 dBTP (we keep ≤ −1 dBTP).
Full numbers: `projects/ref-highlevel-events-001/REVERSE.md`.
