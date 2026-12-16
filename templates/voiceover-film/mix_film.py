#!/usr/bin/env python3
"""Deterministic soundtrack for one voice: VO (the user's ElevenLabs take) + licensed music (drop on the first verb, ducked under speech)
+ real SFX on the instant of each picture cause (timelines/<voice>.events.json). Raw sources are gitignored (Mixkit licences).
usage: python3 mix_film.py <voice>  -> hf/assets/audio/soundtrack_<voice>_raw.wav + cue_report_<voice>.md ; then master.sh <voice>"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt
H = os.path.dirname(os.path.abspath(__file__)); A = f"{H}/hf/assets/audio"; voice = sys.argv[1]
SR = 48000
TL = json.load(open(f"{H}/timelines/{voice}.json")); E = json.load(open(f"{H}/timelines/{voice}.events.json")); D = E["D"]
SRC = json.load(open(f"{A}/sources.json")); N = int(round(D * SR)); mix = np.zeros((N, 2)); _c = {}
def load(k):
    if k in _c: return _c[k]
    ext = os.path.splitext(SRC[k]["url"])[1]; p = f"{A}/src/{k}{ext}"
    if ext == ".mp3":
        w = f"{A}/src/{k}.decoded.wav"
        if not os.path.exists(w): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-ar", str(SR), "-c:a", "pcm_f32le", w], check=True)
        p = w
    y, sr = sf.read(p, always_2d=True, dtype="float64")
    y = np.repeat(y, 2, 1) if y.shape[1] == 1 else y[:, :2]
    if sr != SR:
        g = np.gcd(sr, SR); y = resample_poly(y, SR // g, sr // g, axis=0)
    _c[k] = y; return y
def sync(y, mode):
    a = np.abs(y).max(1)
    return 0 if mode == "start" else int(np.argmax(a)) if mode == "peak" else int(np.argmax(a > a.max() * 10 ** (-30 / 20)))
def place(y, s, g):
    if s < 0:
        y = y[-s:].copy(); s = 0; k = min(len(y), int(0.003 * SR)); y[:k] *= np.linspace(0, 1, k)[:, None]
    e = min(N, s + len(y))
    if e > s: mix[s:e] += y[: e - s] * 10 ** (g / 20)
def rms_db(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12)
# --- VO ---
vo = sf.read(f"{A}/vo/{voice}.wav", dtype="float64")[0]; vo = vo if vo.ndim == 1 else vo.mean(1)
vo2 = np.zeros((N, 2)); n = min(N, len(vo)); vo2[:n] = vo[:n, None]
# --- speech activity (from the measured clauses) -> ducking curve for the music ---
DUCK_DB, ATT, REL = -9.0, 0.04, 0.40
tgt = np.zeros(N)
for c in TL["clauses"]:
    tgt[int((c["start"] - 0.03) * SR): int((c["end"] + 0.02) * SR)] = DUCK_DB
# one-pole smoothing, different attack/release (deterministic loop in blocks of 1 ms)
step = SR // 1000; g = np.zeros(N); cur = 0.0
for i in range(0, N, step):
    t = tgt[i]; k = 1 - np.exp(-0.001 / (ATT if t < cur else REL)); cur += (t - cur) * k; g[i:i + step] = cur
duck = 10 ** (g / 20)
# --- music: drop of track 474 (music time 15.868) lands on the first verb ---
DROP_M = 15.868; shift = DROP_M - E["v"][0]; m_in = shift; m_out = shift + D
m = load("music_474")[int(m_in * SR): int(m_out * SR)].copy()
if len(m) < N: m = np.vstack([m, np.zeros((N - len(m), 2))])
fo = int(0.9 * SR); m[-fo:] *= (np.linspace(1, 0, fo) ** 2)[:, None]
fi = int(0.4 * SR); m[:fi] *= np.linspace(0, 1, fi)[:, None]
active = tgt < 0
music_gain = (rms_db(vo2[active]) - 6.0) - rms_db(m[active])     # music (un-ducked) 6 dB under the speech RMS, then ducked 9 dB more
mix += vo2 + m * 10 ** (music_gain / 20) * duck[:, None]
bed = mix.copy()
# --- SFX: (id, source, event time, sync mode, gain dB, extra) ---
v = E["v"]
S = [("tile1", "sfx_2568", E["hk"][0], "onset", -9), ("tile2", "sfx_2568", E["hk"][1], "onset", -9), ("tile3", "sfx_2568", E["hk"][2], "onset", -9), ("tile4", "sfx_2568", E["hk_p"], "onset", -9),
     ("click1", "sfx_2573", E["hk_click"], "onset", -8),
     ("seam1", "sfx_3115", E["B"][0] - 0.15, "peak", -10),
     ("logo", "sfx_3115", E["logo"], "peak", -12), ("frame", "sfx_3115", E["frame"], "peak", -14),
     ("dive", "sfx_168", E["dive"] + 0.45, "peak", -14),
     ("chip1", "sfx_2568", E["chips"][0], "onset", -10), ("chip2", "sfx_2568", E["chips"][1], "onset", -10), ("chip3", "sfx_2573", E["chips"][2], "onset", -12),
     ("brick", "sfx_2299", E["brick"] + 0.05, "onset", -10),
     ("seam2", "sfx_3115", E["B"][1] - 0.15, "peak", -8),
     ("plan", "sfx_810", v[0] + 0.1, "peak", -14),
     ("stamp", "sfx_2980", E["stamp"], "peak", -9),
     ("hammer", "sfx_830", v[2] + 0.1, "onset", -10),
     ("wipe1", "sfx_3115", E["refo"], "peak", -14),
     ("switch", "sfx_2585", E["elec"] + 0.1, "onset", -8),
     ("wipe2", "sfx_3115", E["canal"], "peak", -14),
     ("key", "sfx_2573", E["key"] + 0.2, "onset", -10),
     ("seam3", "sfx_3115", E["B"][2] - 0.15, "peak", -10),
     ("pill1", "sfx_2568", E["p1"], "onset", -10), ("pill2", "sfx_2568", E["p2"], "onset", -10), ("merge", "sfx_2573", E["merge"] + 0.1, "onset", -9)]
S += [(f"shutter{i+1}", "sfx_1133", E["grid"] + 0.04 + i * 0.13 + 0.1, "peak", -11) for i in range(6)]
S += [("seam4", "sfx_3115", E["B"][3] - 0.15, "peak", -10), ("partner", "sfx_2568", E["partner"], "onset", -10),
      ("trace", "sfx_168", E["trace"] + 0.4, "peak", -15), ("keyland", "sfx_2573", E["chaves"] + 0.12, "onset", -8),
      ("seam5", "sfx_3115", E["B"][4] - 0.15, "peak", -10), ("swell", "sfx_2669", E["end_logo"], "peak", -10),
      ("cta", "sfx_2568", E["cta"], "onset", -10), ("click2", "sfx_2573", E["click"], "onset", -7), ("wa", "sfx_2568", E["wa"], "onset", -10),
      ("final", "sfx_563", E["final"], "onset", -5)]
rep = []
for id_, src, at, mode, gdb in S:
    y = load(src).copy()
    off = sync(y, mode); start = int(round(at * SR)) - off
    if id_ == "final": pass
    # audibility: 30 ms RMS of the sfx at its sync point vs the bed (VO + music) in the same window
    a = int(at * SR); w = int(0.03 * SR); sfx_w = y[max(off, 0): max(off, 0) + w] * 10 ** (gdb / 20)
    bed_db = rms_db(bed[a: a + w]) if a + w < N else -90
    over = rms_db(sfx_w) - bed_db
    if over < 3.0:   # audibility rule: >= +3 dB over the bed at the onset, capped so an effect never swamps the voice
        cap = -8.0 if src in ("sfx_2568", "sfx_2573") else -6.0
        gdb = min(cap, gdb + (3.0 - over)) if gdb < cap else gdb
        sfx_w = y[max(off, 0): max(off, 0) + w] * 10 ** (gdb / 20); over = rms_db(sfx_w) - bed_db
    rep.append((id_, src, at, start / SR, round(gdb, 1), over))
    place(y, start, gdb)
fin = [r for r in rep if r[0] == "final"]
sf.write(f"{A}/soundtrack_{voice}_raw.wav", mix.astype(np.float32), SR, subtype="FLOAT")
with open(f"{A}/cue_report_{voice}.md", "w") as f:
    f.write(f"music: track 474 in at {m_in:.3f}s (drop 15.868 -> video {E['v'][0]:.3f}s), music gain {music_gain:.1f} dB, duck {DUCK_DB} dB (att {ATT}s / rel {REL}s)\n\n| cue | source | sync at (s) | file starts (s) | gain dB | over bed (dB, 30 ms) |\n| --- | --- | --- | --- | --- | --- |\n")
    for r in rep: f.write(f"| {r[0]} | {r[1]} | {r[2]:.3f} | {r[3]:.3f} | {r[4]} | {r[5]:+.1f} |\n")
print(open(f"{A}/cue_report_{voice}.md").read())
print("raw peak", 20 * np.log10(np.abs(mix).max()))
