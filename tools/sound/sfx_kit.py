#!/usr/bin/env python3
"""SFX kit — deterministic, layered, key-aware sound effects synthesised with numpy/scipy (48 kHz mono; stereo at mix time).
Builds on synth_lib.py (same helpers). Every effect returns (audio, peak_t): `peak_t` = seconds from the start of the sample to its
loudest moment, so a mixer can put the PEAK on the visual event (tutor rule, knowledge/15 §C: whoosh peak on the transition midpoint,
not its start). Hits are 3 layers (sub / body / air) with ≈ -5 dB steps (rule: stack 3-5 layers, never one 'perfect' sound).
Variants: pass variant=0..N: ±2 semitones, ±5 % time, ±1.5 dB, deterministic per (name, variant).

  python3 tools/sound/sfx_kit.py render OUTDIR      # render the whole library + print centroid / peak-time / level table
Targets (D, ours): phone speakers have little below 300 Hz -> every effect has energy > 800 Hz (centroid >= 900 Hz, checked in `render`).
Not copies of any commercial UI sound; all synthesised here. Licence: ours, no third-party audio."""
import sys, os, json, zlib
import numpy as np, scipy.signal as ss

SR = 48000


def _rng(name, variant):
    return np.random.default_rng(zlib.crc32(("%s:%d" % (name, variant)).encode()))


def _t(d):
    return np.arange(int(d * SR)) / SR


def _env(n, a, r):
    e = np.ones(n)
    na = max(1, int(a * SR))
    e[:na] = np.linspace(0, 1, na)
    e[na:] = np.exp(-np.arange(n - na) / (r * SR))
    return e


def _bp(x, lo, hi, o=3):
    hi = min(hi, SR * 0.45)
    return ss.sosfilt(ss.butter(o, [lo, hi], "band", fs=SR, output="sos"), x)


def _lp(x, f, o=3):
    return ss.sosfilt(ss.butter(o, f, "low", fs=SR, output="sos"), x)


def _hp(x, f, o=3):
    return ss.sosfilt(ss.butter(o, f, "high", fs=SR, output="sos"), x)


def _fade(x, ms=3):
    n = max(2, int(ms / 1000 * SR))
    x = x.copy()
    x[:n] *= np.linspace(0, 1, n)
    x[-n:] *= np.linspace(1, 0, n)
    return x


def _pk(x, db):
    m = np.max(np.abs(x)) + 1e-12
    return x / m * 10 ** (db / 20)


def _peak_t(x):
    # loudest 20 ms RMS window centre
    w = int(0.02 * SR)
    r = np.sqrt(np.convolve(x * x, np.ones(w) / w, "same"))
    return float(np.argmax(r) / SR)


def _vary(x, name, variant):
    """±2 semitones (resample), ±5 % time is implied by the pitch factor, ±1.5 dB gain; variant 0 = unchanged"""
    if variant == 0:
        return x
    g = _rng(name + "#var", variant)
    semi = g.uniform(-2, 2)
    f = 2 ** (semi / 12)
    n = int(len(x) / f)
    y = ss.resample(x, n)
    return y * 10 ** (g.uniform(-1.5, 1.5) / 20)


def _wrap(name, fn):
    def f(variant=0, **kw):
        x = fn(_rng(name, variant), **kw)
        x = _vary(x, name, variant)
        return _fade(x, 3), _peak_t(x)
    f.__name__ = name
    return f


# ---------------------------------------------------------------- effects
def _tap(r, f=2200, d=0.07):
    tt = _t(d)
    body = np.sin(2 * np.pi * f * tt) * _env(len(tt), 0.0003, 0.012)
    tick = _hp(r.standard_normal(len(tt)), 3500) * _env(len(tt), 0.0002, 0.004)
    low = np.sin(2 * np.pi * (f / 3) * tt) * _env(len(tt), 0.0004, 0.02)
    return _pk(body + 0.5 * tick / (np.max(abs(tick)) + 1e-9) + 0.3 * low, -10)


