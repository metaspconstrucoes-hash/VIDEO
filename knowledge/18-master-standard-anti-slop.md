# 18 — The master's standard (and how not to look like AI slop)
Owner directive 2026-12-18: "This shouldn't look AI-generated, shouldn't look like slop. Build like a motion designer with 30 years of experience and an editor with 40. Ask: what is missing? what would a master do that I'm not doing? How, specifically?" This file is that answer, as a checklist the agent runs BEFORE showing any frame.

## A. The tells of slop (if you see these, stop and fix)
1. Flat gradient background, nothing else (no texture, no depth, no grain). → use `toolkit/motion/env.js` (12 environments) + `Fx.grain/vignette/grade`.
2. One font, one size, always centred, always lower-third. → vary family by intent (captions.js `fontPreset`), vary position (`pos`), size by copy length (`Fit`, captions auto-fit: short = huge, long = smaller, never overflow).
3. Purple/blue glow + glass card + "Inter 700" as the default look for everything. → choose a style FROM the brief (templates/showcase README table), not from habit.
4. Same ease and same duration everywhere; everything fades in together; linear anything. → asymmetric ease, stagger ≤ 0.5 s, overlap moves, hold stillness before a reveal.
5. Everything perfectly symmetric and evenly spaced. → one deliberate asymmetry per frame (offset hero, oversize numeral, cropped type, off-centre mass) and a real grid.
6. Decorative graphics that explain nothing. → every graphic is tied to a spoken claim (knowledge/17 §2).
7. No imperfection: no grain, no light variation, no parallax, no micro-motion. → grain 7–10 %, drifting light layers at different speeds, 0–2 % ambient scale.
8. Text that doesn't fit or collides (overflow, clipped descenders, overlapping lines). → `Fit.text`, line-overlap guard, snapshot every style with SHORT and LONG copy.
9. Stock/placeholder copy, fake numbers presented as real. → placeholders are labelled; real client numbers only from the owner.
10. Emoji as icons, clip-art, random shadows with different angles. → drawn SVG/3D icons, one light direction, shadow = same angle/softness everywhere.

## B. What a master does that the first draft did not (and the specific method)
| Master habit | Our implementation |
|---|---|
| Builds a SPACE, not a backdrop: base → large light shapes → mid texture → particles → vignette → grain, each layer moving at its own speed | `Env.build/drift` presets studio, paper, concrete, blueprint, aurora, bokeh, halftone, floor, topo, linen, rays, ember |
| Treats type as the main actor: pairs a display face with a quiet text face, scales type to content, aligns optically | `fontPreset` (15), `Fit.text`, hero numerals, tracked micro-labels in mono |
| Varies composition shot to shot (centre, left-weighted, top, diagonal) so the eye re-engages | caption `pos`: lower, center, top, upper, left, right, tilt, zig, cycle, alt |
| Finishes: grade, grain, vignette, light leaks, chromatic pulse on whips, letterbox for cinema | `Fx.grade/grain/vignette/leak/ca/flash/letterbox` |
| Uses real depth: 3D elements with soft lighting, DOF, contact shadows, parallax | Blender `mograph3d.py` (alpha WebM), explainer-3d |
| Cuts on the beat/word and places SFX on every graphic (peak on seam midpoint) | `auto_sfx.py`, knowledge/15 §C |
| Camera: slow push on a scene, punch on emphasis, pull-back release, never fight the pan | `Ov.push/punch`, knowledge/17 §1 |
| Annotates like an explainer pro: draws circles/arrows on the exact word, pins to moving footage | `Ov.circle/arrow/underline/callout`, `track_pin.py` |
| Checks like a QC engineer: contact sheet at beats, short AND long copy, safe zones, loudness, A/V sync | `plugin-cli snapshot`, `evals/run_gate.sh`, `tools/qc.py` |
| Keeps a library so each job starts at 80 % | `templates/showcase/*`, `toolkit/*`, Drive 05_TEMPLATES |

## C. The pre-show loop (mandatory)
1. Snapshot beats (hook, each seam, emphasis, CTA). 2. Squint test: is there ONE focal point per frame? 3. Is any text clipped/overlapping/smaller than 40 px (mobile)? 4. Background has ≥ 3 layers + grain? 5. Fonts/positions varied from the previous template? 6. Motion: any linear/default ease, any dead stop, any element moving against the scene direction? 7. Does each graphic map to a claim? 8. Sound: SFX on hits, music ducked, loudness gate. 9. Fix, re-snapshot, only then show.
