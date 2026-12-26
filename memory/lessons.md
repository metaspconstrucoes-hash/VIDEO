# Lessons (proven)

Format: **date — technique** · Context · What worked (numbers) · Evidence (file/render). Newest first.
A lesson that holds 3 times gets promoted into a `video-*` skill.

## 2026-12-16 — Reverse 001: measure motion with homography chains + anchor ROI tracks, fit easing families
- SIFT+RANSAC chain tracks 3D-tilted product screens at 30 fps; object quads from an anchor frame both ways; validation by overlay, blurred-PSNR (30.5 vs 13.9 dB) and CSS matrix3d round-trip (≤0.5/255). Easing: entrances power2/3.out 0.33–0.65 s; camera push power2.inOut 0.9 s.
- Dossier + tools: projects/ref-highlevel-events-001/REVERSE.md, tools/reverse/, knowledge/13-reverse-engineering-video.md.

## 2026-12-15 — Light delivery encode (4.9 MB for 23 s, no visible loss)
- HyperFrames "delivery" render came out 21.5 MB. Re-encode: `ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 23
  -profile:v high -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy
  -movflags +faststart out_small.mp4` → 4.9 MB, audio copied bit-exact, qc.py identical (−14.1 LUFS, −2.1 dBTP).
- Always run this step and send the light file first; keep the big render locally as the master. Re-check
  the light file with qc.py (and look at a frame) before sending; raise quality (crf 20) only if banding shows
  on dark gradients.

## 2026-12-15 — Real-recording sound design pipeline (metasp-reels-001) — fixes "audio not high quality"
- Training 001 audio sounded cheap because every sound was synthesised (earshot) over a synthetic bed.
- Pipeline that worked: one licensed music track as the clock → beat grid from a low-band kick envelope
  (librosa beat tracker drifted 124 ms) → cue sheet where every sound has a visible cause → real SFX
  recordings (Mixkit) placed by onset/peak sync → audibility check (30 ms energy vs. music, raise masked cues)
  → AAC-safe master (−3 dBTP oversampled) → measure the MP4. Result −14.1 LUFS, −2.1 dBTP, sync ±2 ms.
- Files: projects/metasp-reels-001/hf/assets/audio/ (sources.json, cues.json, mix.py, MASTER.md, build_audio.sh).

## 2026-12-15 — Cut picture to the music's structure, not just its beats
- Drop (bar 8) = logo lights; breakdown (kick out) = stillness, mark inhales; one stage per bar; one photo
  per beat; music ends on the button. The film feels "edited" because each section changes on a bar line.

## 2026-12-15 — End-card holds need a slow push
- qc.py flagged 1–1.7 s freezes on the end card; a 1.04 push (sine.inOut, origin at the left text edge so
  copy stays inside the safe zone) over the hold removed them without visible motion noise.

## 2026-12-15 — AAC-safe master: band-limit, oversample, -3 dBTP ceiling (Training 001)
- Chain: `acompressor(-22dB,3:1,8/120ms) → volume → lowpass 16k → aresample 192k → alimiter limit=0.708 → soxr 48k`.
- Numbers: −14.6 LUFS master / −2.97 dBTP; AAC 96–320k all ≤ −1.7 dBTP; delivered −14.7 LUFS / −1.2 dBTP.
  Louder than the v1 sample-limited master (−15.0) AND safe through the codec.
