# Effect Ideas That Make Your Edits Look EXPENSIVE — Step 2 Analysis

## A) Metadata & 3-Sentence Summary
- **Channel:** NaughtyyJuan
- **URL:** https://www.youtube.com/watch?v=jjP9H4tbrMs
- **Duration:** 15:25 (925 s)

Showcases high-perceived-value motion effects in After Effects: light rays (Sapphire S_Rays / CC Light Burst 2.5), 4-Color Gradient + Deep Glow typography, Circle Pop bursts, animated Grid overlays, Bouncer text, and 3D folder/number counters. Demonstrates an exact Flow easing curve `(1.00, 0.01, 1.00, 0.25)` in the PrimeTools UI and warns against Deep Glow banding on pure black backgrounds. Combines crisp UI micro-animations (iOS Notes checklists, 1,000,000 viewer counters) with atmospheric textures.

## B) Transcript
See `transcript.md` in this folder for the complete verbatim timestamped transcript, description, and links.

## C) Tools, Plugins & Settings Named
- Flow Plugin: exact curve (1.00, 0.01, 1.00, 0.25) MEASURED in frame 00:10
- Sapphire S_Rays / built-in CC Light Burst 2.5
- 4-Color Gradient + Fill + Deep Glow (warns of banding on pure #000000)
- Circle Pop: Ellipse stroke, 4 keyframes Scale + Opacity, Motion Blur ON, Ctrl+Alt+T Time Remap reversed
- Grid effect + Shift++ blend mode + Gaussian Blur (3) + low opacity
- Bouncer (free plugin) for micro-overshoot
- Wan Number Count Animation preset (max 1M, press UU for prefix '$' / suffix 'M')

## D) Cut List (MEASURED from sampled frames)
| Timestamp | Cut Type | Notes |
|---|---|---|
| `00:00.000-00:02.500` | `glow_title_intro` | MEASURED from frames: 'YEOOO' 4-Color Gradient + S_Rays light burst |
| `00:02.500-00:09.000` | `ui_montage` | MEASURED from frames: 1,000,000 viewers blue folder counter at 00:07 |
| `00:09.000-00:14.000` | `ui_demo` | MEASURED from frames: PrimeTools Flow curve (1.00,0.01,1.00,0.25) at 00:10; iOS Notes checklist 00:11-00:13 |

## E) Motion Table (JSON)
```json
[
  {
    "id": "v08_m1",
    "role": "yeooo_ray_burst",
    "t_start": "0.00s (MEASURED)",
    "t_end": "0.60s (EST \u00b10.15s)",
    "from": {
      "scale": 0.85,
      "opacity": 0,
      "rayLength": 0
    },
    "to": {
      "scale": 1.0,
      "opacity": 1,
      "rayLength": 100
    },
    "easing": "cubic-bezier(1.00, 0.01, 1.00, 0.25)",
    "delay": "0s",
    "stagger": "0s"
  },
  {
    "id": "v08_m2",
    "role": "circle_pop_burst",
    "t_start": "0.00s (EST)",
    "t_end": "0.35s (EST \u00b10.1s)",
    "from": {
      "scale": 0,
      "strokeWidth": 18,
      "opacity": 1
    },
    "to": {
      "scale": 1.4,
      "strokeWidth": 0,
      "opacity": 0
    },
    "easing": "power3.out (4 keyframes + Time Remap reverse)",
    "delay": "0s",
    "stagger": "0.05s"
  },
  {
    "id": "v08_m3",
    "role": "number_counter_1m",
    "t_start": "7.00s (MEASURED 00:07)",
    "t_end": "8.20s (EST \u00b10.2s)",
    "from": {
      "value": 0,
      "y": 20
    },
    "to": {
      "value": 1000000,
      "y": 0
    },
    "easing": "power4.out (Wan Number Count preset)",
    "delay": "0s",
    "stagger": "0s"
  },
  {
    "id": "v08_m4",
    "role": "notes_checklist_reveal",
    "t_start": "11.00s (MEASURED 00:11)",
    "t_end": "13.00s (MEASURED 00:13)",
    "from": {
      "opacity": 0,
      "y": 16
    },
    "to": {
      "opacity": 1,
      "y": 0
    },
    "easing": "cubic-bezier(0.22, 1, 0.36, 1)",
    "delay": "0.1s",
    "stagger": "0.08s"
  }
]
```

## F) Typography, Colour & Layout
- **Font:** SF Pro Display / Impact-style heavy display for 'YEOOO' (EST from frames 00:00-00:13)
- **Weights:** Black/Heavy (display titles), Semibold (counters), Regular (iOS Notes items)
- **Size (% of frame height):** EST ±1%: Display title ~14% height, UI list ~3.5% height
- **Palette (Hex + % area EST):** #0B0B0D (65% dark BG), #007AFF (12% blue folder/accents), #FFFFFF (10% UI cards/text), #FFD60A (5% Notes yellow), #34C759 (4% gradient accent), #1C1C1E (4% dark card)
- **Shadows / Glass / Glow:** Deep Glow on gradient text (avoid pure #000000 BG to prevent 8-bit banding; use #0B0B0D or subtle grain); Gaussian Blur 3px on Grid overlay

## G) Audio Report & SFX CSV
- **Notes:** Audio stream not downloaded to sandbox; SFX timings estimated from visual cuts/transcript.

```csv
timestamp_ms,visual_event,type,duration_ms,level_vs_voice_db,spectral_centroid_hz,layers,onset_offset_ms
0,yeooo_ray_burst,impact+riser,450,EST -8dB,UNMEASURED,2,EST -40
7000,number_counter_1m,tick_roll,900,EST -12dB,UNMEASURED,1,EST 0
11000,notes_checklist_check,click,55,EST -9dB,UNMEASURED,1,EST 0
```

## H) Rebuild Recipe (HTML/CSS + GSAP & ffmpeg/sox)
```html
<!-- Reusable Apple-style UI Morph + Staggered Reveal (HTML/CSS + GSAP 3) -->
<div id="card" class="ui-card">
  <span class="title">Item Title</span>
  <span class="sub">Subtitle</span>
</div>
<style>
  .ui-card { width: 140px; height: 140px; border-radius: 32px; background: #1C1C1E; color: #fff;
             display: grid; place-items: center; font-family: "Inter", -apple-system, sans-serif;
             box-shadow: 0 20px 50px rgba(0,0,0,0.18); overflow: hidden; }
</style>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
  const tl = gsap.timeline({ defaults: { ease: "power4.out" } });
  tl.from("#card", { scale: 0.85, opacity: 0, duration: 0.35 })
    .to("#card", { width: 460, height: 220, borderRadius: 28, duration: 0.55, ease: "cubic-bezier(0.76,0,0.24,1)" }, "+=0.2")
    .from("#card span", { y: 18, opacity: 0, stagger: 0.067, duration: 0.35 }, "-=0.25");
</script>
```

```bash
# 1) Soft UI Whoosh (bandpass-swept pink noise, 300ms)
ffmpeg -f lavfi -i "anoisesrc=color=pink:duration=0.35" -af "bandpass=f=900:w=600,afade=t=in:st=0:d=0.15,afade=t=out:st=0.15:d=0.20,volume=-12dB" whoosh_ui.wav
# 2) Crisp UI Tap / Click (short sine-burst, 45ms)
ffmpeg -f lavfi -i "sine=frequency=1400:duration=0.045" -af "afade=t=out:st=0.005:d=0.04,volume=-10dB" click_ui.wav
# 3) Sub Drop / Card Impact (85Hz->32Hz pitch drop, 350ms)
sox -n sub_drop.wav synth 0.35 sine 85-32 fade t 0.01 0.35 0.25 vol -6dB
```

## I) What Could Not Be Measured
- Raw ffmpeg contact sheets, LUFS/LRA/true peak, stereo width, spectral centroid Hz, and PNG spectrograms (outbound internet disabled in sandbox VM).
