# Toolkit — niche-agnostic motion library (HyperFrames + GSAP)

Build a finished vertical/square/landscape motion promo for ANY niche from a ~20-line JSON spec. Verified: 3 specs build, `check` 0 errors, draft render 1080×1920 30 fps (construction: 546 frames, 5.6 MB).

```
python3 toolkit/build.py toolkit/specs/restaurant-promo.json /tmp/out/restaurant     # -> HyperFrames project
cd /tmp/out/restaurant
node /home/user/video/.claude/skills/hyperframes/scripts/plugin-cli.mjs check
node …/plugin-cli.mjs snapshot --at 0.8,3,6 -o snaps          # LOOK at contact-sheet.jpg before rendering
node …/plugin-cli.mjs render -q draft -f 30 -o out.mp4         # run via background; grep log for audio_lowered == 0
```
## Spec
`{"name","theme","format":"9x16|1x1|4x5|16x9","lang","captions":[…]?,"audio":{…}?,"theme_overrides":{…}?,"top":0.2?,"scenes":[…]}`
Scene types: `hook`(kicker, headline) · `cards`(items) · `feature` · `stat`(value, suffix, label) · `chat`(messages from out/in) · `morph`(title, sub, button) · `cta`(headline, button). Each takes `duration`; overlap 0.25 s with blur-dissolve seams.
## Themes (`toolkit/themes/*.json`) — 12 niches
automotive, beauty, clinic, construction, ecommerce, education, events, finance-legal, fitness, real-estate, restaurant, tech-saas. Look keys (mode, bg, ink, accent[3], card, radius, fonts, display_weight, display_scale) + playbook (audience, angles, proof, hooks_pt, ctas_pt, shots, music, sfx, do, dont; PT-AO). READ the playbook before writing the brief. New niche = copy a theme, change keys; new client = `theme_overrides` (brand colours/fonts) — never edit shared themes for one client.
## Runtime `toolkit/motion/kit.js` (window.Kit)
Deterministic, fromTo-only: `eases` (out/inOut/snap/settle/soft/pop/press), `up fade out words morph press ring push moveBlur count sweep sceneIn sceneOut rig captionLine`. Morph = animate width/height/radius, never scale-stretch.
## Fonts `toolkit/fonts/` — 8 OFL families (woff2, see LICENSE). Local, so renders are offline-safe.
## Sound — `tools/sound/sfx_kit.py` (13 layered effects, variants, peak-time aware) + `auto_sfx.py events.json out.wav` (peak on the visual midpoint; ticks 12 ms early; SFX bus < −1 dBFS). Then mix with VO/music per `.claude/rules/audio.md`, and gate with `evals/run_gate.sh`.
## Rules
Layout centred on the canvas axis; captions bottom-anchored; image paths relative to the spec dir, then repo root; client logos only from the owner's originals (see memory/brands). Spec the brief first (templates/brief.md); owner gates A/B/C still apply.
## Known gaps
Draft render only checked on stills + frame count (no real-audio mix test); no 3D/camera-rig scene type yet; count-up end value not re-verified at last frame; 60 fps A/B untested.

## Craft modules (added 2026-12-17) — see knowledge/17-mograph-editing-craft.md
- `motion/captions.js` — 12 caption styles; `motion/overlays.js` — circle/underline/arrow/highlight/callout/pin/punch/push.
- `blender/mograph3d.py` (3D elements, alpha), `blender/villa.py` (architecture hero).
- `tools/align_words.py` (script+audio → word times), `tools/track_pin.py` (2D point tracking → pins).
- Showcase templates in `templates/showcase/` (7 folders).
