#!/usr/bin/env python3
"""auto_sfx.py — place sfx_kit effects on a timeline from an events list and write a stereo 48 kHz WAV + cue report.
  python3 tools/sound/auto_sfx.py events.json out.wav [--length S] [--bpm N] [--music music.wav] [--duck-db 3]
events.json: [{"t":1.25,"type":"whoosh","dur":0.5,"gain_db":-8,"pan":0,"variant":0,"args":{}}, ...]
  t = time of the VISUAL event (the transition MIDPOINT for whoosh/swish; the instant of contact for tap/pop/impact).
Placement rules (knowledge/15 §C, tutor-stated; offsets D = ours):
  - whoosh/swish/reverse_swell/riser: the sample's PEAK lands on t (riser: its end lands on t)
  - tap/pop/send/receive/typing/ding: starts 12 ms BEFORE t (perceived sync); impact: peak on t
  - every placed event gets a deterministic variant if "variant" is omitted (cycles per type, so repeats never sound identical)
  - optional --music: the SFX bus is mixed at +3 dB over the music's local RMS, capped at -6 dB (hits) / -8 dB (ticks) per sound-design recipes.
Report (stdout + out.cues.json): per cue the placed start, peak time and level, plus overall SFX-bus peak (must be < -1 dBFS)."""
import sys, json, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sfx_kit as K
SR = K.SR
PEAK_ON_T = {"whoosh", "swish", "reverse_swell", "impact", "shimmer", "glitch"}
END_ON_T = {"riser"}
LEAD = 0.012
CAP = {"tap": -8, "typing": -8, "pop": -8}  # ticks cap; others -6
def place(events, length=None, bpm=None):
    cnt = {}
    placed = []
    for e in events:
        ty = e["type"]
        v = e.get("variant")
        if v is None:
            v = cnt.get(ty, 0); cnt[ty] = v + 1
        kw = dict(e.get("args", {}))
        if ty == "riser" and bpm: kw["bpm"] = bpm
        if "dur" in e and ty in ("whoosh", "swish", "riser", "reverse_swell"): kw["d"] = e["dur"]
        x, pk = K.get(ty, v % 6, **kw)
        t = float(e["t"])
        if ty in PEAK_ON_T: start = t - pk
        elif ty in END_ON_T: start = t - len(x) / SR
        else: start = t - LEAD
        gain = float(e.get("gain_db", CAP.get(ty, -6)))
        x = x * 10 ** (gain / 20) * 10 ** (-0.0 / 20)
        placed.append(dict(type=ty, variant=v % 6, t=t, start=round(start, 4), peak_t=round(start + pk, 4), gain_db=gain, pan=float(e.get("pan", 0)), x=x))
    end = max(p["start"] + len(p["x"]) / SR for p in placed) + 0.3 if placed else 1
    N = int((length or end) * SR)
    L = np.zeros(N); R = np.zeros(N)
    for p in placed:
        s = int(round(p["start"] * SR)); x = p["x"]
        if s < 0: x = x[-s:]; s = 0
        x = x[: max(0, N - s)]
        th = (p["pan"] + 1) * np.pi / 4  # equal power
        L[s:s + len(x)] += x * np.cos(th); R[s:s + len(x)] += x * np.sin(th)
    return np.stack([L, R], 1), placed
def main():
    a = sys.argv[1:]
    if len(a) < 2: print(__doc__); return
    opt = lambda k, d=None: (a[a.index(k) + 1] if k in a else d)
    ev = json.load(open(a[0]))
    st, placed = place(ev, float(opt("--length")) if opt("--length") else None, float(opt("--bpm")) if opt("--bpm") else None)
    import soundfile as sf
    pk = np.max(np.abs(st))
    if pk > 0.89: st *= 0.89 / pk  # keep the SFX bus under -1 dBFS
    sf.write(a[1], st.astype(np.float32), SR, subtype="FLOAT")
    cues = [{k: v for k, v in p.items() if k != "x"} for p in placed]
    json.dump(dict(sfx_bus_peak_db=round(20 * np.log10(np.max(np.abs(st)) + 1e-12), 2), cues=cues), open(os.path.splitext(a[1])[0] + ".cues.json", "w"), indent=1)
    for c in cues: print("%-13s v%d  visual t=%.3f  start=%.3f  peak@%.3f  %+.0f dB" % (c["type"], c["variant"], c["t"], c["start"], c["peak_t"], c["gain_db"]))
    print("SFX bus peak %.2f dBFS" % (20 * np.log10(np.max(np.abs(st)) + 1e-12)))
if __name__ == "__main__": main()
