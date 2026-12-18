#!/usr/bin/env python3
"""align_words.py — word timestamps from (audio + known script) without a speech model (works offline; used when Whisper/ElevenLabs alignment is unavailable).
  python3 tools/align_words.py voice.mp3 "Texto do guião completo." [--out words.json] [--emph "kwanza,30%"] [--min-gap 0.12]
Method (measured-from-audio, as in film 002): 1) 25 ms RMS envelope, adaptive threshold -> speech segments, merged across gaps < min-gap;
2) the script is split into clauses at punctuation and mapped to segments by dynamic programming (cost = |segment_dur - predicted_dur| using ~syllable counts);
3) inside a segment, words are spread by syllable weight, then each boundary is snapped to the nearest local energy minimum within ±70 ms.
Accuracy: segment edges exact to ~25 ms; interior word boundaries ±60–120 ms (syllable model). Good for captions; for karaoke-tight sync use a real aligner (ElevenLabs forced alignment / WhisperX) when a key or model is available.
Output: [{"t","s","e","emph"?}] for toolkit/motion/captions.js."""
import sys, re, json, argparse, subprocess, tempfile, os
import numpy as np, soundfile as sf
def syl(w):
    w = re.sub(r"[^a-záéíóúâêôãõàç0-9%]", "", w.lower()); n = len(re.findall(r"[aeiouáéíóúâêôãõà]+", w))
    return max(1, n + (1 if re.search(r"\d|%", w) else 0))
def load(p):
    try: x, sr = sf.read(p, always_2d=True)
    except Exception:
        t = tempfile.mktemp(suffix=".wav"); subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", p, "-ac", "1", "-ar", "16000", t], check=True); x, sr = sf.read(t, always_2d=True); os.remove(t)
    return x.mean(1), sr
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("audio"); ap.add_argument("script"); ap.add_argument("--out", default="words.json"); ap.add_argument("--emph", default=""); ap.add_argument("--min-gap", type=float, default=0.12)
    a = ap.parse_args(); x, sr = load(a.audio); hop = int(0.025 * sr)
    env = np.sqrt(np.maximum(1e-12, np.convolve(x * x, np.ones(hop) / hop, "same")))[::hop]; db = 20 * np.log10(env + 1e-9)
    thr = max(np.percentile(db, 20) + 6, db.max() - 38); sp = db > thr
    segs = []; i = 0
    while i < len(sp):
        if sp[i]:
            j = i
            while j < len(sp) and sp[j]: j += 1
            segs.append([i * 0.025, j * 0.025]); i = j
        else: i += 1
    m = []
    for s in segs:
        if m and s[0] - m[-1][1] < a.min_gap: m[-1][1] = s[1]
        else: m.append(s)
    segs = [s for s in m if s[1] - s[0] > 0.12]
    clauses = [c.strip() for c in re.split(r"(?<=[,.;:!?])\s+", a.script.strip()) if c.strip()]
    cw = [c.split() for c in clauses]; cs = [sum(syl(w) for w in ws) for ws in cw]; spd = sum(s[1] - s[0] for s in segs) / max(1, sum(cs))  # s per syllable
    # DP: assign consecutive clauses to segments (each segment gets >=1 clause, clauses stay in order); cost = duration mismatch
    C, S = len(clauses), len(segs); INF = 1e18; best = np.full((S + 1, C + 1), INF); back = {}; best[0, 0] = 0
    for si in range(1, S + 1):
        for ci in range(0, C + 1):
            for cj in range(max(0, ci - 8), ci + 1):  # clauses cj..ci-1 -> segment si-1 (cj==ci means empty seg: penalised)
                if best[si - 1, cj] >= INF: continue
                dur = segs[si - 1][1] - segs[si - 1][0]; pred = sum(cs[cj:ci]) * spd
                cost = best[si - 1, cj] + ((dur - pred) ** 2 if ci > cj else 4.0 + dur)
                if cost < best[si, ci]: best[si, ci] = cost; back[(si, ci)] = cj
    assign = [[] for _ in range(S)]; ci = C
    if best[S, C] >= INF: print("warning: could not map clauses to segments; falling back to proportional spread"); assign = None
    else:
        for si in range(S, 0, -1): cj = back[(si, ci)]; assign[si - 1] = list(range(cj, ci)); ci = cj
    words = []
    if assign is None:
        allw = [w for ws in cw for w in ws]; t0, t1 = segs[0][0], segs[-1][1]; tot = sum(syl(w) for w in allw); t = t0
        for w in allw: d = (t1 - t0) * syl(w) / tot; words.append([w, t, t + d]); t += d
    else:
        for si, cl in enumerate(assign):
            ws = [w for c in cl for w in cw[c]]
            if not ws: continue
            t0, t1 = segs[si]; tot = sum(syl(w) for w in ws); t = t0; bounds = []
            for w in ws: d = (t1 - t0) * syl(w) / tot; bounds.append([w, t, t + d]); t += d
            # snap interior boundaries to the lowest-energy frame within ±70 ms
            for k in range(1, len(bounds)):
                b = bounds[k][1]; lo, hi = int(max(t0, b - 0.07) / 0.025), int(min(t1, b + 0.07) / 0.025) + 1
                if hi > lo: nb = (lo + int(np.argmin(db[lo:hi]))) * 0.025; bounds[k - 1][2] = nb; bounds[k][1] = nb
            words += bounds
    em = {w.strip().lower() for w in a.emph.split(",") if w.strip()}
    out = [dict(t=re.sub(r"^[,.;:!?]+|[,.;:!?]+$", "", w), s=round(s, 3), e=round(e, 3), **({"emph": True} if re.sub(r"[^\wáéíóúâêôãõàç%]", "", w.lower()) in em else {})) for w, s, e in words]
    json.dump(out, open(a.out, "w"), ensure_ascii=False, indent=1); print("%d words, %d speech segments, %.1fs -> %s" % (len(out), len(segs), out[-1]["e"], a.out))
if __name__ == "__main__": main()
