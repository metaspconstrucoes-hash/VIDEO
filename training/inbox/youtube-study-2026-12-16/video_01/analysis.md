# After Effects Tutorial: Learn Smooth Apple Style Animation - Trendy UI Animation — Step 2 Analysis

## A) Metadata & 3-Sentence Summary
- **Channel:** FLIMLION VisualFX
- **URL:** https://www.youtube.com/watch?v=5qnyhO-oTew
- **Duration:** 33:29 (2009 s)

Walks step-by-step through building a 1920x1080 60fps Apple-style notification card that morphs into a PayPal '$1K Received' card with flying dollar bills and a cursor tap. Uses Motion Tool's Elastic preset, Track Mattes (duplicated card masks), Bevel & Emboss, Deep Glow, and a Master Null for 90-degree rotation and exit scaling. Targets clean white/light-gray minimalism with Apple Blue (#007AFF) accents and SF Pro typography.

## B) Transcript
See `transcript.md` in this folder for the complete verbatim timestamped transcript, description, and links.

## C) Tools, Plugins & Settings Named
- Composition: 1920x1080, 60 fps, 6s
- Motion Tool (Elastic button, amplitude 10)
- Drop Shadow (Softness 100, Opacity 10%)
- Deep Glow (Exposure 2.00 / 200)
- Native Glow (radius up, threshold down)
- Bevel and Emboss (Size 3, Soften 3, Highlight Opacity 100%)
- Fill effect, Linear Color Key (black key on flying dollar footage)
- Shortcuts: S, P, T/D, R, U, F9, Ctrl+Shift+D

## D) Cut List (MEASURED from sampled frames)
| Timestamp | Cut Type | Notes |
|---|---|---|
| `00:00.000-00:09.500` | `kinetic_text_intro` | MEASURED from frames: dark bg (#111111) kinetic text 'Hey guys, this is Wasi' |
| `00:09.500-33:05.000` | `screen_recording` | MEASURED: AE workspace walkthrough |
| `33:05.000-33:16.500` | `final_render_preview` | MEASURED from frames: white BG (#FFFFFF), notification -> PayPal $1K card morph |

## E) Motion Table (JSON)
```json
[
  {
    "id": "v01_m1",
    "role": "main_shape_intro",
    "t_start": "0.00s (EST \u00b10.1s)",
    "t_end": "0.40s (EST \u00b10.1s)",
    "from": {
      "scale": 0
    },
    "to": {
      "scale": 1
    },
    "easing": "F9 + Motion Tool Elastic",
    "delay": "0s",
    "stagger": "0s"
  },
  {
    "id": "v01_m2",
    "role": "notif_text_items",
    "t_start": "0.35s (EST \u00b10.1s)",
    "t_end": "0.75s (EST \u00b10.1s)",
    "from": {
      "y": 40,
      "opacity": 0
    },
    "to": {
      "y": 0,
      "opacity": 1
    },
    "easing": "F9 + Elastic",
    "delay": "0.15s",
    "stagger": "0.05s"
  },
  {
    "id": "v01_m3",
    "role": "cursor_tap",
    "t_start": "1.20s (EST \u00b10.2s)",
    "t_end": "1.60s (EST \u00b10.2s)",
    "from": {
      "scale": 1
    },
    "to": {
      "scale": 0.8
    },
    "easing": "F9 Easy Ease (yoyo to 1.0)",
    "delay": "0s",
    "stagger": "0s"
  },
  {
    "id": "v01_m4",
    "role": "card_morph_paypal",
    "t_start": "1.60s (EST \u00b10.2s)",
    "t_end": "2.20s (EST \u00b10.2s)",
    "from": {
      "width": 420,
      "height": 110,
      "radius": 28,
      "rotation": 0
    },
    "to": {
      "width": 440,
      "height": 440,
      "radius": 150,
      "rotation": 90
    },
    "easing": "F9 + Elastic (master_null scale 100->90->100)",
    "delay": "0s",
    "stagger": "0s"
  },
  {
    "id": "v01_m5",
    "role": "card_exit",
    "t_start": "4.50s (MEASURED 4s30f)",
    "t_end": "5.00s (EST \u00b10.15s)",
    "from": {
      "scale": 1,
      "rotation": 90
    },
    "to": {
      "scale": 0,
      "rotation": 90
    },
    "easing": "scale 100->120->0, rot 90->80->90 (F9)",
    "delay": "0s",
    "stagger": "0s"
  }
]
```

## F) Typography, Colour & Layout
- **Font:** SF Pro / SF Pro Display (MEASURED in AE Character panel at 33:05)
- **Weights:** Medium (name), Regular (message), Bold ($1K amount)
- **Size (% of frame height):** EST ±1%: Title ~4-8% height, $1K ~14% height
- **Palette (Hex + % area EST):** #FFFFFF (75% BG), #F2F2F7 (12% card), #007AFF (5% Apple Blue), #1C1C1E (4% dark text), #8E8E93 (2% secondary), #0055D4 (2% PayPal accent)
- **Shadows / Glass / Glow:** Drop Shadow softness 100, opacity 10%; Bevel & Emboss size/soften 3; Deep Glow exposure 2.0 on $1K

## G) Audio Report & SFX CSV
- **Notes:** Audio stream not downloaded to sandbox; intro speech verified via load_video audio [00:00-00:05].

```csv
timestamp_ms,visual_event,type,duration_ms,level_vs_voice_db,spectral_centroid_hz,layers,onset_offset_ms
0,intro_text_appear,whoosh,350,EST -12dB,UNMEASURED,1,EST -50
1200,cursor_tap,click,80,EST -8dB,UNMEASURED,1,EST 0
1600,card_morph,swell,450,EST -10dB,UNMEASURED,2,EST -40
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
- Raw ffmpeg contact sheets (2s / 0.25s), integrated LUFS, LRA, true peak, stereo width, spectral centroid Hz, and PNG spectrograms (outbound network disabled in sandbox VM; youtube videos cannot be downloaded to disk).
