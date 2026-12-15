#!/usr/bin/env python3
"""Deterministic soundtrack for Training 001: a 120 BPM drum pulse + frame-placed SFX.

All sounds are earshot renders (sfx/*.wav, made with `earshot make`, owner-usable output).
The cue sheet below mirrors the picture timeline in ../index.html and compositions/*.html:
change one, change the other. Picture cuts sit on beats (beat = 0.5 s = 15 frames at 30 fps).

Run: python3 assets/make_audio.py   -> assets/soundtrack_raw.wav  (then loudnorm, see log.md)
"""
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).parent
SR, DUR, FPS = 48000, 15.0, 30
F = 1 / FPS  # one frame: sound transients land one frame AFTER their picture event


def load(name: str, semitones: float = 0.0) -> np.ndarray:
    d, sr = sf.read(HERE / "sfx" / f"{name}.wav", always_2d=True)
    assert sr == SR, (name, sr)
    if semitones:  # varispeed pitch shift so repeated sounds are not identical
        r = 2 ** (semitones / 12)
        idx = np.arange(0, len(d) - 1, r)
        d = np.stack([np.interp(idx, np.arange(len(d)), d[:, c]) for c in range(2)], axis=1)
    return d


def db(x: float) -> float:
    return 10 ** (x / 20)


mix = np.zeros((int(SR * DUR), 2))


def place(name: str, t: float, gain_db: float = 0.0, peak: float = 0.0, semitones: float = 0.0) -> None:
    """Place `name` so that its transient/peak (seconds into the file) lands at time t."""
    d = load(name, semitones) * db(gain_db)
    start = int(round((t - peak) * SR))
    if start < 0:
        d, start = d[-start:], 0
    end = min(len(mix), start + len(d))
    mix[start:end] += d[: end - start]


BEAT = 0.5
# ---- bed: 0.5 s .. 11.6 s, then a dramatic comma (silence) before the stamp at 12.0 ----
t = 0.5
i = 0
while t < 11.6 - 1e-6:
    place("drum_kick_punch", t, -5)
    if i % 2 == 1:
        place("drum_snare_tight", t, -9, semitones=(-1 if i % 4 == 3 else 0))
    if t + BEAT / 2 < 11.6:
        place("drum_hat_closed", t + BEAT / 2, -15, semitones=(0.7 if i % 2 else 0))
    t = round(t + BEAT, 6)
    i += 1
# end card (12.9-15.0): half-time, open and calm
for k, tt in enumerate((13.0, 14.0)):
    place("drum_kick_punch", tt, -10 - 3 * k)
place("drum_hat_open", 13.0, -22)

# ---- SFX cue sheet (picture event time -> sound one frame later) ----
place("raw_crack", 0.5 + F, -4)                    # S1 crack draws through the headline
place("raw_crack", 0.8 + F, -21, semitones=-9)     # S1 branch b1 creeps (quiet, low: settling stress)
place("raw_crack", 1.0 + F, -23, semitones=-12)    # S1 branch b2 creeps
place("raw_impact", 0.5 + F, -4, peak=0.15)        #     body of the hit
place("raw_whoosh1", 2.5, -6, peak=0.04)           # seam S1->S2 (peak on the cut)
for k, tt in enumerate((2.5, 3.5, 4.5)):           # S2 problem words ignite
    place(f"raw_pop{k + 1}", tt + F, -6, semitones=(0, 1.5, 3)[k])
place("raw_tick", 4.9 + F, -6)                     # S2 strike-through starts
place("raw_whoosh2", 5.5, -6, peak=0.04, semitones=-1.5)  # seam S2->S3
for k, tt in enumerate((7.6, 7.75, 7.9)):          # S3 chips land
    place("raw_tick", tt + F, -8, semitones=(0, 2, 4)[k])
place("raw_whoosh3", 10.0, -8, peak=0.24)          # seam S3->S4
place("raw_riser", 12.0, -10, peak=1.34)           # builds into the stamp
place("raw_stamp", 12.0 + F, -4)                   # S4 "NO PRAZO" stamp lands
place("drum_crash_dark", 12.0 + F, -6, peak=0.29)
place("drum_kick_deep", 12.0 + F, -6)
place("raw_whoosh1", 12.9, -9, peak=0.04, semitones=-3)  # seam S4->S5 (pull-back)
place("raw_pop1", 13.0 + F, -10, semitones=-2)     # S5 CTA pill settles

# gentle fade on the last 0.4 s so the file never ends on a cut-off tail
n = int(0.4 * SR)
mix[-n:] *= np.linspace(1, 0, n)[:, None]
peak = np.abs(mix).max()
if peak > 0.98:
    mix *= 0.98 / peak
sf.write(HERE / "soundtrack_raw.wav", mix, SR, subtype="PCM_24")
print(f"wrote soundtrack_raw.wav ({DUR}s, pre-norm peak {20 * np.log10(peak):.1f} dBFS)")
