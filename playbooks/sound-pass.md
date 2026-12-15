# Playbook — sound pass on a locked picture

1. Cue list from the picture: every cut, impact, UI event, text slam, camera move (frame numbers).
2. Source: `real-sfx` (bundled CC0 UI sounds + your library) / `real-sound` (licensed recordings, JSON mixer) /
   `earshot make` (synthesised, offline) / `tools/openverse_sfx.py` (CC0/BY with attribution).
3. Place: impacts on the frame; whooshes start 3–6 frames before the motion peak; layer transient+body+tail;
   vary repeats (pitch ±2 st, alternate takes).
4. Music: edit at bar lines, button ending; duck −8 to −12 dB under VO (150–300 ms attack/release).
5. Room tone/ambience under everything. Mix check on phone speaker + headphones.
6. Master: −14 LUFS integrated / −1 dBTP for social (knowledge/06 §6 for others). `tools/qc.py` confirms.
7. Credits: every sound's licence into credits.md.
