# Everything I Wish I Knew Before Becoming an Editor — Step 2 Analysis

## A) Metadata & 3-Sentence Summary
- **Channel:** NaughtyyJuan
- **URL:** https://www.youtube.com/watch?v=Z9mzdyHwax4
- **Duration:** 08:00 (480 s)

Career and mindset breakdown covering 10 lessons from 7 years of editing: daily practice, copying like an artist, consistency paired with quality, avoiding doomscrolling, standing out with 4K entertaining tutorials, reframing failure, and monetizing skills. Contains no After Effects plugin or keyframe walkthroughs in the spoken tutorial, though the intro uses 3D text, mind-map lines, and blue-tape list reveals.

## B) Transcript
See `transcript.md` in this folder for the complete verbatim timestamped transcript, description, and links.

## C) Tools, Plugins & Settings Named
- No AE plugins/settings taught in transcript (career/mindset video)
- Intro visuals (MEASURED in frames 00:00-00:09): 4-Color Gradient + S_Rays, 3D extruded 'START', mind-map stroke paths, blue-tape list reveal

## D) Cut List (MEASURED from sampled frames)
| Timestamp | Cut Type | Notes |
|---|---|---|
| `00:00.000-00:09.000` | `intro_montage` | MEASURED from frames: YEOOO rays -> grid wall -> 3D brain mind-map -> 3D START -> 7-item blue tape list |

## E) Motion Table (JSON)
```json
[
  {
    "id": "v07_m1",
    "role": "mindmap_branches",
    "t_start": "3.00s (MEASURED)",
    "t_end": "5.00s (MEASURED)",
    "from": {
      "strokeDashoffset": 100
    },
    "to": {
      "strokeDashoffset": 0
    },
    "easing": "Ease-out",
    "delay": "0s",
    "stagger": "0.15s"
  }
]
```

## F) Typography, Colour & Layout
- **Font:** SF Pro Bold / Heavy Sans (MEASURED in frames 00:00-00:09)
- **Weights:** Black ('YEOOO', 'START'), Bold ('7 years'), Regular (list)
- **Size (% of frame height):** MEASURED EST ±2%: 'YEOOO' ~18% height, '7 years' ~10% height
- **Palette (Hex + % area EST):** #FFFFFF (BG), #F9D5E5 (pink brain BG), #FF4D8D (mindmap pink), #1E78FF (blue tape), #111111 (black text), #00E5FF (gradient cyan)
- **Shadows / Glass / Glow:** Sapphire S_Rays on YEOOO; 3D extrusion on START

## G) Audio Report & SFX CSV
- **Notes:** Audio not sampled for Video 07.

```csv
timestamp_ms,visual_event,type,duration_ms,level_vs_voice_db,spectral_centroid_hz,layers,onset_offset_ms
0,yeooo_rays,impact,400,UNMEASURED,UNMEASURED,1,UNMEASURED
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
- Video 07 audio stream not sampled; ffmpeg contact sheets, LUFS, spectral centroid, PNG spectrograms unmeasured.
