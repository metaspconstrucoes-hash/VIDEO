# Showcase templates — 5 art-directed styles (1080×1920, HyperFrames + GSAP)
Hand-designed, not generated from the generic spec builder. Each folder is a complete HyperFrames project (`index.html`, `kit.js`, local OFL fonts). Edit the text in the HTML (content is plain markup; numbers are the `to:` values in `Kit.count(...)`), swap colours in the `<style>` block, render.

| Folder | Style | Best for | Fonts | Length |
|---|---|---|---|---|
| `blueprint/` | Architectural drawing: self-drawing floor plan with dimension lines → window opens onto a Blender render → spec counters → CTA | construction, architecture, engineering, real-estate | Space Grotesk | 13 s |
| `noir-luxe/` | Black + gold hairlines, serif title with light sweep, arch-framed hero, private-viewing price reveal | luxury property, jewellery, hospitality, premium services | DM Serif Display, Inter | 12 s |
| `brutal-pop/` | Neo-brutalist: hard colour blocks, offset shadows, slam-in type, marquee tapes, sticker, colour-wipe cuts | sales, events, retail, restaurants, youth brands | Bebas Neue, Space Grotesk | 9.4 s |
| `aurora-glass/` | Drifting gradient light, frosted-glass dashboard in 3D, drawing chart line, floating KPIs, glowing CTA | SaaS, fintech, clinics/apps, tech | Sora, Manrope | 10.4 s |
| `editorial-swiss/` | Swiss/editorial: oversized grotesk + italic serif accent, rules that draw, indexed service list that lights in turn, full-bleed colour CTA | studios, agencies, consultancies, architecture | Inter, Playfair Display | 10.2 s |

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