- Evidence: projects/training-001-alicerce/hf/assets/MASTER.md, out/*.qc.md.

## 2026-12-15 — A read hold is not dead air if the story keeps moving (Training 001 hook)
- freezedetect showed 0.67–2.30 s of total stillness in the hook (the most valuable 1.6 s of the ad).
- Fix that kept the doctrine (no idle wobble): motivated motion — the crack keeps branching slowly
  (power1.inOut, 1.1–1.3 s) + a 1.0→1.035 lean-in; two quiet low-pitched creaks (−21/−23 dB) on the branches.
- Rule: freezes ≤ 0.8 s between beats are fine; > 1 s inside the first 3 s must carry motivated motion.

## 2026-12-15 — HyperFrames practicals (confirmed on Training 001, hyperframes@0.10.46)
- GSAP from cdn.jsdelivr.net works offline: HyperFrames serves its vendored copy.
- 9:16 safe band used by `check`: x 120–888 (right edge 780 below y 840), y 288–1248. Big display type
  starting at x=120 must stay ≤ ~620 px wide → Archivo Black 104 px for 8 letters, 196 px for 4.
- A camera scale on a scene pushes left-anchored text out of the safe band; anchor transform-origin on
  the copy's top-left (e.g. `130px 310px`) and keep pushes ≤ 1.06.
- `line_unread` needs ≥ 0.5 s + 0.3 s/word AND ≥ 2 s for the closing lines → bring CTA in with the end card.
- Render 15 s 1080×1920 @30 fps, delivery quality: ~40 s in this container.

## 2026-12-15 — Prompt length of viral code-made videos (measured)
- Context: 1,532 full prompts across awesome-opus5 + MotionVideo gallery.
- Finding: median 35 and 22 words; 57–72% are ≤ 40 words. Intent + constraints ("15-second", "showreel",
  "go all out") beat long specs; quality comes from iteration/review.
- Evidence: `python3 tools/prompt_search.py --stats` and the measurement in toolbox/awesome-opus5.md.

## 2026-12-15 — Seed lessons taken from the vendored doctrine (to be confirmed in our own renders)
- Cut-the-curve seams: partial travel ~12% of frame (≈230 px @1920), exit `power4.in` + entry
  `power4.out`, same distance/duration, cut mid-motion. (source: `.claude/skills/cut-the-curve`)
- Stage ground must be opaque (`#root{background:#000}`) or seams flash white. (source: `seam-craft`)
- Zoom-through blur: 10 px for text, 18–20 px for full-frame surfaces. (source: `cut-the-curve`)
- Dolly-in: 1.1–1.3× over 1.2–2.5 s, scale interpolated in log space. (source: MotionVideo Moves, public)

## 2026-12-16 — voice-over-led film pipeline (works)
- One HTML design template + per-voice timeline JSON (`timing.py` → `build_film.py` → `mix_film.py` → `master.sh`). A new voice = re-run 4 commands, ~3 min render.
- Cut to the speech pauses (scene boundary = midpoint of the pause); object enters on the content word; verbs = one hero card each + progress dots; word-wave captions (active word bright, spoken white, upcoming 34 %) double as sound-off captions.
- Put the music drop on the first verb: shift = drop_music_time − first_verb_time; duck 9 dB under clauses (att 40 ms/rel 400 ms).
- Closing line needs ≥ 2 s on screen (hyperframes craft check): D = last clause end + 1.45 s.
- Captions 54 px Sora 800, width 660, y 1034 (inside the safe zone, 3 lines max).

## 2026-12-16 — expressive voices pause inside clauses
- A voice with dramatic pauses gives more silence runs than clauses (Raquel: 27 vs 18). Greedy "merge smallest gap" mis-grouped; the DP in timing.py (duration vs syllable-weight prediction, minus a reward for long gaps) groups correctly. Always eyeball the printed clause table against the script.
- Background renders die if the launching shell call ends: run render with run_in_background (not `&` inside a call).

## 2026-12-16 — verifying an LLM's "tested" claim
- Re-run supplied scripts before trusting them: the Perplexity reference reproduced exactly (−16.1 LUFS, LRA 7.5, −2.9 dBTP, correlation 0.977) — but its VO was synthetic noise, so masking behaviour is untested. Label results V/D/U.
- Drive uploads: ≈ 7.5 MB per call; copy files out of /root/.claude/uploads to the scratchpad before referencing; secrets in pasted source URLs (pre-signed S3 tokens) must be stripped before committing.

## 2026-12-16
- Rules without exceptions belong in hooks, not CLAUDE.md emphasis (tools/hooks/commit_guard.sh, tested). Keep CLAUDE.md short; procedures to skills.
- Third-party skills: check each LICENSE before vendoring; brand-guidelines (Anthropic branding) and docx/pdf/pptx/xlsx NOT vendored.
- 2026-12-16: Tutorial study — Manus delivered transcripts (valuable) + analysis without raw media (audio numbers are estimates). Always check provenance labels: a "MEASURED" in a third-party synthesis can mean "stated"/"seen in a screenshot". Verify against the transcript before promoting (V4 check found 3 unsupported dB/pitch claims).
- 2026-12-16: A fresh chat opens the DEFAULT branch. Work on a side branch = invisible. Keep main in sync (owner authorised "whatever is needed"; main was a 1-file stub, fast-forwarded). tools/audio_qa.py (Perplexity) works; its measured loudness matches ours; hiss threshold recalibrated (Raquel 0.023 = voice).

## 2026-12-17 — Motion Kit + SFX kit
- `toolkit/build.py` spec→HyperFrames works for 12 niches; condensed display fonts need `display_scale` 1.2–1.45 or they look small; anchor content at top 0.20–0.27H or the lower half looks empty.
- SFX placement: whoosh/swish/impact PEAK on the visual time (sfx_kit returns peak_t); ticks start 12 ms early; riser END on the hit. All sfx_kit centroids ≥ 1.4 kHz (phone-safe). Unverified by ear — only by measurement.
- Known weak: impact uses tanh (some saturation, centroid 4 kHz) — review before relying on it.

## 2026-12-17 — Showcase templates + Blender (owner asked for top-tier, varied, non-AI-looking motion)
- Distinct art direction per template (not one layout re-skinned): blueprint / noir-luxe / brutal-pop / aurora-glass / editorial-swiss in `templates/showcase/`. What kept them from looking generic: one strong idea each (drawn plan; arch + gold hairline; hard offset shadows; 3D frosted glass; oversized type + italic serif accent), real type hierarchy, restrained palettes, transitions that belong to the style (window-open, clip wipe, colour slide).
- `bpy` installs from PyPI under Python 3.11 (`uv venv --python 3.11`); headless Cycles CPU works: 720×1280 @28 spl ≈ 18 s/frame on 4 cores. Sky type enum is MULTIPLE_SCATTERING in Blender 5 (no NISHITA); `aerosol_density` not `dust_density`. Emissive planes behind glass read well as lit interiors; keep emission ≈1 or interiors blow out.
- HyperFrames `check` errors to avoid: animating `left`/`letterSpacing` (use x/scale), `background-clip:text` on a parent whose children are inline-block (apply the gradient to the children), text wider than its box (%-glyph overflow).
- Glyph gaps: Bebas/Space Grotesk lack ✺ — use ● or draw shapes.

## 2026-12-18 — environments, typography, 3D alpha elements
- Texture sources that work headless in Chromium: SVG feTurbulence (+feDiffuseLighting for paper/concrete relief), seeded particles, conic-gradient rays, SVG perspective grid. Grain = tiled noise jittered at 12 fps on overlay blend, 7–10 %.
- Caption fit rule that gives variety: target width fraction by copy length (≤10 ch 84 %, ≤18 74 %, ≤26 66 %, else 58 %), cap multiplier 4× for ≤6 ch.
- Alpha 3D: Cycles film_transparent → RGBA PNG → VP9 yuva420p WebM; ~3.5–5 s/frame at 720², 32 samples, 4 cores. Tracker (LK optical flow + median) = 0.74 px mean error on a synthetic pan.

## 2026-12-18 — 3D elements in HyperFrames
`<video>` element clips must be top-level (not inside timed `.scene.clip`): give each its own data-start/duration/track and animate its opacity with the scene's fades. Put big CTA text away from the element's footprint (check disc = y 440–1300 of 1920) or captions/CTA collide. Premium look needs the softbox/DOF setup in `mograph3d.py`; re-render older elements after look changes (`render_elements.sh`).

- 2026-12-18 **VO-led ad = build from the transcript's timestamps**: scene starts = VO beats (generator `projects/p1-promo-casa-catalogo/make_proposals.py`: one beat list → 3 different edits). Full-bleed vertical crops of 16:9 CGI renders are far more cinematic than framed stages but need big sources (ours are 1920 px → ×2.3 upscale; ask for 4K exports). Wide elevations in 9:16 → `fit:"scan"` (pan) not a static crop.
- 2026-12-18 A CTA that must hold ~15 s (phone numbers spoken slowly) must keep moving (slow push + finite pill pulses) or QC flags frozen frames; builder `cta` now does this.
- 2026-12-18 **Coarse ASR transcript timestamps (1 s grid, drifting up to ~2 s) are NOT cut points.** Always derive beats from the audio itself: 20 ms RMS envelope → speech segments → phrase windows (split a merged segment by syllable count) → picture cuts on phrase starts. Re-check `loudnorm` output sample rate (it upsamples to 96 kHz → add `aresample=48000`). Final mix recipe: loudnorm I=-13.5 gives ≈ -14.3 LUFS measured on short files.

## 2026-12-26 — voice videos from transcripts (METASP_0 video/)
- Owner rule: each image appears ONCE in a video; one exterior per building; choose among all projects; **never the cathedral (P0)** in these videos.
- Use only current renders from each project's render folder; never anything from the "apagar estes" folder.
- Wide renders are shown whole in 9:16 (cards), not cropped to fill.
- **Every spoken sentence must be on screen.** Videos 1–3 shipped once with sentences missing; run `python3 -I video/tools/check-coverage.py` before delivering (empty list = pass).
- Pixabay: `video/tools/pixabay.py`; the key `PIXABAY_KEY` is on the Default cloud environment only (2026-12-26), so from the VIDEO agent environment run downloads in a second session there, or add the variable here. It rate-limits (HTTP 429): pause between searches. It had no African engineering team, no cut-out block wall and no Lubango pictures.
