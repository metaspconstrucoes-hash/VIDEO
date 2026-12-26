# TEMPLATE: "Reel de clips rápidos" (fast-cut architecture reel) for METASP

Derived from Reverse 002 (`REVERSE.md`, numbers in `shots.json`). Rebuild with METASP's own project renders/clips ONLY (never the reference footage, its handle, its audio). Canvas 1080x1920 (9:16, 30 fps); all px below are for 1080 wide (reference 720 x 1.5).

## 0. Hard rules
- Only real METASP renders / clips / photos supplied by the owner. No stock. Never the folder "ADD - apagar estes".
- Text in Portuguese of Angola, pre-1990 spelling (projecto, arquitectura, acção, contacto).
- The credit element is NOT an Instagram handle. It is the METASP wordmark, small, top-left (section 4). No email, no website, no address ever. The only contact allowed anywhere is `WhatsApp +244 947 923 813` (only on the end card).
- Invent nothing (no prices, years, counts).

## 1. Timeline (default 11.0 s; scale only the clip count)
| time | what |
|---|---|
| 0.00 | clip 1 starts on frame 0 (the hook is the picture: best wide render) |
| 0.20-0.30 | wordmark pops in (4 frames) |
| 0.57-0.80 | wordmark tag/second line fades in (optional, see 4) |
| 0.00-2.50 | caption visible (3 clips) |
| body | N = 7-9 clips, hard cuts, 0.77-1.0 s each (rule 2) |
| body end | duration of the last clip + dark end card |
| +0.00 | end card: hard darken x0.247 of the LAST clip frame (freeze) |
| +0.20 | wordmark-big pops (scale pulse) |
| +0.37 | colour pulse starts together with the music sting |
| +4.00 | end of video |

## 2. Slots and per-clip duration rule
Slots (in this order; use fewer clips by dropping from the middle, never the first or the last two):
1. `S1 establishing`: the whole project, wide exterior, hero angle. 0.93 s.
2. `S2 detail`: material/façade close. 0.77 s.
3. `S3 human scale`: a view that suggests walking/moving (render with people or a path). 0.80 s.
4. `S4 angle`: another exterior angle. 0.83 s.
5. `S5 sky/volume`: low angle against sky, roof line. 0.80 s.
6. `S6 aerial`: high angle/plan view of the site. 1.00 s (the longest, the "breath").
7. `S7 interior`: interior render. 0.90 s.
8. `S8 closer`: the most beautiful dusk/night render (it will be frozen and dimmed). 0.97 s.
Duration rule: `dur_frames = 23..30`, no two neighbours equal, mean 26 frames (0.87 s); the longest clip is #6 (30 f). Formula for a different clip count N: total body = 0.875 s x N; give frames from the list [28,23,24,25,24,30,27,29] repeating the pattern, trim from the middle. Never exceed 1.0 s except if a clip must show a slow reveal.
Clips are used as shot: 9:16 crops (use `focus` to keep the subject), scale 1.00, NO Ken Burns/zoom (the reference has none; a drift of <= 1.5 % over the clip is acceptable for stills only: `motion:"dolly", amount 0.1`).
Cuts: hard, 0 frames. No fade, no blur, no flash. Do not align cuts to beats (offset up to +-0.17 s is the reference behaviour); prefer to land the CUT TO THE END CARD on a bar line if the music has one.

## 3. Caption spec (the only headline)
- Text: one line, <= 7 words, sentence case, no full stop, PT-AO. Example: «O projecto mais ousado da Huíla» only if the owner gives that claim; otherwise a neutral line from the script (e.g. «Moradia T4 no Lubango»).
- Visible 0.00-2.50 s (78 frames, f0-f74), hard on/off (no animation, present on frame 0, removed ON the cut f75).
- Font: Inter Medium (500), 37.5 px at 1080 W (3.5 % W), tracking +0.01 em, white #FFFFFF, centred x = 50 %, vertical centre y = 43 % (825 px of 1920). Cap height 27 px.
- Shadow: `0 3px 0 rgba(0,0,0,0.0)` NOT used; use text-shadow `1.5px 3px 0.5px rgba(10,14,28,0.7)` (hard, near-zero blur). No scrim, no box. Max width 71-80 % W (if longer, 2 lines is a failure: shorten the text).
- Only choose a clip for slots 1-3 where the text zone (y 38-48 %) is not bright white.

