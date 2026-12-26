# REVERSE — Architecture documentary (Churchill quote opener), 92.9 s

Source (study only, not in repo): 1280x720, 30 fps CFR, 2787 frames, H.264 + AAC 48 kHz stereo.
Frames dumped to `/tmp/claude-0/s/664154073996/scratchpad/ref/churchill/frames/` (outside the repo). Scripts: `analysis/*.py`, data: `analysis/*.json`, `analysis/mel.png`.
Confidence tags: [M] measured, [V] verified visually on contact sheets, [I] inferred, [?] not verifiable.
Frame numbers are 0-based, t = f/30. A shot's `f0` is its FIRST frame.

## 0. Headline: this is NOT a motion-graphics film
It is a plain, locked-off documentary edit: 16 hard cuts (17 shots), **zero** transitions, **one** text element (two name straps, on a single shot), no title card, no end card, no logo, no letterbox, no fades, no film overlay. All the "design" is in shot choice, shot order, real camera movement and audio. A METASP version must therefore be built from real footage/renders with real camera moves; digital animation is secondary.

## 1. Shot list (16 cuts, 17 shots) [M]+[V]
Cut detection: mean abs frame diff on 160x90 luma + histogram distance. All 16 cuts are single-frame spikes (diff 50-107 vs median 0.53, 95th pct 5.4). No sustained diff ramp anywhere that would mean a dissolve (the only mid-level diff runs, 51-55 s and 70-72 s, are sketchbook pan / hand motion, checked visually). First 3 frames and last frames are full brightness (no fade in/out). Rows 0-6 px and 714-720 px are content (no black bars).

| # | f0-f1 | t0-t1 (s) | dur | type | camera |
|---|---|---|---|---|---|
| 1 | 0-122 | 0.00-4.10 | 4.10 | aerial top-down, canopy + house | drone drift, scale 1->1.058 linear |
| 2 | 123-234 | 4.10-7.83 | 3.73 | forest approach to house (low walk/FPV) | forward move, house 1->~1.25-1.37 (direct SIFT 1.25, chained 1.37), linear |
| 3 | 235-361 | 7.83-12.07 | 4.23 | exterior detail, round window | drone slide: 1->1.10, content shifts +7% x, -4.7% y, linear |
| 4 | 362-642 | 12.07-21.43 | 9.37 | interior reveal (skylight -> chairs/bed) | tilt-down ~0.78 H plus pull to ~0.76 scale, handheld/gimbal |
| 5 | 643-807 | 21.43-26.93 | 5.50 | interior bedroom wide | near static, scale 0.984, dy -3% |
| 6 | 808-1068 | 26.93-35.63 | 8.70 | interview wide, **name straps** | static tripod |
| 7 | 1069-1123 | 35.63-37.47 | 1.83 | interview close two-shot | drift out 0.972 |
| 8 | 1124-1220 | 37.47-40.70 | 3.23 | interview wide (no names) | static |
| 9 | 1221-1443 | 40.70-48.10 | 7.43 | interview medium two-shot (book) | slow drift 0.975 |
| 10 | 1444-1663 | 48.13-55.43 | 7.33 | sketchbook, B/W watercolour, pan reveals model | pan: content moves left 49.8 % of width, ease-in |
| 11 | 1664-1786 | 55.47-59.53 | 4.10 | sketch 1 (pencil + yellow-green) | push 1->1.026, ease-in |
| 12 | 1787-1931 | 59.57-64.37 | 4.83 | sketch 2 (watercolour round window) | push 1->1.026, ease-in |
| 13 | 1932-2084 | 64.40-69.47 | 5.10 | interview wide (hands on model) | static |
| 14 | 2085-2244 | 69.50-74.80 | 5.33 | interview close, handling model | handheld, 0.97 |
| 15 | 2245-2379 | 74.83-79.30 | 4.50 | interview wide (model to face) | static |
| 16 | 2380-2602 | 79.33-86.73 | 7.43 | model macro (3D-printed cube), shallow DOF | slider dolly-in + parallax, 1->~1.44 |
| 17 | 2603-2786 | 86.77-92.90 | 6.13 | closing exterior, drone | push 1->1.078, dx +3.9 % |

