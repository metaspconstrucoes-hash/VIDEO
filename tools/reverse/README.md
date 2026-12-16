# tools/reverse — measuring a reference video (frames → numbers)

Scripts written during Reverse 001 (projects/ref-highlevel-events-001). They expect the **current directory = a work
folder** that holds `frames/f0001.png …` (1-based, from `ffmpeg -i ref.mp4 -vsync 0 frames/f%04d.png`) and write their
JSON/PNG next to it. Frame numbers in the outputs are 0-based (`f = file number − 1`; t = f / fps).
Edit the hard-coded frame ranges / ROIs at the bottom of each script for a new video (they are the Reverse 001 values).

| Order | Script | Does | Needs |
|---|---|---|---|
| 1 | `cuts.py frames diffs.json` | frame diff + histogram distance, lists cut candidates | opencv |
| 2 | `sheet.py out.jpg cols tile_w f1 f2 …` | labelled contact sheet of chosen frames (LOOK at them) | opencv |
| 3 | `homog.py` | SIFT+RANSAC camera track per segment (accumulated homography H per frame) | opencv |
| 4 | `track.py` | track chosen objects (anchor frame + ROI) forward & backward → quad corners per frame | opencv |
| 5 | `objcurves.py` | cx, cy, scale, rotation curves from the quads (+ PNG) | matplotlib |
| 6 | `ease_fit.py` | fits GSAP-style eases + free cubic-bezier to a move; prints best family and duration | scipy |
| 7 | `cursor.py` | colour-key cursor tracker + runs/dwell detection | opencv |
| 8 | `wave.py`, `words.py`, `green.py` | highlight-wave / word-appearance timing by pixel statistics | opencv |
| 9 | `h2css.py` | homography → CSS `matrix3d()` (validated in Chromium: ≤ 0.5/255 error vs OpenCV) | numpy |

Audio (inline in REVERSE.md §4, reproduce with librosa): kick band 35–120 Hz envelope → brute-force bpm/phase comb (110–140 bpm,
0.02 step); HF 6–15 kHz transient list; mel-spectrogram with cuts overlaid.

Validation recipe (always do it): (1) draw tracked quads over frames and look; (2) warp a late, large-scale anchor frame
by the track and compare to real frames with a 2 px blur (Reverse 001: 30.5 dB vs 13.9 dB baseline); (3) round-trip
through `h2css.py` in Chromium.

Pitfalls found: `fromTo` first frames of an entrance are blurred (tracker fails → drop them); anchor on a *sharp* frame; a
colour-key cursor detector also fires on logos with the same blue (restrict by time windows); HF-transient detectors are
swamped by speech sibilants (use stems or only trust huge transients on cut frames).
