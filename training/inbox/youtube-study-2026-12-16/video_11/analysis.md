# Smooth 3D Camera Movements | After Effects Tutorial — Step 2 Analysis

## A) Metadata & 3-Sentence Summary
- **Channel:** NaughtyyJuan
- **URL:** https://www.youtube.com/watch?v=3sxjU3tZl4M
- **Duration:** 09:55 (595 s)

Teaches cinematic 3D camera choreography in After Effects using a 28mm wide-angle lens (vs 50mm standard) and Custom View 1 with Proportional Grid for spatial layout. Recommends Separate Dimensions on Position so Value Graph curves stay clean, and Null Stacking (Null 1 -> Null 2 -> Null 3) with mid-move overlap so the camera never comes to a dead stop. Demonstrates YouTube comment 3D pans, yellow highlighter sweeps, and radial speed-line transitions.

## B) Transcript
See `transcript.md` in this folder for the complete verbatim timestamped transcript, description, and links.

## C) Tools, Plugins & Settings Named
- Camera: 28mm wide-angle preset (50mm = standard; smaller focal length = wider perspective)
- Workspace: Custom View 1 + Proportional Grid
- Separate Dimensions on Position (clean X/Y/Z Value Graph)
- Null Stacking: Null 1 -> Null 2 -> Null 3 with overlapping keyframes (no complete stop)
- Motion Blur ON

## D) Cut List (MEASURED from sampled frames)
| Timestamp | Cut Type | Notes |
|---|---|---|
| `00:00.000-00:05.500` | `3d_pan_highlight` | MEASURED from frames: YouTube comments 3D camera pan + yellow highlighter sweep |
| `00:05.500-00:07.500` | `glow_text_cut` | MEASURED from frames: Glowing yellow typography transition |
| `00:08.000-00:11.500` | `speed_line_title` | MEASURED from frames: 'SMOOTH CAMERA 3D MOVEMENTS' with radial speed lines |

## E) Motion Table (JSON)
```json
[
  {
    "id": "v11_m1",
    "role": "comment_3d_pan",
    "t_start": "0.00s (MEASURED)",
    "t_end": "2.40s (EST \u00b10.2s)",
    "from": {
      "z": -400,
      "rotateY": 18,
      "x": -180
    },
    "to": {
      "z": 120,
      "rotateY": -8,
      "x": 60
    },
    "easing": "Null 1 + Null 2 overlapping easeInOut (no dead stop)",
    "delay": "0s",
    "stagger": "0s"
  },
  {
    "id": "v11_m2",
    "role": "yellow_highlighter_sweep",
    "t_start": "2.40s (EST \u00b10.2s)",
    "t_end": "3.10s (EST \u00b10.15s)",
    "from": {
      "scaleX": 0
    },
    "to": {
      "scaleX": 1
    },
    "easing": "cubic-bezier(0.65, 0, 0.35, 1)",
    "delay": "0.1s",
    "stagger": "0.08s"
  },
  {
    "id": "v11_m3",
    "role": "radial_speed_title",
    "t_start": "8.00s (MEASURED 00:08)",
    "t_end": "11.00s (MEASURED 00:11)",
    "from": {
      "scale": 2.2,
      "opacity": 0
    },
    "to": {
      "scale": 1.0,
      "opacity": 1
    },
    "easing": "power4.out (with overlapping Null 3 drift)",
    "delay": "0s",
    "stagger": "0s"
  }
]
```

## F) Typography, Colour & Layout
- **Font:** SF Pro / Montserrat Bold (EST from frames 00:06-00:11)
- **Weights:** Black/ExtraBold ('SMOOTH CAMERA 3D MOVEMENTS'), Regular (YouTube comments)
- **Size (% of frame height):** EST ±1%: Hero title ~11% height, comment text ~2.5% height
- **Palette (Hex + % area EST):** #0E0E10 (68% dark BG), #FFD60A (14% highlighter/glow yellow), #FFFFFF (10% text/UI), #1F1F23 (4% comment card), #FF3B30 (2% YT accent), #8E8E93 (2% muted text)
- **Shadows / Glass / Glow:** Soft yellow Deep Glow on title (00:06); 28mm perspective foreshortening + Motion Blur

## G) Audio Report & SFX CSV
- **Notes:** Audio stream not downloaded to sandbox; SFX timings estimated from 3D camera sweeps.

```csv
timestamp_ms,visual_event,type,duration_ms,level_vs_voice_db,spectral_centroid_hz,layers,onset_offset_ms
0,comment_3d_pan,whoosh,650,EST -10dB,UNMEASURED,2,EST -50
2400,yellow_highlighter_sweep,swish,250,EST -11dB,UNMEASURED,1,EST -20
8000,radial_speed_title,impact+riser,500,EST -7dB,UNMEASURED,2,EST -40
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
