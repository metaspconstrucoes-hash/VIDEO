# Mixkit — licensed real music + SFX (free)

Used first on metasp-reels-001 (2026-12-15). Hosts: mixkit.co (catalogue pages), assets.mixkit.co (files).

- **Music:** `https://assets.mixkit.co/music/<id>/<id>.mp3` · Stock Music Free License: OK for social posts,
  online ads, YouTube, podcasts; NOT for TV/radio, CD/DVD, games, music-only remixes, Content ID.
- **SFX:** `https://assets.mixkit.co/active_storage/sfx/<id>/<id>-preview.mp3` (or .wav where offered) ·
  SFX Free License: commercial incl. ads and broadcast; no standalone redistribution, no Content ID.
- Never commit the files. Keep `sources.json` (id, title, artist, url, page, licence, licence_url, licence_seen)
  + `fetch.py`; gitignore `src/`. Template: projects/metasp-reels-001/hf/assets/audio/.
- Scraping: parse each `item-grid__item` block separately (titles shift otherwise); some ids return 403.
- Read the licence page with a fresh browser page per licence (modal intercepts clicks).
- Pair with the real-sound doctrine: every sound has a visible cause; measure audibility against the music.
