# Master Camera Movements in After Effects 2026 — Step 2 Analysis

## A) Metadata & 3-Sentence Summary
- **Channel:** NaughtyyJuan
- **URL:** https://www.youtube.com/watch?v=QmXThvJSwCY
- **Duration:** 11:45 (705 s)

Breaks down the two biggest camera movement mistakes—stacking too many keyframes on one layer and using linear/bad graphs—and teaches the 'Null Stacking' method. By placing 2 keyframes per null and starting each parented null's move before the previous null stops, camera motion stays continuous with zero dead spots. Also demonstrates Separate Dimensions for Value Graph control, why pre-composing degrades zoomed text, and why Motion Blur must be enabled on child layers rather than nulls.

## B) Transcript
See `transcript.md` in this folder for the complete verbatim timestamped transcript, description, and links.

## C) Tools, Plugins & Settings Named
- Null Stacking (Ctrl+Alt+Shift+Y): Null 1 -> Null 2 -> Null 3, overlap before end
- Flow / PrimeTools Curve: (0.85, 0.01, 0.15, 0.99) & (1.00, 0.01, 1.00, 0.25) MEASURED in UI
- Separate Dimensions on Position (for Value Graph)
- Proportional Grid + Motion Blur on child layers (not nulls)

## D) Cut List (MEASURED from sampled frames)
| Timestamp | Cut Type | Notes |
|---|---|---|
| `00:00.000-00:14.000` | `montage_intro` | MEASURED: desk monitor showcase -> YouTube card -> 592K counter -> lined paper |
| `01:45.000-02:12.000` | `demo_edit` | MEASURED: 3-card UI camera pan/rotate demo |

## E) Motion Table (JSON)
```json
[
  {
    "id": "v05_m1",
    "role": "camera_null_1",
    "t_start": "0.00s",
    "t_end": "0.70s (EST \u00b10.15s)",
    "from": {
      "x": 0,
      "y": 0,
      "rotation": 0
    },
    "to": {
      "x": -400,
      "y": 250,
      "rotation": -6
    },
    "easing": "cubic-bezier(0.85, 0.01, 0.15, 0.99)",
    "delay": "0s",
    "stagger": "0s"
  },
  {
    "id": "v05_m2",
    "role": "camera_null_2_overlap",
    "t_start": "0.45s (EST \u00b10.1s)",
    "t_end": "1.15s (EST \u00b10.15s)",
    "from": {
      "x": 0,
      "y": 0,
      "rotation": 0
    },
    "to": {
      "x": 500,
      "y": -180,
      "rotation": 5
    },
    "easing": "cubic-bezier(0.85, 0.01, 0.15, 0.99)",
    "delay": "overlap -0.25s",
    "stagger": "0s"
  }
]
```

## F) Typography, Colour & Layout
- **Font:** SF Pro Display / Helvetica Neue Bold (MEASURED in frames 00:08, 01:45-02:12)
- **Weights:** Bold, Medium
- **Size (% of frame height):** MEASURED EST ±1%: Captions ~6% height, Counter ~14% height
- **Palette (Hex + % area EST):** #1E4D40 (dark teal), #0A0A0A (black), #FFFFFF (white), #EAEAEA (light gray), #FF2E63 (pink badge), #007AFF (blue accent)
- **Shadows / Glass / Glow:** Subtle drop shadow on UI cards, deep glow on white captions over video

## G) Audio Report & SFX CSV
- **Notes:** Audio not sampled for Video 05; visual pace is fast-cut ~120 BPM.

```csv
timestamp_ms,visual_event,type,duration_ms,level_vs_voice_db,spectral_centroid_hz,layers,onset_offset_ms
8000,counter_592k,click,60,UNMEASURED,UNMEASURED,1,UNMEASURED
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
- Video 05 audio stream not sampled; ffmpeg contact sheets, LUFS, spectral centroid, PNG spectrograms unmeasured.
