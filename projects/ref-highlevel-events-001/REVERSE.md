# REVERSE — "Events" software-feature promo (9:16, 41.8 s, voice-over + music + SFX)

Reference study, 2026-12-16. Source = a third-party commercial the owner uploaded for study. **The video, its frames and
its audio are not in git** (only measurements, curves, and small contact sheets for analysis). Do not republish; use
this to learn the *language* and rebuild it for the owner's own content.

Everything below is tagged **[M]** measured, **[V]** verified by eye on frames, **[I]** inferred, **[?]** unknown.
Raw data: `analysis/` (camera tracks, object tracks, easing fits, cursor, palette, timeline.json, sheets).
Tools used: `tools/reverse/` (README there). Method: `knowledge/13-reverse-engineering-video.md`.

---------------------------------------------------------------------------------------------------------------------

## 0. What this film is, in one paragraph

A voice-over-led **software-feature announcement**: eleven shots in 41.8 s (average shot 3.8 s), each shot = **one UI
object or one 3D screen** floating on a **blue "aurora" gradient**, entering from below with a soft ease-out, **a
cursor performing the action**, the narrator's phrase and a **UI sound** landing on the same beat, then a hard cut (often
hidden by a 1–2 frame directional blur). One idea per shot; no shot repeats a layout. Text is minimal and uses **one
signature device: a pale-green highlight wave that sweeps through the words as they are spoken**. It opens by
*quantity* (a long stack of tools to cancel), proves with *demo*, then lists *the tools you no longer need*, and ends
on a *3D push into the product* and the *logo pop*.

Structure (problem → product → how it works in 5 verbs → what you stop paying for → logo):

| # | Time (s) | Frames | Shot | Narration (supplied transcript) |
|---|---|---|---|---|
| S1a | 0.000–2.033 | 0–61 | Stack of 11 "tool replaced" bars, close 3D camera, cursor clicks red ✗ | "The list of software subscriptions you can cancel with HighLevel just got even longer." |
| S1b | 2.067–6.700 | 62–200 | Camera pulls back, bars cascade, last bar "Events" lights up and isolates | (same sentence ends 5.3) |
| S2 | 6.700–8.000 | 201–239 | Product logo on dark; ground lights up to white | "Meet Events in HighLevel, a full-blown events platform…" |
| S3 | 8.000–11.033 | 240–330 | Product screen as a 3D plane; push-in 1.0→1.8× | "…right inside your HighLevel account." |
| S4 | 11.033–13.633 | 331–408 | Two option tiles, Ticketed / RSVP | "Ticketed or RSVP," |
| S5 | 13.800–16.033 | 414–480 | Glass container, Online / In Person radio rows | "online or in person." |
| S6a | 16.067–17.633 | 482–529 | "Create Your Event" form rises; cursor presses button | "Create the event," |
| S6b | 17.667–19.200 | 530–575 | "Build the Schedule" + schedule card | "build the schedule," |
| S6c | 19.200–21.667 | 576–650 | Event page card (banner + QR) rises & drifts | "promote the event page," |
| S7 | 21.667–23.333 | 650–699 | Dark ground, "Sell the tickets", ticket unfolds | "sell the tickets," |
| S8a | 23.333–26.667 | 700–799 | Phone slides up, QR scanned (green scan bar) | "and check people in at the door by scanning their QR codes…" |
| S8b | 26.667–28.933 | 800–868 | Two app logos + "Check-in live" phone UI | "…with the HighLevel or Lead Connector mobile apps." |
| S9 | 28.933–34.033 | 868–1021 | 3 struck-off claims, red ✗, green word-wave | "No more third-party event tools, no duct tape, no juggling five tabs." |
| S10 | 34.033–39.000 | 1022–1170 | Fly-up + push into product screen (3D tilt) | "All the tools you need, now including events, under one roof." |
| S11 | 39.000–41.833 | 1170–1254 | Logo pop (1.9×→1.0, unblur), hold, fade | "Try Events in HighLevel today." |

Cut times are frame-exact **[M]** (frame-difference spikes 12–113 on a 0–255 scale, median 2.0; each cut then checked
frame by frame **[V]**).

---------------------------------------------------------------------------------------------------------------------

## 1. The visual system

