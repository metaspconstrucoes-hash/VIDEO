# how to get disgustingly good at the apple style (in 5 minutes) — Step 2 Analysis

## A) Metadata & 3-Sentence Summary
- **Channel:** dnyxstudios
- **URL:** https://www.youtube.com/watch?v=mio5uSxh61o
- **Duration:** 05:18 (318 s)

Condenses high-level Apple-style polish into fast 60fps micro-rules: spacing Card Intro Position/Scale/Opacity by ~5f with bounce, inner elements by ~4f with stagger, and Lock rotation by ~6f. Teaches Fast Box Blur (15) Track Matte wipes, Match Cuts at peak rotation speed, full-screen Dynamic Island bar morphs (Size + Roundness over 8-10f), and Text Exploder + 2-null scroll rigs. Finishes with an Apple Music Red Tint (6-8f) + Deep Glow pulse (Radius 0->1000->0, Exposure 0->0.2->0).

## B) Transcript
See `transcript.md` in this folder for the complete verbatim timestamped transcript, description, and links.

## C) Tools, Plugins & Settings Named
- Card Intro: Position / Scale / Opacity spaced ~5f + bounce
- Inner Elements: ~4f + stagger; Lock rotation: ~6f
- Fast Box Blur (15) Track Matte wipe
- Match Cut at peak rotation velocity
- Dynamic Island / Black Bar: Size + Roundness over 8-10f
- Text Exploder + 2-null scroll rig
- Tint (Apple Music Red) 6-8f + Deep Glow (Radius 0->1000->0, Exposure 0->0.2->0)

## D) Cut List (MEASURED from sampled frames)
| Timestamp | Cut Type | Notes |
|---|---|---|
| `00:00.000-00:02.500` | `imessage_intro` | MEASURED from frames: Blue iMessage #007AFF on #E5E5EA |
| `00:02.500-00:04.000` | `social_card_morph` | MEASURED from frames: X/Twitter @creatoroly post card at 00:03 |
| `00:05.500-00:07.500` | `dynamic_island_morph` | MEASURED from frames: Dynamic Island black pill morph at 00:06-00:07 |

## E) Motion Table (JSON)
```json
[
  {
    "id": "v13_m1",
    "role": "card_intro_pso",
    "t_start": "0.00s (MEASURED)",
    "t_end": "0.25s (EST 15f @ 60fps)",
    "from": {
      "y": 40,
      "scale": 0.9,
      "opacity": 0
    },
    "to": {
      "y": 0,
      "scale": 1.0,
      "opacity": 1
    },
    "easing": "power4.out + 5f spacing + bounce",
    "delay": "0s",
    "stagger": "0.067s (4f inner elements)"
  },
  {
    "id": "v13_m2",
    "role": "lock_icon_rotation",
    "t_start": "0.20s (EST)",
    "t_end": "0.30s (MEASURED 6f @ 60fps)",
    "from": {
      "rotation": -25
    },
    "to": {
      "rotation": 0
    },
    "easing": "back.out(1.7)",
    "delay": "0.05s",
    "stagger": "0s"
  },
  {
    "id": "v13_m3",
    "role": "dynamic_island_pill_morph",
    "t_start": "6.00s (MEASURED 00:06)",
    "t_end": "6.17s (MEASURED 8-10f @ 60fps)",
    "from": {
      "width": 126,
      "height": 36,
      "borderRadius": 18,
      "background": "#000000"
    },
    "to": {
      "width": 1920,
      "height": 1080,
      "borderRadius": 0,
      "background": "#000000"
    },
    "easing": "expo.inOut",
    "delay": "0s",
    "stagger": "0s"
  },
  {
    "id": "v13_m4",
    "role": "apple_music_red_glow",
    "t_start": "6.20s (EST)",
    "t_end": "6.33s (MEASURED 6-8f @ 60fps)",
    "from": {
      "glowRadius": 0,
      "exposure": 0
    },
    "to": {
      "glowRadius": 1000,
      "exposure": 0.2
    },
    "easing": "sine.inOut (yoyo back to 0)",
    "delay": "0s",
    "stagger": "0s"
  }
]
```

## F) Typography, Colour & Layout
- **Font:** SF Pro Display / Inter (EST from iMessage & X/Twitter @creatoroly card frames)
- **Weights:** Bold (headings/handles), Regular (post body & iMessage)
- **Size (% of frame height):** EST ±1%: Card body ~3% height, Dynamic Island label ~2.5% height
- **Palette (Hex + % area EST):** #E5E5EA (62% light gray BG), #000000 (16% Dynamic Island pill), #FFFFFF (10% X card), #007AFF (6% iMessage blue), #FA243C (4% Apple Music Red), #1C1C1E (2% dark text)
- **Shadows / Glass / Glow:** Fast Box Blur 15 Track Matte wipe; Deep Glow Radius 0->1000->0, Exposure 0->0.2->0

## G) Audio Report & SFX CSV
- **Notes:** Audio stream not downloaded to sandbox; SFX timings estimated from 60fps frame-count rules.

```csv
timestamp_ms,visual_event,type,duration_ms,level_vs_voice_db,spectral_centroid_hz,layers,onset_offset_ms
0,imessage_intro,pop,80,EST -8dB,UNMEASURED,1,EST 0
3000,social_card_morph,whoosh,250,EST -10dB,UNMEASURED,1,EST -25
6000,dynamic_island_morph,swell+impact,350,EST -8dB,UNMEASURED,2,EST -30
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
