# Soundtrack master chain (reproducible)

1. `python3 assets/make_audio.py` → `soundtrack_raw.wav` (deterministic mix, sample peak ≈ -1.5 dBFS)
2. Master:
   ```
   ffmpeg -i soundtrack_raw.wav -af "acompressor=threshold=-22dB:ratio=3:attack=8:release=120:knee=4,\
   volume=15.5dB,lowpass=f=16000:poles=2,aresample=192000,\
   alimiter=limit=0.708:attack=2:release=80:level=false,aresample=48000:resampler=soxr" \
   -c:a pcm_s24le soundtrack.wav
   ```
3. Measured (loudnorm): master -14.6 LUFS, -2.97 dBTP. After AAC encode at 96k–320k: ≤ -1.7 dBTP at every bitrate.

## Why this chain (v2, 2026-12-15)
v1 limited at 48 kHz to a -1.9 dB sample ceiling (-15.0 LUFS, -1.5 dBTP in WAV). The HyperFrames render's
AAC encode then overshot to ≈ -0.2 dBTP, its delivery guard cut the WHOLE mix by 7 dB and the MP4 shipped
at -22.5 LUFS. Fixes: band-limit before limiting (AAC's own low-pass rings on HF transients), limit at 4×
oversampling (≈ true-peak limiting), ceiling -3 dBTP so the codec has 2 dB of room. Result is louder AND safe.