(`shots.json` carries the same data; shot ids are 1-based there.)

Transition at every boundary: **hard cut, 0 frames** [M]. No dip, dissolve, wipe, blur, whip, flash. 16 cuts in 92.9 s = 10.3 cuts/min; average shot length 5.46 s; median 5.1 s; range 1.83-9.37 s. Pattern: establishing (3 aerial/exterior shots, 4.1+3.7+4.2 s) -> interior (9.4+5.5) -> interview block (wide 8.7 / close 1.8 / wide 3.2 / medium 7.4) -> sketches (7.3+4.1+4.8) -> interview (wide 5.1 / close 5.3 / wide 4.5) -> model (7.4) -> closing exterior (6.1). Rule: never two similar shots in a row; the interview alternates wide/close; inserts (sketches, model) illustrate what is being said.

## 2. Camera moves [M] (analysis/camera.py chained LK+RANSAC similarity; direct.py SIFT)
* Drone shots (1, 3, 17) and the forest approach (2): **constant velocity** (best-fit ease exponent n=1.0-1.1, RMSE 0.006-0.009 of normalised progress, i.e. linear). Totals: scale +5.8 %, +10 %, +7.8 %.
* Flat artwork (sketchbook, shots 10-12): true 2D moves, **ease-in only** (accelerating, no settle): t^1.4 (pan, RMSE 0.019), t^1.7 (sketch 1, RMSE 0.010), t^1.4 (sketch 2, RMSE 0.013); a linear or ease-in-out model fits far worse (RMSE 0.08-0.14). Last-third speed is 1.3-1.5x average, first-third 0.4-0.7x, so each move is cut off at full speed by the next cut. Total push only +3.1 % over 4-5 s: very gentle. Pan covers half the frame width in 7.3 s.
* Interview wide shots (6, 8, 13, 15): static, scale drift < 0.2 %. Close/medium (7, 9, 14): 2.5-3 % drift, handheld character.
* Model macro (16): slider move, 3D parallax (a 2D scale model explains little); rack of shallow DOF keeps the cube sharp.
* Live-action shots contain 3D parallax; a single 2D similarity transform only raises PSNR by ~0-1 dB there (see validation). Digital Ken-Burns is therefore only a valid substitute for the flat artwork shots.

## 3. On-screen text [M]
Only two strings, both inside shot 6 (f808-f1068, t 26.933-35.633, 8.70 s):

| | Left strap | Right strap |
|---|---|---|
| line 1 (name) | `Steven Holl` | `Dimitra Tsachrelia` |
| line 2 (role) | `Principal Architect` (italic) | `Associate Architect` (italic) |
| left edge x | 138 px (10.8 % W) | 736 px (57.5 % W) |
| name baseline y | 362 px (50.3 % H); cap height 26 px | same |
| role baseline y | 387 px (53.75 % H); cap/ascender 17 px | same |
| block bbox | x 138-319 (181 px), y 335-388 | x 736-1028 (292 px), y 320-390 |

* Font: high-contrast old-style serif, Garamond family look (Adobe Garamond Pro / EB Garamond), name in Regular roman, role in Italic. Case: Title Case. Tracking: normal (0). Size estimate from cap-height / 0.65: name ~40 px (5.6 % of frame height), role ~27 px (3.7 %). [I from M]
* Colour: near-white, mean (252, 254, 248) with a soft dark drop shadow (visible on bright floor; ~2 px offset, ~4 px blur, estimated ~45 %) [I]. Alignment: both lines left-aligned to the block's left edge. Each strap sits beside its person (on the empty window glass/wood next to them), vertically centred on the frame middle (46.5-54 % H).
* **Animation: none.** The white pixel count is identical on the first frame of the shot (f808: 684 px >228) and 8 frames later; it is 0 on f807. It disappears on f1069, the first frame of the next shot. The straps are hard-on / hard-off with the cut, no fade, no slide, no scale. Screen-locked while the picture is static. [M]
* No other text: no title, no quote text for the Churchill VO, no captions/subtitles, no end card, no logo/watermark [V, 1 s contact sheets + denser frames].
* The straps do NOT reappear when the same interviewees appear later (shots 8, 13, 15) or in the close-ups.

