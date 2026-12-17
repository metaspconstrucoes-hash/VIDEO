# Rebuild film 002 from a fresh clone (tested layout, 2026-12-16)
Needs: the repo, the Drive folder (`training/DRIVE.md`), environment "VIDEO agent" (Mixkit allowed), ffmpeg, Node 22.
1. VO: download the three ElevenLabs mp3s from Drive (folder `02_CLIENTS/METASP-Construcoes/02_voiceovers/film-002_architecture`; ids in `training/DRIVE.md` / `drive_map.json`), then `ffmpeg -i <mp3> -ar 48000 -ac 1 hf/assets/audio/vo/<voice>.wav` (voices: keren, matheus, raquel).
2. Music/SFX: `python3 hf/assets/audio/fetch.py` (re-fetches Mixkit track 474 + SFX listed in `sources.json`; licences in `credits.md`; raw audio is gitignored).
3. Order (matters): `python3 build_film.py <voice>` → `python3 mix_film.py <voice>` → `bash master.sh <voice>` → `python3 build_film.py <voice>` again (copies the soundtrack in).
4. Render with the Bash tool `run_in_background`: `node /home/user/video/.claude/skills/hyperframes/scripts/plugin-cli.mjs render -q delivery -f 30 -o ../out/<name>.mp4` inside `hf-<voice>/` (~2.5 min); then the light encode + `bash evals/run_gate.sh <file>` (commands in `playbooks/voiceover-led-film.md`).
Expected: 38–39.5 s, ≈ 7 MB, −14.3/−13.7/−13.9 LUFS, TP ≤ −1.5 dBTP, `audio_lowered` = 0.