## 4. Handle / credit element: METASP wordmark top-left
Reference: glyph 4.7 % W + condensed handle, top-right at (90 %, 24.7 %). METASP replacement, minimal:
- `metasp-wordmark.svg` (brand folder, white version), height 28 px at 1080 W (cap ~20 px), left edge x = 8 % W (86 px) and top-left safe: y = 11 % H (211 px) (below Instagram's top UI; same band as the reference bug, mirrored). Opacity 0.95, no shadow, no box. Optionally a tiny line "ARQUITECTURA · ENGENHARIA" in Inter Tight 600 uppercase, 16 px, tracking +0.12 em, 0.7 opacity, 20 px below it (omit if in doubt).
- Entrance: wordmark at t = 0.20 s: 4 frames stepped (alpha 0.5/0.65/0.85/1.0 at scale 0.88/0.94/0.98/1.0, ease out), then static through the whole body, on every clip. Second line fades in 0.57-0.80 s (alpha 0, .28, .66, .77, .90, .96, 1 over 8 frames).
- Colour pulse (replaces the Instagram gradient): wordmark crossfades from white to METASP accent (brand.json primary) over 13 frames, holds 52 frames, back to white over 13 frames. Start 13 frames BEFORE a cut so the full colour arrives on the cut: start t = 2.07 s, full at 2.50, hold to 4.23, white at 4.67. Optional slow rotating conic gradient is NOT needed.
- Removed on the cut to the end card (hard).

## 5. End card spec
1. Hard cut at the end of S8: show the LAST frame of S8 frozen (still), multiplied by 0.247 (black overlay `rgba(0,0,0,0.753)`), no blur, 1-frame step, no ramp.
2. Logo (`metasp-mark.svg` or the full white logo) centred at (50 %, 47.9 %), width 13.3 % W (144 px at 1080). Present from frame 0 of the card at 0.98, then scale keys: 0.98 @0 f, 1.09 @6 f, 0.90 @9 f, 1.0 @15 f (spring-like, step at 20 fps). 
3. Under it a 1-line text at (50 %, 56.9 %) (gap 56 px at 720 = 84 px at 1080 from the logo's bottom): `WhatsApp +244 947 923 813`, Inter Tight 600 uppercase, 34 px x1.5 = 51 px, white, tracking +0.04 em; appears at +6 frames (0.2 s) at alpha 1 with scale keys 1.10 @0, 0.90 @3, 1.0 @9 f. (the card is the ONLY place the contact appears).
4. Colour pulse on the logo: white -> accent over 13 frames starting at card + 11 f (0.37 s), hold 52 f, back to white 13 f.
5. Hold to the end: card duration 4.0 s total.

## 6. Audio rules
- Music only (licensed/owner music; default instrumental supplied by the owner), no voice, mono-compatible.
- Level: -14 LUFS integrated, true peak <= -1 dBTP (reference is -12.5 / +0.1: too hot).
- Shape: 0.3 s fade-in; body music; fade-out from card - 1.3 s down to -20 dB below body level, reaching silence EXACTLY at the cut to the end card; 0.33 s of digital silence; then a sting/impact (SFX or music hit, 0.75 s sustained tail, peak +8 dB over the body level) at card + 0.37 s (same frame the colour pulse starts); tail decays to silence by card + 1.8 s; the last ~1.8 s of the card stay silent. Total audio 9.2 s in an 11.0 s video.
- No SFX on cuts (the reference has none). If a light tick is wanted, <= -24 dB, never louder than the music.
- Bass-forward, band-limited music is fine, 120-130 bpm.

## 7. Grade
None. Do not add LUT, vignette, grain, blur or transitions. If renders differ in white balance, match S1..S8 with a +-5 % exposure/saturation tweak only. End card = x0.247 black overlay.

## 8. MVS mapping (`AGENT_GUIDE.md`, `APPLE_STYLE.md`)
Style `limpo` or `apple-escuro` (no brand gradient background is visible, footage fills the frame). Skeleton (replace `<<..>>`):
```json
{"mvs":1,"name":"Reel <<projecto>>","format":"9:16","style":"apple-escuro",
 "music":{"src":"<<musica.mp3>>","volume":0.8,"fadeOut":1.3},
 "captions":false,"transition":"none","fit":"none",
 "sfx":[{"src":"<<sting.mp3>>","at":7.37,"volume":0.9}],
 "scenes":[
  {"type":"video","src":"<<s1.mp4>>","in":0,"dur":0.93,"volume":0},
  {"type":"video","src":"<<s2.mp4>>","in":0,"dur":0.77,"volume":0},
  {"type":"video","src":"<<s3.mp4>>","in":0,"dur":0.80,"volume":0},
  {"type":"video","src":"<<s4.mp4>>","in":0,"dur":0.83,"volume":0},
  {"type":"video","src":"<<s5.mp4>>","in":0,"dur":0.80,"volume":0},
  {"type":"video","src":"<<s6.mp4>>","in":0,"dur":1.00,"volume":0},
  {"type":"video","src":"<<s7.mp4>>","in":0,"dur":0.90,"volume":0},
  {"type":"photo","src":"<<s8-frame.jpg>>","motion":"none","dur":0.97},
  {"type":"cta","src":"<<s8-frame.jpg>>","head":"METASP","dur":4.0}],
 "layers":[
  {"type":"text","start":0,"dur":2.5,"text":"<<legenda>>","x":135,"y":780,"w":810,"h":90,"size":37,"color":"#FFFFFF","track":"Legenda"},
  {"type":"logo","start":0.2,"dur":6.8,"x":86,"y":211,"w":150,"track":"Marca"}]}
```
For stills used as clips use `photo` with `motion:"none"` (or `dolly` amount <= 0.1). `scenes[*].transition` = `"none"` everywhere. The `cta` scene adds the WhatsApp pill itself: leave `contact` out; the engine's pill replaces step 5.3 (accept the pill's look if the exact line cannot be restyled; the number must stay exactly as above). Renderer: `node video/tools/render.mjs reel.mvs.json --assets PASTA --out saida`; then open the contact sheet and check: caption not cropped, wordmark not over a bright area, last clip frozen and dark.

## 9. Engine GAPS (to build; exact parameters)
(From reading `video/src/ve-core.js` anim lists: ANIM_IN has pop/fade/scaleUp/blurIn, ANIM_LOOP has pulse/dolly/kenburns; no confirmed support for items below. Verify before coding.)
1. Persistent overlay across all scenes with own timeline: a layer with `scene` omitted already exists, but verify it survives hard cuts without re-triggering `anim.in`.
2. Hard dim of a frozen last frame: `dim` on `cta`/`photo`: `{"dim":0.753,"dimStep":true,"blur":0}` (multiply 0.247, 1-frame step).
3. Spring scale pulse keys on a layer: `anim.pulseKeys:[[0,0.98],[0.2,1.09],[0.3,0.90],[0.5,1.0]]` seconds,scale, plus a `step:20` (hold every 3rd frame) option for the "on threes" feel. Handle variant: `[[0,1.10],[0.1,0.90],[0.3,1.0]]`.
4. Stepped (20 fps) fade/pop for the logo entry: alpha `[0.5,0.65,0.85,1]`, scale `[0.88,0.94,0.98,1]` at f6-f9.
5. Linear white->accent tint crossfade on a logo/mark: `tint:{"to":"accent","in":13,"hold":52,"out":13,"start":2.07}` frames; optional conic gradient `rotate: 126 deg/s clockwise`.
6. Text with hard drop shadow: `shadow:{"dx":1.5,"dy":3,"blur":0.5,"color":"rgba(10,14,28,0.7)"}`; caption hard-on/off with no animation (`anim.in:"none"`).
7. Audio: music `end` envelope: fade to silence at time T, `silenceGap:0.33`, then a timed sting (sfx `at` exists); music must not restart; master loudness normaliser to -14 LUFS / -1 dBTP.
8. `video` scenes with `volume:0` and `in` offset; clip durations in frames (23-30 f) rather than seconds: allow `durF`.
9. No Ken Burns by default for `photo` clips when `motion:"none"`; hard cut `transition:"none"` must be exactly 0 frames (no 1-frame crossfade).
