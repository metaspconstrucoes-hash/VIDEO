# Showcase templates — 5 art-directed styles (1080×1920, HyperFrames + GSAP)
Hand-designed, not generated from the generic spec builder. Each folder is a complete HyperFrames project (`index.html`, `kit.js`, local OFL fonts). Edit the text in the HTML (content is plain markup; numbers are the `to:` values in `Kit.count(...)`), swap colours in the `<style>` block, render.

| Folder | Style | Best for | Fonts | Length |
|---|---|---|---|---|
| `blueprint/` | Architectural drawing: self-drawing floor plan with dimension lines → window opens onto a Blender render → spec counters → CTA | construction, architecture, engineering, real-estate | Space Grotesk | 13 s |
| `noir-luxe/` | Black + gold hairlines, serif title with light sweep, arch-framed hero, private-viewing price reveal | luxury property, jewellery, hospitality, premium services | DM Serif Display, Inter | 12 s |
| `brutal-pop/` | Neo-brutalist: hard colour blocks, offset shadows, slam-in type, marquee tapes, sticker, colour-wipe cuts | sales, events, retail, restaurants, youth brands | Bebas Neue, Space Grotesk | 9.4 s |
| `aurora-glass/` | Drifting gradient light, frosted-glass dashboard in 3D, drawing chart line, floating KPIs, glowing CTA | SaaS, fintech, clinics/apps, tech | Sora, Manrope | 10.4 s |
| `editorial-swiss/` | Swiss/editorial: oversized grotesk + italic serif accent, rules that draw, indexed service list that lights in turn, full-bleed colour CTA | studios, agencies, consultancies, architecture | Inter, Playfair Display | 10.2 s |
| `explainer-3d/` (verified 2026-12-18: check 0 errors, rendered; elements via `toolkit/blender/render_elements.sh`) | Explainer with **Blender 3D elements** (coin, bars, device, check) as alpha WebM over a drifting-light scene + captions + drawn circle/arrow/callouts + continuous camera push/punch/pull-back | any explanation video | Inter | 14 s |
| `environments-lab/` | Specimen of the 12 textured environments (`toolkit/motion/env.js`) with varied display faces | backgrounds for any job | Anton, Instrument Serif, Syne… | 26 s |
| `captions-lab/` | Specimen of the 12 caption styles (`toolkit/motion/captions.js`) — copy the style you need | captions on any video | 15 font presets × 10 positions, short+long copy | 51 s |

## Use
```
cp -r templates/showcase/<style> projects/<slug>/hf && cd projects/<slug>/hf
CLI=/home/user/video/.claude/skills/hyperframes/scripts/plugin-cli.mjs
node $CLI check && node $CLI snapshot --at 1,3,5,7 -o snaps     # LOOK at snaps/contact-sheet.jpg
node $CLI render -q delivery -f 30 -o out.mp4                    # run in background; light re-encode: libx264 CRF 23
```
Placeholders to replace before delivery: brand wordmark text, phone/WhatsApp, prices, numbers, logo (ONLY the owner-supplied original; never the website logo — see memory/brands). Add music/SFX per `.claude/rules/audio.md` (`tools/sound/auto_sfx.py`).

## 3D from Blender (blueprint hero + noir-luxe hero)
`toolkit/blender/villa.py` builds a procedural modern villa with `bpy` (pip package `bpy`, Python 3.11: `uv venv --python 3.11 .venv && uv pip install bpy numpy`), Cycles CPU, dusk Multiple-Scattering sky, lit interiors, pool, slow dolly+orbit.
```
python toolkit/blender/villa.py OUT --frames 72 --res 720 1280 --samples 28      # ≈18 s/frame on 4 cores
ffmpeg -framerate 24 -i OUT/f_%04d.png -vf "minterpolate=fps=24:mi_mode=mci,setpts=2*PTS,scale=1080:1920:flags=lanczos" -c:v libx264 -crf 20 -pix_fmt yuv420p -an templates/showcase/blueprint/assets/villa.mp4
ffmpeg -i OUT/f_0036.png -q:v 2 templates/showcase/noir-luxe/assets/hero.jpg
```
Renders are NOT committed (big, regenerable). Write your own scene script beside `villa.py` for other subjects (interiors, product turntables, city blocks).

## Rules these templates follow (knowledge/05, 15)
fromTo-only, no linear/default eases, transforms not layout props, one dominant direction per scene, seam = blur/clip/colour wipe with overlapped timing, type never stretched, centred or deliberately grid-locked, safe zones (nothing critical in the top 200 / bottom 300 px except footers).

## 3D elements (alpha WebM) — `toolkit/blender/mograph3d.py`
`python mograph3d.py coin|bars|text3d|device|check|cards OUT --frames 60 --res 720 720 --samples 32 [--text "-30%"] [--color r g b]` → RGBA PNG sequence →
`ffmpeg -framerate 24 -i OUT/f_%04d.png -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 0 -crf 24 -auto-alt-ref 0 el_coin.webm` → `<video muted playsinline>` in the composition (explainer-3d). ≈3.5 s/frame at 720², 4 cores.
## Captions on real footage
`python3 tools/align_words.py voice.mp3 "script text" --emph "kwanza,30%"` → words.json (offline, ±60–120 ms) or use a real aligner; feed to `Captions.build(tl,"#cap",words,{style:"hormozi"})`. Pin graphics to moving footage: `python3 tools/track_pin.py clip.mp4 --x 540 --y 900 --scale` → `Ov.pin(...)`.

| `kinetic-manifesto` | 9:16, 14 s | Type-only manifesto: night-concrete env, Anton + Instrument Serif italic + Inter + JetBrains Mono, per-line Fit (hero lines vs supporting), ghost outline numerals, long paragraph fitted to box. Verified by snapshot. |
| `project-explainer/` | 9:16·4:5·1:1·16:9 | Explainer film builder from the company's own plans/renders (see its README, knowledge/19) | Sora, Manrope | any |
