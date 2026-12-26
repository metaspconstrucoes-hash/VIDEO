# Reverse 002: Instagram architecture reel (Oslo Opera House), 11.0 s, 720x1280, 30 fps

Source (study only, not committed): `/tmp/claude-0/s/664154073996/scratchpad/ref/short/src.mp4`; frames in the same folder (`frames/f0001.png...`, 330 frames; numbers below are 0-based f = file-1, t = f/30).
Confidence tags: [M] measured, [V] validated, [I] inferred, [?] unknown. Scripts here: `cuts.py` (diff+histogram cuts), `camera.py` (SIFT partial-affine chain per clip). Raw outputs: `shots.json`.

## 1. Structure in one line
8 hard-cut handheld clips (0.77-1.0 s each, 7.0 s) with a persistent top-right "social bug" (Instagram glyph + handle), a caption on the first 2.5 s, then a 4.0 s end card (the last clip frozen, darkened to 24.7 %, big glyph + handle with a scale pulse). No transitions, no zooms, no grade: all polish comes from overlays, rhythm and sound.

## 2. Cut list [M][V]
Frame diff (mean abs luma, 180x320) spikes of 35-81 vs median < 1; histogram distance 0.50-0.81. I looked at +-2 frames around every cut (contact sheet): all are single-frame hard cuts, no blur, flash, dip or zoom frames.

| # | f0-f1 | t0 - t1 (s) | frames | dur s | content |
|---|---|---|---|---|---|
| 1 | 0-27 | 0.000-0.933 | 28 | 0.933 | Opera from fjord, wide, water foreground |
| 2 | 28-50 | 0.933-1.700 | 23 | 0.767 | glass+gold wing close, birds |
| 3 | 51-74 | 1.700-2.500 | 24 | 0.800 | walking up marble roof towards glass wall |
| 4 | 75-99 | 2.500-3.333 | 25 | 0.833 | ramp beside glass facade, person+pram |
| 5 | 100-123 | 3.333-4.133 | 24 | 0.800 | roof crest against clouds |
| 6 | 124-153 | 4.133-5.133 | 30 | 1.000 | high angle over plaza, harbour, city |
| 7 | 154-180 | 5.133-6.033 | 27 | 0.900 | interior timber wall + angled glass |
| 8 | 181-209 | 6.033-7.000 | 29 | 0.967 | dusk exterior, blue hour (freeze-like) |
| end | 210-329 | 7.000-11.000 | 120 | 4.000 | clip 8 still, darkened, end card |

Pacing [M]: 7 cuts in the 7.0 s body (1.0 cut/s), mean shot 26.25 frames = 0.875 s (range 0.77-1.0), no two equal lengths (23, 24, 24, 25, 27, 28, 29, 30 frames): a hand-cut, not a metronome. Order = wide establishing -> details -> human scale -> sky -> aerial -> interior -> dusk "closer" (dark, so the darkening on the end card reads as a continuation). Each clip is vertical 9:16 footage already; no re-framing.

Camera [M]: SIFT partial-affine chain per clip: scale 1.000 +-0.006 and rotation < 0.3 deg in every clip (no digital zoom/punch-in). Residual handheld drift over a whole clip: clip1 (-4.7,+3.7) px, c2 (-0.3,+4.7), c3 (+7.3,+13.4), c4 (-11,-9.4), c5 (-18.2,-1.4), c6 (-1.1,+1.6), c7 (-6.8,+2.7), c8 (+0.8,-0.4), end card (<0.1). I.e. the "camera move" is just the phone; the reel does no Ken Burns. (Clips 1-2 have natural bird/water motion; clip 8 is practically a still.)

## 3. Text and icons

### 3.1 Caption "Norway's most unconventional Opera House" [M]
- Visible f0-f74 (0.00-2.50 s), i.e. across clips 1-3, removed on the cut f75. No entrance animation (full strength on frame 0; the 3-frame difference at the start is footage), no exit animation.
- Single line, sentence case, typographic apostrophe, no trailing full stop. Bbox x 104-615 (width 512 px = 71.1 % of W), centred (cx 359.5 = 49.9 %). Vertical: ink y 540-562 (ascender top to descender), cap height 18 px, centre line y~551 = 43.0 % of H. Font size ~25 px = 3.5 % W (cap ratio ~0.72).
- Look: geometric/neo-grotesque sans, medium (not bold) weight, slightly open tracking (+0.01 em), round bowls: Instagram's own caption face (a Sans like Inter Medium / Instagram Sans is the right substitute). Colour pure white (255). Shadow: hard dark drop, dy ~ +2 px, dx ~ +1 px, near zero blur, colour ~(53,40,28) over blue sky (black at alpha ~0.7). Visible in profile as a dark 2 px line under each stem.
- Sits over sky/water/glass with no scrim; legibility comes only from the shadow. Over the bright marble (clip 4+ it is gone) it would fail.