### 1.1 Canvas and grid [M]
720×1280, 30 fps CFR. All hero objects are horizontally centred (cx ≈ 360 ± 4 px) with **centre y at 40–55 % of the
height** (cy 520–700); the lower third is left to a gradient glow (and, on dark shots, to the phone/ticket bottom fade).
Text sits in the upper third (y≈250–350). Scale ×1.5 for 1080×1920.

### 1.2 Palette [M] (sampled; `analysis/palette.json`)
| Role | Hex | Where |
|---|---|---|
| Ink navy (darkest ground) | `#010c19` / `#031221` | dark shots, vignette |
| Deep blue | `#0a487a` / `#0c497a` | mid gradient |
| Product blue | `#1d6caa`, `#1684de`, `#3b82f6`-ish buttons | gradient, CTA buttons |
| Sky / glow | `#a4dafa`, `#a6dcfd` | bottom-left light source |
| White ground | `#fafbfd` | bright shots (S3–S6) |
| Glass border | `#7fc0f2` | app frame outline |
| Text white | `#f2fbfc` | all type |
| Highlight wave | `#b7f3c0` (pale mint) → vivid green on dwell | word wave |
| ✗ red | `#e63e55` | struck claims |
| Cursor | fill `#139ef4`, white outline | all cursor moments |
k-means over the whole film: 18 % white, 36 % navy/deep blue, 30 % mid-blues, 9 % sky.

### 1.3 Background = a rotating light gradient, not a static fill [M]
Corner-luma time series (`analysis/sheets/bg_corners.png`): the bright lobe **travels around the frame**: top (11–12.5 s)
→ right/bottom-right (16.3) → bottom-left (19.3) → left/top-left (21.6) = about **one revolution per 10–11 s, clockwise
(~34°/s)** on the bright shots. On dark shots (21.7–41) the lobes move 3–4× slower and stay low (light always comes from
the **bottom**; top-right is the darkest corner). Build: a large `conic/linear-gradient` whose **angle animates linearly**,
over a navy base, plus a soft radial "uplight" at the bottom. Transitions between ground states are *themselves* motion:
S2 (6.7–8.0) swaps dark→white in 1.3 s *before* the app appears (a "lights on" beat), S7 (21.667) swaps white→dark on the
cut.

### 1.4 Glass UI language [V]
* Product screen: white window, **radius ≈ 16–20 px**, a **translucent light-blue 3 px frame** (`#7fc0f2`, ~55 % alpha) with
  a soft outer glow, a darker inner shadow at the bottom edge.
* Option tiles: white rounded squares **214×224 px** (≈ 321×336 @1080), radius ≈ 20 px, soft drop shadow
  (`0 18px 40px rgba(0,30,70,.25)` equivalent), a **navy circle icon** above a 2-line-height label.
* Choice container: **glass panel** (white 12 % fill, 1.5 px white 60 % border, radius ≈ 22 px) holding two white row cards
  (495×119 px each, 118 px pitch → 4 px gap, label left, line-icon right).
* Shadows are always soft and low-opacity; nothing has a hard black shadow.

### 1.5 Typography [V], fonts [?] best matches
* "Build the Schedule", "Sell the tickets": geometric sans, medium, **≈ 46–50 px cap-to-descender height**, tracking
  ≈ +1 % → best match **Poppins Medium** (SIL OFL, available).
* Struck-claim lines ("Third-party event tools"…): rounder humanist sans, medium → **Manrope Medium** (OFL). Size ≈ 42 px
  (line width 505 px for 23 characters), left edge x = 168 after a 60 px ✗ icon at x = 56–116.
* App UI: Inter-like at 6–14 px (rendered at large scale only in S10).
* Logos are the vendor's trademarks (not reproducible; take the client's own logo in a rebuild).

### 1.6 The cursor [M]
Cyan arrow (`#139ef4`, white 1.5 px stroke), ≈ 36×32 px (area 450–550 px²). Moves on **curved arcs with ease-in-out
speed** (human-like), never straight lines; **dwells 0.1–0.6 s before each click**; and each click is *followed* by the
object reacting (tile rocks, radio fills, button presses). Measured runs (`analysis/cursor.json`):
* 0.30–2.00 s enters stack from top-left, 3 arcs (x 30→530, y 520→630→300→…)
* 11.37–15.67 s enters from the **left edge** (x=0 at 11.37), arcs to Ticketed (dwell 11.87–12.00), swings right to RSVP,
  leaves on a long arc, returns to "In Person" (dwell **14.60–14.97**, radio fills at ≈15.0), exits left (x≈0 at 15.67).
