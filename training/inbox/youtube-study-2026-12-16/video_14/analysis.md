# Apple-Style UI Motion Graphics in After Effects | Recreate Creatoroly Project (FREE Project Files) — Step 2 Analysis

## A) Metadata & 3-Sentence Summary
- **Channel:** Mhd Labs
- **URL:** https://www.youtube.com/watch?v=SB8JBPvtWvA
- **Duration:** 22:20 (1340 s)

Recreates the Creatoroly Apple-style UI sequence in a 1080x1080 59.94/60fps comp using SF Pro Display Bold, Motion 4 (50/50, 60/60, 65/65, 80/80 influence), and Flow. Covers an odometer 'Creatoroly 48k' counter, cursor click on '+ New', stacked UI cards, and a flight-boarding sequence ('Don't miss next flight' -> plane Auto-Orient Along Path -> clocks -> 'England -> Germany' -> 'Boarding 9:10PM' dark card). Specifies exact finishing polish: Fast Box Blur (3->0), Gaussian Blur (12), Deep Glow (Radius 300, Exposure 0.3-1.0), Roundness 60, and 5f/10f linear-keyframe bounce.

## B) Transcript
See `transcript.md` in this folder for the complete verbatim timestamped transcript, description, and links.

## C) Tools, Plugins & Settings Named
- Composition: 1080x1080, 59.94 / 60 fps
- Font: SF Pro Display Bold
- Motion 4 influences: 50/50, 60/60, 65/65, 80/80 + 5f/10f Bounce (requires linear keyframes)
- Flow Plugin, FX Console, Text Exploder (5f text stagger)
- Effects: 4-Color Gradient, CC Toner, Fast Box Blur (3->0), CC Light Sweep, Gaussian Blur (12), Deep Glow (Radius 300, Exposure 0.3-1.0)
- Path & Shape: Auto-Orient Along Path (plane), Roundness 60, Screen dots + Ctrl+Alt+T Time Remap

## D) Cut List (MEASURED from sampled frames)
| Timestamp | Cut Type | Notes |
|---|---|---|
| `00:00.000-00:04.500` | `odometer_counter` | MEASURED from frames: 'Creatoroly 48k' odometer counter rolling up |
| `00:04.500-00:09.500` | `cursor_and_cards` | MEASURED from frames: Cursor click on '+ New' (00:05-00:06) -> stacked UI cards (00:08-00:09) |
| `00:13.000-00:17.500` | `flight_boarding_sequence` | MEASURED from frames: 'Don't miss next flight' -> plane -> clocks -> 'England -> Germany' -> 'Boarding 9:10PM' dark card |

## E) Motion Table (JSON)
```json
[
  {
    "id": "v14_m1",
    "role": "creatoroly_48k_odometer",
    "t_start": "1.00s (MEASURED 00:01)",
    "t_end": "4.00s (MEASURED 00:04)",
    "from": {
      "y": 120,
      "blur": 3
    },
    "to": {
      "y": 0,
      "blur": 0
    },
    "easing": "Motion 4 (80/80 influence) + Fast Box Blur 3->0",
    "delay": "0s",
    "stagger": "0.083s (5f @ 60fps)"
  },
  {
    "id": "v14_m2",
    "role": "plus_new_cursor_click",
    "t_start": "5.00s (MEASURED 00:05)",
    "t_end": "6.00s (MEASURED 00:06)",
    "from": {
      "scale": 1.0
    },
    "to": {
      "scale": 0.85
    },
    "easing": "5f/10f Bounce (yoyo to 1.0)",
    "delay": "0s",
    "stagger": "0s"
  },
  {
    "id": "v14_m3",
    "role": "plane_auto_orient_path",
    "t_start": "13.00s (MEASURED 00:13)",
    "t_end": "15.00s (EST \u00b10.2s)",
    "from": {
      "progress": 0,
      "scale": 0.8
    },
    "to": {
      "progress": 1,
      "scale": 1.0
    },
    "easing": "Motion 4 (65/65 influence) + Auto-Orient Along Path",
    "delay": "0s",
    "stagger": "0.083s (5f)"
  },
  {
    "id": "v14_m4",
    "role": "boarding_910pm_card",
    "t_start": "15.50s (EST \u00b10.2s)",
    "t_end": "17.00s (MEASURED 00:17)",
    "from": {
      "width": 240,
      "height": 120,
      "borderRadius": 60,
      "opacity": 0
    },
    "to": {
      "width": 680,
      "height": 340,
      "borderRadius": 60,
      "opacity": 1
    },
    "easing": "Motion 4 (60/60 influence) + Deep Glow (Radius 300)",
    "delay": "0s",
    "stagger": "0.083s (5f)"
  }
]
```

## F) Typography, Colour & Layout
- **Font:** SF Pro Display Bold (MEASURED in transcript & AE frames)
- **Weights:** Bold ('Creatoroly', '48k', 'Boarding 9:10PM'), Medium (subtitles/routes)
- **Size (% of frame height):** EST ±1% (1080x1080): '48k' ~11% height, card headers ~5% height
- **Palette (Hex + % area EST):** #F5F5F7 (60% light BG), #111113 (18% dark boarding card), #FFFFFF (10% white cards/text), #007AFF (6% Apple Blue), #FF9500 (3% clock/flight accent), #8E8E93 (3% muted route text)
- **Shadows / Glass / Glow:** Roundness 60px; Deep Glow (Radius 300, Exposure 0.3-1.0); CC Light Sweep; Gaussian Blur 12px; Fast Box Blur 3->0 during motion

## G) Audio Report & SFX CSV
- **Notes:** MEASURED from load_video audio [00:00-00:20]: Lo-fi/ambient beat (~90-95 BPM EST ±5), mechanical slot clicks on 48k counter, crisp mouse click on '+ New', soft card whooshes, plane whoosh + clock ticks.

```csv
timestamp_ms,visual_event,type,duration_ms,level_vs_voice_db,spectral_centroid_hz,layers,onset_offset_ms
1200,48k_odometer_roll,click_roll,1100,EST -10dB,UNMEASURED,1,EST 0
5200,plus_new_click,click,60,EST -7dB,UNMEASURED,1,EST 0
8200,stacked_cards,whoosh,300,EST -10dB,UNMEASURED,1,EST -25
13500,plane_flight_path,whoosh,480,EST -9dB,UNMEASURED,2,EST -40
14800,clocks_tick,tick,120,EST -11dB,UNMEASURED,1,EST 0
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