### 3.2 Top-right "bug": Instagram glyph + handle [M]
- Glyph bbox x 632-666, y 299-333 (34x34 px = 4.7 % W), centre (649,316) = (90.1 %, 24.7 %). Handle "@ARCHITECTURE_HUNTER" bbox x 515-666, y 358-371, right-aligned to the glyph's right edge (x=666 = 92.5 % W), cap height 13 px (1.0 % H), width 151 px (21 % W), centre y 28.5 %. Condensed grotesque, uppercase, medium-bold (Instagram-Sans-Condensed look; Bebas/Oswald-like), white, underscore kept, tracking about 0. No shadow measurable (glyph profile: bg 118 -> ring 250; dip <= 5 % just outside).
- Entrance (stepped at ~20 fps: pairs of identical frames f6=f7, f9=f10, f18=f19, f21=f22): glyph f6 ghost rounded-square only, scale 0.88, alpha ~0.5; f8 scale 0.94, alpha ~0.65; f9 full alpha, scale 1.0 with the ring circle; f12 the dot appears (+4 % size overshoot: bbox 631-666 at f12). So t=0.20-0.30 s, a 4-frame pop-in/build of the glyph itself. Handle fades in f17-f24: alpha 0.28, 0.66, 0.66, 0.77, 0.90, 0.90, 0.96, 0.99 (ease-out, ~0.23 s, no travel), start 0.57 s.
- Stays on the screen through f209 (all 8 clips, never repositioned). Hard removed on the end-card cut f210.

### 3.3 Glyph colour: white -> gradient -> white (this is the "magenta" change) [M]
Ring-pixel colour per frame (mean RGB of the glyph mask):
- white (236,248,252) from f12; slight shift to (242,249,251) f30-50 (background-dependent, soft anti-aliasing).
- f62-f75: linear crossfade white -> Instagram conic gradient over 13 frames (0.43 s). Saturation 20 -> 225 (f52-62 flat 20, f75 225). The gradient is complete exactly on the cut f75.
- f75-f127: gradient held 52 frames (1.73 s); gradient is a conic (orange / red / magenta / violet) that ROTATES clockwise: violet-hue centroid angle +12 deg (f76), +39 (f84), +107 (f96), +150 (f108), +178 (f116), -167 (f120), -123 (f128): ~4.2 deg/frame = ~126 deg/s = one turn per ~2.9 s. Orange centroid: -140 deg (f76) -> +73 (f128), same rate.
- f127-f140: gradient -> white crossfade, 13 frames, back to white (244,242,240) and stays white through f209.
- On the end card the same 13 / 52 / 13 pattern repeats: white f210-221, gradient in f221-f234 (saturation 4,5,17,17,31,69,69,88,120,121,143,175,175,196,236), held f234-f286, out f287-f299 (230 -> 4), white f299-f329. Timing tied to sound (section 5).
Rule: the colour reveal is a 13-frame linear tint crossfade of a rotating conic gradient, 78 frames total per "pulse", twice in the film.

### 3.4 End card [M][V]
- Darkening: hard 1-frame step on f210, no ramp, no blur. Per-channel regression f209->f210: k = 0.247/0.247/0.243, offset ~0 => multiply by 0.247 (= black overlay alpha 0.753; equivalently brightness x0.25). Validation: frame f209 x0.247 vs real f210 (outside the glyph areas): PSNR 46.7 dB (x0.20: 36.7, x0.30: 33.8). Normalised Laplacian variance 0.120 -> 0.131 (no blur added). Background of the end card is a still: mean abs diff f210 vs f329 = 2.1 (lower half; sensor noise) while the same dark area before darkening drifted 4.6.
- Top-right bug disappears on the same frame as the darkening (they are not carried over).
- Big glyph: centred x 49.9 %, y 47.9 % (centre px 359.5, 612.5), 96 px square (13.3 % W) final. Appears already on f210 (frame 0 of the card) at 0.98, then scale pulse: f210 0.98, f212 0.99, f213-214 1.01, f215 1.03, f216-217 1.09 (peak, 105 px), f218 1.03, f219-221 0.90 (86 px trough), f222-224 0.93-0.96, f225-227 1.0 (settled). I.e. pop to 1.09 over 0.2 s, drop to 0.90 at 0.3 s, ease to 1.0 by 0.5 s: damped-spring-like. (Stepped ~20 fps.)
- Handle: "@ARCHITECTURE_HUNTER" bbox 223-495 x 716-740 (272 px = 37.8 % W; cap height 24 px = 1.9 % H; font ~34 px condensed), centred x 49.9 %, y 56.9 % (gap 56 px between glyph bottom 660 and handle top 716). Appears at f216 at alpha 1 and scale 1.10 (300 px wide), 0.90 at f219-221 (246 px), 0.93 f222, 0.96 f224, 1.0 f225: the same pulse as the glyph (shared keys 1.10 -> 0.90 -> 1.0 on f216/219/225) but starting 6 frames (0.2 s) later. Colour white, no gradient.

