#!/usr/bin/env python3
"""Deterministic soundtrack builder: real recordings only (sources.json), placed per cues.json.

1. python3 fetch.py            (sources are not in git: Mixkit licence forbids redistributing raw items)
2. python3 mix.py              -> soundtrack_raw.wav (48 kHz float mix) + cue report
3. master (MASTER.md)          -> soundtrack.wav
Sync points are measured from each file (onset = first sample above -30 dB of its peak, or its peak),
so 'at' in the cue sheet is where the audible transient lands, not where the file starts.
"""
import json, os, subprocess, sys
import numpy as np
import soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt

HERE = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(HERE, "cues.json")))
SRC = json.load(open(os.path.join(HERE, "sources.json")))
SR = C["sample_rate"]; N = int(round(C["duration"] * SR)); T0 = int(round(C.get("offset", 0) * SR))
mix = np.zeros((N, 2), np.float64)
_cache = {}


def load(key):
    if key in _cache:
        return _cache[key]
    ext = os.path.splitext(SRC[key]["url"])[1]
    path = os.path.join(HERE, "src", key + ext)
    if ext == ".mp3":  # decode once to wav via ffmpeg (deterministic)
        wav = os.path.join(HERE, "src", key + ".decoded.wav")
        if not os.path.exists(wav):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-ar", str(SR), "-c:a", "pcm_f32le", wav], check=True)
        path = wav
    y, sr = sf.read(path, always_2d=True, dtype="float64")
    if y.shape[1] == 1:
        y = np.repeat(y, 2, 1)
    y = y[:, :2]
    if sr != SR:
        g = np.gcd(sr, SR)
        y = resample_poly(y, SR // g, sr // g, axis=0)
    _cache[key] = y
    return y


def sync_offset(y, mode):
    a = np.abs(y).max(1)
    if mode == "start":
        return 0
    if mode == "peak":
        return int(np.argmax(a))
    return int(np.argmax(a > a.max() * 10 ** (-30 / 20)))  # onset


def fades(y, fi, fo):
    n = len(y)
    if fi:
        k = min(n, int(fi * SR)); y[:k] *= np.linspace(0, 1, k)[:, None]
    if fo:
        k = min(n, int(fo * SR)); y[n - k:] *= np.linspace(1, 0, k)[:, None] ** 2
    return y


def place(y, at_sample, gain_db):
    g = 10 ** (gain_db / 20)
    s = at_sample
    if s < 0:  # head cut before the sync point: 3 ms fade so the cut is not a click (step = broadband, AAC rings on it)
        y = y[-s:].copy(); s = 0
        k = min(len(y), int(0.003 * SR)); y[:k] *= np.linspace(0, 1, k)[:, None]
    e = min(N, s + len(y))
    if e > s:
        mix[s:e] += y[: e - s] * g


report = []
# music
m = C["music"]; y = load(m["src"])
y = y[int(m["in"] * SR): int(m["out"] * SR)].copy()
y = fades(y, 0, m.get("fade_out", 0))
place(y, T0, m["gain_db"])
report.append(("music", m["src"], 0.0, m["out"], m["gain_db"]))

for c in C["cues"]:
    y = load(c["src"]).copy()
    if "in" in c:
        y = y[int(c["in"] * SR): int((c["in"] + c.get("len", 1e9)) * SR)]
    if "lowpass" in c:
        y = sosfilt(butter(4, c["lowpass"], "lowpass", fs=SR, output="sos"), y, axis=0)
    if "highpass" in c:
        y = sosfilt(butter(2, c["highpass"], "highpass", fs=SR, output="sos"), y, axis=0)
    off = sync_offset(y, c["sync"])
    start = T0 + int(round(c["at"] * SR)) - off
    if "end" in c:  # hard end time in video seconds (with fade_out before it)
        keep = T0 + int(round(c["end"] * SR)) - max(start, 0)
        y = y[: max(0, keep + max(0, -start))]
    y = fades(y, c.get("fade_in", 0), c.get("fade_out", 0))
    place(y, start, c["gain_db"])
    report.append((c["id"], c["src"], c["at"], start / SR, c["gain_db"]))

peak = np.abs(mix).max()
sf.write(os.path.join(HERE, "soundtrack_raw.wav"), mix.astype(np.float32), SR, subtype="FLOAT")
with open(os.path.join(HERE, "cue_report.md"), "w") as f:
    f.write("| cue | source | sync at (s) | file starts at (s) | gain dB |\n| --- | --- | --- | --- | --- |\n")
    for r in report:
        f.write(f"| {r[0]} | {r[1]} | {r[2]:.3f} | {r[3]:.3f} | {r[4]} |\n")
print(f"mixed {len(report)} layers, {C['duration']} s, raw peak {20*np.log10(peak):.2f} dBFS")