* 16.40–17.73 s enters from the **right edge** (x≈700), settles on "+ Create Event" at (350,760) (dwell **16.97–17.60**).

---------------------------------------------------------------------------------------------------------------------

## 2. Motion language (the part to reuse)

### 2.1 Entrances: always from BELOW, ease-out power2–3, 0.33–0.65 s [M]
Fitted from tracked object quads (`analysis/ease_fits.json`; 'rmse' = fit error in normalised progress):

| Move | Window (s) | Δ | Best GSAP ease | cubic-bezier fit |
|---|---|---|---|---|
| S4 tile rises | 11.10–11.43 (0.33 s) | cy 604→518 px | **power2.out** (0.018) | (.29,.58,.62,.94) |
| S6a form rises | 16.13–16.77 (0.63 s) | cy 738→519 | **power3.out** (0.040) | (.26,1.03,.95,.94) |
| S7 ticket rises | 21.80–22.23 (0.43 s) | cy 788→633 | **power3.out** (0.020) | (.17,.68,.57,1.12) |
| S6b card slides in from the RIGHT | 17.70–18.07 (0.37 s) | cx 615→356 | **sine/power2.out** (0.029) | (0,−.09,.22,.71) |
| S8 phone rises | 23.40–23.93 (0.53 s) | cy 721→697 + scale 1.00→1.06 | **power2/sine.out** | — |
| S11 logo pop | 39.00–39.60 (0.60 s) | scale 1.91→1.00 (+ blur 20 px→0) | **power3.out** (0.044) | (.13,.22,.09,.81) |
So: a "rise" is ~100–220 px (≈ 8–17 % of frame height) at 0.33–0.65 s; heavier/larger objects get power3 and longer.

### 2.2 Camera moves on 3D screens: power2.inOut, 0.9 s, with a long ease-in lead [M]
* **S3 push-in** (`analysis/camera/h_s3app.json`): scale **1.00→1.80** and pan x 359→735 px between **9.60 and 10.50 s**
  (0.9 s) = **power2.inOut** (rmse 0.02; bezier (.60,.19,.34,.78)). Before it, 1.5 s of near-stillness with a slow
  0.92→1.0 breathing and −2…−4° of tilt (the plane is never flat to camera). After it, a 0.5 s hold, then the cut.
* **S10 push** (`h_s10push.json`): enters from *below the frame* (centre y 388 px → −359 px = the plane flies **up** through
  the frame), scale **0.83→2.42** between 34.73 and 35.80 s = **power2.in** (accelerating into the screen), rotation
  +4°→−7°→−5°, perspective term h32 0→3e-4 (a rotateX tilt). Then 3 s of very slow drift (scale 2.4→2.37, x/y ≈ 0) and
  a final ease-out *zoom-out* to 1.87 in the last 0.3 s before the cut. [M]
* **S1 cards** (`h_s1a/h_s1b`): a close camera pans the stack (frame-centre maps from x 385 to 680 px in 2 s, rotation
  +2.5°) then **whips** (scale 1.30→1.14, rot +2.5→−8°) in the last 0.3 s; after the cut the camera is already pulled back
  (scale ≈ 0.3×, rot ≈ −13° tilt) and drifts; the stack recedes to 0.1×, then the one remaining bar ("Events") scales
  back up and exits right. (S1b has ≥ 20 inliers/frame: lower confidence than S3/S10.) [M, medium confidence]
* **Validation [M]:** converting the S3 homography track to CSS `matrix3d` (`tools/reverse/h2css.py`) reproduces
  OpenCV's warp inside Chromium to **0.05–0.48/255 mean error**, and warping the f330 frame by the measured track predicts
  frames 270–326 at **30.5 dB PSNR (2 px blur) vs 13.9 dB for a no-motion baseline**. The camera track is therefore a
  *replayable asset*: feed each frame's matrix3d to the screenshot plane.

### 2.3 Object "reactions" [M]
Tiles rock when pressed: `s4_ticketed` rotates **0° → −6° (11.7–12.1 s) → +4.5° (12.1–12.5, 10° swing in 0.35 s)**, settles at +4.5°;
`s4_rsvp` −2° → +2.8° the same way; scale dips 1.0→0.90 on press then ~0.92. Radio dot fills instantly on dwell end
(frame-exact in f450). Button presses scale ≈ 0.97 (inferred from the blob size dip at 17.4–17.6).
6c/S7 objects **drift slowly in the direction of entry** after landing (event card cy 700→350 over 2.4 s ≈ −146 px/s at the
end, ease-out) so nothing is ever static for more than ~0.3 s — the "something meaningful is moving at every paused second"
rule.

