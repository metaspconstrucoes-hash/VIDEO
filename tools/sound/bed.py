#!/usr/bin/env python3
"""bed.py — deterministic synthesised music beds (scratch/placeholder-grade, own synthesis = no licence issues).
  python3 tools/sound/bed.py STYLE out.wav --length 49.56 [--vo-from 0.4 --vo-to 44.5 --vo-db -9]
STYLE: warm (slow pads + soft plucks, 60 bpm, A-minor) | pulse (minimal 92 bpm tick/marimba/sub) | drive (108 bpm kick/bass/stabs, builds to the 34 s brand line)
The bed is written at 'full' level with a VO-region dip automation (default -9 dB between --vo-from/--vo-to, smooth 0.8 s ramps) so it sits under a voice.
Real mix with the recorded VO = tools/sound/mix_vo.sh (sidechain duck + loudness). For a final licensed-music version swap this bed for a Mixkit track."""
import sys, numpy as np, scipy.signal as ss, soundfile as sf
SR = 48000
def T(d): return np.arange(int(d * SR)) / SR
def lp(x, f, o=2): return ss.sosfilt(ss.butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return ss.sosfilt(ss.butter(o, f, 'high', fs=SR, output='sos'), x)
def midi(n): return 440 * 2 ** ((n - 69) / 12)
def adsr(n, a=.01, r=.3):
    t = np.arange(n) / SR; e = np.minimum(1, t / max(a, 1e-3)) * np.exp(-t / r); return e
def put(buf, x, at, g=1.0):
    s = int(at * SR)
    if s >= len(buf): return
    x = x[:len(buf) - s]; buf[s:s + len(x)] += x * g
def pad(notes, d, bright=1800):
    t = T(d); x = np.zeros_like(t)
    for n in notes:
        f = midi(n)
        for det in (-0.07, 0.0, 0.07):
            x += ss.sawtooth(2 * np.pi * f * (1 + det * .01) * t) * .12 + np.sin(2 * np.pi * f * t) * .08
    x = lp(x, bright); a = np.minimum(1, t / 1.2) * np.minimum(1, (d - t) / 1.4); return x * a
def pluck(n, d=1.4, dark=3200):
    t = T(d); f = midi(n); x = sum(np.sin(2 * np.pi * f * k * t) * (1 / k ** 1.3) for k in (1, 2, 3, 4, 5)); return lp(x, dark) * adsr(len(t), .004, .35) * .6
def marimba(n, d=.9):
    t = T(d); f = midi(n); x = np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 18); return x * adsr(len(t), .002, .14) * .6
def kick(d=.45):
    t = T(d); f = 48 + 110 * np.exp(-t * 22); ph = 2 * np.pi * np.cumsum(f) / SR; return np.sin(ph) * np.exp(-t * 7.5) * .95
def hat(d=.07, rng=None):
    n = rng.standard_normal(int(d * SR)); return hp(n, 7000) * np.exp(-T(d) * 55) * .25
def bass(n, d=.4):
    t = T(d); f = midi(n); x = ss.sawtooth(2 * np.pi * f * t) * .5 + np.sin(2 * np.pi * f * t) * .6; return lp(x, 380) * adsr(len(t), .006, .28) * .8
def reverb(x, wet=.25):
    out = np.zeros_like(x); 
    for dl, g in ((.037, .55), (.071, .45), (.109, .38), (.157, .3)):
        k = int(dl * SR); y = np.zeros_like(x); y[k:] = x[:-k] * g; out += y
    out = lp(out, 4500)
    return x * (1 - wet * .4) + out * wet
def render(style, length):
    N = int(length * SR); L = np.zeros(N); R = np.zeros(N); rng = np.random.default_rng(5)
    def both(buf): return buf
    m = np.zeros(N)
    if style == "warm":
        ch = [(45, 57, 60, 64, 67), (41, 53, 57, 60, 64), (48, 55, 60, 64, 67), (43, 55, 59, 62, 66)]  # Am9 Fmaj7 C G
        bar = 4.0; n = int(length / bar) + 1
        for i in range(n):
            put(m, pad(ch[i % 4], bar + 1.6), i * bar, .9)
            arp = [ch[i % 4][k] + 12 for k in (1, 2, 3, 4, 3, 2, 1, 2)]
            for j, nt in enumerate(arp):
                if 8 <= i * bar + j * .5 and (j % 2 == 0 or i % 2): put(m, pluck(nt), i * bar + j * .5, .32)
        m = reverb(m, .35)
    elif style == "pulse":
        bpm = 92; b = 60 / bpm; root = 33
        put(m, lp(np.sin(2 * np.pi * midi(root) * T(length)) * .5, 120) * np.minimum(1, T(length) / 2), 0, .9)
        pent = [57, 60, 62, 64, 67, 69, 72]
        for i in range(int(length / (b / 2))):
            t0 = i * b / 2
            if i % 2 == 0: put(m, hat(rng=rng), t0 + b / 4, .5)
            if i % 4 in (0, 3) and t0 > 2: put(m, marimba(pent[(i * 3 + i // 8) % 7]), t0, .38)
            if i % 8 == 0: put(m, pad((45, 52, 57), b * 4, 1200), t0, .45)
        m = reverb(m, .22)
    else:  # drive
        bpm = 108; b = 60 / bpm; roots = [45, 45, 41, 43]
        for i in range(int(length / b)):
            t0 = i * b; bar = int(t0 / (b * 4)); intense = 1.0 if 11.7 <= t0 < 48 else .55
            if t0 > 1.0: put(m, kick(), t0, .9 * intense)
            put(m, hat(rng=rng), t0 + b / 2, .55 * intense)
            if i % 2 == 1 and t0 > 11: put(m, hat(.05, rng), t0 + b / 4, .4)
            put(m, bass(roots[bar % 4] - (12 if i % 2 else 0)), t0, .6 * intense)
            if i % 4 == 0 and t0 > 3: put(m, pad((roots[bar % 4] + 12, roots[bar % 4] + 19, roots[bar % 4] + 24), b * 3.6, 1600), t0, .5)
        m = reverb(m, .18)
    m = m / (np.max(np.abs(m)) + 1e-9) * .6
    return np.stack([m, np.roll(m, int(.011 * SR)) * .97], 1)
def main():
    a = sys.argv[1:]
    if len(a) < 2: print(__doc__); return
    opt = lambda k, d: type(d)(a[a.index(k) + 1]) if k in a else d
    length = opt("--length", 49.56); v0 = opt("--vo-from", 0.4); v1 = opt("--vo-to", 44.5); vdb = opt("--vo-db", -9.0)
    x = render(a[0], length); t = np.arange(len(x)) / SR
    g = np.ones(len(x)); dip = 10 ** (vdb / 20)
    ramp = lambda t, a_, b_: np.clip((t - a_) / .8, 0, 1)
    g = 1 - (1 - dip) * (ramp(t, v0, 0) * (1 - ramp(t, v1, 0)))
    fo = np.clip((length - t) / 2.0, 0, 1); x = x * (g * fo)[:, None]
    sf.write(a[1], x.astype(np.float32), SR, subtype="FLOAT"); print("bed", a[0], "->", a[1], "peak %.1f dBFS" % (20 * np.log10(np.max(np.abs(x)) + 1e-9)))
if __name__ == "__main__": main()
