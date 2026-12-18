# project-explainer — one spec → 9:16, 4:5, 1:1 and 16:9 films from the company's OWN project assets
Built 2026-12-18 on the owner's brief: videos that explain our projects in short AND long form, using the plans/renders we already have (never self-made stand-ins), shown professionally, minimal brand bug, easy to edit.

```
python3 templates/project-explainer/build_explainer.py SPEC.json --out OUT [--aspects 9x16,4x5,1x1,16x9] [--assets DIR]
cd OUT/<aspect> && CLI=/home/user/video/.claude/skills/hyperframes/scripts/plugin-cli.mjs
node $CLI check && node $CLI snapshot --at 2,6,10 -o snaps     # LOOK at snaps/contact-sheet.jpg
node $CLI render -q delivery -f 30 -o out.mp4                  # background; then light re-encode CRF 23 (owner prefers ~7 MB)
```
Worked example with REAL assets: `examples/spec.casa-catalogo.json` (Drive `04_Projects/P1 Residencial`; ids in `training/DRIVE.md`). Copy the files named there into `examples/assets-real/` (gitignored). `examples/spec.example.json` + `make_demo_assets.py` = synthetic stand-ins for dry runs only.

## Owner rules (do not break)
- **Project visuals = the owner's renders only.** Do NOT use the 3D house I built (`toolkit/blender/villa.py`, an invented villa) nor the owner's unfinished 3D models of the projects. The generic **mograph 3D elements** (coin, bars, device, check, cards… `toolkit/blender/mograph3d.py`, alpha WebM) ARE allowed in explainers (owner, 2026-12-18).
- **Plans: keep simple.** Use the CATALOG sheet (`05 Demonstrativo (catálogo)/Projecto_Casa_Catalogo_METASP_v2.pdf`, page 1 = coloured planta baixa). Show ONLY the drawing: `crop` away title block, tables, legend, north arrow, notes. Never use a plan for measurements; no area/measure chips (chips carry the room name only).
- Never use files from `04_Projects/ADD - apagar estes` (outdated).
- Burned-in labels/disclaimers in renders ("E1 · Alçado norte", "ESTUDO PRÉVIO – NÃO VÁLIDO PARA CONSTRUÇÃO", corner glyph) are cropped out; the disclaimer stays honest through our own `badge: "Estudo prévio"`.
- Brand bug = minimal: wordmark (`memory/brands/metasp/logo-wordmark-light.png`, owner's file only) ~70 % opacity in a safe corner; `brand.mode` = `wordmark` | `mark` | `both` | `name`; optional `brand.handle`.

## Spec
```jsonc
{ "assets_dir":"assets-real", "brand":{"mode":"wordmark","handle":""}, "theme":{"env":"studio","accent":"#6cc4f5",…}, "grade":"filmic",
  "captions":{"on":true,"style":"pop","font":"clean","max_words":3,"max_chars":20},   // words from each shot's "say" (placeholder timing) OR spec.words=[{t,s,e,emph}] from tools/align_words.py
  "shots":[ …one object per scene… ] }
```
Common shot fields: `type`, `dur` (s), `kicker`, `head` (`*word*` = serif accent), `sub`, `say`, `layout` (`split` default | `full`), `crop` ([x,y,w,h] normalised), `badge`. Any of `crop`/`layout` can be per-aspect: `{"default":[…],"16x9":[…]}`.
| type | what it does | extra fields |
|---|---|---|
| `title` | typographic opener on the textured environment, optional dimmed `src` backdrop | `src`,`crop` |
| `render` / `photo` | framed asset with crop marks. Auto fit: **cover** if aspect is close, **contain** over blurred backdrop if not, **scan** (slow pan) if very wide; focus-point push/pull/drift. 16:9 can go `full` (full-bleed + lower-third) | `src`,`focus`,`zoom`,`move` push\|pull\|drift\|none,`fit`,`dir` |
| `plan` | paper (or blueprint if the plan is dark) stage with grid; wipe-reveal with scan line; camera travels room to room with highlight + name chip; zooms back out | `src` (jpg/png/**pdf**),`page`,`crop`,`rooms:[{name,rect:[x,y,w,h] relative to the crop}]` |
| `compare` | before/after wipe | `before`,`after`,`before_label`,`after_label` |
| `video` | turntable/walkthrough clip as framed shot (untested on real files) | `src` |
| `spec` | counters (only for numbers the owner supplied — never read from plans) | `items:[{value,dec,suffix,label}]` |
| `cta` | closing line + WhatsApp pill | `contact` |
The builder prints WARNINGS: upscaling >1.6× (ask for a bigger export), room zoom blur. Read them. `python3 tools/asset_intake.py FOLDER` scans a folder first (kind guess, max safe zoom per format).

## Layout per format (designed 9:16-safe first)
9:16 stage 972×880 @y250, text below, captions y1430 (nothing in the top 250 / bottom 380). 4:5 and 1:1 shrink the stage. 16:9: stage left + text panel right (renders go full-bleed with lower-third). Headline size is fitted to its copy length per format (`Fit.text`), long copy shrinks, short copy grows.

## Not built yet (honest list)
chapter cards + progress bar for long form (>60 s) · `video` shots on real turntables · music/SFX pass (use `tools/sound/auto_sfx.py` with the shot starts) · real VO word timings (use `tools/align_words.py`) · 360°/panorama viewer · map/site-plan fly-in.