### 2.4 Text [M]
* Word-by-word stagger: "Build the Schedule" words reach 50 % at **17.967 / 18.067 / 18.200 s** → **0.10–0.13 s per word**,
  each word fading+rising over ≈ 0.17–0.20 s (10→90 % = 0.167 s for word 1, 0.133 s word 2, 0.167 s word 3).
* **The green wave** (S7, S9, [V]+[M]): a ~3-letter-wide pale-mint glow passes through the line at the speaking speed:
  "Sell the tickets" wave centre goes x 270→610 px in 0.9 s (21.7→22.57, ≈ 380 px/s); S9 lines: wave 1 at 29.7–31.0 s,
  wave 2 at 31.9–32.6 s, wave 3 at 32.9–33.9 s (green-pixel energy curve, `analysis/sheets/green.png`/`wave.png`).
  The active line is full white, inactive lines sit at ≈ 30 % opacity with ✗ dimmed to match; at 31.45–31.6 s the stack scrolls
  up ≈ 80 px as line 1 fades out. After its wave a word stays white.
* Lines **blur-in** (4–6 px → 0) as they appear at 28.97–29.1 s.

### 2.5 Transitions [V][M]
1. **Hard cut hidden by 1–2 frames of directional blur** (S5→S6a vertical blur f481; S6a→S6b horizontal blur f529–533).
2. **Hard cut on a section change** (S6c→S7 at 21.667 with the largest audio transient, +50 dB HF rise at 21.655).
3. **White-out** (S2→S3: ground goes white, f240 is a near-white frame, app arrives on white).
4. **Vanish in one frame + empty beat** (S4: tiles disappear f409→410, 4 frames of only the cursor, then S5 fades up).
5. **Match-move** (S7 ticket → S8 phone: same centre x, ticket scale 1.0→1.47 while the phone rises).
6. **Dissolve to dark** (S8b→S9, f868→869) and **fade to black** (S11, 41.2–41.83 s).
Never: wipes, spins, page-curls, bounce/elastic. Overshoot only on the cursor/tile rock (≤ 10°).

---------------------------------------------------------------------------------------------------------------------

## 3. Shot-by-shot spec (rebuild sheet)

Positions are centres in 720×1280 px unless stated. Entrance easing as in §2.1.

