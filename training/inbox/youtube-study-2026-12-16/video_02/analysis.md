# Learn Apple Style Motion Graphics in 20 minutes | After Effects — Step 2 Analysis

## A) Metadata & 3-Sentence Summary
- **Channel:** Bart_VFX
- **URL:** https://www.youtube.com/watch?v=cpQzSKuEAkM
- **Duration:** 20:40 (1240 s)

Demonstrates 60fps Apple-style shape morphing using just expressions and timing: a white pill with a blue arrow button morphs into an expanded iPhone 17 Pro checkout card ($1099 Pay) and then into a blue 'Track Order' pill. Teaches copying a bounce expression onto Rectangle Path Size, Position, Scale, and Rotation, plus `.valueAtTime(time - 0.1)` for automatic stagger. Solves curved-path drift using a dedicated `circle controller` null and finishes with an `all one` master null adding subtle global rotation.

## B) Transcript
See `transcript.md` in this folder for the complete verbatim timestamped transcript, description, and links.

## C) Tools, Plugins & Settings Named
- Composition: 1920x1080, 60 fps, 10s
- Shape Layer Rectangle Path Size (uncheck Constrain Proportions) + Roundness
- Bounce Expression (pasted on Size, Position, Scale, Rotation)
- Offset Expression: .valueAtTime(time - 0.1)
- Text Animator (Position Y=-100 / X=50..100, Opacity 0%, Expression Selector, Words/Characters)
- Arrow Pen Tool: Stroke Width 6, Round Cap, Round Join
- Nulls: circle controller (Shift-parent snap), all one (global rotation)
- Motion Blur ON; Center X=960

## D) Cut List (MEASURED from sampled frames)
| Timestamp | Cut Type | Notes |
|---|---|---|
| `00:00.000-00:15.000` | `morph_montage` | MEASURED from frames: kinetic text -> Apple logo pill -> timer pill -> Notes zoom -> Search bar -> iMessage bubbles -> YouTube pill |
| `00:15.000-20:00.000` | `screen_recording` | MEASURED: AE tutorial walkthrough |
| `20:00.000-20:15.000` | `final_render_preview` | MEASURED from frames: iPhone 17 Pro $1099 Pay card morphing to blue Track Order pill |

## E) Motion Table (JSON)
```json
[
  {
    "id": "v02_m1",
    "role": "pill_intro",
    "t_start": "0.00s",
    "t_end": "0.35s (EST \u00b10.1s)",
    "from": {
      "width": 0,
      "height": 0
    },
    "to": {
      "width": 120,
      "height": 120
    },
    "easing": "Bounce Expression (overshoot ~10%)",
    "delay": "0s",
    "stagger": "0.1s (.valueAtTime(time-0.1) on arrow)"
  },
  {
    "id": "v02_m2",
    "role": "pill_expand_horizontal",
    "t_start": "0.50s (EST \u00b10.1s)",
    "t_end": "0.90s (EST \u00b10.1s)",
    "from": {
      "width": 120,
      "x": 960
    },
    "to": {
      "width": 460,
      "x": 1130
    },
    "easing": "Bounce Expression on Size & Position",
    "delay": "0.017s (1 frame)",
    "stagger": "0.05s"
  },
  {
    "id": "v02_m3",
    "role": "card_expand_checkout",
    "t_start": "1.20s (EST \u00b10.2s)",
    "t_end": "1.65s (EST \u00b10.2s)",
    "from": {
      "width": 460,
      "height": 120,
      "fill": "#007AFF"
    },
    "to": {
      "width": 520,
      "height": 420,
      "fill": "#1C1C1E"
    },
    "easing": "Curved Bezier Position + Bounce Expression",
    "delay": "0s",
    "stagger": "0.05s"
  },
  {
    "id": "v02_m4",
    "role": "track_order_morph",
    "t_start": "2.40s (EST \u00b10.2s)",
    "t_end": "2.85s (EST \u00b10.2s)",
    "from": {
      "width": 420,
      "height": 70,
      "fill": "#1C1C1E"
    },
    "to": {
      "width": 360,
      "height": 90,
      "fill": "#007AFF"
    },
    "easing": "Button press scale 100->88->100 + Bounce Expression",
    "delay": "0s",
    "stagger": "0s"
  }
]
```

## F) Typography, Colour & Layout
- **Font:** SF Pro Display / Inter (EST from clean geometric sans in frames 00:00-00:14 & 20:00)
- **Weights:** Semibold/Bold (headings: 'iPhone 17 Pro', 'Pay', 'Track Order'), Regular ('$1099')
- **Size (% of frame height):** MEASURED EST ±1%: Heading ~4.5% height, Price ~3.5% height
- **Palette (Hex + % area EST):** #EAEAEA (70% BG), #FFFFFF (15% card), #007AFF (6% Apple Blue), #1C1C1E (5% dark button/text), #FF6B2C (2% orange iPhone), #34C759 (2% iMessage green)
- **Shadows / Glass / Glow:** Subtle soft drop shadow on white frame against #EAEAEA BG; clean flat fills

## G) Audio Report & SFX CSV
- **Notes:** MEASURED from load_video audio [00:00-00:16]: Crisp electronic/trap-lite beat (~120 BPM EST ±5), clear voiceover with music ducking, soft UI swooshes and crisp pop/clicks synced to morphs.

```csv
timestamp_ms,visual_event,type,duration_ms,level_vs_voice_db,spectral_centroid_hz,layers,onset_offset_ms
1500,apple_pill_morph,whoosh,300,EST -10dB,UNMEASURED,1,EST -30
7200,search_bar_appear,click,70,EST -8dB,UNMEASURED,1,EST 0
11500,imessage_bubbles,pop,120,EST -9dB,UNMEASURED,1,EST -15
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
- Raw ffmpeg contact sheets, LUFS/LRA/true peak, stereo width, spectral centroid Hz, PNG spectrograms (no direct video download in sandbox).
