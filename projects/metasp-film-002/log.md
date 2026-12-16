# METASP Construções — Projectos Arquitectónicos ~40s (PT-AO, voice-over) — production log

Brand: metasp · created 2026-12-16

State of the job, newest first. Every session: read this first, append before you stop.

| Date | Stage | What happened / decided | Next |
| --- | --- | --- | --- |
| 2026-12-16 | brief | Project created | Fill brief.md, get Gate A |
| 2026-12-16 | script (Gate A) | VO script written in 4 TTS flavours (plain / Fish Audio / ElevenLabs v3 / ElevenLabs v2). Owner will generate audio and send it. | on audio arrival: measure real durations and pauses, lock timeline to the voice, build, render, QC |
| 2026-12-16 | audio in | Owner sent 3 mp3s (Keren / Raquel / Matheus) but ALL THREE are the identical Keren file (md5 equal). Transcript timestamps were ~0.3 s early vs the audio. | Ask for Raquel + Matheus files |
| 2026-12-16 | build (Keren) | timing.py (clause times from audio), build_film.py + film_template.html (1 design, per-voice timeline), mix_film.py + master.sh. check 0 errors; snapshots reviewed; render ok (no audio_lowered); light encode 6.2 MB; qc.py PASS (-14.4 LUFS, -2.2 dBTP). | Owner picks / reacts; render Raquel + Matheus when their files arrive: `python3 timing.py <v> && python3 mix_film.py <v> && bash master.sh <v> && python3 build_film.py <v>` then render |
| 2026-12-16 | Matheus | Matheus mp3 arrived (distinct md5). timing 18/18 clauses, build, mix (-13.6 LUFS master), render OK, qc PASS -13.7 LUFS / -1.6 dBTP, 7.1 MB. Keren v2 re-rendered centred/bigger. | Raquel file still missing |
| 2026-12-16 | Raquel | Raquel mp3 arrived (distinct). Her take pauses inside clauses (27 runs vs 18): timing.py now groups runs into clauses by DP (syllable-weight duration vs reward for long gaps); verified against Keren/Matheus structure. Render OK, qc PASS -13.9 LUFS / -2.7 dBTP, 7.1 MB. All 3 voices done. | Owner A/B pick |