**S1a 0.000–2.033 — stack, close.** Eleven glass bars in a 3D stack, labelled *CRM & Pipeline Management / Unlimited Sales
Funnels / Website Builder / Surveys & Forms / Email Marketing / 2-Way SMS Marketing / Booking & Appointments / Workflow
Automations / Courses-Products / Call Tracking / Events*. Each bar: [label | product logo + green ✓ | 1–3 rival-tool
icons | red ✗]. Camera pans and tilts; cursor arcs in from top-left and hovers the red ✗. Frame 61 is near-empty (cards
faded by the whip) → cut.
**S1b 2.067–6.700 — pull-back.** New camera 3× further away, −13° tilt; bars cascade; upper bars fade as the cursor passes
(each bar's ✗ is "clicked"); from ≈ 4.6 s the stack recedes to ~0.1× and only the bottom bars remain, then "Events"
brightens to **solid product blue** (the only filled bar), the others dim, and it slides right out (6.0–6.7).
**S2 6.700–8.000 — logo.** Product logo centred (cy 610→540 px: floats **up 70 px** over 0.8 s, scale 1.0→1.05→0.85 =
inhale then recede), ground lights from dark to white by 8.0 s.
**S3 8.000–11.033 — product plane.** White-out into a small tilted window (cy ≈ 585, tilt −3.8°) → §2.2 push-in.
**S4 11.033–13.633 — Ticketed / RSVP.** Left tile centre (244→256, 518–530), right tile (500→490, 600–625) — i.e. an
**offset diagonal pair**, 70–90 px lower on the right. Rise 0.33 s, rock on press (§2.3). Cursor from left edge. Tiles
cut off in 1 frame at 13.667.
**S5 13.800–16.033 — Online / In Person.** Glass container 495×253 at centre (360, 575); fades in over 2 frames,
scales 0.70→1.0 (13.8→14.4); rows pop at f416 and f418 (0.067 s stagger); radio fills on the second row at ≈ 15.0; at
15.3–15.9 the container drifts +6 % scale; exit blur f481.
**S6a 16.067–17.633 — Create form.** White card 456×543 (rises cy 738→519 in 0.63 s), header icon (blue square, pencil),
fields (Event name *AI Workshop 2026*, Date & time *Feb 10 · 2:00 PM*, Location *Innovation Hub, New York*, Hosted by
*Startup Hub*), blue "+ Create Event" button at the bottom; cursor from the right, dwell 16.97–17.60, card flicks left.
**S6b 17.667–19.200 — schedule.** Title "Build the Schedule" above; schedule card 485×496 slides in from the right (§2.1),
**rows appear one by one** (2 rows at 18.5 s → 6 rows by 19.0 s ⇒ ≈ 0.13 s/row), card scales 1.0→1.22 over the shot.
**S6c 19.200–21.667 — event page.** Hard cut. Card 541×372 (purple→orange skyline banner with two light beams, title
*Founders Meetup*, price *$49*, a QR block, three avatar dots), floating **megaphone chips** at both lower edges drifting
(inferred). Rises/drifts as §2.3 and leaves upward 21.5–21.667.
**S7 21.667–23.333 — sell.** Dark ground, title top-centre, ticket card (FOUNDERS MEETUP / CONNECT · LEARN · BUILD +
perforation + QR + tear edge) arrives from below with a **book-fold unfold** (two planes rotating about the perforation:
visible in f652–660 as a thin sliver widening to the full ticket), scale 1.0→1.47, settles 1.3.
**S8a 23.333–26.667 — scan.** Phone (dark bezel, notch) rises, ticket QR sits in a white rounded square with four corner
brackets; **green scan bar** sweeps vertically ~0.6 s/pass (×3, with brightness blips = successful scans); at 26.5 the QR
greys out.
**S8b 26.667–28.933 — check-in live.** Two product logos stack at the top (appear 26.70–27.05), phone UI cross-fades:
*CHECK-IN · LIVE · Founders Meetup · 43 of 145 checked in* + progress bar (fills ≈ 40 %→75 % over 27.0–28.8 s) + a highlighted
row (*Charlotte Reed · VIP · just now*) + *3 New In The Last Minute*.
**S9 28.933–34.033 — struck claims.** Three left-aligned lines, ✗ circle + text; product screen rises to y ≈ 720 from the bottom
(29.5–30.0) and stays; §2.4 wave; scroll at 31.5.
**S10 34.033–39.000 — fly-up push.** §2.2.
**S11 39.000–41.833 — logo.** Logo (≈ 590×78 px final) pops from 1.91× with 20 px blur to 1.0 in 0.6 s; hold ~1.9 s; fade to black
from 41.2 s.

---------------------------------------------------------------------------------------------------------------------

## 4. Audio design

**Loudness [M]:** −14.3 LUFS integrated, LRA 3.1 LU, **true peak −0.4 dBTP** (hotter than our −1 dBTP rule — a social-feed
mastering choice). Stereo AAC 48 kHz, 74 kb/s (low). Container audio runs 0.11 s past the picture (41.94 vs 41.83 s).
**Music [M]:** **125.0 BPM** (kick-envelope fit, rmse 10 ms; beat 0.48 s; grid phase 0.042 s). First 6.7 s = arpeggio/pad
only; **kick and bass enter at 6.76 s** (exactly on the logo shot); chord stabs enter ≈ 21.7 s (exactly on the "Sell"
cut); another texture change ≈ 29 s (S9). So *the music sections line up with the picture sections* even though the
cuts are not on the beat (§0). Music sits under the voice, never ducked sharply: the voice-band energy is continuous.
**Voice [I]:** clean synthetic-sounding professional narrator, no breaths, even level, centred; sentences are timed
so the **object for each verb lands on that verb** (create → form, build → schedule, promote → page, sell → ticket,
check in → phone).
**SFX [M-limited]:** the supplied transcript lists them (whoosh 5.0, clicks 11/12/14, impact 17, pop 18, whoosh 20,
tear 22, beeps 23/26, buzzers 29/31/33, click 36, final hit 40.6). Speech sibilants swamp a high-band detector, so exact
onsets were verified only where the transient is huge and sits on a cut: **6.595** (+35 dB; swoosh peak 105 ms *before*
the logo cut), **11.060** (+45 dB; 27 ms after the tiles appear), **17.665** (+24 dB; same frame as the schedule
cut), **21.655** (+50 dB; 12 ms before the sell-cut) → **SFX are placed on the cut frame or ≤ 0.1 s before it**.
Three red-✗ buzzers at 29/31/33 = one per struck claim (matches the three wave peaks, ≈ 1–2 s apart).
[?] A clean stem separation (needs a model download) would give per-SFX onsets.

---------------------------------------------------------------------------------------------------------------------

## 5. How to rebuild this in HyperFrames (recipe)

1. **One composition per shot**, shot length = the narrated phrase; build the master timeline from the narration
   (voice first, per the studio's "audio is the clock" rule), *then* place cuts at phrase/verb starts.
2. **Ground**: `div` with a large `linear-gradient` over `#031221`; animate the angle `0→360°` over ≈ 10.5 s on bright shots and
   0→90° over 10 s on dark shots; bottom radial glow `#a4dafa` at 35–60 % opacity.
3. **3D screens**: an `<img>` plane with `transform-origin:0 0` and **`matrix3d()` per frame from a measured/handwritten
   homography** (`tools/reverse/h2css.py`); or `perspective:1200px; rotateX/Y` for hand-keyed moves. Use `power2.inOut`
   0.9 s for pushes, `power2.in` for the "dive" into the screen.
4. **Objects**: `y: +120…+220` → 0 with `power2.out` 0.33–0.45 s (small) / `power3.out` 0.5–0.65 s (large), plus
   `opacity 0→1` over the first 0.15 s; settle drift 3–8 % scale or 100–300 px over the remaining shot (ease-out).
5. **Cursor**: SVG arrow on a motion path (bezier arcs) with `power2.inOut` per leg, a 0.1–0.6 s dwell, then trigger the
   reaction (rock ±5°, radio fill, button scale 0.97) *on the dwell's last frame*.
6. **Word-wave**: split text into characters; animate a `background-clip:text` gradient mask (`#b7f3c0` 3-char wide)
   across the line at the speaking rate (≈ 380 px/s at 42 px type); active line 100 % opacity, others 30 %.
7. **Transitions**: cut on the audio hit; hide with a 1–2 frame CSS `filter: blur(18px)` + `translateY/X` streak on the
   outgoing object; ground swap on section changes.
8. **Sound**: real recordings (Mixkit workflow in `toolbox/mixkit.md`), one click/whoosh per cut or reaction placed on the
   cut frame (or ≤ 0.1 s before), a music track with a section change on the biggest cut, voice at the front. Master chain
   as in `projects/metasp-reels-001/hf/assets/audio/MASTER.md` (−14 LUFS, ≤ −1 dBTP).
9. **Verify**: render → overlay the *measured reference tracks* on the render (same tool) → compare cut times (±1 frame) and
   easing fits (rmse ≤ 0.05).

---------------------------------------------------------------------------------------------------------------------

## 6. Confidence, limits, what I did NOT do

* Frames *looked at* (not only measured): ~250 (every 0.5 s on 7 sheets, +0.03–0.07 s steps around every cut on 4 dense
  sheets, S1 at 0.2 s). The rest of the 1255 frames are covered by numeric detectors; a short event between two samples
  could be missed [?].
* Camera/object tracks: S3, S4, S5, S6a, S6c, S7, S8 are reliable (overlays match; `track_overlay*.jpg`). **S6b's quad is
  skewed at f540** (anchor was behind a blur frame) → use only its slide-in curve (cx 615→356), not its scale/rotation.
  **S1b** tracks with 20–60 inliers; S9's homography is mostly UI-text changes, so its scale/rot curves are indicative.
* Easing "best" = best of my library by RMSE in normalised progress; for entrances 3 of 4 top candidates are within
  ±0.03 of each other. Treat as *family + duration*, not a single exact curve.
* No word-level ASR was available offline: sub-phrase narration times inside 15.6–25.7 are an even split of the supplied
  phrase boundaries; **visual** times are measured.
* SFX identities and times other than the four sync points are the supplied transcript's (rounded to 1 s).
* Fonts are best matches by eye (Poppins, Manrope); logos and the product UI are third-party material.
* Not done: a full HyperFrames replica + frame diff (the owner asked for the reverse-engineering first; the measured
  assets are ready for it); per-frame alpha/blur amounts of every transition; stem-separated SFX onsets.
