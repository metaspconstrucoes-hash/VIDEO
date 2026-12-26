# Decisions

Format: **date — decision** · Options · Chosen · Why · Revisit when.

## 2026-12-15 — Delivery size policy
- Chosen: after every render, make `<name>_small.mp4` (crf 23, slow, audio copy) and deliver that; master stays local.
- Why: owner could not download 21.5 MB; the light file downloaded fine. Revisit if banding appears.

## 2026-12-15 — Licensed audio is never committed (metasp-reels-001)
- Options: commit raw Mixkit files / commit the mixed soundtrack / commit only manifest + scripts.
- Chosen: manifest (`sources.json`, URLs + licence read date) + `fetch.py` + `mix.py` + `build_audio.sh`; src/, raw
  and master WAVs gitignored. Why: Mixkit licences forbid standalone redistribution; the film is the licensed use.

## 2026-12-15 — Music for METASP 001: Mixkit 474 "What About Action?" (Diego Nava)
- Compared with 471: 474 has a drop on bar 8 and a breakdown at beat 30 that fit a 23 s arc, darker timbre (centroid 2.57 kHz).
- Licence limit: online/social only — re-license before any TV/radio use.

## 2026-12-15 — METASP motion direction = UP ("building rises")
- Every seam exits up and enters from below; photos drift up. One current for the whole film.

## 2026-12-15 — HyperFrames usage telemetry left OFF
- The HyperFrames CLI offers an anonymous usage beacon (`events`). Not enabled: no owner consent yet.
- Revisit when: the owner says yes/no (record it in preferences.md).

## 2026-12-15 — How to bring upstream tools into the repo
- Options: git submodules; full copies of every repo; curated skill copies + manifest.
- Chosen: curated copies of each skill folder into `.claude/skills/` (so Claude Code loads them),
  pinned by commit in `vendor/lock.json`, reproducible with `tools/vendor_sync.py`. Full apps
  (OpenMontage, VideoLingo, AutoClip, HyperFrames CLI, Remotion) are installed on demand by
  `tools/setup.sh` and documented in `toolbox/`.
- Why: submodules don't load as skills and are often not initialised in cloud sessions; full copies
  would be >1 GB. Curated copies are 17 MB and always present.
- Revisit when: a vendored skill needs files outside its folder (then add them to the manifest `only` list).

## 2026-12-15 — MotionVideo content
- Stored: free gallery prompts (with creator credit) and public Move descriptions.
- Not stored: Move/Template prompts (Pro; terms forbid bulk redistribution). Never invent them.

## 2026-12-15 — Remotion vs HyperFrames as the default code renderer
- Default: HyperFrames (Apache-2.0, HTML/GSAP, no licence threshold, strongest motion doctrine).
- Remotion when the project is already React, or needs its Elements/maps/captions ecosystem — and
  only after checking the Remotion licence threshold (company > 3 employees needs a paid licence).

