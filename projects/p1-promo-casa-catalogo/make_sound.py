#!/usr/bin/env python3
"""Sound design for proposals A/B/C: SFX event lists (cut to the picture's scene starts) + music bed -> build/sound/mix_<id>.wav (NO voice).
Philosophy (how a pro scores a VO-led ad): the VOICE is the lead (-14 LUFS in the final), the music is a bed that dips ~9 dB under speech and
breathes up in the gaps, every picture move has a matching sound, SFX are SUBTLE and never fight consonants (VO-heavy 2-5 kHz), and the
brand/CTA hit gets the biggest cue. Cues sit ON the visual event (tools/sound/auto_sfx.py rules).
Run: python3 make_sound.py  (needs build/ from make_proposals.py)  -> then tools/sound/mix_vo.sh with the recorded VO."""
import json, subprocess, sys
from pathlib import Path
HERE = Path(__file__).parent; S = HERE / "build" / "sound"; S.mkdir(parents=True, exist_ok=True)
TOOLS = HERE / "../../tools/sound"
def ev(t, type, g, **k): return dict(t=round(t, 3), type=type, gain_db=g, **k)
def common_end(e, soft=False):
    e += [ev(33.0, "riser", -17, dur=1.9), ev(34.25, "impact", -13 if not soft else -16), ev(35.3, "ding", -17, args=dict(key=880.0)), ev(36.0, "shimmer", -24)]
    e += [ev(36.9, "tap", -20)]  # pill lands: soft tick as the WhatsApp line is spoken
# A — Luz: soft, wide, "air" — whooshes low, shimmer on light, ding on brand; no hard hits
A = []
for t in (3.0, 7.0, 11.0, 15.0, 19.0, 23.0, 31.0): A.append(ev(t + .5, "whoosh", -20, dur=.9, pan=-.15 if int(t) % 2 else .15))
A += [ev(0.9, "shimmer", -24), ev(12.0, "tap", -22), ev(16.0, "tap", -22), ev(19.9, "shimmer", -19), ev(24.7, "pop", -22), ev(26.6, "pop", -22), ev(28.5, "pop", -22), ev(10.0, "riser", -22, dur=1.0)]
common_end(A, soft=True)
# B — Do traço à obra: tactile (taps/typing = pencil on paper), plan-led
B = []
for t in (3.0, 19.0, 23.0, 31.0): B.append(ev(t + .5, "whoosh", -19, dur=.7))
B += [ev(7.45, "swish", -17), ev(0.9, "tap", -22), ev(1.2, "tap", -22), ev(7.9, "typing", -19), ev(9.6, "pop", -20), ev(12.85, "pop", -20), ev(16.1, "pop", -20), ev(11.5, "typing", -21), ev(14.8, "typing", -21), ev(19.9, "shimmer", -20), ev(23.9, "tap", -22)]
common_end(B)
# C — Ritmo: percussive, every cut is hit; risers into the claim
C = []
for t in (3.0, 7.0): C.append(ev(t + .1, "impact", -17))
for t in (11.0, 15.0, 19.0, 23.0, 31.0): C.append(ev(t + .35, "whoosh", -17, dur=.6))
C += [ev(0.8, "pop", -20), ev(5.0, "tap", -22), ev(9.6, "riser", -19, dur=1.4), ev(11.1, "impact", -16), ev(15.4, "tap", -22), ev(19.4, "tap", -22), ev(24.7, "pop", -21), ev(26.6, "pop", -21), ev(28.5, "pop", -21), ev(20.5, "glitch", -24)]
common_end(C)
BED = {"A": "warm", "B": "pulse", "C": "drive"}
BEDGAIN = {"A": -3.0, "B": -4.0, "C": 0.0}
for pid, E in (("A", A), ("B", B), ("C", C)):
    E.sort(key=lambda x: x["t"]); (S / f"events_{pid}.json").write_text(json.dumps(E, indent=1))
    subprocess.run([sys.executable, str(TOOLS / "auto_sfx.py"), str(S / f"events_{pid}.json"), str(S / f"sfx_{pid}.wav"), "--length", "49.56"], check=True, capture_output=True)
    subprocess.run([sys.executable, str(TOOLS / "bed.py"), BED[pid], str(S / f"bed_{pid}.wav")], check=True, capture_output=True)
    # no-VO preview mix: bed (already dipped for VO) + SFX, safe ceiling
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(S / f"bed_{pid}.wav"), "-i", str(S / f"sfx_{pid}.wav"), "-filter_complex",
                    f"[0:a]volume={BEDGAIN[pid]}dB[b];[1:a]volume=0dB[s];[b][s]amix=inputs=2:normalize=0,alimiter=limit=0.89:level=disabled[o]", "-map", "[o]", "-ar", "48000", str(S / f"mix_{pid}.wav")], check=True)
    print(pid, len(E), "cues ->", S / f"mix_{pid}.wav")
