# 17 — Mograph & editing craft (camera, captions, demonstrative graphics, 3D, tracking)
Status legend: **S** = supported by a source we read (cited), **D** = our doctrine (derived from knowledge/05, 15 and measured in our own renders), **U** = unverified hypothesis to test. Sources are thin (vendor pages, course listings) — treat S as "reported", not as law.
Sources used 2026-12-17: Opus/CapCut/Choppity guides on captions, punch-ins, pattern interrupts (S); School of Motion kinetic-type series & Skillshare course outlines (topics only: precomps, audio sync, markers, camera moves, range selectors — S); Blender transparent-film notes (S).

## 1. Camera language (what moves, and why) — D unless stated
- **Zoom in** = "look here": importance, intimacy, emphasis. **Zoom out / pull back** = reveal context, relief, "here is the system". Never zoom without a reason tied to the sentence.
- Two kinds: **push** (slow, 8–18 % over a whole scene, `Ov.push`) for focus and cinematic weight; **punch** (6–10 %, 0.35–0.5 s out-and-settle, `Ov.punch`) on the emphasised word/beat. Punch-ins placed on speech emphasis, scene changes or beats feel intentional; random ones feel amateur (S: Opus guide).
- Direction discipline: one dominant direction per scene; never push against a pan; exits continue the entry's direction; match velocity at seams (`seam-craft`).
- Parallax: background moves ~40 % of the foreground; blur the far plane slightly; no scale-only fake depth when real 3D is available.
- 3D camera orbit: ≤ 25–30° total, ease in-out, ≥ 3 s; the subject stays in the middle third; lens 45–65 mm for products (no wide-angle distortion), 28–35 mm for architecture.
- Zoom **out** to end a segment (release), zoom **in** to start one (promise). Stillness for 0.3–0.5 s before a reveal.

## 2. Rhythm & retention — S (rule of thumb) + D
- A pattern interrupt every ~2–4 s in talking/explainer cuts (S: CapCut/Opus): punch-in, b-roll or 3D element swap, caption-style change, SFX hit, colour block. Reset more than once, not only in the hook (S).
- Align big visual changes to the beat/word emphasis; if the beat harms comprehension, clarity wins (S).
- Hook = first 0–3 s: claim + motion + (face or product), survives sound-off.
- Every spoken **claim gets a visual**: number→counter/stat, comparison→bars/split, process→numbered 3D steps, place→map/pin, risk→red circle+arrow, result→check/coin. Graphics are *explanations*, never decoration.

## 3. Captions (toolkit/motion/captions.js, 12 styles; lab = templates/showcase/captions-lab)
- Word timestamps come from the audio (Whisper/ElevenLabs alignment), never guessed. Group on pauses; ≤ 3 words / ≤ 20 chars per line (stack: 4), ≤ 2 lines.
- Position: lower-middle (y ≈ 58–70 % of H) for talking-head, keep clear of platform UI (bottom 300 px, right 140 px).
- One accent colour for the active/emphasised word; emphasis also gets a 6–10 % punch. Active word highlighted, earlier words stay white (S: Hormozi-style).
- Style by intent: `hormozi/pop/punch` = energy & sales; `karaoke/underline/boxed` = teaching, follow-along; `blur/mask/stack` = premium, brand film; `typewriter/outline` = tech/mystery; `lower` = documentary/interview.
- Change caption style (or colour) at a retention dip as a pattern break (S).

## 4. Demonstrative overlays (toolkit/motion/overlays.js)
`Ov.circle / underline / arrow / highlight / callout` draw themselves with stroke-dashoffset (hand-drawn feel, 0.4–0.6 s, ease in-out), appear *on* the keyword's timestamp, leave 0.2 s after. Pin them to moving footage with `tools/track_pin.py` + `Ov.pin` (measured: sub-pixel on synthetic pan, mean 0.74 px).

## 5. 3D assets (toolkit/blender/mograph3d.py, villa.py)
RGBA PNG sequences from Blender Cycles (film transparent) → VP9 alpha WebM → `<video>` over any scene. Scenes: coin, bars, text3d, device, check, cards. Soft three-light studio, bevel every edge (razor edges look CG-cheap), clearcoat/gold/glass materials, our own per-frame easing (settle curve), no linear. Render at ≥ 720 px, 24 fps, 28–32 samples + denoise. Keep palette = brand ± one accent. Write a new scene function for each new explanation (funnel, gears, shield, map pin, rocket…).

## 6. Edit style recipes
- **Viral/addictive**: cut every 1–3 s, 1–2 punch-ins per 10 s, word-pop captions, SFX on every graphic (whoosh peak on seam midpoint), colour-block flashes ≤ 3 frames, number counters, ending on a hard CTA.
- **Premium/brand**: slower cuts (3–6 s), slow push, blur/mask captions, serif+hairline, 1 hero 3D object, long ease tails, silence before the reveal.
- **Explainer**: each beat = one concept = one graphic; draw-on lines, 3D object per concept, zoom out to show the whole system at the end.
## 7. Open (U)
60 fps A/B for card scenes; shake/handheld emulation values; motion-blur sample count for fast whips; real-footage tracking with rotation/perspective (we do translation+scale only); AE/Premiere interchange.
