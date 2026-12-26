# TEMPLATE — "Architect documentary" style for METASP (from reverse-churchill-doc)

Goal: a 60-95 s calm, premium, documentary film in 16:9 (adapt to 9:16 at the end, see section 9) built ONLY from real METASP project renders, photos, drone/walk-through clips and the owner's real recordings. Numbers come from `REVERSE.md`.
Never invent footage. If a slot has no real asset, leave the slot empty ("SUBSTITUIR FOTO") and tell the owner; do not use stock or AI pictures of "METASP projects".

## 1. Hard rules (read first)
1. Transitions between shots: **hard cut only** (MVS `transition:"none"`). No fade, blur, slide, zoom, whoosh between shots. Exception: none.
2. Text is rare: at most ONE pair of name straps (people on screen) and nothing else, plus the corner logo. No captions, no title card, no end card, no CTA text, no contact data. If a CTA is wanted, make a separate version; this template has none.
3. Brand: only a minimal METASP wordmark/logo, top-left, constant for the whole film. Spec: logo height 3.2 % of frame height (23 px on 720), left margin 3.5 % W (45 px), top margin 5 % H (36 px), opacity 70 %, no animation, no box, no glow. Fade-in: none (present from frame 0, like everything else in this style) or, if the owner wants gentler, a 0.5 s fade-in at 0.3 s (the only allowed fade).
4. Spelling PT-AO old orthography on every string: projecto, arquitectura, director, acção, contacto, óptimo. Never an email, website or address on screen. Only contact allowed anywhere: WhatsApp +244 947 923 813, and not in this template.
5. People on screen: only people who gave consent and are named by the owner. Names/roles on straps must be given by the owner (never invented, never copy "Steven Holl" or "Dimitra Tsachrelia").
6. Rights: log every asset in `credits.md`.

## 2. Shot types and slots (what real asset goes where)
Pick shots in the order of the story arc in section 4. Each slot lists the asset you need, the camera move to apply, and the duration range (source average 5.5 s; never shorter than 1.8 s, never longer than 9.4 s).

| Slot (source shot) | Asset to use | Move | Dur |
|---|---|---|---|
| A. Aerial opener (1, 17) | drone/aerial clip of the project (or best top/oblique render fly-over) | clip's own motion; if still render: linear scale 1.00->1.06 over the shot, no easing | 4-6 s |
| B. Approach (2) | ground-level approach to the building (walk-through render or clip toward the facade) | linear forward move; if still: scale 1.00->1.25 linear | 3.5-4.5 s |
| C. Exterior detail (3) | facade detail render/photo (a characteristic opening, material) | linear lateral slide 7 % of width + scale 1->1.10 | 4-4.5 s |
| D. Interior reveal (4) | interior render/walk-through; the longest shot, under the voice-over | slow tilt/dolly, constant speed; still: vertical pan 60 % of frame height over 9 s, linear | 8-9.5 s |
| E. Interior wide (5) | calm interior render, mostly still | scale 1->1.016 linear | 5-5.5 s |
| F. Interview wide (6, 8, 13, 15) | real footage of a METASP person on tripod, wide | static (no digital move) | 3-9 s |
| G. Interview close/medium (7, 9, 14) | same session, tighter | static or 2.5-3 % drift | 1.8-7.5 s |
| H. Drawing insert (10, 11, 12) | real hand sketch / plan sketch scanned flat, or the project plan on paper (never cropped) | 2D move, ease-in only (section 5) | 4-7.5 s |
| I. Object/model detail (16) | physical model or material sample macro, or a close render with shallow depth of field | slider dolly-in 1->1.40 over ~7 s, linear; still: scale 1->1.25 linear | 6-7.5 s |
| J. Closing exterior (17) | same building as slot A from a different angle | scale 1->1.08 linear, dx +4 % | 5.5-6.5 s |

If the project has no interview footage (likely at first), keep the rhythm by substituting F/G with owner-recorded voice-over over interior/exterior renders; keep the per-shot durations and the wide/close alternation (wide render / detail render).