## 2026-12-16 — film 002 built as single-file composition (no sub-compositions)
- Why: per-voice generator + shared timeline; `check` only warns (nested_structure) — accepted. Generated `hf-<voice>/` dirs are gitignored; source of truth = template + timelines + shared `hf/assets`.
- Not done: calling update_environment to unblock ASR hosts (not essential; changes the owner's environment).

## 2026-12-16 — Phase plan
- Phase 0 closed (film 002 approved: "I like it"). Phase 1 = sound-design upgrade + motion-design training from the owner's pack; see ROADMAP.md. Knowledge captured in playbooks/voiceover-led-film.md, templates/voiceover-film/, skill voiceover-film.
- Owner's end-goal: any person/agent with the repo reaches Phase-0 quality → parity test in ROADMAP.md; the repo must carry everything (recipes, scripts, traps), never only chat memory.

## 2026-12-16
- Added .claude/settings.json hooks (SessionStart context, PreToolUse commit guard); vendored 7 Anthropic skills; YouTube study delegated to Manus; research prompts delivered as pasteable text (owner is out of uploads).
- 2026-12-16: YouTube study route = (1) owner's browser agent extracts transcripts/chapters as text (cheap, carries spoken settings); (2) owner downloads files locally with own cookies → Drive; agent MEASURES audio (numbers) and views contact sheets. Browser screenshots give no audio — not the route for sound.
- 2026-12-16: Fast-forwarded `main` to the working branch so a new chat opening the repo link gets the agent; continue developing on `claude/video-agent-foundation` and keep main in sync at the end of every session (owner: "do whatever is needed").
- 2026-12-17: Drive reorganised: 01_INBOX / 02_CLIENTS/<client>/{01_brand,02_voiceovers,03_source-assets,04_deliveries} / 03_REFERENCE_LIBRARY / 04_ARCHIVE; map in training/DRIVE.md + drive_map.json + Drive 00_README.txt. Multi-niche by design: one client folder per brand. Connector limits: can't move owner-uploaded files (copy instead).

## 2026-12-18 — project films come from our own files, one spec, four formats
Decision: `templates/project-explainer` builds 9:16, 4:5, 1:1, 16:9 from one JSON spec using the owner's real renders and the CATALOG plan (cropped to the drawing). Trade-off: auto fit modes (cover/contain/scan/full-bleed) instead of hand-framing every shot; per-aspect `crop`/`layout` overrides exist for the cases where auto is not enough. Project 3D models and the invented villa are not used; generic mograph 3D elements (coin/bars/device/check) ARE allowed (owner clarification). Previews + source pack on Drive 05_TEMPLATES (ids in training/DRIVE.md).

## 2026-12-18 — Owner direction: "input (message or code) → output always a video"
- Owner: stop building each video from scratch. Explain once → produce instructions (code) → infrastructure places everything; usable by any agent and by hand.
- Chosen: **METASP Video Script (MVS v1)** in repo METASP_0 (`video/script/`, branch `claude/video-editor`). One JSON = one video in any of 4 formats. Compiler `video/src/ve-script.js` (10 blocks: photo, video, title, plan, list, stat, compare, quote, logo, cta; voice word-sync `until`/`fit`; captions; repairs + report; brand contact rule; PT-AO spelling). Renderer `node video/tools/render.mjs x.mvs.json` → light MP4 + editable `projecto.json`. Editor tab «Instruções» (text → Claude → JSON → editable video).
- Why: a 31 s video renders in ~25 s; same instructions → same video; every layer stays editable.
- Perplexity CapCut-class spec (5 parts) kept as reference only: METASP_0 `video/docs/spec/`.
- Drive 05_TEMPLATES demos (from instructions): P1 A `196-pa8z8cf8gcbfkISCTd0AMRsfoGNDr`, todos-os-blocos 9:16 `161LTo9He9llNH0Rxr_wGAGnRin1lWuXj`, 16:9 `1EhW3SAJHTMXP-IszQzojhM09dTKxqbtc`.

## 2026-12-19 · Estilo Apple + elementos 3D passaram para a app (METASP_0, ramo claude/video-editor, commit 1160033)
- MVS tem estilos apple-claro/escuro, aurora, noir, swiss, brutal; blocos chat e bento; photo layout:card e panel:glass; `elements` 3D (coin/bars/text3d/device/check, WebM alfa; sem alfa no Safari iPhone, MP4 exportado OK); transições blur/rise; motion dolly; sons automáticos (swish no meio da transição, pop nos cartões).
- Guias para agentes fracos: video/script/APPLE_STYLE.md, ASSETS.md, recipes/*.mvs.json (placeholders <<…>> avisados pelo compilador). Testes S01–S14 (14/14) e 30/30 do editor.

- 2026-12-26: 3 reverse-engineered templates live in METASP_0 (`claude/video-editor`, commit 21dd4ef): infografia (Rickshaw), documentario (Churchill/Holl), reel (opera reel). Examples built on the NEW P5 renders (Drive 04_Projects/P5). Analyses sit in `projects/reverse-churchill-doc` and `projects/reverse-opera-reel`.

- 2026-12-26 · First five voice-over videos (infografia template): Bend (comece pelo projecto), Bands07 (o mestre já sabe fazer), Bands13 (um grande edifício), Bands12 (reformas), Bans06 (o erro no desenho). Scripts, trimmed voice and image list: METASP_0 `video/script/voz/`. Removed from audio: a stutter and a stray end phrase (Bands07), "estamos de Luanda" (Bans06).
