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
BRAND = 35.0      # "Metasp Construções" starts ~34.95 s in the recorded VO (measured); pill lands s+1.2 = 36.2 s ~ "a sua casa começa aqui" (36.34)
def scenes(pid):
    sp = json.loads((HERE / "build" / f"spec.{pid}.json").read_text()); t = 0.0; out = []
    for sh in sp["shots"]:
        out.append((round(t, 3), sh)); t += sh["dur"] - 0.45
    return out
def plan_cues(s, d, gain):
    """room-tour timing of the builder's plan shot: t0 = s+1.7, per = (d-2.7)/n, chip lands at ta + min(.95, per*.5)*.75"""
    n = 3; per = max(1.0, d - 2.7) / n; t0 = s + 1.7
    return [ev(t0 + k * per + min(.95, per * .5) * .75, "pop", gain) for k in range(n)]
def common_end(e, soft=False):
    e += [ev(BRAND - 1.9, "riser", -17, dur=1.9), ev(BRAND + .15, "impact", -16 if soft else -13), ev(36.2, "ding", -17, args=dict(key=880.0)), ev(36.9, "shimmer", -24), ev(38.0, "tap", -21)]
def build(pid):
    S = scenes(pid); E = []
    for k, (s, sh) in enumerate(S):
        ty = sh["type"]; last = ty == "cta"
        if k == 0 or last: continue
        if pid == "A":
            E.append(ev(s + .5, "whoosh", -20, dur=.9, pan=-.15 if k % 2 else .15))
            if ty in ("render", "title"): E.append(ev(s + .75, "tap", -23))
        elif pid == "B":
            E.append(ev(s + .45, "swish" if ty == "plan" else "whoosh", -17 if ty == "plan" else -19, dur=.7))
            if ty == "plan": E += [ev(s + 1.0, "typing", -19), ev(s + 5.6, "typing", -21), ev(s + 9.0, "typing", -21)]
        else:
            if ty == "title": E.append(ev(s + .1, "impact", -17))
            else: E.append(ev(s + .35, "whoosh", -17, dur=.6))
        if ty == "plan": E += plan_cues(s, sh["dur"], -21)
    if pid == "A": E += [ev(0.9, "shimmer", -24), ev(21.9, "shimmer", -19), ev(T3 - 1.0, "riser", -22, dur=1.0)]
    if pid == "B": E += [ev(0.9, "tap", -22), ev(1.2, "tap", -22), ev(21.9, "shimmer", -20)]
    if pid == "C": E += [ev(0.8, "pop", -20), ev(T3 - 1.4, "riser", -19, dur=1.4), ev(T3 + .1, "impact", -16), ev(T5 + 1.0, "glitch", -24)]
    common_end(E, soft=(pid == "A")); return E
T3 = 11.70; T5 = 20.35
BED = {"A": "warm", "B": "pulse", "C": "drive"}
BEDGAIN = {"A": -3.0, "B": -4.0, "C": 0.0}
for pid in ("A", "B", "C"):
    E = build(pid)
    E.sort(key=lambda x: x["t"]); (S / f"events_{pid}.json").write_text(json.dumps(E, indent=1))
    subprocess.run([sys.executable, str(TOOLS / "auto_sfx.py"), str(S / f"events_{pid}.json"), str(S / f"sfx_{pid}.wav"), "--length", "49.56"], check=True, capture_output=True)
    subprocess.run([sys.executable, str(TOOLS / "bed.py"), BED[pid], str(S / f"bed_{pid}.wav"), "--vo-from", "0.2", "--vo-to", "48.8"], check=True, capture_output=True)
    # no-VO preview mix: bed (already dipped for VO) + SFX, safe ceiling
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(S / f"bed_{pid}.wav"), "-i", str(S / f"sfx_{pid}.wav"), "-filter_complex",
                    f"[0:a]volume={BEDGAIN[pid]}dB[b];[1:a]volume=0dB[s];[b][s]amix=inputs=2:normalize=0,alimiter=limit=0.89:level=disabled[o]", "-map", "[o]", "-ar", "48000", str(S / f"mix_{pid}.wav")], check=True)
    print(pid, len(E), "cues ->", S / f"mix_{pid}.wav")
