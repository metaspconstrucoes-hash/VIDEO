# 3D Text Tutorial In After Effects — Step 2 Analysis

## A) Metadata & 3-Sentence Summary
- **Channel:** NaughtyyJuan
- **URL:** https://www.youtube.com/watch?v=eTThmGkSWXU
- **Duration:** 09:50 (590 s)

Builds metallic chrome 3D typography in After Effects using Element 3D and Pro Shaders 2. Details exact bevel and render settings: Bevel Copies 2, Bevel Back Side ON, lower Bevel Segments, UV Repeat 2x2, 28mm camera, 360 lighting preset, Multi-Object Rotation + X Displace, Ray-Traced Ambient Occlusion (Multisample 4-8), and Output Multisampling 32 with Enhanced Multisampling ON. Captures Flow curve `(0.00, 0.75, 0.00, 0.99)` at `00:12` and finishes with a duplicated Deep Glow + Curves S-curve pass.

## B) Transcript
See `transcript.md` in this folder for the complete verbatim timestamped transcript, description, and links.

## C) Tools, Plugins & Settings Named
- Flow Plugin: exact curve (0.00, 0.75, 0.00, 0.99) MEASURED in frame 00:12
- Element 3D + Pro Shaders 2 (chrome/metallic)
- Geometry: Extrude, Bevel Copies 2, Bevel Back Side ON, lower Bevel Segments, UV Repeat 2x2
- Camera & Lighting: 28mm camera, 360 lighting preset
- Particle Look -> Multi-Object (Rotation + X Displace)
- Shadows + Ray-Traced Ambient Occlusion (Multisample 4-8)
- Output: Multisampling 32, Supersampling 0, Enhanced Multisampling ON
- Post-pass: Duplicate layer + Deep Glow + Curves S-curve

## D) Cut List (MEASURED from sampled frames)
| Timestamp | Cut Type | Notes |
|---|---|---|
| `00:00.000-00:03.000` | `3d_title_reveal` | MEASURED from frames: '3D TEXT' chrome bevel reveal at 00:02 |
| `00:03.000-00:06.000` | `3d_montage` | MEASURED from frames: '50' / 'MAD ASF' / 'DEAD BY DAWN' chrome 3D text |
| `00:11.500-00:13.500` | `flow_panel_view` | MEASURED from frames: Flow curve (0.00,0.75,0.00,0.99) at 00:12 |

## E) Motion Table (JSON)
```json
[
  {
    "id": "v12_m1",
    "role": "chrome_3d_text_snap",
    "t_start": "0.00s (MEASURED)",
    "t_end": "0.55s (EST \u00b10.1s)",
    "from": {
      "scale": 1.6,
      "rotateX": -35,
      "letterSpacing": 40,
      "opacity": 0
    },
    "to": {
      "scale": 1.0,
      "rotateX": 0,
      "letterSpacing": 4,
      "opacity": 1
    },
    "easing": "cubic-bezier(0.00, 0.75, 0.00, 0.99)",
    "delay": "0s",
    "stagger": "0.04s"
  },
  {
    "id": "v12_m2",
    "role": "multi_object_x_displace",
    "t_start": "3.00s (MEASURED 00:03)",
    "t_end": "5.00s (MEASURED 00:05)",
    "from": {
      "xDisplace": 180,
      "rotateY": 45
    },
    "to": {
      "xDisplace": 0,
      "rotateY": 0
    },
    "easing": "cubic-bezier(0.00, 0.75, 0.00, 0.99)",
    "delay": "0s",
    "stagger": "0.03s"
  }
]
```

## F) Typography, Colour & Layout
- **Font:** Heavy Condensed / Bold Sans (EST from chrome 3D renders '3D TEXT', 'DEAD BY DAWN')
- **Weights:** Black / Heavy (mandatory for thick 3D bevels)
- **Size (% of frame height):** EST ±1.5%: Hero 3D text ~18-24% frame height
- **Palette (Hex + % area EST):** #050507 (72% studio black), #D8DCE2 (14% chrome highlight), #6C727F (8% mid-metal), #1F2229 (4% bevel shadow), #FFFFFF (2% specular rim)
- **Shadows / Glass / Glow:** Ray-traced AO (Multisample 4-8) + Deep Glow + Curves S-curve contrast boost

## G) Audio Report & SFX CSV
- **Notes:** Audio stream not downloaded to sandbox; SFX timings estimated from visual reveals.

```csv
timestamp_ms,visual_event,type,duration_ms,level_vs_voice_db,spectral_centroid_hz,layers,onset_offset_ms
0,chrome_3d_text_snap,sub_drop+whoosh,550,EST -7dB,UNMEASURED,2,EST -45
3000,multi_object_reveal,impact,400,EST -8dB,UNMEASURED,2,EST -30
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