## 3. Timing rules
* Average shot length 5.5 s (10 cuts/min). Longest shot 9.4 s on the thesis; shortest 1.8 s (a single punch-in close-up inside an interview).
* Never two consecutive shots of the same type/angle; alternate wide/close.
* Cut inside a gap in the speech (+-0.1 s) in about 60 % of cuts; 3-4 cuts per film may land on a phrase start; 2-3 may cut mid-phrase (picture changes, voice continues).
* First cut at 4.1 s (so the first shot has time to breathe), voice enters 0.35 s after that first cut, not before it.
* Total 60-95 s. Scale the interview/insert block, never the opening or the closing.
* A music-only breather of 7 s with no voice after the thesis (a calm interior wide) and a closing exterior of ~6 s with pad only.

## 4. Story arc (copy the beats)
1. 0.0-4.1 hook: aerial, music pad only.
2. 4.1-19 thesis: voice-over (owner's script, ~9 short phrases, <= 14 words each) over B, C, D.
3. 19-27 breather: E, music only; first music note exactly on the cut into E.
4. 27-48 authority: F (with straps, 8.7 s) then G/F alternating.
5. 48-64 proof: H x3 (drawing pan, then two push-ins).
6. 64-79 explanation: F/G/F with the physical model.
7. 79-87 payoff: I.
8. 87-93 outro: J, pad only. Same building as the opener (bookend).

## 5. Camera-move spec (for stills / renders)
Parametrise every move as `scale_from, scale_to, dx%, dy%, dur, ease`. Origin = frame centre. Never move text-less shots with a bounce/overshoot/ease-out.
* Linear (constant velocity): aerial, approach, exterior, interior, model, closing. `ease: "none"` / linear. (GSAP `ease:"none"`; ffmpeg zoompan with constant increment.)
* Flat artwork (drawings): **ease-in power 1.5** (`progress = t^1.5`; GSAP `power1.in` is t^2 -- use custom `t^1.5` or power1.in for the stronger version). Push-in: scale 1.00->1.03 over 4-5 s (s(t)=1+0.03*t^1.6). Pan: translate 50 % of the frame width in 7.3 s (progress t^1.4). The move is NOT finished at the cut (it is still accelerating): do not slow down at the end.
* Max digital push on any still: 1.10 for 4 s (render ~110 % of final size to keep 100 % pixel density; for 1280x720 deliver from >= 1408x792 source). Larger pushes (1.25-1.44) only when the move is a real "forward" move on a 3D render (prefer an animated camera render over scaling a still).
* Interview/tripod: no digital move. Handheld feel only from the clip.
* Never rotate (source rotation is 0-5 deg of handheld noise, ignore).

## 6. Text spec: name strap (the only text)
Use only in the first wide interview shot (about 8.7 s, may be 6-9 s), one strap per person, placed beside the person on empty area.
* Content: line 1 name (Title Case), line 2 role (Title Case, e.g. "Director de Projecto", PT-AO). Never an email or phone.
* Font: Garamond family (EB Garamond; in MVS `$fEditorial` is the nearest). Line 1 Regular roman, size 5.6 % of frame height (40 px at 720; 60 px at 1080). Line 2 Italic, 3.7 % of frame height (27 px at 720; 40 px at 1080). Line spacing: baseline 1 to baseline 2 = 3.5 % of H (25 px at 720). Tracking 0. Left aligned.
* Colour: #FCFEF8 (near-white), drop shadow offset 2 px (at 720), blur 4 px, rgba(0,0,0,0.45).
* Position (left person): left edge x = 10.8 % W, baseline 1 at y = 50.3 % H. Right person: left edge x = 57.5 % W, same baseline. Rule: straps flank the two people at their eye/chest height, in clear zones, never over a face.
* Animation: **none**. On at the first frame of the shot, off on the first frame of the next shot. (If a weaker AI feels it needs a softening: allowed alternative is opacity 0->1 in 0.25 s and out in 0.25 s, but the reference does not do this.)
* Only if both people are visible. If the shot is a close-up, no straps.

## 7. Grade
* Natural: do not LUT. Black point luma 5-17, highlights up to 240-255; saturation moderate (interiors ~100-120/255, exteriors ~55-70, drawings near monochrome).
* Slight warm balance on timber/interior; keep greens natural. No vignette, no grain, no letterbox, no overlay, no film dust.
* Match shots by selection, so use renders in the same time of day and light direction (soft daylight). Do not mix night and day renders.
* Drawings: scan on white paper, keep paper white (luma 200-230).

## 8. Audio rules
* Layers: (a) voice-over (0 -> ~19 s) or the interview's own sync speech; (b) music: ambient pad + sparse piano only (licensed, see `credits.md`); (c) ambience: low room tone.
* No music under interview speech. Music only in: 0-4.1 (pad fade in from -32 dB), 19.3-27 (sparse piano, first note on the cut, -25.7 LUFS), 86-end (pad, -28 LUFS, held to end, no fade needed, add a 1.5 s fade-out at the very end for delivery).
* No SFX, no whooshes at cuts. Sync room tone continuous per shot.
* Loudness: speech sections -16 LUFS-I (web) / -14 (social); the music-only sections end up ~9-11 LU below speech (match: breather -25.7 vs speech -17.1 in the reference). True peak <= -1 dBTP. (Reference master was -17.5 LUFS, TP -2.8.)
* J-cut: start the outro pad 0.8 s before the cut into the closing exterior; let voice phrases overlap cuts at 2-3 places.

## 9. 9:16 adaptation
Re-frame per shot with MVS `focus` ([x,y] 0-1) on the building feature or on the speaker (head at 35-40 % H). Interview: use the single-speaker close/medium angles; skip the wide two-shot straps (or stack name straps left-aligned at x=8 % W, y=62 % H, 5.2 % H font). Logo top-left inside the safe zone (x 6 %, y 8 %).

## 10. MVS v1 mapping (METASP Video Script)
Base: `{"mvs":1,"format":"16:9","style":"editorial","captions":false,"transition":"none","fit":"none","brand":true}` and every scene gets `transition:"none"`.

| Shot type | MVS scene | Options | Covered now? |
|---|---|---|---|
| A,B,C,E,J drone/exterior/interior stills | `photo` | `src`, `dur` 4-6, `motion:"dolly"` (continuous slow approach), `amount` 0.3-0.5 (0.06-0.10 push), no kicker/head/body | partly: ease unknown (see gap 1), text-free `photo` OK |
| A,B,J clips | `video` | `src`, `in`, `dur` | yes (no text, `volume:0` for B-roll) |
| D interior reveal | `photo`/`video` | `motion:"panLeft"` is horizontal; vertical tilt missing | gap 2 |
| F,G interview | `video` | `src`, `in`, `volume:1` (sync speech) | yes |
| H drawing | `photo` or `plan` (`plan` never crops, on paper card) | `motion:"zoomIn"`, `amount:0.3` or `panRight` | partly (gap 1) |
| I model macro | `video` or `photo` + `motion:"zoomIn"`, `amount:1.0` | | yes if clip; still ok |
| Voice-over | `voice.src` + `words`, `fit:"none"`, `until` per scene | `start` = 4.45 | yes |
| Music | `music` `{src, volume, fadeOut:1.5}` | one file with pad + piano | partly (gap 4) |
| Logo | `brand:true` or free `layers` `{type:"logo", scene:..., x,y,w,h}` per section 1.3 | | check position (gap 6) |

Example skeleton (replace file names, durations from section 2):
```json
{"mvs":1,"name":"Documentario do projecto","format":"16:9","style":"editorial","captions":false,
 "transition":"none","fit":"none",
 "voice":{"src":"voz.mp3","start":4.45},
 "music":{"src":"musica-pad-piano.mp3","volume":0.35,"fadeOut":1.5},
 "scenes":[
  {"type":"video","src":"aerea.mp4","dur":4.1,"volume":0},
  {"type":"photo","src":"aproximacao.jpg","dur":3.7,"motion":"dolly","amount":0.6},
  {"type":"photo","src":"fachada-detalhe.jpg","dur":4.2,"motion":"panRight","amount":0.3},
  {"type":"photo","src":"interior-1.jpg","dur":9.4,"motion":"dolly","amount":0.5},
  {"type":"photo","src":"interior-2.jpg","dur":5.5,"motion":"zoomIn","amount":0.15},
  {"type":"video","src":"entrevista-larga.mp4","dur":8.7,"volume":1},
  {"type":"video","src":"entrevista-plano-fechado.mp4","dur":1.8,"volume":1},
  {"type":"photo","src":"esboco-1.jpg","dur":7.3,"motion":"panRight","amount":0.5},
  {"type":"photo","src":"esboco-2.jpg","dur":4.1,"motion":"zoomIn","amount":0.2},
  {"type":"photo","src":"maqueta.jpg","dur":7.4,"motion":"zoomIn","amount":1.0},
  {"type":"video","src":"aerea-final.mp4","dur":6.1,"volume":0}],
 "layers":[{"type":"text","scene":6,"start":0,"dur":8.7,"text":"<<Nome>>","x":138,"y":300,"w":380,"h":60,"size":40,"color":"#FCFEF8"}]}
```
(The 3 `<<...>>` placeholders must be replaced; check the layer coordinates in the 1280x720 canvas or rescale.)

## 11. GAPS in the engine (exact parameters)
1. **Easing per move.** `motion` has no ease parameter. Need `motion:{kind:"zoomIn"|"pan", from:1.0, to:1.03, ease:"linear"|"in", power:1.5}`: linear for drone/exterior shots, `progress = t^1.5` (pan) / `t^1.7` (push) for drawings, no ease-out at all. Also arbitrary `dx,dy` in % of frame (pan: 49.8 % W; slide: 7.2 %, -4.7 %).
2. **Vertical tilt** (`tiltDown`): 60-78 % of frame height over 9.4 s, linear. Also `panUp/panDown`.
3. **Name-strap / lower-third scene option** (`"straps":[{"name":"...","role":"...","x":0.108,"y":0.503,"align":"left"}]`): Garamond regular 5.6 % H + italic 3.7 % H, colour #FCFEF8, shadow (2,2,blur 4, 45 %), hard on/off with the scene (`in:"cut"`, `out:"cut"`), two straps per scene, lines baseline spacing 3.5 % H. The current free `text` layer can't mix regular and italic or add a shadow reliably, and positions need % coordinates.
4. **Music cue/section mixer:** `music.sections:[{at:0,to:4.1,volume:-32dB->-22dB fadeIn:2}, {at:19.3,to:27,...},{at:86,to:end}]` plus `duckSpeech:false` (no music under interview). Currently one music bed per film; need `at`/`to` on `music` (the schema has `at`, `in`, `fadeIn`, `fadeOut`, so a list of `music` entries may already work: test). Also `audioLead` (J-cut) per scene: `audio.at = sceneStart - 0.77`.
5. **Native-audio policy per scene:** `video.volume` exists; need `roomtone:true` (keeps sync sound and crossfades 0 frames) and `loudness:"-16 LUFS"` normalisation of interview clips.
6. **Persistent corner logo** (`brand` overlay): 3.2 % H high, margin x 3.5 % W, y 5 % H, 70 % opacity, on all scenes including `video` ones; check that `brand:true` does not draw a footer or banner and that the logo does not conflict with the strap region (x 10.8 %, y 46-54 %).
7. **`transition:"none"` verified as a true 0-frame cut** with video audio of the next scene starting on the same frame (no 0.1-0.4 s `transitionDur` overlap). If the renderer still overlaps, add `transitionDur:0`; the schema minimum is 0.1 (so a gap: allow 0).
8. **Slow dissolve (not used in the reference, but common in the genre):** `transition:"fade"` with `transitionDur` 0.5-1.0 s (schema max 0.6; widen to 1.5 and allow dip-to-white-free crossfade). Not needed for this template; keep as an optional upgrade.
9. **Letterbox** (2.39:1, bars 66 px top/bottom at 1280x720): reference has none, so NOT needed; mention only because owners often ask. Parameter if added: `letterbox:{ratio:2.39, color:"#000"}`.
10. **Constant-velocity "video-like" still motion with parallax** (2.5D): an optional depth-map based `motion:"parallax"` for stills of renders; the reference's drone/dolly moves are 3D and cannot be mimicked by plain scaling (validation: scale-only model gains 0-1 dB PSNR).
11. **Shot-type metadata** (`kind`: aerial|approach|detail|interior|interview|drawing|model) and a lint rule: no two consecutive scenes of the same kind, mean duration 4.5-6.5 s, max 9.5 s, and 'no text except straps'.

## 12. QA checklist before showing
- Contact sheet each 1 s: every cut is a hard cut, no ghost frames.
- Only one strap pair, 6-9 s, correct spelling, no email.
- Logo top-left at the same place on all frames.
- Cuts vs speech gaps: >= 60 % in pauses.
- Loudness numbers measured: speech section -14/-16 LUFS, music-only sections ~9-11 LU lower, TP <= -1 dBTP.
- No unlicensed asset; credits listed.
