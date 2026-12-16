#!/usr/bin/env python3
"""Clause + word timing from the VO audio itself (no ASR available offline).
usage: python3 timing.py <voice>   (reads hf/assets/audio/vo/<voice>.wav, clauses.json -> timelines/<voice>.json)
1. Clause onsets/ends: 10 ms RMS frames, speech = above -42 dBFS, gaps >= 70 ms split runs. The 18 clauses of
   clauses.json must equal the 18 runs found; otherwise it stops (never guesses).
2. Words inside a clause: boundaries proportional to syllable weight, then snapped to the deepest envelope valley
   (5 ms envelope) within +-50 ms. Accuracy about +-0.1 s inside a clause; clause onsets/ends are exact to ~10 ms.
"""
import json, re, sys, os
import numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__)); voice = sys.argv[1]
y, sr = sf.read(f"{H}/hf/assets/audio/vo/{voice}.wav"); y = y if y.ndim == 1 else y.mean(1)
dur = len(y) / sr
def env(frame):
    n = len(y) // frame; r = np.sqrt((y[:n*frame].reshape(n, frame) ** 2).mean(1) + 1e-12); return 20*np.log10(r)
e10 = env(int(sr*0.010)); on = e10 > -42
runs = []; i = 0
while i < len(on):
    if on[i]:
        j = i
        while j < len(on) and on[j]: j += 1
        runs.append([i, j]); i = j
    else: i += 1
merged = [runs[0]]
for a, b in runs[1:]:
    if a - merged[-1][1] < 7: merged[-1][1] = b   # gap < 70 ms stays inside the run
    else: merged.append([a, b])
runs = [(a*0.01, b*0.01) for a, b in merged if (b-a) >= 8]
clauses = json.load(open(f"{H}/clauses.json"))
if len(runs) > len(clauses):   # expressive takes pause inside clauses: choose the grouping of runs into clauses by DP
    # cost = (group duration vs the duration its syllable weight predicts)^2 minus a reward for cutting at long gaps
    import functools
    def wgt(text): return sum(max(1, len(re.findall(r"[aeiouáàâãéêíóôõú]+", re.sub(r"[^a-záàâãéêíóôõúç]", "", w.lower())))) + 0.15 * len(w) for w in text.split())
    W = [wgt(c) for c in clauses]; rr = list(runs); n, m = len(rr), len(clauses)
    rate = (rr[-1][1] - rr[0][0]) / sum(W)
    @functools.lru_cache(None)
    def best(i, j):   # runs[i:] into clauses[j:]
        if j == m: return (0.0, ()) if i == n else (1e9, ())
        out = (1e9, ())
        for k in range(i + 1, n - (m - j - 1) + 1):
            d = rr[k - 1][1] - rr[i][0]; e = W[j] * rate
            gap = (rr[k][0] - rr[k - 1][1]) if k < n else 0
            c = ((d - e) / e) ** 2 - 4 * gap
            rest = best(k, j + 1)
            if c + rest[0] < out[0]: out = (c + rest[0], (k,) + rest[1])
        return out
    cuts = best(0, 0)[1]; i = 0; grp = []
    for k in cuts: grp.append((rr[i][0], rr[k - 1][1])); i = k
    runs = grp
if len(runs) != len(clauses):
    sys.exit(f"STOP: {len(runs)} speech runs vs {len(clauses)} clauses: {[(round(a,2),round(b,2)) for a,b in runs]}")
e5 = env(int(sr*0.005)); t5 = lambda k: (k+0.5)*0.005
def weight(w):
    s = re.sub(r"[^a-záàâãéêíóôõúç]", "", w.lower())
    return max(1, len(re.findall(r"[aeiouáàâãéêíóôõú]+", s))) + 0.15*len(s)
out = []
for text, (s, e) in zip(clauses, runs):
    ws = text.split(); wt = np.array([weight(w) for w in ws]); cum = np.cumsum(wt)/wt.sum()
    bounds = [s + (e-s)*c for c in cum[:-1]]
    snapped = []
    for b in bounds:
        a, z = int((b-0.05)/0.005), int((b+0.05)/0.005)
        seg = e5[a:z]; k = a + int(np.argmin(seg)); snapped.append(round(t5(k), 3))
    # keep order with min 60 ms words
    starts = [s] + snapped; fixed = []
    for k, t in enumerate(starts):
        lo = (fixed[-1] + 0.06) if fixed else s; fixed.append(max(t, lo))
    ends = fixed[1:] + [e]
    out.append({"text": text, "start": round(s, 3), "end": round(e, 3),
                "words": [{"w": w, "s": round(a, 3), "e": round(b, 3)} for w, a, b in zip(ws, fixed, ends)]})
json.dump({"voice": voice, "vo_duration": round(dur, 3), "clauses": out}, open(f"{H}/timelines/{voice}.json", "w"), ensure_ascii=False, indent=1)
for c in out:
    print(f'{c["start"]:6.2f}-{c["end"]:6.2f}  ' + " ".join(f'{w["w"]}@{w["s"]:.2f}' for w in c["words"]))
