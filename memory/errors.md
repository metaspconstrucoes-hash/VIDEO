# Errors log

Format: **date — short title** · Symptom · Cause · Fix · Prevention. Newest first.
Before any risky step (new tool, new API, long render), grep this file for the tool name.

## 2026-12-16 — Looked for the owner's skill "reverse engineer flyer" and did not find it
- Symptom: not in VIDEO (any branch) nor METASP_0 (main + 2 claude/* branches) nor metasp-autoposter; the only `flyer` hits are the Wright Flyer demo in cinematic-film.
- Cause: the skill is not on GitHub in the repos the session can reach (maybe a claude.ai skill / local file / another account). `gh search`/user-repo listing is blocked ("sessions are bound to their configured repositories").
- Fix: used the owner's brain rules (METASP_0 `claude/relaxed-feynman-tsdcbp`: BRAIN.md, OWNER_ORDERS.md) + the vendored `reverse-any-video` method, measured by hand. Told the owner plainly.
- Prevention: when a named skill is missing, say so in the first report line and ask for the file/link next time; do not pretend it was used.

## 2026-12-16 — Colour-key cursor detector hit logos; HF-transient SFX detector hit speech
- Cursor key (cyan) also matched product-logo arrows → restrict by time windows. Speech sibilants swamp 6–15 kHz rise detection → trust only huge transients on cut frames; stem separation needs an offline model (not available).

## 2026-12-15 — Process stage cards ghosted on top of each other (metasp-reels-001)
- Symptom: snapshot at 4.6 s showed stage 1 with stage 3's pipes and dim labels showing through.
- Cause: later stage entries were `fromTo({opacity:0.35}…)` at t>0 with default `immediateRender:true` — their
  FROM state (opacity 0.35) is rendered from time 0, so all four cards were visible at once.
- Fix: entries that start later from a hidden state use `opacity:0` in `from` (power4.out reaches 0.35 in ~1 frame).
- Prevention: a `fromTo` placed later in a timeline paints its `from` immediately; `from` must equal the CSS
  resting state, or set `immediateRender:false` (and then think about cold seeks). Always snapshot mid-scene.

## 2026-12-15 — AAC overshoot +2 dBTP from the codec's first frame and from a head-cut click
- Symptom: master −3 dBTP, AAC peaks +2 dBTP at 0.013 s and at 16.6 s.
- Cause: (1) a full-level transient inside AAC's first frame overshoots ~+4 dB (also on the raw music);
  (2) trimming a file before its sync point leaves a step (click) the codec rings on.
- Fix: 2-frame audio pre-roll (T0 = 0.066667 s, picture shifted the same) + 3 ms fade on every head cut.
- Prevention: never start a mix on a transient at sample 0; always fade cut heads.

## 2026-12-15 — Mixkit scrape: SFX titles shifted by one card
- Symptom: catalogue durations did not match the files. Cause: regex took the title from the previous card.
- Fix: parse per `item-grid__item` block. IDs 788, 1143, 1144, 3046 return 403 — skip.
- Prevention: verify id↔title↔duration on 3 samples before trusting any scraped catalogue.

## 2026-12-15 — Delivered MP4 at -22.5 LUFS although the WAV master measured -15.0 LUFS / -1.5 dBTP
- Symptom: HyperFrames render printed `audio_lowered: Audio lowered 7.0 dB across the whole mix`; qc.py → FAIL -22.5 LUFS.
- Cause: AAC encoding adds inter-sample overshoot (measured: WAV -1.5 dBTP → AAC 192k -0.2 dBTP, up to +3 dBTP
  at 128k on another master). The renderer's delivery guard (ceiling -1 dBTP) then cuts the WHOLE mix.
  My limiter was a sample-peak limiter at 48 kHz with HF transients left in — exactly what AAC rings on.
- Fix: master chain v2: lowpass 16 kHz → upsample 192 kHz → alimiter ceiling 0.708 (-3 dBTP) → soxr back to 48 kHz.
  Result -14.6 LUFS master, ≤ -1.7 dBTP after AAC at 96–320k; delivered MP4 -14.7 LUFS / -1.2 dBTP.
- Prevention: (1) always measure loudness on the DELIVERED file, never trust the WAV; (2) read the render log
  for `audio_lowered`; (3) for any AAC deliverable, master to -3 dBTP oversampled (chain in
  projects/training-001-alicerce/hf/assets/MASTER.md).

## 2026-12-15 — qc.py flagged a dark brand ground as "black frames"
- Symptom: WARN black frames 2.50–4.53 s on a scene with ground #15171b and small text.
- Cause: blackdetect pix_th=0.10 → luma threshold ≈ 38/235; #15171b is ≈ 36. Text covered < 2 % of the frame.
- Fix: pix_th=0.05 (≈ 27). Tested on a synthetic file (2 s #15171b + 1 s black): only the real black is flagged.
- Prevention: test every detector against the brand palette, not only against pure defects.

## 2026-12-15 — cinematic-film deps: skia ImportError and espeak-ng "Unable to locate package"
- Symptom: `pip install skia-python` succeeds but `import skia` → `ImportError: libEGL.so.1`; `apt-get install espeak-ng` → "Unable to locate package".
- Cause: skia-python needs system EGL/GL libs; a fresh container has empty apt lists.
- Fix: `apt-get update` then `apt-get install -y libegl1 libgl1 espeak-ng`. Built into `tools/setup.sh cinematic`.
- Prevention: after any pip install of a native wheel, import it once; run apt-get update before apt-get install.

## 2026-12-15 — Openverse: throttled, empty category filter, file host blocked
- Symptom: (1) HTTP 429 "Expected available in 26534 seconds" after ~4 anonymous calls; (2) `category=sound_effect`
  → 0 results for queries that return 240 without it; (3) download of the result URL refused by the proxy.
- Cause: (1) anonymous rate limit is very low; (2) Freesound items carry `category: null`; (3) files live on
  the provider's CDN (cdn.freesound.org), not on api.openverse.org.
- Fix: `tools/openverse_sfx.py` caches search results so `get` needs no API call; category filter documented as
  "leave off"; cdn.freesound.org added to the VIDEO agent environment allow-list.
- Prevention: plan SFX searches (few, precise queries); for volume, ask the owner to register an Openverse app
  and add OPENVERSE_TOKEN as an environment secret. Prefer `real-sfx`/`earshot` for bulk SFX.

## 2026-12-15 — My own QC script: two bugs caught by testing it on planted defects
- Symptom: a 1280x720 file passed the "resolution ≥ 1080 short side" check; a 3 s frozen black clip showed "frozen: none".
- Cause: (1) condition used `h >= min or w >= min` (long side satisfied it); (2) freezedetect/silencedetect print
  no end/duration when the event runs to EOF, so zip() dropped it.
- Fix: use `min(w,h)`; close open-ended events at EOF (`_open_ended`). Re-tested: both now flagged.
- Prevention: every QC/check tool gets tested against a file with planted defects before it is trusted.

## 2026-12-15 — Short links blocked by network allow-list
- Symptom: `curl https://go.nicksaraev.com/...` → proxy 403; web-fetch → `ENOTFOUND`.
- Cause: the cloud environment allows only listed hosts.
- Fix: created personal cloud environment "VIDEO agent" with `go.nicksaraev.com`,
  `motionvideo.xyz`, `api.openverse.org` allowed. Redirect targets were mostly github.com (already allowed).
- Prevention: when a new resource host is needed, ask for it via the environment tools at once;
  do not guess the content of a link that could not be read.

## 2026-12-16 — three "different" voice uploads were one file
- Symptom: Keren/Raquel/Matheus mp3s had the same md5 and duration (36.519 s).
- Cause: the owner uploaded the Keren file three times.
- Fix: checksum every upload before building; built Keren only, said so, asked for the other two. Never fake a voice.
- Prevention: `md5sum` all attachments first.

## 2026-12-16 — transcript phrase timings are coarse
- Symptom: pasted ElevenLabs timings ran ~0.3 s ahead of real speech onsets.
- Cause: they are rounded/segment times, not word alignments. No offline ASR (huggingface/pytorch hosts blocked).
- Fix: measure from the audio: 10 ms RMS runs (−42 dBFS, gaps ≥ 70 ms) = clause onsets (exact); words = syllable-weighted split snapped to envelope valleys (±~0.1 s). `projects/metasp-film-002/timing.py` stops if run count != clause count.
- Prevention: lock the timeline to the audio, never to pasted timestamps.

## 2026-12-16 — fromTo end-state ghost on click ring
- Symptom: a stray ring visible before the click (fromTo from-state painted at build time).
- Fix: CSS rest opacity 0 + `immediateRender:false` on late tweens.

## 2026-12-16 — YouTube unreachable
- youtu.be / www.youtube.com / i.ytimg.com return 403 from the agent proxy; yt-dlp not installed. Do not retry. Route: Manus prompt (prompts/research/manus-video-study.md). Environment not changed (owner did not ask).
- 2026-12-16 (Opus): model change does not change network. With YouTube hosts allowed, YouTube still refuses datacenter IPs (bot check). Don't try to bypass it (denied). Use Drive (owner uploads the files) or text research.
- 2026-12-16: Manus synthesis labelled sound numbers MEASURED that the tutor never said (VO −12…−6 dB, music −24…−18, pitch ±3–8 %). Cause: summariser filling gaps. Prevention: grep the transcript for each number before promoting; demote to U.

## 2026-12-18 — template build errors
- Env layer appended last in #root with z-index 0 covered the scenes (positioned later DOM wins) → `root.prepend(env)`.
- HyperFrames lint: `<video data-start>` nested inside a timed `.clip` wrapper → wrong frames/disappears; make the video a top-level clip and animate clip-path on the video itself.
- Inline HTML attribute quoting with font stacks ('Anton') broke style attr → text rendered at default size; use &quot; or DOM styles.
- Syne 800 / wide faces overflowed fixed sizes → every headline goes through Fit.text; captions auto-fit.
- Blender: applying rotation on a parent breaks children parented in world space → build a rig Empty and parent everything to it; text objects cannot apply rotation.

## 2026-12-18 — overlay div inside Env host dimmed all text; masks clipped accents
- Symptom: whole template looked washed out (text at ~40% brightness); lint text_occluded.
- Cause: a darkening overlay appended inside `#envbg` with z-index:1 escaped into the root stacking context above the scenes.
- Fix: give the env host `z-index:0;isolation:isolate`. Prevention: any scrim added to an Env host stays inside an isolated host.
- Also: overflow-hidden line masks need ≥.5em top padding (with equal negative margin) or accents (Ó, À) are cut. Check accents in every PT-AO snapshot.

## 2026-12-18 — project-explainer builder
- Plan camera showed the LAST room's zoom at t=0: every `fromTo` renders its from-state immediately and later tweens override earlier ones. Fix: `immediateRender:false` on all but the first tween of a chain.
- Lint text_box_overflow on headlines inside fixed-height flex boxes: flex children shrink. Fix `.tx>*{flex-shrink:0}`, line-height ≥1.1 (cedilla), mask padding .3em.
- Real assets carry burned-in labels/disclaimers/title blocks: ALWAYS inspect the file before framing; crop; never show a preliminary study without our "Estudo prévio" badge.
- Drive downloads land in `/root/.claude/projects/.../tool-results/` as .jpg/.pdf (not inline): copy to scratchpad, rasterise PDFs with `pdftoppm -r 400 -f N -l N`.

- 2026-12-18 **Unknown env name** (`night-concrete` is a showcase look, not an `Env` name) → page_error. Valid: studio,paper,concrete,blueprint,aurora,bokeh,halftone,floor,topo,linen,rays,ember. Prevention: check `env.js` list before writing a spec.
- 2026-12-18 CTA headline overflowed its box by 4 px (descender of "ç" in mask) when a tail pill exists → cta `head_max` 1.4→1.2.
- 2026-12-18 Name clash in generator (`B` used for both a path and a proposal list) → TypeError; keep path vars distinct.
- 2026-12-18 Owner sent only the TRANSCRIPT of "Humpata 9.m4a", not the audio → cannot mux the VO; built picture+sound to the transcript timing and left `mix_vo.sh` ready. Always ask the owner (in the summary) to attach the audio file itself.