def _pop(r, f=900, d=0.14):
    tt = _t(d)
    ph = 2 * np.pi * np.cumsum(f * (1.6 * np.exp(-tt * 28) + 1)) / SR
    return _pk(np.sin(ph) * _env(len(tt), 0.0008, 0.035) + 0.15 * _bp(r.standard_normal(len(tt)), 1500, 6000) * _env(len(tt), 0.0003, 0.01), -9)


def _whoosh(r, d=0.55, f_a=400, f_b=5200, peak=0.55):
    """noise through log-spaced bands, a spotlight sweeps upward; amplitude envelope PEAKS at `peak` (fraction of d)"""
    n = int(d * SR)
    x = r.standard_normal(n)
    pos = np.linspace(0, 1, n)
    y = np.zeros(n)
    cs = np.geomspace(f_a, f_b, 10)
    for k, c in enumerate(cs):
        g = np.exp(-((pos - k / 9) / 0.2) ** 2)
        y += _bp(x, c * 0.7, c * 1.45) * g
    # asymmetric bell: rises to `peak`, falls after
    e = np.where(pos < peak, np.sin(0.5 * np.pi * pos / peak) ** 2, np.cos(0.5 * np.pi * (pos - peak) / (1 - peak)) ** 2)
    return _pk(y * e, -7)


def _swish(r, d=0.32):  # short card-motion swish, brighter
    return _whoosh(r, d=d, f_a=900, f_b=7500, peak=0.5)


def _riser(r, d=2.0, bpm=None, f_lo=250, f_hi=3200):
    if bpm:
        d = round(d * bpm / 60.0) * 60.0 / bpm if d * bpm / 60.0 >= 1 else d
    tt = _t(d)
    cum = np.cumsum(f_lo * np.geomspace(1, f_hi / f_lo, len(tt))) / SR
    tone = np.sin(2 * np.pi * cum) * 0.35 + np.sin(2 * np.pi * 2 * cum) * 0.15
    noise = _bp(r.standard_normal(len(tt)), 500, 6500)
    amp = np.linspace(0, 1, len(tt)) ** 2.2
    return _pk((tone + 0.35 * noise / (np.max(abs(noise)) + 1e-9)) * amp, -9)


def _impact(r, f0=52, d=1.4):
    """3 layers: sub (pitch-dropping sine) -0 dB, body (noise 120-900 Hz + click) -5 dB, air (HF tail) -10 dB"""
    tt = _t(d)
    n = len(tt)
    sub = np.sin(2 * np.pi * (f0 + 38 * np.exp(-tt * 16)) * tt) * _env(n, 0.002, 0.4)
    body = _bp(r.standard_normal(n), 120, 900) * _env(n, 0.001, 0.12)
    body = body / (np.max(abs(body)) + 1e-9) * 10 ** (-5 / 20)
    click = _hp(r.standard_normal(n), 3000) * _env(n, 0.0004, 0.01)
    click = click / (np.max(abs(click)) + 1e-9) * 10 ** (-8 / 20)
    air = _bp(r.standard_normal(n), 1800, 9000) * _env(n, 0.02, 0.35)
    air = air / (np.max(abs(air)) + 1e-9) * 10 ** (-10 / 20)
    return _pk(np.tanh(1.4 * (sub + body + click + air)), -4)


def _ding(r, key=880.0, d=1.2):
    """bell tuned to `key` Hz (partials 1, 2.0, 3.0, 4.2 — all >= 800 Hz for phone speakers when key >= 800)"""
    tt = _t(d)
    x = sum(a * np.sin(2 * np.pi * key * m * tt) * _env(len(tt), 0.002, dd) for m, a, dd in [(1, 1, 0.55), (2.0, 0.45, 0.35), (3.0, 0.22, 0.22), (4.2, 0.1, 0.12)])
    return _pk(x, -9)


def _shimmer(r, d=1.0, key=1760.0):
    tt = _t(d)
    x = sum(np.sin(2 * np.pi * key * m * tt + r.uniform(0, 6.28)) * _env(len(tt), 0.01 + i * 0.02, 0.2 + 0.05 * i) for i, m in enumerate([1, 1.5, 2, 3, 4]))
    return _pk(x * (1 + 0.3 * np.sin(2 * np.pi * 9 * tt)), -11)


