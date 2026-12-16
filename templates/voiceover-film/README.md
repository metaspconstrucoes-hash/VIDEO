# Template — voice-over-led motion film (9:16, HyperFrames)

Proven on `projects/metasp-film-002` (3 voices → 3 films, QC PASS, owner: "I like it"). Copy this folder's scripts into a new
project, change the **content** (clauses, copy, photos, brand colours/fonts/logo) and keep the **mechanics**.

## Files
| File | Role |
| --- | --- |
| `clauses.json` | The spoken script split into clauses = the speech runs the audio will contain (18 in film 002) |
| `timing.py <voice>` | Measures clause onsets/ends from `hf/assets/audio/vo/<voice>.wav` (10 ms RMS, −42 dBFS, gaps ≥ 70 ms) and estimates word times (syllable weight snapped to envelope valleys). Groups extra pauses into clauses by DP. Stops if it cannot match. → `timelines/<voice>.json` |
| `build_film.py <voice>` | Derives every picture event from the timeline (`EV`), writes `timelines/<voice>.events.json`, generates `hf-<voice>/` from `film_template.html` (+ copies assets + the voice's soundtrack) |
| `film_template.html` | The design: scenes as clips on one root timeline, word-wave captions, cursor, push-in, cards rising from below, centred 720-wide layout |
| `mix_film.py <voice>` | VO + licensed music (drop on first verb, ducked 9 dB under speech) + real SFX at event times, with audibility report → `soundtrack_<voice>_raw.wav`, `cue_report_<voice>.md` |
| `master.sh <voice>` | Static gain to ≈ −13.2 LUFS → lowpass 18 k → 192 kHz alimiter −3 dBTP → 48 k. AAC-safe |
| `fetch.py` + `sources.json` | Download the licensed audio sources (never commit them; `.gitignore` covers `src/`) |
| `fonts/` | Sora + Manrope (OFL) — replace per brand |

## Order of commands (project root = `projects/<slug>/`)
```
python3 hf/assets/audio/fetch.py                       # licensed sources → hf/assets/audio/src/
ffmpeg -i take.mp3 -ar 48000 -ac 1 -c:a pcm_s24le hf/assets/audio/vo/<voice>.wav
python3 timing.py <voice>                              # READ the printed clause table against the script
python3 build_film.py <voice>                          # writes events (needed by the mixer)
python3 mix_film.py <voice> && bash master.sh <voice>  # soundtrack
python3 build_film.py <voice>                          # again: copies the finished soundtrack in
cd hf-<voice> && node <repo>/.claude/skills/hyperframes/scripts/plugin-cli.mjs check
... snapshot --at <times> -o ../qc/snap   # LOOK at frames (centred? big? safe?)
... render -q delivery -f 30 -o ../out/<name>.mp4      # run with run_in_background; ~2.5 min; grep audio_lowered (must be 0)
ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 23 -profile:v high -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart in_small.mp4
python3 tools/qc.py <in_small.mp4> --platform reels --duration <D>
```
Deliver the `_small` file; keep the master local. Full reasoning and traps: `playbooks/voiceover-led-film.md`.
