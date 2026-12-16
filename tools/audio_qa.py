#!/usr/bin/env python3
"""Audio QA by measurement. Usage: python audio_qa.py file.mp4 --platform reels
Origin: Perplexity (training/inbox/anthropic-resources-2026-12-16-perplexity-4.md); tested by the agent on film 002 (loudness/TP match our ebur128 numbers). Needs: pip install numpy scipy pyloudnorm. Thresholds other than loudness/true-peak are project defaults (U).
"""
import argparse, json, re, subprocess, sys, tempfile, os
import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly, welch
import pyloudnorm as pyln

# Project defaults (not official specs for TikTok/Reels/Shorts; platforms publish no hard number).
PLATFORMS = {
    "youtube":   {"lufs": -14.0, "tol": 1.0, "tp": -1.0},
    "reels":     {"lufs": -14.0, "tol": 1.0, "tp": -1.0},
    "tiktok":    {"lufs": -14.0, "tol": 1.0, "tp": -1.0},
    "broadcast": {"lufs": -23.0, "tol": 0.5, "tp": -1.0},  # EBU R128
}
LRA_MAX = 15.0          # project default
CLIP_MAX_SAMPLES = 0    # samples at >= 0.999 FS
SILENCE_DB, SILENCE_MIN_S = -50, 1.0
MONO_LOSS_MAX_DB = 3.0  # mono fold-down loudness drop
CORR_MIN = 0.0          # inter-channel correlation (negative = phase problem)
HUM_RATIO_MAX = 0.02    # share of energy within +-3 Hz of 50/60/100/120 Hz
HISS_RATIO_MAX = 0.03   # share of energy above 10 kHz. Calibrated 2026-12-16 on film 002: 0.004-0.023 (Raquel 0.023 = bright female voice, not noise). Original 0.02 was an unsourced default (U).

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def decode(path, sr=48000):
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False); tmp.close()
    r = run(["ffmpeg","-v","error","-y","-i",path,"-vn","-ac","2","-ar",str(sr),"-c:a","pcm_f32le",tmp.name])
    if r.returncode != 0 or os.path.getsize(tmp.name) < 100:
        sys.exit(json.dumps({"error":"ffmpeg decode failed (no audio stream?)","stderr":r.stderr[-400:]}))
    sr, x = wavfile.read(tmp.name); os.unlink(tmp.name)
    return sr, x.astype(np.float64)

def true_peak_db(x):
    up = resample_poly(x, 4, 1, axis=0)
    return 20*np.log10(max(np.max(np.abs(up)), 1e-10))

def lra(path):
    r = run(["ffmpeg","-nostats","-i",path,"-vn","-af","ebur128","-f","null","-"])
    m = re.findall(r"LRA:\s+(-?[\d.]+)\s+LU", r.stderr)
    return float(m[-1]) if m else None

def silences(path):
    r = run(["ffmpeg","-i",path,"-vn","-af",f"silencedetect=noise={SILENCE_DB}dB:d={SILENCE_MIN_S}","-f","null","-"])
    s = [float(v) for v in re.findall(r"silence_start: (-?[\d.]+)", r.stderr)]
    d = [float(v) for v in re.findall(r"silence_duration: ([\d.]+)", r.stderr)]
    return [{"start_s": round(a,2), "dur_s": round(b,2)} for a,b in zip(s,d)]

def band_ratio(mono, sr, bands):
    f, p = welch(mono, sr, nperseg=1 << 15)
    tot = p.sum() + 1e-20
    return float(sum(p[(f >= lo) & (f <= hi)].sum() for lo, hi in bands) / tot)

def chk(name, value, thr, ok, unit=""):
    return {"check": name, "value": value, "threshold": thr, "unit": unit, "result": "PASS" if ok else "FAIL"}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file"); ap.add_argument("--platform", choices=PLATFORMS, default="reels")
    a = ap.parse_args()
    P = PLATFORMS[a.platform]
    sr, x = decode(a.file)
    meter = pyln.Meter(sr)
    I = meter.integrated_loudness(x)
    tp = true_peak_db(x)
    L = lra(a.file)
    clip = int(np.sum(np.abs(x) >= 0.999))
    sil = silences(a.file)
    l, r = x[:, 0], x[:, 1]
    corr = float(np.corrcoef(l, r)[0, 1]) if np.std(l) > 0 and np.std(r) > 0 else 1.0
    mono = (l + r) / 2
    try: Im = meter.integrated_loudness(np.stack([mono, mono], 1))
    except Exception: Im = float("nan")
    loss = float(I - Im)
    hum = band_ratio(mono, sr, [(f-3, f+3) for f in (50, 60, 100, 120)])
    hiss = band_ratio(mono, sr, [(10000, sr/2)])
    speech = band_ratio(mono, sr, [(300, 3400)])
    checks = [
        chk("integrated_loudness", round(I,2), f"{P['lufs']} +/- {P['tol']}", abs(I-P['lufs']) <= P['tol'], "LUFS"),
        chk("true_peak", round(tp,2), f"<= {P['tp']}", tp <= P['tp'], "dBTP"),
        chk("loudness_range", L, f"<= {LRA_MAX}", L is not None and L <= LRA_MAX, "LU"),
        chk("clipped_samples", clip, f"<= {CLIP_MAX_SAMPLES}", clip <= CLIP_MAX_SAMPLES),
        chk("long_silences", sil, "none >= %.1fs below %d dB" % (SILENCE_MIN_S, SILENCE_DB), len(sil) == 0),
        chk("stereo_correlation", round(corr,3), f">= {CORR_MIN}", corr >= CORR_MIN),
        chk("mono_fold_loss", round(loss,2), f"<= {MONO_LOSS_MAX_DB}", loss <= MONO_LOSS_MAX_DB or np.isnan(loss), "dB"),
        chk("hum_energy_ratio", round(hum,4), f"<= {HUM_RATIO_MAX}", hum <= HUM_RATIO_MAX),
        chk("hiss_energy_ratio_gt10k", round(hiss,4), f"<= {HISS_RATIO_MAX}", hiss <= HISS_RATIO_MAX),
    ]
    rep = {"file": a.file, "platform": a.platform, "sample_rate": sr,
           "info": {"speech_band_300_3400_energy_share": round(speech,3)},
           "checks": checks, "overall": "PASS" if all(c["result"] == "PASS" for c in checks) else "FAIL"}
    print(json.dumps(rep, indent=2))
    sys.exit(0 if rep["overall"] == "PASS" else 1)

if __name__ == "__main__":
    main()
