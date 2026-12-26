# Owner preferences

Newest first. Record the owner's words where possible.

## 2026-12-16 — wants references reverse-engineered with measurements
- "Reverse engineer professionally, meticulously" a reference video (frame split + measuring movement), to reuse the language later for other info.

## 2026-12-15 — deliver LIGHT files, same quality
- The 21.5 MB render would not download; the 4.9 MB re-encode did. Owner: "Lighter videos without editing quality.
  We want things that have lots of qualities but are lighter." → ship the light file as the primary delivery.

## 2026-12-15 — autonomy, audio, logo
- "Act completely autonomously… I trust you. Just go… Don't ask me none." → run approval gates myself, log them.
- Audio quality matters: Training 001 audio was "not high quality enough". Use real recordings + licensed music.
- **Use the logo the owner sent (Drive). Never the logo on the website.**
- The agent will make all kinds of videos, not only construction; owner will feed examples and assets later.
- Liked Training 001 visuals: "not bad… really impressive".

## 2026-12-15 — founding brief
- Goal: "master video creation" — every discipline connected to video, at premium/ad-agency level.
- Wants the agent to behave as a professional premium video maker, ad specialist, 50+ years of experience.
- Wants to test the agent's limits; push to the limit and be fully professional.
- "Don't neglect anything. Everything is important." Keep all context, errors and contacts in memory.
- "You develop through training, not through ignoring stuff or guessing." → never guess a tool's
  behaviour; read the source or test it, and log the result.
- Works in English in chat; GitHub account `metaspconstrucoes-hash` (Brazil-based business →
  expect PT-BR deliverables; confirm language per job).
- Name of the system: "the video agent".

## 2026-12-16 — film 002 feedback (owner, with annotated screenshots)
- Centre everything on the 1080 axis (not a left column); make logo/cards/text noticeably bigger so people can see them on a phone; captions centred and a little lower; no decorative blue blocks (the plain blue "brick" rectangle was rejected: use real photos instead). Screenshots are tips, not literal instructions: produce the best result.
- Layout rule now in film_template.html: cards 720 wide at x=180, hero top ≈ 330-340, captions bottom-anchored at y 1250 (centred, 60 px Sora 800), end card centred.

## 2026-12-16 — owner approved film 002 ("I like it"); says sound is still bad and must improve (Phase 1). Wants the repo to be self-sufficient: brain + skills so anyone with the repo gets the same quality.

## 2026-12-16 — nothing lives only in chat (owner rule)
- Everything the agent needs later must live in the repo or on the owner's Drive folder (`training/DRIVE.md`): text/scripts → git; binaries → Drive + a row in DRIVE.md; every external resource → `memory/sources.md`. Update the agent (skills, knowledge, playbooks, memory) in the same session as the work.
- Perplexity is the owner's research channel: prepare complete prompts under `prompts/research/`; the answers come back into `training/inbox/` and get distilled.
- 2026-12-16: Owner works without a computer at times; keep going with what exists, store in memory, resume the file-based steps when the owner says the computer is back.

## 2026-12-18 — owner feedback on the showcase templates (taste + process)
- Backgrounds looked monotonous: always add environment layers + texture (toolkit/motion/env.js); some briefs may stay basic, others need texture — decide per brief.
- Use different fonts and different caption positions/sizes per template; do NOT lock to one size or short copy only — fit long and short copy (Fit.text / captions fit).
- Act as a master (30y motion design / 40y editing): ask "what is missing, what would a master do, how exactly" and do it; must not look AI-generated/slop (knowledge/18).
- Nothing lives only in chat: templates go to Drive (05_TEMPLATES) and the agent (repo) is updated continuously in the same session.
- 3D means real 3D motion elements (Blender) like After Effects explainers/viral edits, not only architecture; also captions with demonstrative elements on arbitrary videos; camera moves, tracking, smooth transitions, mograph-style editing.

## 2026-12-18 — project explainer films (owner, direct rules)
- Use the owner's REAL completed project assets from Drive `04_Projects` (P0 Catedral, P1 Residencial); never self-made stand-ins. Ignore folder "ADD - apagar estes" (outdated).
- **Do not use the invented 3D house (villa.py) nor the owner's unfinished project 3D models**: use the renders. CLARIFIED same day: the generic mograph 3D ELEMENTS (coin, bars, device, check…) are allowed and wanted in explainers.
- Floor plans: keep simple; use the CATALOG version (`05 Demonstrativo (catálogo)`); never the full sheet — crop to the DRAWING only (no title block/tables/legend/notes). Plans are not used for measurements: no area/measure callouts.
- Films in several sizes (9:16, 4:5, 1:1, 16:9; short AND long form); templates easy to edit; minimal brand name/logo present but unobtrusive.
- Think like a master architect + editor + AE artist + advertiser: ask what is missing, answer it, implement it (knowledge/19).
- The owner may set timers ("5 past 5"): a scheduled message `trig_018e34jY6BQHpzLiiULcFvtm` was created to resume work at 05:05 Luanda time.

- 2026-12-18 Owner recorded Script A (VO "Humpata 9", 49,56 s) and wants **3 different professional proposals** of the film: think like an After Effects master (VO-driven cuts, elements treated with intent, sound design per picture event). Owner adds a second phone number in the VO (924 26 48 96): on screen keep only WhatsApp +244 947 923 813 unless told otherwise.

- 2026-12-26 (owner, templates): NO sound effects in videos (swish/pop/tick removed; "terrible"). Brand top-left = logo symbol first, then the name METASP, small. Transitions must be smooth: old content leaves while the new enters (no dead frames). Default music = Lil Uzi Vert instrumental (owner-supplied). Templates are saved and improved over time (METASP_0 `video/script/TEMPLATES.md`, library `T-*.json`).

- 2026-12-26 · Infographic videos (owner feedback): they must not look flat; use the reference's transitions and animate text AND elements. Images appear with what is being said; some full photos, some without background. The owner searches Pinterest, removes backgrounds and sends them; we decide what can come from project renders. Cut silences in the voice so it stays natural. Shorts/reels should be at least ~30 s.
- 2026-12-26 · Voice videos (owner): the script dictates each video; pick from ALL projects (P4 and P6 have no renders yet), do not repeat pictures between videos. References are knowledge for new ideas, not fixed moulds. Send the Pinterest list FIRST and do not build until the pictures arrive. End-card logo stays still.
- 2026-12-26 · Two templates only: infografia (voice transcripts) and the documentary after the Churchill clip, which needs more varied angles and real camera movement ("yours looks static").
