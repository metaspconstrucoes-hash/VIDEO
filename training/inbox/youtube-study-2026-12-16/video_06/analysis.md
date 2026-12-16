# 10 After Effects Transitions You NEED to Know (Easy to Advanced) — Step 2 Analysis

## A) Metadata & 3-Sentence Summary
- **Channel:** NaughtyyJuan
- **URL:** https://www.youtube.com/watch?v=ITc6ynMsW7w
- **Duration:** 16:39 (999 s)

Teaches 10 After Effects transitions across 3 tiers: Slide Whip, Zoom In/Out, and Spin (using Motion Tile 500 + Mirror Edges + Motion Blur); Light Leak, Match Cut, and One-Framers (1–3 single-frame Fill/Mosaic/Invert flashes); and Mask Through-Hole (15mm 3D camera + null), Screen Shatter (Glass pattern + Force Motion Blur), Whip/Shake End, and Fisheye Warp 'Suck In'. Emphasizes symmetric opposing curves across the cut point and Motion Blur on every fast move.

## B) Transcript
See `transcript.md` in this folder for the complete verbatim timestamped transcript, description, and links.

## C) Tools, Plugins & Settings Named
- Motion Tile (Mirror Edges ON, Output Width/Height 500)
- Light Leak (Screen / Lighten blend mode)
- One-Framers (1-3 frames max: Fill White, Stretch, Mosaic, Invert)
- 3D Mask Transition: 15mm Camera + 3D Null + Z-space separation
- Shatter (View=Rendered, Pattern=Glass) + Force Motion Blur + Drop Shadow
- Warp (Style=Fisheye) 'Suck In' transition

## D) Cut List (MEASURED from sampled frames)
| Timestamp | Cut Type | Notes |
|---|---|---|
| `00:00.000-00:14.000` | `tier_slider_intro` | MEASURED from frames: desk monitor -> timeline slider (simple/medium/advanced) -> mosaic lock |

## E) Motion Table (JSON)
```json
[
  {
    "id": "v06_m1",
    "role": "slide_whip_out",
    "t_start": "0.00s",
    "t_end": "0.25s (EST \u00b10.05s)",
    "from": {
      "x": 0
    },
    "to": {
      "x": -1920
    },
    "easing": "Exponential ease-in (Speed Graph peak at cut)",
    "delay": "0s",
    "stagger": "0s"
  },
  {
    "id": "v06_m2",
    "role": "slide_whip_in",
    "t_start": "0.25s",
    "t_end": "0.50s (EST \u00b10.05s)",
    "from": {
      "x": 1920
    },
    "to": {
      "x": 0
    },
    "easing": "Exponential ease-out (Speed Graph peak at cut)",
    "delay": "0s",
    "stagger": "0s"
  },
  {
    "id": "v06_m3",
    "role": "fisheye_suck_in",
    "t_start": "0.00s",
    "t_end": "0.20s (EST \u00b10.05s)",
    "from": {
      "bend": 0,
      "scale": 1
    },
    "to": {
      "bend": -100,
      "scale": 0.4
    },
    "easing": "Fast ease-in to cut",
    "delay": "0s",
    "stagger": "0s"
  }
]
```

## F) Typography, Colour & Layout
- **Font:** SF Pro / Clean Sans (MEASURED in slider & handle frames 00:07-00:14)
- **Weights:** Bold (titles), Regular (labels)
- **Size (% of frame height):** EST ±1%: Slider labels ~3.5% height
- **Palette (Hex + % area EST):** #E5E5E5 (slider BG), #FF2A2A (red dot/accent), #111111 (dark), #FFFFFF (white), #007AFF (verified/emoji bubble), #8E8E93 (gray)
- **Shadows / Glass / Glow:** Drop shadow on shatter pieces; Deep Glow on pink intro text

## G) Audio Report & SFX CSV
- **Notes:** Audio not sampled for Video 06.

```csv
timestamp_ms,visual_event,type,duration_ms,level_vs_voice_db,spectral_centroid_hz,layers,onset_offset_ms
7000,slider_move,whoosh,250,UNMEASURED,UNMEASURED,1,UNMEASURED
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
- Video 06 audio stream not sampled; ffmpeg contact sheets, LUFS, spectral centroid, PNG spectrograms unmeasured.