## 4. Colour grade [M]/[V] (analysis/grade.json)
* Natural, warm-neutral, mildly filmic. No LUT-like teal/orange push; no crushed blacks: p1 luma 5-17 on live action, p99 210-255.
* Interior timber shots (4, 5, 6, 8, 13, 15): mean RGB ~ (145,125,100)-(156,136,110), saturation ~100-120/255, warm honey wood against cool green window light. Forest shots: green-dominant (63,86,35) on aerial; shaded woods (50,56,42), luma 53 (darkest shot). Exteriors with the white house: neutral (127,130,121)-(126,125,114), low sat 54-57. Sketch shots: nearly monochrome white paper, luma 197-227, sat 6-22 (page-white), with yellow-green and orange accents (shots 11, 12). Sketchbook shot 10 on black spiral book: sat 20.
* Interview skin tones natural, shallow DOF (f/2-ish bokeh, green background in close-ups).
* Vignette: none applied. Corner/centre luma ratio 0.4-1.56 is scene content (checked on static shots 6 vs 8: 0.86 vs 1.04, no consistent roll-off). Letterbox: none. Overlay/grain: none detected beyond camera noise/compression [?].
* Matching between shots is by choice of footage (all same daylight look), not by a visible shot-matching grade [I].

## 5. Audio [M] (analysis/audio.py, mel.png, speech_segs.json)
Integrated -17.5 LUFS, LRA 9.2 LU, true peak -2.8 dBFS (louder than our -14/-16 targets by 3.5 LU; for us: master -14 social / -16 web, TP <= -1).

| Section | Content | Loudness |
|---|---|---|
| 0.0-4.1 (shot 1) | drone/pad bed (tonal harmonics 40-300 Hz) fading in from -32 dB RMS, no voice | -19.4 LUFS-I, TP -8 |
| 4.45-19.25 (shots 2-4) | **voice-over** (the Churchill quote narration), ~9 phrases, over the same low pad / room tone | -17.1 LUFS, TP -3.1 |
| 19.3-27.1 (shots 4 end, 5) | no voice, **sparse music: single piano-like notes start at 21.5 s exactly on the cut** (f643), plus ambience | -25.7 LUFS |
| 27.13-85.4 (shots 6-16) | interview **synchronous speech** (single continuous room tone, no music under it), 35 phrases | -17.1 LUFS, TP -2.8 |
| ~86.0-92.9 (end of shot 16 and shot 17) | speech ends 85.4; sustained **pad drone starts ~86.0, 0.77 s BEFORE the cut to the closing exterior (f2603)**, then runs to the end; steady, no fade-out detected (level -33 dB RMS at 92 s vs -33.4 at 90 s) | -28.0 LUFS |

* Tempo: no beat-driven music; librosa's 152 bpm is speech rhythm, not a grid. Music is ambient pad + sparse piano, not cut-synced except one cue at 21.43.
* No SFX/whoosh at any cut (no HF transient on cut frames beyond speech). No ducking move needed: music and voice never overlap in full level (music is silent under speech, or the pad sits ~-25 LUFS below).
* Audio/picture relation: 10 of 16 cuts fall inside a pause between phrases (+-0.1 s) of the speech track (12.07, 26.93 (voice 27.13), 35.63, 40.70, 48.13, 64.40, 69.50, 74.83, 79.33, 86.77); 3 cuts happen on a phrase onset/offset (35.63 on start, 55.47 on end, 64.40 on start); 4.10 leads the VO start (4.45) by 0.35 s; 7.83, 37.47 and 59.57 cut mid-speech (picture changes under continuing sound, J/L style); 21.43 cuts with the first music note. [M]
* VO-over-b-roll (0-20 s) tells the "thesis"; picture carries the audience from sky to house to interior while the quote is spoken. Then the music-only breather (19.3-27) is the only silence in the film.

