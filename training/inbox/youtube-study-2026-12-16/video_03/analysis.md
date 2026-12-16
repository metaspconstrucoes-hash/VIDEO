# The Ultimate Apple Style Animation Guide — Step 2 Analysis

## A) Metadata & 3-Sentence Summary
- **Channel:** NaughtyyJuan
- **URL:** https://www.youtube.com/watch?v=5j4HmfgPCDI
- **Duration:** 06:36 (396 s)

Distills the Apple-style motion design formula into 5 pillars: minimal white/black/light-gray palette, SF Pro Display typography, rounded shape-layer morphs controlled by nulls, generous centered breathing room, and subtle quick easing. Includes a 30-second Range Selector word-reveal recipe (Position 100, Opacity 0%, Ramp Up, Ease High -50, Ease Low 100) and a two-layer Glassmorphism recipe. Emphasizes that smooth visuals require equally smooth sound effects.

## B) Transcript
See `transcript.md` in this folder for the complete verbatim timestamped transcript, description, and links.

## C) Tools, Plugins & Settings Named
- Font: SF Pro Display (Bold for titles, Regular/Medium for body)
- Text Animator 30s Recipe: Position 100, Opacity 0%, Range Selector -> Words, Shape = Ramp Up, Ease High = -50, Ease Low = 100, Offset -100 to 100
- Glassmorphism: Shape Layer (Adjustment Layer ON + Fast Box Blur) + Duplicate (No Fill, White Stroke, Overlay blend, ~30% Opacity)
- Bevel and Emboss (Layer Styles), Subtle Drop Shadow

## D) Cut List (MEASURED from sampled frames)
| Timestamp | Cut Type | Notes |
|---|---|---|
| `00:00.000-00:05.500` | `ui_bento_montage` | MEASURED from frames: YouTube player -> kinetic text -> 4-card Apple UI bento grid |
| `00:05.500-00:14.500` | `vhs_rewind_cut` | MEASURED: CRT scanline -> VHS rewind icon -> 2007 Steve Jobs iPhone keynote |

## E) Motion Table (JSON)
```json
[
  {
    "id": "v03_m1",
    "role": "word_reveal_30s",
    "t_start": "0.00s",
    "t_end": "0.60s (EST \u00b10.15s)",
    "from": {
      "y": 100,
      "opacity": 0
    },
    "to": {
      "y": 0,
      "opacity": 1
    },
    "easing": "Ramp Up (Ease High -50, Ease Low 100)",
    "delay": "0s",
    "stagger": "word-based via Offset -100->100"
  },
  {
    "id": "v03_m2",
    "role": "bento_card_click",
    "t_start": "3.50s (MEASURED)",
    "t_end": "4.50s (MEASURED)",
    "from": {
      "scale": 1,
      "fill": "#0F1E3A"
    },
    "to": {
      "scale": 0.96,
      "fill": "#1C1C1E"
    },
    "easing": "Smooth fast-out slow-in",
    "delay": "0s",
    "stagger": "0.08s"
  }
]
```

## F) Typography, Colour & Layout
- **Font:** SF Pro Display (MEASURED in transcript & frames)
- **Weights:** Bold (titles), Medium/Regular (subheadings)
- **Size (% of frame height):** MEASURED EST ±1%: Hero text ~6% height, Bento KPI ~5% height
- **Palette (Hex + % area EST):** #F2F2F7 (55% BG), #FFFFFF (25% cards), #1C1C1E (10% dark card/text), #007AFF (4% blue pill/link), #8A2BE2 (3% donut accent), #FF3B30 (3% red underline)
- **Shadows / Glass / Glow:** Glassmorphism via Adjustment Layer Fast Box Blur + 30% Overlay white stroke; subtle Drop Shadow

## G) Audio Report & SFX CSV
- **Notes:** Audio not sampled for Video 03; tutor states smooth SFX are used throughout.

```csv
timestamp_ms,visual_event,type,duration_ms,level_vs_voice_db,spectral_centroid_hz,layers,onset_offset_ms
4000,enter_button_click,click,80,UNMEASURED,UNMEASURED,1,UNMEASURED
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
- Video 03 audio stream not sampled; ffmpeg contact sheets, LUFS, spectral centroid, PNG spectrograms unmeasured.
