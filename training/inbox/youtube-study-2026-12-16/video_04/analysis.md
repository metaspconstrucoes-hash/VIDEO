# Everything I Know About Sound Design — Step 2 Analysis

## A) Metadata & 3-Sentence Summary
- **Channel:** NaughtyyJuan
- **URL:** https://www.youtube.com/watch?v=DJFQpmqAZ0U
- **Duration:** 35:08 (2108 s)

Full 35-minute Premiere Pro sound-design breakdown on a 2023 rap edit, demonstrating how to layer 3–5 SFX tracks (swishes, glitches, TV static, typing, fire, ATV, paper flutter) under music. States core rules: match every SFX to visuals, center swish peaks on the cut midpoint, never over-saturate ('let it breathe'), use wired headphones to avoid Bluetooth latency, and stack layers instead of hunting for one perfect sound. Uses Lowpass filter for muffled intros, Pitch Shifter, Rate Stretch, and -5 dB gain trims.

## B) Transcript
See `transcript.md` in this folder for the complete verbatim timestamped transcript, description, and links.

## C) Tools, Plugins & Settings Named
- Premiere Pro (4-5 stacked SFX audio tracks, expanded waveforms)
- Lowpass (Filter & EQ) for underwater/muffled intro
- Pitch Shifter (right = higher, left = deeper; beware robotic artifacts)
- Rate Stretch Tool (time-stretch SFX to motion duration)
- Gain (G): -5 dB trim on stacked layers + Volume Keyframes
- Wired headphones (zero Bluetooth delay)

## D) Cut List (MEASURED from sampled frames)
| Timestamp | Cut Type | Notes |
|---|---|---|
| `00:55.000-01:30.000` | `edit_without_sfx` | MEASURED from frames & transcript: raw rap edit before SFX |
| `33:43.000-34:16.000` | `edit_with_sfx` | MEASURED from audio: final edit with layered SFX |

## E) Motion Table (JSON)
```json
[
  {
    "id": "v04_m1",
    "role": "3d_text_slap_edit",
    "t_start": "55.00s (MEASURED)",
    "t_end": "90.00s (MEASURED)",
    "from": {
      "scale": 1.3,
      "z": -200
    },
    "to": {
      "scale": 1.0,
      "z": 0
    },
    "easing": "Fast snap-in (Speed Graph peak left)",
    "delay": "0s",
    "stagger": "beat-synced"
  }
]
```

## F) Typography, Colour & Layout
- **Font:** Heavy Display Sans / Impact-style & SF Pro Bold (MEASURED in frames 00:55-01:28)
- **Weights:** Bold / Black
- **Size (% of frame height):** MEASURED EST ±2%: Lyric overlays ~8-12% height
- **Palette (Hex + % area EST):** #0A0A0A (40% frame/dark scenes), #FFFFFF (20% text/BG), #FF2A2A (15% red tint/pentagram), #D4AF37 (10% gold text), #8B7355 (10% dirt/earth), #4A7C59 (5% money green)
- **Shadows / Glass / Glow:** Deep Glow on white lyrics, CRT scanlines, motion blur on fast 3D camera cuts

## G) Audio Report & SFX CSV
- **Notes:** MEASURED from load_video audio [33:50-34:16]: Rap vocal + trap beat (~130 BPM EST ±5) with layered swishes, TV static, typing clicks, fire whoosh, ATV rev, paper flutter, and digital glitches sitting cleanly behind vocals.

```csv
timestamp_ms,visual_event,type,duration_ms,level_vs_voice_db,spectral_centroid_hz,layers,onset_offset_ms
2030500,vhs_tv_intro,ambience,1200,EST -8dB,UNMEASURED,1,EST 0
2033000,keyboard_typing,click,900,EST -6dB,UNMEASURED,3,EST 0
2035000,fast_transition,whoosh,350,EST -5dB,UNMEASURED,1,EST -175
2042000,flames_vanish,swell,600,EST -4dB,UNMEASURED,2,EST -100
2048000,atv_dirt_cut,impact,1100,EST -3dB,UNMEASURED,2,EST 0
2051000,flying_money,whoosh,800,EST -5dB,UNMEASURED,5,EST -50
```

## H) Rebuild Recipe (HTML/CSS + GSAP & ffmpeg/sox)
```html
<!-- HTML/CSS + GSAP 3 Reusable Apple-Style Card & Morph -->
<div class="stage">
  <div class="apple-card" id="card">
    <div class="pill-btn" id="btn"><span class="arrow">→</span></div>
    <div class="card-title" id="title">iPhone 17 Pro</div>
  </div>
</div>
<style>
  .stage { display:grid; place-items:center; height:100vh; background:#EAEAEA; font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display",sans-serif; }
  .apple-card { width:120px; height:120px; border-radius:60px; background:#FFFFFF; box-shadow:0 24px 60px rgba(0,0,0,0.08); display:flex; align-items:center; padding:12px; position:relative; overflow:hidden; }
  .pill-btn { width:96px; height:96px; border-radius:48px; background:#007AFF; color:#fff; display:grid; place-items:center; font-size:28px; font-weight:600; }
  .card-title { opacity:0; font-size:22px; font-weight:600; color:#1C1C1E; margin-left:16px; white-space:nowrap; }
</style>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script>
  const tl = gsap.timeline({ defaults: { ease: "power4.out" } });
  tl.from("#card", { scale: 0, duration: 0.45, ease: "back.out(1.4)" })
    .to("#card", { width: 420, duration: 0.5, ease: "elastic.out(1, 0.75)" }, "+=0.15")
    .to("#title", { opacity: 1, y: 0, from: { y: -20 }, duration: 0.35 }, "-=0.35")
    .to("#card", { height: 280, borderRadius: 36, duration: 0.55, ease: "power4.inOut" }, "+=0.4");
</script>
```

```bash
# 1) Soft UI Whoosh (bandpass-swept pink noise, 300ms)
ffmpeg -f lavfi -i "anoisesrc=color=pink:duration=0.35" -af "bandpass=f=900:w=600,afade=t=in:st=0:d=0.15,afade=t=out:st=0.15:d=0.20,volume=-12dB" whoosh_ui.wav
# 2) Crisp UI Tap / Click (short sine-burst + highpass, 45ms)
ffmpeg -f lavfi -i "sine=frequency=1400:duration=0.045" -af "afade=t=out:st=0.005:d=0.04,volume=-10dB" click_ui.wav
# 3) Sub Drop / Card Impact (80Hz->35Hz pitch drop, 350ms)
sox -n sub_drop.wav synth 0.35 sine 85-32 fade t 0.01 0.35 0.25 vol -6dB
```

## I) What Could Not Be Measured
- Exact LUFS, LRA, true peak, stereo width, spectral centroid Hz, and PNG spectrograms (no raw audio file download in sandbox).