## 6. Edit structure (story beats)
1. **Hook 0.0-4.1** aerial, pad only: what we are looking at, no words for 4.4 s.
2. **Thesis 4.1-19.3** VO quotes Churchill, three approach/exterior shots then the interior reveal (9.4 s, the longest shot, to give the quote room).
3. **Breather 19.3-26.9** music-only bedroom wide with the first note on the cut; no voice for 7.6 s.
4. **Authority 26.9-48.1** interview block, names shown once (8.7 s), then close-ups alternate (wide/close/wide/medium).
5. **Proof 48.1-64.4** sketches (pan then two slow push-ins) while the architect talks: the idea made visual.
6. **Explanation 64.4-79.3** interview wide/close/wide with the physical model handled.
7. **Payoff 79.3-86.8** model macro, speech finishes.
8. **Outro 86.8-92.9** return to the house exterior with pad only (bookend: opens and closes on the same exterior).

## 7. Validation done
* Cuts: 16 diff spikes, all single-frame; each contact-sheet row (1 s interval, 4 sheets) and a first/mid/last sheet per shot (`/tmp/.../sm/shots0.jpg`, `shots1.jpg`) viewed; every spike is a real content change, no ghost/dissolve frames, no fade at frame 0 or 2786.
* Text: pixel-level whiteness mask on both ROIs for f790-f1240: on at f808, constant count (684 +-35), off at f1069; position bbox stable to +-2 px for the left strap over the whole shot; 4x crop viewed to read the strings and font.
* Camera model: reconstruct a mid-shot frame by warping the shot's first frame with (a) no move, (b) linear scale/translation from first->last, (c) per-frame measured track; PSNR vs real frame (2 px blur, 640x360, mean over 25/50/75 % points):

| shot | none | linear | measured |
|---|---|---|---|
| 11 sketch 1 | 28.4 | 28.2 | **39.4** |
| 12 sketch 2 | 27.6 | 32.8 | **38.3** |
| 10 sketch pan | 9.5 | 10.3 | 14.1 |
| 1 aerial | 17.7 | 17.7 | 17.7 |
| 2 forest | 16.7 | 17.4 | 17.4 |
| 3 exterior | 16.3 | 16.1 | 15.9 |
| 17 closing | 12.1 | 12.6 | 13.0 |
| 16 model | 13.5 | 13.5 | 15.0 |

Result: flat sketches are reproduced to 38-39 dB (the 2D camera model is right, and the non-linear ease matters: linear gets 28-33 dB); live-action shots do not rise above baseline because they are 3D parallax (drone/dolly), so the numbers there are a measurement of the camera path, not a reproducible 2D transform. The sketch pan (shot 10) only reaches 14 dB because the new page enters (content not in the first frame).
* Not done / caveats: the film was not re-rendered here (no source footage permitted to be reused; the template is a spec). Font identity is a visual guess [I]. Audio sections were classified from spectrogram + band energy, nothing was listened to [I].

## 8. Five rules to carry over
1. Hard cuts only; shot variety does the work. 5.5 s average, longest on the thesis.
2. Real camera movement (drone/dolly/slider) at constant velocity; ease-in (t^1.4-1.7) for 2D moves on flat artwork, never ease-out.
3. Text is rare: one strap pair, once, 8.7 s, hard-on/hard-off, serif, no animation.
4. Cut in speech gaps; let sound lead (J-cut) into the final exterior.
5. Silence is a beat: one 7.6 s music-only breather and a pad outro; interview carries no music underneath.
