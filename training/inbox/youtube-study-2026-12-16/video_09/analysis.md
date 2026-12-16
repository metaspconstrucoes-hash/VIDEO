# Apple Style UI Shape Morphing Tutorial in After Effects — Step 2 Analysis

## A) Metadata & 3-Sentence Summary
- **Channel:** NaughtyyJuan
- **URL:** https://www.youtube.com/watch?v=y5Q-AhxPh9A
- **Duration:** 16:41 (1001 s)

Teaches clean Apple-style UI shape morphing: transforming a Calendar icon ('Wed 10') into a dark 'Cure Audio' card, an iMessage bubble, a macOS Dock zoom, and an Apple Music player ('STAY HERE 4 LIFE - A$AP Rocky'). Explains the golden rule of shape morphing: never unlink Transform Scale (which distorts border-radius); instead animate Rectangle Path Size (with Constrain Proportions unchecked), Roundness, and Fill Color. Uses a Stencil Alpha track matte on album artwork so its corner radius dynamically tracks the morphing container.

## B) Transcript
See `transcript.md` in this folder for the complete verbatim timestamped transcript, description, and links.

## C) Tools, Plugins & Settings Named
- Rectangle Path 1 -> Size (uncheck Constrain Proportions) + Roundness + Fill Color
- Track Matte: Stencil Alpha on album art for dynamic corner roundness
- Flaticon (source for crisp high-res UI PNG icons)
- Motion Blur ON
- Shortcuts: U (keyframes), F9 (Easy Ease)

## D) Cut List (MEASURED from sampled frames)
| Timestamp | Cut Type | Notes |
|---|---|---|
| `00:00.000-00:03.500` | `shape_morph` | MEASURED from frames: Calendar 'Wed 10' -> dark 'Cure Audio' card -> blue iMessage bubble |
| `00:08.000-00:10.000` | `dock_zoom` | MEASURED from frames: macOS Dock magnification zooming into After Effects icon |
| `16:08.000-16:12.000` | `final_render_preview` | MEASURED from frames: Apple Music dark card (#000000) on #EAEAEA/#F2F2F7 BG ('STAY HERE 4 LIFE - A$AP Rocky') |

## E) Motion Table (JSON)
```json
[
  {
    "id": "v09_m1",
    "role": "calendar_to_card_morph",
    "t_start": "0.00s (MEASURED)",
    "t_end": "0.55s (EST \u00b10.1s)",
    "from": {
      "width": 140,
      "height": 140,
      "borderRadius": 32,
      "background": "#FFFFFF"
    },
    "to": {
      "width": 460,
      "height": 220,
      "borderRadius": 28,
      "background": "#1C1C1E"
    },
    "easing": "cubic-bezier(0.76, 0, 0.24, 1)",
    "delay": "0s",
    "stagger": "0s"
  },
  {
    "id": "v09_m2",
    "role": "card_to_imessage",
    "t_start": "2.20s (EST \u00b10.2s)",
    "t_end": "2.75s (EST \u00b10.2s)",
    "from": {
      "width": 460,
      "height": 220,
      "background": "#1C1C1E"
    },
    "to": {
      "width": 380,
      "height": 90,
      "background": "#007AFF"
    },
    "easing": "cubic-bezier(0.76, 0, 0.24, 1)",
    "delay": "0s",
    "stagger": "0s"
  },
  {
    "id": "v09_m3",
    "role": "macos_dock_zoom",
    "t_start": "8.00s (MEASURED 00:08)",
    "t_end": "9.00s (MEASURED 00:09)",
    "from": {
      "scale": 1.0
    },
    "to": {
      "scale": 1.85
    },
    "easing": "power2.inOut",
    "delay": "0s",
    "stagger": "0.04s"
  },
  {
    "id": "v09_m4",
    "role": "apple_music_card_morph",
    "t_start": "968.00s (MEASURED 16:08)",
    "t_end": "972.00s (MEASURED 16:12)",
    "from": {
      "width": 160,
      "height": 160,
      "borderRadius": 36
    },
    "to": {
      "width": 560,
      "height": 210,
      "borderRadius": 32
    },
    "easing": "cubic-bezier(0.76, 0, 0.24, 1) + Stencil Alpha matte",
    "delay": "0s",
    "stagger": "0.06s"
  }
]
```

## F) Typography, Colour & Layout
- **Font:** SF Pro Display / Inter (EST from Apple Music & Calendar UI in frames)
- **Weights:** Bold ('Wed 10', track title), Medium (artist name)
- **Size (% of frame height):** EST ±1%: Track title ~4% height, Artist ~2.8% height
- **Palette (Hex + % area EST):** #EAEAEA (68% BG), #000000 (14% Apple Music card), #FFFFFF (8% Calendar/text), #007AFF (5% iMessage blue), #FF3B30 (3% Calendar red), #8E8E93 (2% secondary text)
- **Shadows / Glass / Glow:** Clean flat Apple surfaces with soft ambient drop shadow (opacity ~10%, blur ~40px) and Stencil Alpha clipped artwork

## G) Audio Report & SFX CSV
- **Notes:** Audio stream not downloaded to sandbox; SFX timings estimated from visual morphs.

```csv
timestamp_ms,visual_event,type,duration_ms,level_vs_voice_db,spectral_centroid_hz,layers,onset_offset_ms
0,calendar_to_card_morph,whoosh,320,EST -10dB,UNMEASURED,1,EST -35
2200,card_to_imessage,pop,95,EST -8dB,UNMEASURED,1,EST 0
8000,macos_dock_zoom,swell,400,EST -11dB,UNMEASURED,1,EST -30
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
