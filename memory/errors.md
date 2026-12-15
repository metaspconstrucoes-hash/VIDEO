# Errors log

Format: **date — short title** · Symptom · Cause · Fix · Prevention. Newest first.
Before any risky step (new tool, new API, long render), grep this file for the tool name.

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