## 4. Grade / look [M][I]
Footage is the phone's native HDR look (p1 ~ 3-17, p99 ~ 208-253, std 42-73 luma, mean saturation 42-119/255 depending on clip). No LUT, no vignette beyond the content (centre/edge luma ratios vary 0.63-2.5 with the scene), no grain/overlay, no blur. Only added darkness is the end-card x0.247. Colour continuity comes from blue sky/water in 5 of 8 clips. Hard sharpening visible (halo near high-contrast edges) is the platform's compression.

## 5. Audio [M]
- AAC mono-like (analysed as mono), 9.194 s inside an 11.0 s video: sound ends at f276 (9.19 s); the last 1.8 s of the end card is silent.
- Loudness (ebur128): integrated -12.5 LUFS, LRA 3.1 LU, true peak +0.1 dBFS (hot, slightly clipped; volumedetect max 0.0 dB, mean -14.9 dB). We target -14 LUFS / <= -1 dBTP.
- Content: music only, no voice (spectral energy: 20-120 Hz 38.8 dB, 120-500 Hz 39.9, 500-2k 33.1, 2-8k 6.6, 8-11k -8.3; centroid 808 Hz): a bass-heavy, dull, low-passed beat (Instagram-library-style loop), 129 bpm by beat_track (onset grid ~0.465 s; kick comb-fit gave a weaker 122 bpm [?]).
- Level path: starts at -31 dB (0-0.3 s fade-in), climbs to -25 .. -15 dB over 0.3-4.5 s, peak -13 dB at 4.8 s, falls from 5.7 s (-19 dB) to -36 dB at 6.9 s (a 1.3 s fade-out that ends exactly as the picture goes dark), then 7.00-7.33 s DIGITAL SILENCE (0.33 s, f210-f219), then at 7.35-7.40 s (f220.5-222) a big impact/sting to -4 dB, sustained -4 .. -13 dB until 8.1 s (a bass-rich "hit + tail"), decays to -65 dB at 8.8 s, off at 9.19 s.
- Sync: the picture cut to the end card (f210) is simultaneous with the music dying; the sting at 7.37 s coincides with the gradient crossfade start (f221/222, saturation 5 -> 17) and with the end of the glyph's pulse trough (f219-221). Cut frames vs beat grid (122 bpm fit): offsets -99, +176, -7, -156, +152, +169, +87, +70 ms (random within +-0.17 s) => cuts are NOT beat-locked [M]. They are on a ~0.8-0.9 s rhythm (~1.8 beats at 129 bpm). Onset-strength peaks near cuts: only f154 (5.13 s) is above 3 (3.7 vs mean 0.9) [M]; f28 2.9; rest ~1.5-2.
- No separate SFX on cuts (no HF transients on cut frames) [M].

## 6. What makes it feel professional [I]
1. Clip lengths 0.77-1.0 s: fast enough to feel edited, long enough to read the picture; uneven by +-2 frames so it does not feel mechanical.
2. Hard cuts only; variety comes from camera height/angle/subject (wide -> detail -> human -> sky -> aerial -> interior -> dusk).
3. One constant UI "bug" (glyph + handle) anchors identity and gives a persistent colour accent; it animates twice (colour pulse) so the eye is led to the end card.
4. Sparse type: a single caption, 3.5 % W, only while the story is established (first 2.5 s).
5. The end card is the last picture frozen and dimmed (not a new background), so it is a hold, plus a springy pop of icon and handle and a colour pulse landing on the music sting after 0.33 s of silence: contrast = emphasis.
6. Music dying into silence before the end card then a sting is the strongest piece of sound design.

## 7. Validation done
- Cut list cross-checked by diff spikes, histogram distance and visual contact sheets of f-2..f+2 (all 8 cuts).
- Darkening factor reproduced by prediction (PSNR 46.7 dB vs 33.8-36.7 for wrong factors).
- Camera drift from SIFT chain (inlier-based RANSAC, overlay regions masked); scale ~1.0 confirmed visually by the sheets.
- Glyph gradient timings from per-frame mask statistics (same mask each frame, f30 white reference), rotation by hue-centroid angles; end-card pulse sizes by thresholded bbox (+-1 px, so scale keys +-0.01).
- Not done: pixel-overlay reconstruction of the caption font; exact typeface (no font match tool). Font identities are looks, not identifications [?].