def _reverse_swell(r, d=1.0):
    n = int(d * SR)
    x = _bp(r.standard_normal(n), 700, 8000)
    e = np.linspace(0, 1, n) ** 3
    return _pk(x * e, -9)


def _glitch(r, d=0.22):
    n = int(d * SR)
    x = np.zeros(n)
    k = 0
    while k < n:
        L = int(r.uniform(0.004, 0.02) * SR)
        f = r.uniform(900, 6000)
        seg = np.sign(np.sin(2 * np.pi * f * _t(L / SR)[:L])) * r.uniform(0.3, 1)
        x[k:k + len(seg)] += seg[: n - k]
        k += L + int(r.uniform(0, 0.012) * SR)
    return _pk(_bp(x, 800, 9000), -12)


def _typing(r, d=0.5):  # 3 soft ticks (typing indicator)
    n = int(d * SR)
    x = np.zeros(n)
    for i, at in enumerate([0.02, 0.18, 0.34]):
        s = _tap(r, f=1800 + 250 * i, d=0.05)
        a = int(at * SR)
        x[a:a + len(s)] += s[: n - a] * 10 ** (-3 * i / 20)
    return _pk(x, -14)


def _send(r):  # message sent: rising swish into a pop
    w = _swish(r, d=0.22)
    p = _pop(r, f=1100)
    x = np.zeros(int(0.5 * SR))
    x[: len(w)] += w * 0.6
    a = int(0.16 * SR)
    x[a:a + len(p)] += p[: len(x) - a]
    return _pk(x, -9)


def _receive(r):  # message received: soft two-note ding
    d1 = _ding(r, key=1320, d=0.5)
    d2 = _ding(r, key=1760, d=0.6)
    x = np.zeros(int(0.8 * SR))
    x[: len(d1)] += d1 * 0.8
    a = int(0.09 * SR)
    x[a:a + len(d2)] += d2[: len(x) - a]
    return _pk(x, -10)


LIB = {n: _wrap(n, f) for n, f in dict(tap=_tap, pop=_pop, whoosh=_whoosh, swish=_swish, riser=_riser, impact=_impact, ding=_ding, shimmer=_shimmer,
                                       reverse_swell=_reverse_swell, glitch=_glitch, typing=_typing, send=_send, receive=_receive).items()}


def get(name, variant=0, **kw):
    if name not in LIB:
        raise KeyError("unknown sfx '%s' (have %s)" % (name, sorted(LIB)))
    return LIB[name](variant, **kw)


def centroid(x):
    S = np.abs(np.fft.rfft(x))
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return float((S * f).sum() / (S.sum() + 1e-12))


def render(outdir):
    import soundfile as sf
    os.makedirs(outdir, exist_ok=True)
    rows = []
    for name in sorted(LIB):
        for v in (0, 1, 2):
            x, pk = get(name, v)
            sf.write(os.path.join(outdir, "%s_v%d.wav" % (name, v)), x.astype(np.float32), SR, subtype="FLOAT")
            rows.append(dict(name=name, variant=v, dur_s=round(len(x) / SR, 3), peak_t=round(pk, 3), centroid_hz=round(centroid(x)), peak_db=round(20 * np.log10(np.max(np.abs(x))), 1), rms_db=round(20 * np.log10(np.sqrt(np.mean(x * x)) + 1e-12), 1)))
    json.dump(rows, open(os.path.join(outdir, "library.json"), "w"), indent=1)
    print("%-14s %2s %6s %7s %9s %7s %7s" % ("name", "v", "dur", "peak_t", "centroid", "peakdB", "rmsdB"))
    for r in rows:
        print("%-14s %2d %6.2f %7.3f %9d %7.1f %7.1f%s" % (r["name"], r["variant"], r["dur_s"], r["peak_t"], r["centroid_hz"], r["peak_db"], r["rms_db"], "   <900Hz!" if r["centroid_hz"] < 900 else ""))
    return rows


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "render":
        render(sys.argv[2])
    else:
        print(__doc__)
