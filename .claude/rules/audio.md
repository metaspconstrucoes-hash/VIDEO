---
paths:
  - "tools/sound/**"
  - "projects/**/audio/**"
  - "projects/**/mix_*.py"
  - "projects/**/master.sh"
  - "templates/voiceover-film/**"
---
# Audio rules (load only when touching audio)
- The agent cannot hear: every claim is a measurement. Run `python3 tools/audio_qa.py <file> --platform reels` (needs `pip install pyloudnorm scipy numpy`) and `bash tools/hooks/loudness_gate.sh <file>` before delivery. Report the numbers.
- Targets: social −14 LUFS ±1 (we master ≈ −13.2 pre-AAC), true peak ≤ −1 dBTP, LRA small; broadcast −23 (EBU R128). Re-measure AFTER the AAC encode.
- Whoosh/swish: loudest point on the MIDPOINT of the visual transition, not its start. Stack 3–5 layers (sub/body/air), ≈ −5 dB per layer; never one "perfect" sound. Don't saturate; leave silence before a reveal. (knowledge/15 §C, tutor-stated.)
- Duck music under VO (we use −9 dB, attack 40 ms, release 400 ms); SFX audibility ≥ +3 dB over the bed, capped −8 dB (ticks) / −6 dB (others). Check on a phone-speaker simulation (mono, 300 Hz high-pass).
- Raw licensed audio (Mixkit etc.) is never committed; record licences in credits.md. Order: build_film → mix_film → master.sh → build_film.
- Full doctrine: `knowledge/06-sound-design-mix.md`, `knowledge/15-…`, skill `sound-design-recipes`.
