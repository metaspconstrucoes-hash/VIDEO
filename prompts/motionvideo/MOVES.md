# MotionVideo Moves — public vocabulary

Named motion-design techniques (public fields only). Use the NAMES and explanations as shared vocabulary in briefs. The copy-ready prompts are Pro: never invent them.

## camera

### Dolly in
<sub>slug `dolly-in` · aka push in, slow push, camera push in, zoom in slowly</sub>

**The whole frame moves steadily closer to the subject, so attention narrows onto one thing without a cut.**

A dolly in moves the camera toward the subject over one to three seconds. In a code-made video the "camera" is usually one transform on a world container, so a dolly in is a scale and translate on that container, not on each element.

It reads as "look here, this matters." Use it to go from a full layout to the one button, number or line that the scene is about.

- Push **1.1x to 1.3x** over 1.2 to 2.5 s. Bigger pushes start to feel like a zoom effect, not a camera.
- Interpolate scale in log space. Linear scale looks like it speeds up toward the end.
- Keep captions, logo bug and grain outside the world so they do not grow with it.

Common mistakes: pushing while text is still typing and reflowing, pushing into a screenshot past its native resolution so it goes soft, and following a push straight away with a pull out, which reads as indecision. End the move with a settle, never a hard stop.

_Good for: product demos, explainers, focus on a detail_

### Breathing push
<sub>slug `breathing-push` · aka camera drift, slow zoom on hold, ken burns, subtle push</sub>

**A barely visible, continuous push of 2 to 4 percent during a hold that keeps a static frame feeling alive.**

A breathing push is a camera move the viewer should not consciously notice. During a hold, the world scales from 1.00 to about 1.03 across the whole shot, so a still frame never looks frozen.

It works on title cards, quotes, end cards, product hero shots and any moment where the content is done animating but the frame needs to stay on screen for reading time.

- Keep it between **2 and 4 percent** of scale for the full hold, 2 to 6 seconds.
- Use linear or a very soft ease. It should feel like drift, not a move.
- When the next scene starts, begin it at the scale where this one ended, or reset on a cut.

Common mistakes: pushing hard enough that it becomes a dolly in, applying it to text layers that then shimmer as they resample, and stacking it with other camera moves in the same shot. If the renderer shows subpixel jitter, render text outside the world or at a higher scale.

_Good for: title cards, holds, end cards_

### Punch in
<sub>slug `camera-punch-in` · aka punch zoom, digital punch in, beat zoom, snap in</sub>

**A sudden 4 to 8 frame jump in framing, tighter on the subject, used to hit a beat or a key word.**

A punch in is a fast, short reframe: the camera snaps closer in a handful of frames and then holds. It comes from editing, where a punch in is a crop on the same take, and in code it plays the same role: emphasis without a new shot.

Use it on a music hit, the landing of an object, or the word in a line that carries the meaning. Small values work best. A **4 to 15 percent** punch already reads clearly; larger values belong to a crash zoom.

- Spend 4 to 8 frames on the move, then hold.
- Use a snappy ease-out or a stiff spring with almost no overshoot.
- Release with a slower move or on the next cut, never as a mirror of the punch.

Common mistakes: punching on every beat until it reads as a twitch, punching into soft or low-resolution assets, and timing the punch a frame after the sound. Land the move on the hit frame or one frame before it.

_Good for: music videos, beat hits, emphasis_

### Crash zoom
<sub>slug `crash-zoom` · aka snap zoom, fast zoom, smash zoom, whip zoom</sub>

**A violent, very fast zoom from wide to tight with motion blur, used for comedy, shock or a hard reveal.**

A crash zoom rushes the camera from a wide frame to a tight one in under half a second, usually with heavy motion blur and sometimes a slight overshoot. It is louder than a punch in: the travel itself is the point.

It works for reveals ("and the winner is..."), comic double takes, and energetic social edits where a moment needs a jolt. Use it once or twice per film at most.

- Go from 1x to **2x or more** in 6 to 12 frames.
- Ease in hard and stop hard: an expo-in curve, a short settle, then hold.
- Add radial or directional blur only during the fastest frames.

Common mistakes: zooming linearly, which looks like a slideshow transition; landing off target so the subject drifts into frame after the move; and zooming into a raster image that turns to mush at 3x. If the subject is a screenshot, build it big or vector so the end frame is sharp.

_Good for: reveals, comedy beats, social edits_

### Pull back reveal
<sub>slug `pull-back-reveal` · aka pull out, zoom out reveal, dolly out, reveal shot</sub>

**The camera pulls away from a detail to show the larger scene it belongs to, turning a close-up into context.**

A pull back reveal starts tight on one element and moves the camera away until the surrounding scene explains it: a single bubble becomes a chat inside a phone, a button becomes a full dashboard, a word becomes a sentence.

It is the natural closer for a sequence. Close-ups set up "what is this," the pull back answers "this is where it lives."

- Pull from about **1.3x to 1.0x** (or further for big reveals) over 1.5 to 3 s.
- Interpolate in log scale so the pace feels even as the frame widens.
- Let new elements arrive during the pull so the wider frame is not empty.

Common mistakes: revealing context that was never designed (empty edges, cut-off UI), pulling back and then immediately pushing in again, and starting the pull while the close-up text is still being read. If the reveal is very large, like a desktop shrinking to a dot, split it into eased segments with short holds rather than one long linear drift.

_Good for: closing shots, context reveals, UI tours_

### Parallax layers
<sub>slug `parallax-layers` · aka parallax scroll, multiplane camera, depth parallax, layered parallax</sub>

**Foreground, midground and background move at different speeds as the camera travels, creating depth from flat layers.**

Parallax fakes depth by moving each layer by an amount inversely related to its distance. Near layers slide far, distant layers barely move. It is the oldest trick in the multiplane camera and still the cheapest way to make a flat scene feel spatial.

It works for title scenes, illustrated explainers, product shots over a backdrop and slow lateral camera moves.

- Use 3 to 5 depth planes. Typical speed ratios: background 0.2, midground 0.5, subject 1.0, foreground 1.4.
- Make distant layers smaller, slightly blurred (2 to 8 px) and shifted 10 to 30 percent toward the background color.
- Drive every layer from one camera value so the ratios stay locked.

Common mistakes: animating each layer with its own keyframes, so the depth drifts apart; foreground layers that move fast across text and hurt readability; and gaps at the edges of slower layers. Oversize every layer by its maximum travel so no edge ever shows.

_Good for: title scenes, illustrated explainers, hero shots_

### Camera orbit
<sub>slug `camera-orbit` · aka orbit shot, arc shot, 360 product spin, turntable camera</sub>

**The camera circles around a subject on an arc, revealing its sides and depth while keeping it centered.**

An orbit moves the camera along an arc around a subject while always looking at it. The subject stays put in the center; the world and lighting swing around it. It reads as inspection and gives a product or a 3D object weight.

It works in real 3D scenes and in 2.5D setups where a card, device or logo can rotate on its Y axis with perspective.

- A partial arc is usually stronger than a full turn: **10 to 40 degrees** over 3 to 8 seconds.
- Keep the speed even in the middle and ease only at the ends, or loop with constant speed.
- Combine with a small push (10 to 25 percent) only if it is designed as one arc.

Common mistakes: orbiting a flat element far enough that it goes edge-on and disappears, letting text in the scene rotate into unreadable angles, and orbiting at a rate that strobes on fine detail. With 2.5D cards, keep perspective between 1200 and 2000 px so the distortion stays believable.

_Good for: product shots, 3D objects, logo reveals_

### Rack focus
<sub>slug `rack-focus` · aka focus pull, pull focus, depth of field shift, focus shift</sub>

**Focus shifts from one layer to another: the old subject softens into blur while the new one sharpens.**

A rack focus moves attention between two subjects at different depths without moving the camera. One layer blurs out while the other comes into focus, so the viewer's eye follows the sharp area.

In code it is an animated blur on two or more layers, sometimes with a small scale change to mimic focus breathing on a real lens.

- Defocused layers sit at **6 to 12 px** of blur; the focused one at 0.
- Transfer over 0.5 to 0.8 seconds with a smooth move curve.
- Start the incoming sharpen a few frames after the outgoing blur begins.

It works for over-the-shoulder setups, a phone in the foreground with a dashboard behind it, or a headline in front of an image. Use it once or twice per film; it is a strong signal.

Common mistakes: blurring text that still needs to be read, animating heavy blur in a renderer that cannot keep up (pre-render the layers if needed), and racking between layers that sit at the same apparent depth, which just looks like a fade.

_Good for: cinematic shots, foreground/background reveals, storytelling_

### Camera shake
<sub>slug `camera-shake` · aka handheld shake, screen shake, impact shake, handheld camera</sub>

**The frame jitters with decaying, seeded noise for a few frames after an impact, or drifts gently like a handheld camera.**

Camera shake comes in two flavors. **Impact shake** is a short, decaying jolt on a hit: a slam, a drop, a bass hit. **Handheld drift** is a slow, low-amplitude wander that makes a shot feel filmed rather than generated.

Both should be driven by seeded noise, not random numbers per frame, so renders are repeatable and the motion is smooth enough to read as a camera.

- Impact: 2 to 6 px of translation (plus up to 0.5 degrees of rotation), 3 to 6 frames, decaying to zero.
- Handheld: 1 to 3 px, noise frequency around 0.5 to 1.5 Hz, continuous.
- Shake the world container, not the captions.

Common mistakes: shaking text that must be read, using white noise that looks like a broken render, shaking every hit until nothing feels like an impact, and shaking in calm UI documentation where it reads as a bug. Many polished brand films ban it outright; keep it for energetic or physical moments.

_Good for: impacts, action beats, documentary feel_

### Dolly zoom
<sub>slug `dolly-zoom` · aka vertigo effect, vertigo shot, zolly, contra zoom, trombone shot</sub>

**The subject holds its size while the background stretches or compresses behind it, creating an uneasy shift in space.**

A dolly zoom moves the camera toward or away from the subject while changing the field of view in the opposite direction. The subject stays the same size on screen, but the background seems to rush away or close in. It reads as realization, dread or a sudden shift in perspective.

In 3D, animate camera distance and FOV together so `distance × tan(fov / 2)` stays constant. In 2.5D, keep the subject layer at a fixed scale while background layers scale at different rates by depth.

- A strong effect needs a real depth gap and a background with lines or texture.
- Run it slow (2 to 4 s) for unease, fast (under 1 s) for a jolt or a riser.

Common mistakes: a flat background with nothing to show the stretch, letting the subject drift in size because the math is not locked, and using it as a generic transition. It is a statement move: once per film is plenty.

_Good for: dramatic beats, risers, realization moments_

### 2.5D camera projection
<sub>slug `camera-projection-2-5d` · aka 2.5D parallax photo, camera projection, photo parallax, depth map parallax, 3D photo effect</sub>

**A still image is split into depth layers or mapped onto depth, so a virtual camera can move through it with real parallax.**

2.5D camera projection turns a flat picture into a shallow 3D set. The image is cut into layers (subject, mid, background) or paired with a depth map, and a virtual camera moves a short distance through it. Near parts shift more than far parts, so a photo or illustration gains real volume.

It works for archival photos, AI-generated stills, illustrated backgrounds and establishing shots where you have no footage.

- Keep camera travel small: a slow push or lateral drift of **3 to 8 percent** of the frame.
- Fill the holes behind cut-out subjects (inpaint or extend the background) before moving.
- Add a little focus blur on far layers to sell the depth.

Common mistakes: moving too far so stretched pixels and torn edges appear around the subject, using a noisy depth map that wobbles hair and fine detail, and combining it with a fast orbit. Short, slow moves are the whole trick.

_Good for: photos, establishing shots, AI stills_

### Overhead fly-over
<sub>slug `overhead-fly-over` · aka fly-over shot, crane up, top-down reveal, bird's-eye view, drone shot</sub>

**The camera glides low over a surface, then rises to a straight-down overhead view that shows the whole layout at once.**

A fly-over treats a flat thing, like a landing page, a map, a board or a desk of objects, as a landscape. The camera starts low and tilted, glides across it, then cranes up to look straight down so the whole layout reads as one picture.

It is a strong single-take move for showing something long: a page, a timeline, a workflow. The low pass gives scale and detail, the overhead gives structure.

- Fly the low pass at one steady speed; ease only at the start.
- Rise in log scale with a slow-down into the overhead and a short hold there.
- Use shallow depth of field on the low pass so near content softens.

Common mistakes: changing speed constantly so it feels like a drone in wind, tilting so steeply the content becomes unreadable, and rising past the point where text is legible without holding long enough to show the full layout. Keep one continuous camera; a cut in the middle breaks the effect.

_Good for: landing pages, maps and boards, long layouts_

## data

### Bar chart race
<sub>slug `bar-chart-race` · aka racing bar chart, animated ranking chart, bar race animation, ranking over time</sub>

**Horizontal bars grow and swap rank over time while a large date counter ticks, showing who leads and when the lead changes.**

A bar chart race plays a ranking through time. Each row is a bar with a label and value; as the clock advances, bars stretch or shrink and slide past each other when their rank changes. A big date or year in a corner tells the viewer where they are.

It works when the story is about **overtakes**: market share, popularity, records. It fails when the order barely changes, because then it is just a slow bar chart.

What makes it readable:

- Interpolate values between data points every frame, and animate rank position separately with a short ease so swaps glide instead of teleporting.
- Keep the axis scale moving smoothly toward the current maximum, never jumping.
- Show 8 to 12 bars. More turns into noise.
- Give each entity a fixed color for the whole run.

Common mistakes: linear rank swaps that cross bars through each other with no easing, labels that jitter because numerals are not tabular, and a pace so fast that no overtake can be read. Slow down around the moments that matter.

_Good for: rankings, history, social clips_

### Line chart draw-on
<sub>slug `line-chart-draw` · aka animated line graph, line graph draw, graph line animation, trend line reveal</sub>

**A chart line draws itself from left to right with a glowing head, so the viewer follows the trend as it happens instead of seeing it all at once.**

The line is revealed along its length, usually by animating the stroke dash offset or clipping the path from left to right. A small dot or glow rides the leading tip, and the latest value can travel with it as a label.

Use it when the shape of the trend is the message: growth, a crash, a recovery. The draw speed sets the drama, so let it slow down near the key turn and arrive at the final point with a gentle ease.

Things that help:

- Draw the axis and gridlines first, faint, so the line has a stage.
- Fill the area under the line a beat later with a low-opacity gradient.
- End with a small pulse or callout on the last point.

Common mistakes: drawing at constant speed over an uneven path, which makes steep segments feel rushed; letting the camera or axis rescale while the line draws; and smoothing the data so much that real dips disappear. A wobbly, decorative line reads as fake; the line should be the data.

_Good for: growth stories, finance, product metrics_

### Counter roll-up
<sub>slug `counter-roll-up` · aka number count up, animated counter, stat counter, number ticker, big number reveal</sub>

**A big number counts up from zero and decelerates onto its final value, often with a small punch when it lands.**

The counter roll-up turns a single statistic into an event. The number climbs quickly at first, then slows as it approaches the target, and lands with a tiny scale bump, a color change or a sound hit.

It works for one strong number per shot: users, revenue, time saved. Two counters running at once split attention, so stagger them or pick one.

Details that matter:

- Use **tabular numerals** and reserve the final width so the digits do not jitter or re-center.
- Ease the value, not the frame rate: an ease-out curve on the value gives the deceleration for free.
- Round to display precision every frame and format with separators (1,240,000 rather than 1240000).
- Pair the number with its unit and a short label in the same block.

Common mistakes: linear counting that stops abruptly, counting so long the viewer stops caring (under 1.5 seconds is usually enough), and fake precision like decimals that flicker. Only animate real numbers.

_Good for: stats, launch videos, milestones_

### Donut chart sweep
<sub>slug `donut-chart-sweep` · aka pie chart animation, animated donut chart, radial progress, ring chart sweep</sub>

**Donut or pie segments sweep around the circle one after another, each settling into its share while the percentage counts beside it.**

A donut sweep builds a part-to-whole chart by growing each segment's arc around the ring. Segments start from 12 o'clock and fill clockwise in order, so the eye reads the shares as they arrive.

It suits proportions with few parts: two to five segments. A single-value version (one arc on a faint track) is the cleanest way to show a percentage like 72%.

What makes it read well:

- Sweep each segment with an ease-out, and start the next one just before the previous one finishes so it feels continuous.
- Leave a small gap between segments, and round the stroke caps only if there are very few of them.
- Put the key number in the hole and count it in sync with the sweep.
- Pull the important segment out slightly or brighten it after the build.

Common mistakes: too many slices, legends far from the ring that force eye travel, and rotating the whole chart while it builds. Spinning donuts look busy and make the angles harder to compare.

_Good for: percentages, market share, budgets_

### Map route draw
<sub>slug `map-route-draw` · aka animated map route, travel route animation, path on map, journey line map</sub>

**A route line draws across a map from origin to destination, with a marker leading the line and the camera following the journey.**

The route draw shows movement through geography. A line grows along the path, a marker or icon rides its head, and stops can pop in as the line reaches them. On longer journeys the camera pans or zooms to keep the head in frame.

Use it for travel, logistics, delivery, migration, or any story where where-it-went matters. It also works for transit networks, where many routes draw in staggered.

Good practice:

- Mute the base map (low contrast, few labels) so the route is the brightest thing on screen.
- Draw at roughly constant ground speed, then ease out at the destination.
- Drop a short pulse or ring on each stop as the line arrives.
- If the camera moves, ease it on a slightly slower curve than the line so it trails rather than leads.

Common mistakes: straight lines for curved routes, a camera that jumps between zoom levels, and busy map styles that hide the path. Great-circle arcs for flights and real road geometry for drives make it believable.

_Good for: travel, logistics, explainers_

### Dot swarm chart
<sub>slug `dot-swarm-chart` · aka scatter swarm, unit chart, isotype chart, dots rearrange into chart, beeswarm animation</sub>

**Many small dots, one per unit, fly from a loose cloud into a grid, cluster or scatter plot, so quantities become something you can count.**

In a dot swarm, every dot stands for a thing: a person, a million people, a sale. The dots start scattered or piled up, then travel to positions that form a chart. Because the same dots keep moving, they can regroup from one chart to the next and carry the viewer with them.

It shines when scale is the point, or when you want to show the same population sliced several ways.

What makes it work:

- Give each dot a slightly different delay (a few frames of random stagger) so the swarm moves like a flock, not a block.
- Move dots along gentle curves rather than straight lines.
- Color the dots that matter before they move, so the viewer tracks them.
- Say what one dot equals, on screen.

Common mistakes: too many dots to render smoothly, motion so chaotic that nobody sees the final shape, and changing dot meaning between charts. Let the final arrangement hold for a full second before the next regroup.

_Good for: population data, scale, explainers_

### Highlight one bar
<sub>slug `highlight-one-bar` · aka focus bar, dim the rest, spotlight data point, emphasize one value</sub>

**After a chart builds, every bar fades to grey except one, which takes the accent color and a label, telling the viewer exactly where to look.**

Highlighting one bar is the simplest way to make a chart say one thing. The full chart appears in neutral tones, holds briefly, and then everything except the subject dims while that one bar brightens, maybe grows a little, and gets its value label.

Use it whenever a chart has a hero: your product against competitors, this year against past years, the outlier. It also works on lines, dots and map regions.

How to do it well:

- Build the chart first in one neutral color; the change of color is the moment.
- Dim the others to around 25 to 35% opacity, not zero, so the context stays.
- Add one emphasis only: color, a small lift, or a label. Stacking all three plus a glow is too much.
- Time the highlight on a beat or a spoken word.

Common mistakes: starting with a rainbow chart so the highlight has nothing to contrast against, highlighting several bars at once, and moving the bar so far that the comparison is distorted.

_Good for: comparisons, product vs competitors, explainers_

### Axis and grid reveal
<sub>slug `axis-and-grid-reveal` · aka chart axis animation, gridlines draw in, chart build, axis unfold</sub>

**The chart frame builds before the data: axes extend from the origin, gridlines draw across in a quick stagger, and tick labels fade in.**

An axis reveal sets the stage for the data. The baseline and vertical axis grow out from their shared corner, faint gridlines unfold across the plot one after another, and tick labels fade in. Only then does the data arrive.

It matters most in explainers, where the viewer needs to know what is being measured before the line or bars appear. In fast promo edits it can be compressed into a quarter of a second.

Keep it subtle:

- Axes are the strongest lines; gridlines sit at low opacity, around 10 to 20%.
- Stagger gridlines from the baseline upward so the build has direction.
- Label units once, clearly, rather than on every tick.
- Leave a short gap before the data starts, so the frame is read as context.

Common mistakes: animating the frame as loudly as the data, rescaling the axis after the data is in place, and decorative tick marks that do not match the real scale. A chart frame that bounces undermines trust in the numbers.

_Good for: explainers, chart intros, reports_

### Stacked area grow
<sub>slug `stacked-area-grow` · aka animated area chart, stacked area chart animation, layered area reveal, streamgraph grow</sub>

**Layered areas rise from the baseline one band at a time, each stacking on the last, so the viewer sees both the total and its parts.**

A stacked area grows each band up from the baseline in turn, or sweeps the whole stack in from left to right. The top edge shows the total; the bands show how it is split and how that split shifts over time.

It works for composition over time: revenue by product, energy mix by source, traffic by channel. Three to five bands is the readable range.

Good choices:

- Put the steadiest band at the bottom so the others have a stable floor.
- Grow bands bottom to top with a short stagger, each rising from the top of the one below it.
- Use related colors with clear value steps, and label bands directly at the right edge instead of in a legend.
- After the build, isolate one band by dimming the rest if there is a point to make.

Common mistakes: animating band heights from zero independently so they overlap, using too many similar colors, and sweeping so fast that the shape change over time is missed. Ease the sweep out so the latest period gets attention.

_Good for: composition over time, reports, explainers_

### Annotation callout
<sub>slug `annotation-callout` · aka chart callout, data label pop, leader line annotation, pointer label</sub>

**A leader line draws out from a data point and a short label pops in at its end, pointing the viewer to the one detail that matters.**

An annotation callout attaches meaning to a spot on a chart. A small ring pulses on the point, a thin leader line draws out to clear space, and a label with a number or a few words springs in at its end.

Use it for peaks, drops, records, and anything the voiceover names. One callout per moment keeps it clear; if you need several, bring them in one at a time and remove the previous one.

Good practice:

- Draw the leader line from the data point outward, so the eye travels from data to text.
- Keep label text short: a value and two to four words.
- Spring the label in with a small overshoot, then hold still while it is read.
- Place the label where it never covers the data it describes.

Common mistakes: callouts that appear before the data point exists, long sentences in tiny type, and labels that drift with the camera. Give each callout at least a second of hold time per short line of text.

_Good for: key moments, explainers, voiceover sync_

### Sankey flow
<sub>slug `sankey-flow` · aka animated sankey diagram, flow diagram animation, alluvial flow, money flow chart</sub>

**Bands of varying width flow from sources to destinations, drawing left to right so the viewer sees where every share of a total goes.**

A Sankey flow shows a total splitting and merging as it moves through stages. Nodes appear as bars on the left, then curved bands draw toward the next column, their widths matching the amounts. The animation turns a dense diagram into a sequence the viewer can follow.

It works for budgets, user funnels, energy use and supply chains, anywhere the question is where does it go.

Making it readable:

- Reveal one stage at a time: nodes, then the bands leaving them, then the next nodes.
- Grow bands along their length (a clip or mask moving left to right), not by fading.
- Color bands by their source so a stream stays identifiable after it splits.
- After the build, light up one path end to end and dim the rest.

Common mistakes: showing all stages at once, too many thin bands that turn into spaghetti, and labels placed on the bands where they collide. Group small flows into an "Other" band and label nodes outside the flow.

_Good for: budgets, funnels, explainers_

### Before and after data split
<sub>slug `before-after-split` · aka before after comparison, comparison slider, split screen comparison, then vs now chart</sub>

**Two states of the same chart or metric share the frame, split by a divider that slides across to reveal the change from before to after.**

A before and after split puts two versions side by side, or stacked under a moving divider, so the difference is impossible to miss. The divider travels across the frame, revealing the after state behind it, often with the key numbers updating as it passes.

Use it for results: load time before and after, costs before and after, a map in 2000 against 2025. It is strongest when the layout is identical and only the data changes.

What helps:

- Keep axes, scale and framing identical on both sides; otherwise the comparison lies.
- Label each side plainly ("Before" and "After", or the two dates) and keep labels fixed.
- Move the divider with a slow in-out ease, pause in the middle, then finish.
- Finish with the delta as a single number: "-62%" or "3x faster".

Common mistakes: different scales on each side, a divider that moves so fast the before state never registers, and decorative wipes that hide the data. The change should be visible in a still frame.

_Good for: results, case studies, comparisons_

## generative

### Particle assemble
<sub>slug `particle-assemble` · aka particles forming a logo, particle text effect, particle convergence, dust to logo, particle disintegration</sub>

**Thousands of scattered particles fly in and settle into a logo, word or image, or break apart from it and drift away.**

A cloud of points starts loose across the frame, then each point travels to its own target pixel sampled from a logo, word or photo. The shape appears to condense out of dust. Played backwards, the same setup becomes a disintegration.

It reads well because the viewer sees chaos turn into meaning, so it works for logo reveals, title cards and the payoff of a section. It is weaker as background decoration.

- Sample targets from the shape's filled pixels on a grid, then shuffle the order with a seeded random so arrivals do not sweep in reading order.
- Give each particle a slightly different start time and duration. All of them landing on the same frame looks mechanical.
- Ease the final 20 percent hard so the shape locks into crisp edges, then cross to the real vector logo once the dots are settled.

**Common mistakes:** too few particles (the shape never reads), particles still jittering after they land, and using `Math.random()` per frame so every render differs. Compute every position from the frame number and a seed.

_Good for: logo reveals, title cards, openers_

### Flow field
<sub>slug `flow-field` · aka vector field animation, perlin flow field, curl noise particles, flow lines, noise field trails</sub>

**Particles drift along an invisible current defined by noise, leaving soft streaks that look like wind, smoke or iron filings.**

A flow field assigns a direction to every point in the frame, usually from 2D or 3D noise. Particles read that direction each step and move along it, so thousands of points follow coherent, swirling lanes instead of random paths. Draw their recent positions as thin lines and the field becomes visible as streams.

It works as a living background behind type, as a texture for abstract openers, and as a metaphor for data, traffic or ideas moving.

- Use curl noise or rotate gradient noise 90 degrees so particles circulate instead of piling into sinks.
- Keep the noise scale large: two or three big swirls across the frame read better than dozens of small eddies.
- Animate the field itself slowly through a third noise dimension so the currents evolve.

**Common mistakes:** simulating step by step in a way that breaks when the renderer jumps to frame 400, trails that fill the screen to a gray mush, and contrast high enough to fight the text on top. Precompute paths deterministically or integrate from frame zero with a fixed step.

_Good for: backgrounds, abstract openers, ambient loops_

### Noise displacement
<sub>slug `noise-displacement` · aka perlin noise displacement, simplex noise wobble, displacement map animation, organic distortion, noise warp</sub>

**Coherent noise pushes vertices or pixels around over time, so a flat shape, grid or surface ripples and breathes like something alive.**

Displacement offsets each vertex or pixel by a value sampled from smooth noise. Move through the noise over time and the surface undulates: a plane becomes rolling terrain, a sphere becomes a blob, a line becomes a hand-drawn wobble, a photo warps like heat haze.

It is the base ingredient of most organic looks in code-made video. Use it to make rigid geometry feel soft, to give a still frame life during a long hold, or to transition between states by ramping the amount up and back down.

- Layer two octaves: one large slow wave for the overall shape and one small faster one for surface detail at about a quarter of the strength.
- Animate the amplitude, not just the time offset. A ramp from 0 to full and back is a ready-made transition.
- Keep motion speed low. Noise that changes fast reads as jitter, not as life.

**Common mistakes:** displacing text you want people to read, using white noise instead of gradient noise, and a seed that changes between renders.

_Good for: organic surfaces, terrain, transitions, holds_

### Instanced grid
<sub>slug `instanced-grid` · aka dot grid animation, grid ripple, cube grid wave, instancing, field of dots, tile grid animation</sub>

**A large grid of identical dots, tiles or cubes where every cell reacts to one shared field, producing ripples, waves and shapes that sweep across.**

One shape repeated hundreds or thousands of times in rows and columns, with each copy's scale, height, color or rotation driven by a single function of its position and time. A distance-from-center sine gives a ripple, a moving point gives a wake, a sampled image turns the grid into a low-resolution picture.

The grid reads as one organism, which makes it good for tech and data themes, for transitions where a pixel image resolves out of the field, and for loops.

- Drive everything from one field function, for example `sin(distance * k - t * speed)`, and map it to two properties at once, such as scale and brightness.
- Add a small per-cell delay from distance so motion visibly travels instead of happening everywhere at once.
- Use real instancing (WebGL, Three.js `InstancedMesh`) above a few thousand cells; separate DOM nodes will crawl.

**Common mistakes:** cells so small the pattern turns to moire after video compression, perfectly uniform motion with no falloff, and a grid that never resolves into anything meaningful.

_Good for: tech themes, loops, pixel reveals, transitions_

### L-system growth
<sub>slug `l-system-growth` · aka procedural tree growth, branching growth animation, recursive branches, fractal tree, growing vines, space colonization</sub>

**Lines branch and split from a single seed point into a tree, root network or vein pattern that grows across the frame over time.**

Growth systems start from one point and repeatedly split into branches according to rules: an L-system rewrites a string of turtle commands, recursion splits each branch into two shorter ones at an angle, and space colonization grows toward scattered attractor points. Animated, the structure creeps outward generation by generation.

It reads as growth, connection and spreading, so it fits stories about networks, ecosystems, teams, roots of an idea or a product reaching more people.

- Generate the full structure once with a seed, store each segment with its depth, then reveal segments by depth over time. Rendering stays a pure function of the frame.
- Taper stroke width by depth and slightly vary angles with the seed so it looks grown, not drawn with a ruler.
- Let children start before parents finish, overlapping by about half a segment, so growth flows instead of stepping.

**Common mistakes:** perfectly symmetric trees that look like clip art, too many generations so the tips become noise, and growth at a constant speed with no slowdown at the tips.

_Good for: networks, growth stories, organic reveals_

### Flocking boids
<sub>slug `flocking-boids` · aka boids, flocking simulation, swarm animation, school of fish animation, murmuration</sub>

**Many small agents steer by three simple rules, separation, alignment and cohesion, so they move together like a flock of birds or a school of fish.**

Each agent looks at its neighbors and adjusts its heading to avoid crowding, match their direction and stay near the group. No one leads, yet the whole swarm turns, splits and rejoins like a living thing.

It reads as collective behavior: communities, crowds, markets, many users acting together. A target force lets the flock gather into a shape or chase a point, which turns ambient motion into storytelling.

- Tune separation radius first. It sets the density of the flock more than any other value.
- Cap speed and turn rate so agents bank smoothly instead of snapping.
- Point each agent along its velocity. Orientation is what sells the effect, even with simple triangles.
- Simulate from frame zero with a fixed timestep and seeded start positions, or bake the paths to a buffer, so any frame renders the same.

**Common mistakes:** too few agents to look like a group, all agents at the same speed, a flock that stays clumped in the middle of the frame forever, and simulation tied to real time so the render differs from the preview.

_Good for: community themes, ambient life, shape formation_

### Voronoi cells
<sub>slug `voronoi-cells` · aka voronoi diagram animation, cellular pattern, delaunay triangulation, cracked glass pattern, worley noise</sub>

**The frame splits into organic cells around moving seed points, with borders that shift and redraw as the points drift, like foam, cracked mud or stained glass.**

A Voronoi diagram divides space so each region contains every pixel closest to one seed point. Animate the points and the borders slide, cells grow and shrink, and neighbors trade edges. The look sits between biology and architecture: skin cells, giraffe patches, dried earth, stained glass.

It works for themes of territory, partitioning and many parts making a whole, and as a shattered-glass transition when cells fly apart.

- Move seeds slowly with seeded noise. Fast seeds make borders flicker.
- Use Lloyd relaxation once at setup for even cell sizes, or leave it off for a rougher, more natural look.
- Fill cells from a short palette and keep borders thin and consistent. The pattern does the work.
- For a shatter, give each cell its own spin and drift outward from the impact point with a short stagger by distance.

**Common mistakes:** hundreds of tiny cells that turn to noise on a phone, rainbow fills, and recomputing the diagram with a library that returns cells in different order each frame, which makes colors jump.

_Good for: backgrounds, shatter transitions, biology themes_

### Reaction-diffusion
<sub>slug `reaction-diffusion` · aka turing patterns, gray-scott, coral pattern, organic maze pattern, zebra stripe generator</sub>

**Two simulated chemicals spread and react to grow labyrinths, spots and coral-like stripes that slowly fill the frame from a seed.**

Reaction-diffusion simulates two substances that diffuse at different rates and convert each other. Depending on two rates (feed and kill), the result settles into spots, stripes, mazes or splitting cells. The growth front creeps outward and fills shapes in a way that feels biological rather than drawn.

Use it when something should feel alive or grown: a logo filling with coral texture, a background that evolves over a whole film, a transition where pattern spreads to cover the frame.

- Seed inside a mask, such as a logo or word, and confine growth to it for a strong reveal.
- Run thousands of simulation steps per second of video. Render several steps per frame on the GPU.
- Map the concentration through a two-color ramp with a sharp threshold. Smooth gradients look muddy.

**Common mistakes:** parameters that die out to blank or explode to noise, running in real time so renders vary, and starting from random noise everywhere instead of a deliberate seed. Simulate once with a fixed step count per frame and cache frames if the renderer seeks.

_Good for: organic textures, logo fills, evolving backgrounds_

### Metaballs
<sub>slug `metaballs` · aka gooey blobs, lava lamp effect, blob merge animation, isosurface blobs, sticky circles</sub>

**Soft round blobs drift and, when close, stretch and fuse into one gooey surface, then neck and split apart again like a lava lamp.**

Each blob contributes a falloff field. Summing the fields and drawing everything above a threshold gives a surface where nearby blobs merge with smooth necks instead of overlapping as hard circles. Pull them apart and the neck thins and snaps.

It reads as liquid, playful and cohesive, good for merging ideas, joining teams, loading states and transitions where one shape splits into many or many pool into one.

- In 2D, the cheapest version is blur plus a contrast threshold (an SVG `feColorMatrix` alpha clamp or a shader step). In 3D, raymarch a smooth-minimum distance field.
- Keep blob sizes varied, roughly 1x to 2.5x between smallest and largest.
- Time merges so the neck forms over 8 to 12 frames. Faster and it pops, slower and it looks stuck.

**Common mistakes:** blurry edges because the threshold is too soft, blobs that never touch so the effect never shows, and running the blur on large full-frame layers that slow renders to a crawl.

_Good for: merge moments, playful brands, loaders, transitions_

### Ordered dither
<sub>slug `ordered-dither` · aka dithering effect, bayer dither, 1-bit animation, pixel dither, dithered gradient, retro dither</sub>

**Images, gradients or 3D renders reduced to a small set of colors through a fixed threshold pattern, giving a crisp 1-bit, retro-print look.**

Ordered dithering compares each pixel against a small repeating threshold matrix, usually a 4x4 or 8x8 Bayer pattern, and outputs one of two (or a few) colors. Gradients become cross-hatched textures and 3D shading becomes a lattice of dots. Because the matrix is fixed, the pattern stays put while the image under it moves, which looks intentional rather than noisy.

It suits tech, retro computing and editorial looks, and it makes generic 3D or gradients feel designed.

- Quantize at a coarse pixel size (3 to 6 screen pixels per dither cell) and upscale with nearest-neighbor so it survives video compression.
- Pick two colors with strong contrast from the brand palette, not just black and white.
- Keep the matrix fixed in screen space. Re-randomizing per frame turns it into static.

**Common mistakes:** dither cells so fine that the encoder smears them into gray, applying it over small text, and using error diffusion (Floyd-Steinberg) on moving footage, which crawls and shimmers from frame to frame.

_Good for: retro looks, tech brands, stylized 3D_

### Attractor trails
<sub>slug `attractor-trails` · aka strange attractor, lorenz attractor animation, chaos trails, clifford attractor, particle trails</sub>

**Points follow the equations of a strange attractor, tracing glowing ribbons that loop around invisible centers without ever repeating.**

A strange attractor is a small set of equations, such as Lorenz, Aizawa, Thomas or Clifford, whose solutions orbit forever without settling or repeating. Integrate thousands of points through it and draw their recent history, and you get dense, woven ribbon forms that slowly rotate in 3D.

It reads as complexity with order inside, so it suits science, AI, finance and anything about systems or chaos. It also makes a striking slow backdrop for a single line of type.

- Integrate with a small fixed step from seeded starting points, and precompute positions so any frame can be rendered directly.
- Color by speed or by the age of the trail segment. A gradient along the trail shows direction.
- Rotate the camera slowly around the form. Most attractors only make sense in three dimensions.

**Common mistakes:** a single trail that looks like a scribble, step sizes so large the shape breaks down, and additive glow cranked up until the core is a white blob with no structure.

_Good for: science themes, abstract backdrops, AI and data_

### Infinite fractal zoom
<sub>slug `infinite-fractal-zoom` · aka fractal zoom, mandelbrot zoom, endless zoom loop, droste effect, recursive zoom</sub>

**The camera dives into a self-similar shape forever: every level reveals the same pattern again, so the zoom loops seamlessly.**

A self-similar structure, either a true fractal like the Mandelbrot set or a designed recursion where a shape contains a smaller copy of itself, lets the camera zoom without end. When the zoom reaches the next copy at exactly the scale of the start, the loop point is invisible.

It reads as depth, infinity and detail inside detail, good for loops, intros and ideas like scale, recursion or a product that contains whole worlds.

- Zoom on a log scale: scale = `base ^ t`, not a linear ramp. Linear zoom looks like it accelerates forever.
- For a designed recursion, place the child copy at a fixed ratio (for example 1/8) and offset, then loop when scale reaches 8x.
- For true fractals, use double precision or perturbation once zoom passes about 10^6, or the image dissolves into blocks.

**Common mistakes:** a zoom target that drifts off the detail so the screen fills with flat color, a visible jump at the loop point, and too much rotation stacked on the zoom.

_Good for: loops, intros, scale stories_

## sound

### Beat-synced cuts
<sub>slug `beat-synced-cuts` · aka cutting on the beat, cut to the beat, beat matching edit, music sync edit</sub>

**Scene changes land exactly on the music's downbeats, so the edit feels played by the track instead of laid over it.**

Every scene change happens on a measured beat of the song, usually a downbeat. The viewer never sees the sync; they feel that the film and the music are one thing.

It works best for launch films, reels and anything with a clear groove. Big changes (new scene, the reveal, the logo) go on bar 1 of a phrase; smaller changes can sit on beat 3 or on an off-beat for swing.

How to make it hold up:

- Measure the track. Tempo plus first downbeat gives every beat time; guessing drifts by half a second within a minute.
- Cut on the frame closest to the beat. At 30 fps a frame is 33 ms, so rounding is fine; drifting is not.
- Vary the length. Cutting on every single beat for 20 seconds turns into a metronome. Mix 1-, 2- and 4-beat shots.

Common mistakes: syncing to a tempo read off the track's title instead of the audio, starting the music on a pickup note so everything sits a beat late, and fast cuts over text that needs two beats to read.

_Good for: launch films, showreels, music videos_

### BPM grid timing
<sub>slug `bpm-grid-timing` · aka beat grid, tempo grid, bpm timing, musical timing for animation</sub>

**All motion durations are written in beats rather than seconds, so every move starts and ends on the song's tempo grid.**

Instead of timing an animation in arbitrary milliseconds, you derive every duration from the tempo. At 120 BPM a beat is 500 ms, half a beat 250 ms, a bar 2 s. A card that slides in over one beat and holds for three looks like it belongs to the song even when nothing is cutting.

It is the backbone of any beat-driven piece and also works for silent films: pick a tempo, build the grid, and the rhythm stays consistent across scenes.

How it reads well:

- Start times snap to the grid; durations are whole or half beats.
- Easing still matters. A move that lasts one beat should finish settling on the next beat, not halfway.
- Leave small secondary motions off the grid so the piece breathes.

Common mistakes: snapping everything (it starts to feel mechanical), using a tempo that does not divide cleanly into your frame rate without accounting for rounding, and forgetting that the grid starts at the first downbeat, not at 0 s of the audio file.

_Good for: music-led motion, silent loops, UI promos_

### Kick pulse
<sub>slug `kick-pulse` · aka kick drum bounce, bass pulse, beat bounce scale, pulse on the beat</sub>

**An element punches up in scale on every kick drum and eases back before the next one, like it is being pushed by the bass.**

A logo, a shape or a whole layer jumps a few percent in size on each kick hit, then relaxes. The attack is instant and the release is slower, which is what makes it read as a hit rather than a wobble.

Use it on drops, chorus sections and end cards, where the music is at full energy. It gives an otherwise static frame a heartbeat.

What makes it work:

- Fast attack, slow release. 1 to 2 frames up, 6 to 10 frames down.
- Small amounts. 3 to 8 percent scale is plenty on a large element. More reads as a glitch.
- Drive it from detected kicks, not from every beat. Many tracks skip kicks in fills and breakdowns, and the pulse should skip with them.

Common mistakes: pulsing text people need to read, scaling from the wrong anchor so the element appears to slide, and running the pulse through quiet sections where there is no kick to justify it. Pair with a brightness bump of a few percent for extra weight.

_Good for: drops, logo end cards, music videos_

### Waveform visualizer
<sub>slug `waveform-visualizer` · aka audio waveform animation, oscilloscope animation, audiogram, sound wave line</sub>

**A line traces the actual shape of the audio, scrolling or redrawing each frame so the sound becomes visible.**

The waveform visualizer draws the audio signal as a line or a row of mirrored bars. It reads as "this is the sound" more literally than any other visual, which is why it shows up in podcast clips, audiograms and music cards.

There are two main styles:

- **Oscilloscope**: a short window of samples around the current time, redrawn each frame. Lively and jittery.
- **Overview**: the whole clip drawn as an amplitude envelope, with a playhead or fill showing progress. Calm and readable.

When it works: anything where the audio is the product, a voice clip, a song preview, a sound-design reel. It is a weak choice as decoration on a film that is about something else.

Common mistakes: using a random sine wave instead of the real audio (viewers notice it ignores the voice), drawing raw samples without smoothing so it becomes noise at video resolution, and letting the line clip off the top on loud peaks. Normalize to the clip's peak and leave headroom.

_Good for: podcast clips, audiograms, music cards_

### Frequency bars
<sub>slug `frequency-bars` · aka audio spectrum bars, equalizer animation, spectrum analyzer, FFT visualizer</sub>

**A row of bars rises and falls with the music's frequency content, bass on one side and treble on the other.**

Frequency bars split the audio into bands and give each band a bar whose height follows its loudness. It is the classic equalizer look, and it reads instantly as music.

It works on music cards, beat-driven reels and anything where you want the track to feel present on screen. It can also be bent into rings, radial bursts or the outline of a logo.

To make it read as real:

- Use a log frequency scale. A linear FFT puts almost all the action in the first few bars.
- Fast rise, slower fall. Bars that jump up in 1 frame and fall over 6 to 10 feel musical; symmetric motion feels like noise.
- Fewer, wider bars read better on video than 256 hairlines. 24 to 64 is a good range.

Common mistakes: fake random bars (they never match a kick, and people notice), no smoothing so bars flicker every frame, and letting the bass bars sit at maximum all the time because the low end was not normalized separately.

_Good for: music cards, reels, logo rings_

### Lyric sync
<sub>slug `lyric-sync` · aka synced lyrics animation, word-by-word lyrics, karaoke text animation, lyric video timing</sub>

**Each word of the lyrics appears or highlights exactly when it is sung, timed to the vocal rather than to a guess.**

Lyric sync puts the words on screen in step with the singer, word by word or syllable by syllable. Done well, the viewer reads along without effort and the type feels like it is singing.

It is the core of lyric videos and works for spoken word and voiceover captions too.

How to get it right:

- Time from the vocal. Separate the vocal stem, run forced alignment or transcription with word timestamps, then correct by hand where the singer stretches a word.
- Show the line early, highlight the word on time. Readers need the whole line about 300 ms before the first word.
- Give long notes a visible sustain, such as a fill that runs across the word while it is held.

Common mistakes: timing lines off the beat grid instead of the voice (singers are rarely exactly on the beat), revealing words late so the text chases the vocal, and cramming effects through the letters so they stop being readable. Glow and trails belong behind the type.

_Good for: lyric videos, spoken word, captions_

### Sound-reactive particles
<sub>slug `sound-reactive-particles` · aka audio reactive particles, music reactive visuals, beat reactive particles, audio-driven particle system</sub>

**A particle field breathes with the music: bass pushes it outward, highs add sparkle, and the drop throws it apart.**

Here the music drives the parameters of a particle system. Instead of keyframing, you map audio features to forces: low-end energy to expansion, mids to speed or turbulence, high frequencies to brightness or spawn rate, and onsets to bursts.

It is the natural look for music visualizers, VJ-style loops and drop moments in a reel.

What separates good from noisy:

- Map a few features clearly. Three mappings the viewer can feel beat ten they cannot.
- Smooth the inputs. Raw audio features jitter every frame; a short envelope makes the field move like a body.
- Scale reactions by importance: a light nudge on every beat, a strong burst only on the drop or the biggest hits.

Common mistakes: everything reacting at full strength all the time so the frame turns to static, random seeds that change between renders, and reacting to the overall loudness only, which flattens kick, snare and vocal into one blur.

_Good for: music visualizers, drops, VJ loops_

### Hit frames on transients
<sub>slug `transient-hit-frames` · aka sound on contact frame, impact sync, SFX sync, hit sync</sub>

**Every visible contact, landing or click shares its exact frame with the peak of its sound, so picture and audio feel like one event.**

A hit frame is the moment of contact: the ball touches the floor, the card lands, the cursor clicks. A transient is the sharp start of a sound. When the loudest sample of the sound sits on the contact frame, the viewer believes the sound came from the picture.

This matters most for sound effects on UI demos, physics pieces and anything with impacts.

How to place them:

- Measure each sound file's peak offset once (the time from file start to its loudest sample) and schedule it at `contact time − peak offset`.
- One sound per meaningful event. A group of five cards gets one sound, or a sound on the first and last.
- If you cannot be exact, be late, not early. Audio a frame early reads as wrong much sooner than audio a frame late.

Common mistakes: aligning the file start rather than its peak, so every sound lags by its attack time; triggering sounds on animation start instead of contact; and stacking so many effects that none of them read.

_Good for: UI demos, physics animations, product films_

### Silence before the drop
<sub>slug `silence-hold` · aka silence hold, dead air before drop, quiet before the drop, breath before the hit</sub>

**Sound cuts out and the picture freezes or empties for a beat or two, so the next hit lands twice as hard.**

A deliberate silence is the most powerful sound in a film. The music drops out, the picture holds still or goes nearly empty, and the viewer leans in. Whatever comes next, the drop or the product name, gets their full attention.

Use it once or twice in a piece: before a drop, before a reveal, or after the final hit as a full stop.

How to make it work:

- Match picture to sound. If audio stops but everything keeps moving, the silence feels like a glitch. Slow or freeze motion with it.
- Keep it short. One or two beats (0.5 to 1 s at 120 BPM) is tension; four seconds is a mistake unless it is the concept.
- Put one thing on screen. A single word, one dot, a cursor hovering.

Common mistakes: fading the music out slowly instead of cutting it (the tension leaks away), leaving room tone or reverb tails that blur the gap, and using the trick so often that it stops surprising.

_Good for: drops, product name reveals, endings_

### Riser build
<sub>slug `riser-build` · aka build up to the drop, tension build, riser sync, pre-drop build</sub>

**Over the bars leading into a drop, motion speeds up, the camera pushes in and the frame tightens until the drop releases it.**

A riser is the rising sweep or snare roll producers use to build into a drop. The visual version matches it: over the last 4 or 8 bars before the drop, everything accelerates toward one point.

Typical tools: a slow camera push that speeds up, cuts that halve in length (every 2 beats, then every beat, then every half beat), a light or color that intensifies, and a shape that grows to fill the frame exactly on the drop.

When it works: launch films and reels built on a track with a clear drop. It is the single best way to make the main reveal feel earned.

Common mistakes:

- A linear build. Tension needs an accelerating curve; ease-in, not linear.
- Overshooting the drop. If the build peaks before the drop frame, the drop lands flat. The maximum happens on the drop frame, then releases.
- No release. The frame after the drop should open up, calmer or wider, so the contrast reads.

_Good for: launch films, reveals, reels_

### Sidechain pump
<sub>slug `sidechain-pump` · aka sidechain motion, ducking motion, pumping effect, sidechain compression visual</sub>

**Background layers dip in brightness or scale on every kick and swell back between them, mirroring the pumping sound of dance music.**

In dance music, sidechain compression makes the pads and bass duck on every kick and swell back in, creating that breathing pump. The visual version does the same thing to the picture: on each kick, background layers dip a little, and they recover before the next one.

It differs from a kick pulse. A pulse pushes the hero element up on the hit; the pump pulls the surroundings down. Used together, the subject seems to punch through the frame.

Best for house, techno and EDM-driven pieces, club visuals and drops.

What makes it convincing:

- The dip is instant and the recovery follows a curve that fills most of the beat, so the frame breathes once per kick.
- Apply it to the background, ambient light or secondary layers, never to text.
- Match depth to the track. A heavily pumped mix can take a 30% brightness dip; a gentle one wants 10%.

Common mistakes: recovering too fast so it looks like a flicker, and pumping during sections without a steady four-on-the-floor kick.

_Good for: EDM drops, club visuals, music loops_

### Stinger sync
<sub>slug `stinger-sync` · aka logo sting, sonic logo animation, audio logo sync, end sting</sub>

**A short, distinct sound plays with a logo lockup so the final frame and the sound resolve together as one signature.**

A stinger is a short sound, usually under two seconds, that ends a film or marks a brand moment. The visual lockup and the sound are built as one gesture: the logo arrives on the sting's main hit, and the motion settles as its tail decays.

It works on end cards, channel intros, bumpers and transitions between segments of a series. Reused across videos, it becomes recognizable on its own.

How to build it:

- Design the animation around the sound's envelope. The fastest moment of motion lands on the hit; the slow settle covers the ring-out.
- Keep both short. 1 to 2 seconds total, with a clear final frame held after the sound ends.
- Leave silence after it. A beat of quiet makes the sting read as an ending.

Common mistakes: a sting that peaks while the logo is still moving in, so the hit feels detached; a long tail with nothing on screen; and changing the sting every video so it never becomes a signature.

_Good for: end cards, bumpers, series intros_

## texture

### Film grain
<sub>slug `film-grain` · aka grain overlay, noise overlay, film texture, grain effect</sub>

**A fine layer of monochrome noise, regenerated every frame, that makes flat vector or UI frames feel shot rather than exported.**

Film grain is a thin layer of random luminance noise laid over the frame and refreshed on every frame. It makes clean vector work read as a physical image, and it covers the banding that 8-bit encoders put into large soft gradients.

It works best on flat color fields, dark scenes and long gradients, and on films that want a warm, slightly analog feel. It is wrong for UI documentation where every pixel of the product should be sharp.

- Keep it small: about **1.5 to 4 percent** luminance, monochrome, not colored speckle.
- Regenerate it each frame (or every second frame for a slower, filmic pulse). A frozen grain pattern looks like a dirty screen.
- Seed the generator from the frame number so renders are identical every time.
- Put it above the world and below the text, or above everything at lower strength.

Common mistakes: grain so heavy it eats small type, grain that only covers one layer so its edge shows, and grain that disappears after encoding because it was too fine for the bitrate. Check the final MP4, not the preview.

_Good for: brand films, dark scenes, gradient backgrounds, retro looks_

### Chromatic aberration
<sub>slug `chromatic-aberration` · aka RGB split, color fringing, channel split, chroma fringe</sub>

**Red and blue channels drift a pixel or two apart toward the frame edges, giving a lens-like color fringe on high-contrast shapes.**

Chromatic aberration imitates a cheap or wide lens: the red, green and blue channels land in slightly different places, so hard edges pick up a thin warm fringe on one side and a cool fringe on the other. Done lightly, it makes a computer-made frame feel like it passed through glass.

It works on high-contrast edges, hand-drawn or retro looks, and as a brief accent on an impact frame. Real lenses fringe more at the edges than in the center, so the offset should grow with distance from the frame center.

- Keep the resting offset at **1 to 2 px** at 1080p, near zero in the center.
- Shift channels outward from center (radial), not all in one direction.
- Clamp at the frame edge so a colored border does not appear.
- Spike it briefly (3 to 6 frames) on a hit, then settle back.

Common mistakes: a constant 6 px split over everything, which reads as a broken monitor, and fringing on small body text, which makes it unreadable. If the viewer notices the effect before the content, it is too strong.

_Good for: retro looks, impact frames, hand-drawn styles, music videos_

### Halftone
<sub>slug `halftone` · aka halftone dots, dot screen, comic dots, print dots</sub>

**Tone is drawn as a grid of dots whose size follows brightness, giving a printed, comic-book or newspaper finish that can animate.**

Halftone turns a continuous image into a grid of dots: dark areas get big dots, light areas get small ones. In motion it does two jobs. It is a finish that makes photos and gradients look printed, and it is a graphic element in its own right, a field of dots that can grow, flip color or sweep across the frame as a transition.

It suits editorial, comic, manga and poster styles, and explainer graphics that want a print feel without image assets.

- Pick a cell size you can see on a phone: around **8 to 16 px** at 1080p.
- Rotate the grid (15 or 45 degrees) for a classic print look.
- Animate dot radius from a value (brightness, a gradient, a moving falloff) rather than moving the grid itself.
- Keep text out of the halftone or on a solid plate above it.

Common mistakes: cells so small they turn into moire or mush after compression, a grid that slides with the camera and flickers, and halftone applied to everything so nothing stands out.

_Good for: editorial, comic and manga, posters, transitions_

### Glow and bloom
<sub>slug `glow-and-bloom` · aka bloom effect, soft glow, outer glow, neon glow, halation</sub>

**Bright parts of the frame bleed a soft halo of light into their surroundings, so the lead element looks lit rather than drawn.**

Bloom takes the brightest pixels in a frame, blurs them, and adds them back on top, so light spills past edges the way it does in a camera. A glow is the same idea on one element: a blurred copy behind it. Used on one thing, it tells the viewer where the light is and where to look.

It works on dark backgrounds, neon and screen-light looks, emissive 3D materials, and a hero card that needs to separate from its background.

- One light source per scene, on the lead only.
- Threshold the bloom so only the brightest 5 to 10 percent of pixels contribute.
- Keep glow opacity low (**15 to 35 percent**) and the radius wide and soft.
- Fade the glow in after the element lands, over 300 to 500 ms.

Common mistakes: glow on every icon and label, which looks like a default effect, and bloom on white text that blurs the letterforms. Bright things on dark backgrounds already look bigger, so a strong glow makes them look swollen.

_Good for: dark scenes, hero cards, 3D renders, neon looks_

### Paper texture
<sub>slug `paper-texture` · aka paper grain, paper background, papercraft look, paper tooth</sub>

**A visible paper surface with fibers and tooth sits under the artwork, and ink or color sits in it, so the film reads as made by hand.**

Paper texture puts a physical surface under the animation: a warm off-white with faint fibers, tooth and uneven tone. Strokes and fills then pick up that surface, getting lighter where the paper is raised. The result reads as drawn, printed or cut by hand, even when everything is generated in code.

It suits hand-drawn, crayon, pencil, collage and storybook styles, and explainers that want warmth instead of a software look.

- Generate the texture from low-frequency noise for tone plus high-frequency noise for tooth, or use one scanned sheet.
- Multiply the artwork onto the paper so the texture shows through the color.
- Keep the paper still. If the camera moves, the paper moves with the scene, not in screen space.
- Add a very slight per-frame jitter (boil) to line work only if the style is frame-by-frame.

Common mistakes: a tiled texture with a visible repeat, paper that is too dark so contrast drops, and crisp vector UI pasted on top, which breaks the illusion.

_Good for: hand-drawn styles, explainers, storybook films, collage_

### CRT scanlines
<sub>slug `crt-scanlines` · aka scanlines, CRT effect, retro monitor, old TV effect, VHS look</sub>

**Thin dark horizontal lines, a slight screen curve and a soft phosphor glow make the frame look like it is playing on an old tube monitor.**

The CRT look recreates an old tube screen: dark horizontal scanlines, a faint bulge toward the corners, a vignette, a little glow around bright pixels and sometimes a slow brightness roll. It sets a time period instantly and gives retro-futuristic films a strong identity.

Use it for retro or archival sequences, terminal and hacker aesthetics, and footage that is meant to be shown on a screen inside the scene. It can be the whole film's finish or only the content of one TV in the frame.

- Scanline period of **3 to 4 px** at 1080p, darkening 15 to 30 percent.
- Add a slow rolling band (a brighter stripe moving down every 4 to 8 seconds) rather than constant flicker.
- Barrel distortion should be small, a few percent at the corners.
- Pair with a soft glow and a 1 px channel offset.

Common mistakes: scanlines too fine for the output size, which turn into moire after scaling, fast flicker that can hurt viewers, and a CRT finish on the end card where the logo must be clean.

_Good for: retro looks, archival footage, terminal aesthetics, launch films_

### Mesh gradient
<sub>slug `mesh-gradient` · aka animated gradient, gradient mesh, fluid gradient, aurora gradient</sub>

**Several soft color points drift slowly under a background, blending into a smooth, shifting field of color that never quite repeats.**

A mesh gradient blends color from several control points instead of a single line, so the background looks like soft, flowing light. Animated, the points drift on slow paths and the colors pool and separate. It gives a scene depth and movement without adding objects.

It works as a background behind product shots, hero type and glass UI, and as a brand color field on title cards. It depends on the palette: three to five colors from the brand, close in value, read as calm. Saturated opposites read as noise.

- Use 3 to 5 points, each moving on a slow loop (**8 to 20 seconds** per cycle).
- Interpolate in OKLab or OKLCH so blends do not go gray.
- Add 1 to 3 percent grain on top to stop banding in the encode.
- Keep motion slow enough that the eye stays on the foreground.

Common mistakes: the generic purple-blue gradient orb, which reads as template design, motion fast enough to compete with the content, and a perfectly smooth gradient that bands into stripes once compressed.

_Good for: backgrounds, title cards, glass UI, brand films_

### Risograph print
<sub>slug `risograph-print` · aka riso effect, duotone, print misregistration, two-color print, spot color print</sub>

**Two or three flat spot-color inks overlap with grainy fills and a slight misregistration, like a small-run risograph poster.**

The risograph look comes from cheap stencil printing: a few flat spot inks, visible grain inside fills, overlaps that create a third color, and layers that do not quite line up. It reads as indie, editorial and human, and it is a strong way to give a whole film one coherent finish.

It suits studio intros, posters that move, event promos and explainers with a zine feel. Duotone, mapping an image to two inks, is the simplest version.

- Limit the palette to **2 or 3 inks** plus paper. Overlaps multiply.
- Offset one ink layer by **2 to 4 px**, and change the offset only on hits, not every frame.
- Fill shapes with stipple or grain rather than flat color.
- Keep small text in one ink so it stays readable.

Common mistakes: misregistration that jitters on every frame, which looks like a rendering bug, too many colors so the print logic is lost, and photos dropped in at full color next to riso graphics.

_Good for: studio intros, posters, editorial, music promos_

### Light sweep
<sub>slug `light-sweep` · aka sheen, shine effect, glint, specular sweep, logo shine</sub>

**A narrow band of light slides across a logo, card or button once, as if it caught a reflection, then the surface settles back.**

A light sweep is a soft, angled highlight that travels across a surface once. It suggests the object is glossy and physical, and it marks a moment: the logo is done, the card is ready, the product has arrived.

It works as a lockup move on end cards, on metallic or glass surfaces, and on a hero button or badge after it lands. It is a full stop, so it belongs at the end of a phrase.

- Run it **once per film**, or once per hero object, over **600 to 1000 ms** on the film's main ease.
- Angle the band 20 to 30 degrees from vertical; make it 10 to 20 percent of the object's width.
- Clip it to the object's shape and use an additive or screen blend at low opacity.
- Start it after the object has fully settled.

Common mistakes: repeating the sweep on a loop, which turns it into a loading shimmer, a band so bright it washes out the logo, and a sweep over a matte, flat design where no light could reflect.

_Good for: logo lockups, end cards, glass and metal, badges_

### Motion blur
<sub>slug `motion-blur` · aka subframe blur, shutter blur, directional blur, temporal blur</sub>

**Fast-moving elements smear along their path within each frame, the way a camera shutter records them, so quick moves look smooth instead of strobing.**

A real camera keeps its shutter open for part of each frame, so anything moving quickly smears along its path. Rendered frames are instants, so fast motion in code looks choppy and strobes. Motion blur adds the smear back, and it is often the single biggest difference between a cheap and a finished-looking render.

Use it on fast moves: whips, pushes, flying cards, spinning shapes, quick slides. Elements at rest should be perfectly sharp.

- **Subframe accumulation** is the most faithful: render several moments inside each frame and average them. Four subframes cover moderate speed; very fast moves need eight or more.
- A 180-degree shutter (samples spread over half the frame) is a natural default.
- Cheaper option: blur each element along its direction of travel, scaled by speed, zero when settled.
- Never average across a cut.

Common mistakes: visible ghost copies from too few subframes, blur on text that has stopped, and blur that points in a different direction from the motion.

_Good for: fast moves, product launches, 3D fly-throughs, beat-synced edits_

### Ink bleed
<sub>slug `ink-bleed` · aka ink spread, watercolor bleed, ink wash, sumi-e reveal, ink reveal</sub>

**Ink or paint spreads from a point into the paper with ragged, feathered edges, revealing an image or shape the way wet media soaks in.**

Ink bleed imitates wet media soaking into paper. A mark starts as a drop and spreads outward with an uneven, fibrous edge, darker where the ink pools and lighter at the fringe. It can be a texture on strokes or a reveal: the next image appears inside a growing ink stain.

It suits ink painting and watercolor styles, hand-made explainers, title reveals over paper and quiet, contemplative films.

- Grow the mask from a seed point with noise on its edge so the boundary is ragged, not circular.
- Spread fast at first and slow down (ease out over **800 to 1500 ms**), like real absorption.
- Darken the edge slightly where pigment collects.
- Let the paper texture show through the ink.

Common mistakes: a perfectly round expanding circle with a blur on it, which reads as a vector mask, spreading at constant speed, and ink that bleeds over clean UI or small type. Wet media looks best when it stays on paper.

_Good for: ink painting styles, title reveals, hand-drawn explainers, watercolor_

### Grainy gradient
<sub>slug `grainy-gradient` · aka noise gradient, dithered gradient, gradient with grain, grain gradient</sub>

**A soft color gradient carries visible noise so it looks tactile and printed, and so it survives video compression without banding.**

A grainy gradient is a smooth color ramp with noise mixed into it. The noise does two things. It gives the gradient a tactile, almost sprayed surface instead of a plastic one, and it breaks up the flat steps that 8-bit video turns large gradients into.

It works for backgrounds, glow shapes behind type, sky-like fields and any large area of soft color, especially in dark films where banding is worst.

- Add noise **before** quantizing to 8 bits, at about 1 to 3 percent for invisible dithering or 5 to 10 percent for a visible grainy style.
- Use monochrome noise so hue stays stable.
- Animate the noise per frame for a living surface, or keep it fixed if the gradient itself moves.
- Check the gradient in the final encode at the target bitrate.

Common mistakes: adding grain only to the preview and losing it in export, noise so strong it competes with the content, and high-contrast gradients where no amount of noise hides the steps.

_Good for: backgrounds, dark films, brand color fields, posters_

## timing

### Squash and stretch
<sub>slug `squash-and-stretch` · aka squash & stretch, squash and stretch animation, bouncing ball animation, elastic deformation</sub>

**An object flattens on impact and lengthens in fast travel while keeping its volume, so it reads as soft, alive and pulled by gravity.**

Squash and stretch is the oldest trick for making a shape feel like it has mass. A ball lengthens along its direction of travel when it moves fast, flattens against the floor on contact, then springs back to round. The eye reads the deformation as weight and softness long before it reads the geometry.

The rule that makes it work is **volume preservation**: if the shape grows 30 percent on one axis, it shrinks on the other so the area stays about the same. `scaleX = 1 / scaleY` is a good starting point.

It works best on:

- mascots, dots, balls and blobs
- buttons and chips that get pressed or land
- playful brands where a little rubber is welcome

Common mistakes:

- scaling from the center instead of the contact point, so the ball floats above the floor while it squashes
- stretching on the screen axis instead of along the velocity
- deforming text, logos or product UI that must stay legible
- holding the squash too long; two to four frames on contact is plenty

_Good for: characters, mascots, playful brands, bouncing objects_

### Anticipation
<sub>slug `anticipation` · aka wind-up, anticipation animation, pre-move, crouch before jump</sub>

**A small move in the opposite direction before the main action, like a crouch before a jump, so the viewer knows something is about to happen.**

Anticipation is the small opposite move that comes before the real one. A character crouches before it jumps, a card dips 6 px before it flies up, a logo shrinks a hair before it pops. It tells the viewer where to look and makes the main action feel powered instead of teleported.

The size of the wind-up sets the energy. A barely visible dip reads as precise and product-like; a deep, slow crouch reads as cartoon. The wind-up is usually slower than the action it sets up: the crouch eases in, the release snaps.

Use it for:

- jumps, launches and throws
- elements that leave the frame fast
- big reveals you want the audience ready for

Common mistakes:

- wind-ups on every element, which makes the whole film feel hesitant
- a wind-up as big as the action, which reads as a stutter
- a fast exit with no wind-up at all, which can look like a dropped frame
- adding anticipation to text the viewer is still reading

_Good for: characters, launches, hero reveals, fast exits_

### Overshoot and settle
<sub>slug `overshoot-and-settle` · aka overshoot animation, ease out back, back easing, bounce settle</sub>

**An element travels slightly past its resting place and eases back, giving arrivals a sense of momentum instead of a dead stop.**

An object with momentum does not stop exactly where it is going. Overshoot lets it pass the target by a few percent and come back, so the arrival has a little life. In code this is either an `easeOutBack` curve or an underdamped spring.

How much is the whole decision. A rough budget by tone:

- premium or editorial: none
- confident product: 0 to 3 percent
- friendly: 4 to 8 percent
- playful or kids: 8 to 17 percent

Overshoot is punctuation. Put it on the hero, or on the last item of a group so it marks the moment the group is complete. Scale overshoot reads more strongly than position overshoot, so use about half as much on scale.

Common mistakes:

- overshoot on everything, which turns a product film into a toy
- springing opacity, which clips above 1 and makes the fade look cut off
- scaling up from 0, which passes through tiny unreadable sizes; start at 0.85 or higher
- wobble that is still visible while the viewer tries to read

_Good for: UI arrivals, logo pops, playful brands, emphasis_

### Follow-through and overlapping action
<sub>slug `follow-through` · aka overlapping action, drag, follow through animation, trailing motion</sub>

**Loose parts of an object start moving after the body and keep going after it stops, so a move reads as one physical thing instead of a rigid block.**

When a body stops, the loose parts attached to it keep going for a moment: hair, a tail, a cape, a shadow, a label hanging under a card. When the body starts, those parts start late. That offset is follow-through and overlapping action, and it is what separates a rigid move from a physical one.

In code it is cheap. Run the attached part on the same curve as the body with a delay of 2 to 6 frames, or on a softer spring so it trails and catches up. Each step further from the body gets a little more lag.

Good places for it:

- UI cards with labels, badges or shadows
- characters with limbs, ears or antennas
- tab indicators whose back edge catches up with the front edge

Common mistakes:

- lag so long that the parts look disconnected
- every part on the same delay, which reads as a second block arriving late
- trailing parts that wobble far more than the body, which looks like jelly
- splitting up text lines that need to be read together

_Good for: characters, UI cards, tab indicators, shadows and labels_

### Spring animation
<sub>slug `spring-animation` · aka spring physics, spring easing, damped spring, physics-based animation</sub>

**Motion driven by a damped spring instead of a fixed curve, tuned with stiffness, damping and mass, so arrivals feel physical and consistent.**

A spring moves a value toward its target the way a weight on a spring would. Instead of choosing a duration and a curve, you choose **stiffness** (how hard it pulls), **damping** (how quickly it calms down) and **mass** (how heavy it feels). One set of numbers then handles arrivals, presses and interruptions with the same physics.

The number that predicts the feel is the damping ratio, `damping / (2 × √(stiffness × mass))`. Near 1 the value lands firmly with no wobble. Around 0.6 it overshoots once and settles. Below 0.4 it rings like a cartoon.

Springs suit anything that should feel physical. Use a cubic-bezier instead when a move must finish on an exact frame, like a wipe that lands on a beat.

Common mistakes:

- mixing several spring personalities in one scene, so objects seem to come from different worlds
- restarting a spring from zero velocity when its target changes, which leaves a visible kink
- forgetting that a spring has no fixed end; compute its settle time before placing it on a cue

_Good for: product UI, morphing shapes, interruptible motion, physical arrivals_

### Staggered timing
<sub>slug `staggered-timing` · aka stagger animation, cascade animation, offset animation, sequential reveal</sub>

**A group of items runs the same animation with small start offsets, so the group arrives as one directional ripple instead of all at once.**

Stagger takes one animation and starts it at slightly different times for each item in a group. Cards, list rows, words or logos cascade in, and the group reads as a single gesture with a direction.

Typical offsets:

- words in a headline: 60 to 120 ms
- cards and tiles: 80 to 160 ms
- many small items, like a logo wall: 40 to 80 ms

Keep the whole cascade under about 0.8 s. Past that, shrink the offset or reveal in chunks. Order follows meaning: reading order for text, importance for features, center-out for radial layouts.

Common mistakes:

- offsets below two frames, which read as simultaneous anyway
- a perfectly even ladder across a dozen items, which looks generated; group them in phrases like 2 + 3 + 2
- varying the easing per item; keep the curve and duration identical and vary only the start time
- exits that stagger as slowly as entrances; use half the offset, or exit all at once

_Good for: lists and grids, feature rows, headlines, logo walls_

### Slow in and slow out
<sub>slug `slow-in-slow-out` · aka ease in out, ease-in-out, easing curve, acceleration and deceleration</sub>

**A move starts gently, gathers speed in the middle and decelerates into its stop. The default for anything traveling between two on-screen points.**

Real objects do not jump to full speed or stop dead. Slow in and slow out spaces the frames tightly at the start and end of a move and widely in the middle, so the object accelerates, travels, then decelerates. In code that is an ease-in-out curve: `cubic-bezier(0.83, 0, 0.17, 1)` for a strong quint shape, or a sine in-out for something gentler.

Use it when something moves between two places that are both on screen:

- camera pushes, pans and pulls
- a card rearranging into a new layout
- wipes and panels that cross the frame

The steepness of the curve is the character. A gentle sine feels calm and expensive; a steep quint feels decisive.

Common mistakes:

- `linear` on anything except constant-speed motion such as tickers and rotation loops
- ease-in-out on entrances, which makes them arrive sluggishly; entrances should only decelerate
- a steep curve on a slow two-second camera move, which makes the middle feel rushed
- the same duration for short and long moves; longer travel needs more time

_Good for: camera moves, layout changes, wipes, repositioning_

### Ease-out entrance
<sub>slug `ease-out-entrance` · aka ease out, decelerate, expo out, enter soft, leave fast</sub>

**Elements arrive fast and decelerate into place, then leave by accelerating away, so entrances feel confident and exits get out of the way.**

The single most useful easing rule: things that **arrive** decelerate, things that **leave** accelerate. An entrance on an exponential ease-out covers most of its distance in the first third of its duration, then glides into place. The viewer sees motion immediately and gets a calm landing to read.

A good default is `cubic-bezier(0.16, 1, 0.3, 1)`. Exits use the mirror, an ease-in like `cubic-bezier(0.7, 0, 0.84, 0)`, take 60 to 75 percent of the entrance time and travel less.

It reads well for:

- headlines, cards and panels entering
- anything that needs a readable resting state soon after it appears

Common mistakes:

- ease-in entrances, which make the element feel late and then slam into place
- ease-out exits, which make leaving elements linger and compete with what comes next
- exits as long as entrances, which slows the whole film down
- animating an exit at all when the scene is about to cut; let the cut do it

_Good for: text entrances, cards and panels, product films, exits_

### Arcs
<sub>slug `arc-motion` · aka motion arcs, arc animation, curved motion path, parabolic path</sub>

**Moving objects follow curved paths rather than straight lines, the way thrown balls, swinging limbs and real hands on a mouse do.**

Almost nothing in the physical world travels in a straight line. A thrown object follows a parabola, a limb swings around a joint, a hand moving a mouse traces a soft curve. Motion on arcs reads as natural; motion on straight lines between keyframes reads as computed.

In code, an arc usually comes from animating x and y on different curves. Run x on a gentle ease and y on an ease-out going up and an ease-in coming down, and the path bends into a parabola. For a cursor, put one bezier control point off the straight line by 10 to 20 percent of the distance.

Where it matters most:

- jumps, throws and landings
- cursors traveling between buttons
- logos or dots that fly to a new position

Common mistakes:

- interpolating x and y together on one curve, which always gives a straight line
- arcs that bend against gravity for no reason
- arcs that bend to a different side on every move, which looks random
- huge arcs on UI elements, which turns a precise move into a cartoon

_Good for: cursors, jumps and throws, flying elements, characters_

### Moving hold
<sub>slug `moving-hold` · aka breathing hold, living hold, micro drift, slow push on hold</sub>

**During a pause the frame keeps a trace of motion, like a 2 percent push-in or a slow drift, so a held moment never looks frozen.**

A hold is where the viewer actually reads. But a frame where nothing moves at all looks like the video stalled. A moving hold keeps a tiny amount of motion running while everything important stays put: a 1 to 3 percent push-in, a slow background drift, a gentle scale breath on a logo.

The motion has to be slow enough not to compete. Run it at a steady speed across the whole hold, and keep it on the camera or the background, not on the text being read.

It works for:

- the hold right after a big reveal
- end lockups and calls to action
- stats or quotes that need several seconds on screen

Common mistakes:

- drift fast enough that the eye follows it instead of reading
- easing the drift in and out inside the hold, which makes the frame pulse
- holding before the big moment instead of after it; the longest hold belongs right after the peak
- cutting a hold below the read floor: one to three words need at least 0.8 s fully settled

_Good for: end lockups, quotes and stats, after a reveal, calls to action_

### Secondary action
<sub>slug `secondary-action` · aka secondary animation, supporting action, reaction animation, environment reaction</sub>

**A smaller supporting motion that happens with the main one, like a blink during a hop or neighbors nudging aside when a card lands.**

Secondary action is a small extra motion that supports the main one without competing with it. A character hops and its eyes glance at a light; a card lands and its neighbors nudge 4 to 8 px aside; a button is pressed and a ring spreads from it. The scene feels connected because things respond to each other.

Two rules keep it honest: the secondary motion is **smaller** than the main action, and it comes **later**, usually as the main action lands. If it is as big or as early, the viewer no longer knows which move matters.

It works for:

- landings and clicks, where the world can react
- mascots and characters, through blinks, glances and breathing
- dashboards, where a changing number can tint its label

Common mistakes:

- secondary motion that starts before the main action and steals the focus
- reactions on everything in the frame
- reactions on a different spring or curve family from the rest of the film

_Good for: characters, clicks and landings, dashboards, mascots_

### Animating on twos
<sub>slug `animating-on-twos` · aka on twos, stepped animation, choppy frame rate, stop motion look, 12 fps animation</sub>

**Each pose is held for two or more frames, giving smooth code-driven motion the stepped, hand-made cadence of cel animation or stop motion.**

Code animation is perfectly smooth by default, which can make it feel synthetic. Animating on twos holds each pose for two frames, so a 24 fps film shows 12 new poses per second. On threes or fours it gets choppier and more handmade. Paper, pencil, crayon and pixel styles look far more convincing with this stepped cadence.

Nothing needs redrawing. Compute the animation as usual, then quantize time before sampling it: `t = floor(frame / 2) * 2 / fps`. Line boil, where hand-drawn strokes jitter slightly on each new pose, is the same trick applied to a noise seed.

It works for:

- hand-drawn, paper and collage looks
- pixel art and sprite-style loops
- character moments inside an otherwise smooth film, for contrast

Common mistakes:

- stepping the camera as well, which turns a smooth pan into a stutter
- stepping text that should stay perfectly stable
- mixing stepped and smooth layers without a clear rule, so it reads as dropped frames

_Good for: hand-drawn looks, pixel art, stop motion, characters_

## transitions

### Match cut
<sub>slug `match-cut` · aka graphic match, shape match cut, match on action</sub>

**A hard cut between two shots that share a shape, color or position, so the eye carries straight across and the change feels intended.**

A match cut is a plain cut with one thing held constant across it: a circle becomes a button, a horizon becomes a divider line, a word in the same spot becomes another word. The viewer's eye is already parked on that shape, so the new shot arrives without a search.

It works best when the two shots are different things that rhyme, and when the cut lands on a beat or mid-action. It costs zero screen time, which makes it the strongest option when a film is short on seconds.

Common mistakes:

- **Alignment drift.** A few pixels of offset in position or size reads as a mistake. Compare the frame before and after the cut side by side.
- Matching shapes that are too small to register. The shared element should be the dominant shape in both frames.
- Cutting between two still frames. Keep something moving through the cut so it reads as one gesture.
- Using it every scene. Three or four good matches per film are enough.

_Good for: launch films, short ads, beat-synced edits_

### Whip pan transition
<sub>slug `whip-pan-transition` · aka whip transition, swish pan, smear transition, whip tilt</sub>

**The outgoing shot snaps sideways into a directional blur and the next shot decelerates in from the same direction, hiding the cut in the smear.**

A whip pan fakes a camera flicking so fast that the picture smears. The cut sits inside the blurriest frames, so the viewer never sees it. It reads as energy and momentum, a jump to the next idea without a pause.

Use it between sections that belong to the same world, on a beat, ideally with a short whoosh whose peak lands on the cut frame. A vertical version (whip tilt) works well for scrolling into a new page or panel.

Common mistakes:

- **Mismatched direction.** If the outgoing shot leaves to the left, the incoming one must arrive moving left too, or the motion reverses and jolts.
- Blur on every frame. Apply directional blur only during the fastest part of the move; the start and the settle should be sharp.
- Symmetric timing. The exit should accelerate hard and the entry should spend longer decelerating.
- Whipping every two seconds. It loses its punch fast; save it for jumps in energy.

_Good for: high-energy edits, hype teasers, music-driven cuts_

### Wipe transition
<sub>slug `wipe-transition` · aka mask wipe, linear wipe, edge wipe, scan line wipe</sub>

**A moving edge sweeps across the frame, revealing the next shot behind it, often with a thin accent-colored line leading the reveal.**

A wipe replaces one shot with another along a moving edge: a straight line, a diagonal, a clock hand, or a brand shape. It openly says "new section" without the softness of a fade, which suits chapter breaks, list items and before/after comparisons.

It looks designed rather than default when the edge has character. A thin accent-colored bar or line that runs a few frames ahead of the reveal edge gives the eye something to follow and hides any aliasing on the mask.

Common mistakes:

- **Linear speed.** A constant-speed wipe looks like a 1990s slideshow. Use an in-out curve unless you want a deliberately mechanical look.
- Wiping against the film's direction of travel. If time moves left to right, keep wipes moving the same way every time.
- Soft, feathered edges at large sizes. They read as a smudge; keep the edge crisp or use a clear leading line.
- Mixing three wipe shapes in one film.

_Good for: chapter breaks, explainers, before/after reveals_

### Iris transition
<sub>slug `iris-transition` · aka iris wipe, iris in, iris out, aperture transition, circle wipe</sub>

**A circle or aperture closes down on a point of the frame and opens again onto the next shot, centred on the same spot.**

An iris shrinks the visible picture to a point, then opens it onto something new. Because the closing point is chosen, it doubles as a pointer: the last thing you see is the button, face or product you want remembered, and the next shot opens from the same place.

A plain circle reads playful and cartoon-like. A bladed camera aperture reads mechanical and premium, and suits photo, camera and hardware products. Both work well on a strong beat, closing just before it and snapping open on it.

Common mistakes:

- **Closing on nothing.** Center the iris on the subject, not on the frame center by default.
- Leaving it fully closed too long. Two to four frames of black is plenty; more feels like a stall.
- Opening too small. The final radius must reach past the farthest frame corner, or corners stay masked for a frame.
- Using a soft feathered circle, which looks like a vignette rather than a transition.

_Good for: playful edits, camera and photo products, focus on a detail_

### Morph transition
<sub>slug `morph-transition` · aka magic move, shared element transition, morph cut, smart animate</sub>

**One element persists across two scenes and glides from its old size, position and color into its new one while the rest of the scene changes around it.**

A morph transition carries one shared element from scene A into scene B: a card becomes a page, a pill becomes a toolbar, a word becomes a logo. Nothing is replaced; the viewer watches one thing change, so continuity is built into the edit.

It is the backbone of continuous-take product films and app demos, where every scene should grow out of the previous one. Interpolate position, size, corner radius and color together on one curve, and let the destination scene's supporting elements arrive after the traveller is most of the way there.

Common mistakes:

- **Guessed coordinates.** Measure the element's box in both scenes; an off landing creates a visible pop on the last frame.
- Animating font size, which shimmers. Scale the element and swap to the real text on the landing frame.
- Morphing two things that have no relationship. Use a match cut or push instead.
- Everything arriving at once with the traveller.

_Good for: product demos, app launch films, continuous takes_

### Color flood transition
<sub>slug `color-flood-transition` · aka flood fill transition, shape expand transition, circle grow transition, shape mask transition</sub>

**A shape grows out of an element in the frame until its color covers the screen, then becomes the next scene's background or shrinks into its next element.**

A color flood turns a small element, usually a button, dot or card, into the whole frame. It reads as "this thing opens up into the next idea", which is why it pairs naturally with a click or a beat drop. The flood can hold as the next scene's background, or contract into a different element and hand the story on.

Use the element's own shape (circle, pill, rounded rectangle) so the growth feels like the object expanding, not a generic wipe. A copy of the button's label can ride on top of the flood and land as the next title.

Common mistakes:

- **Stopping at the frame edge.** The shape must grow past the farthest corner, or corners stay uncovered for a frame.
- Too slow. Much past a third of a second reads as a fade rather than a burst.
- Stacking bugs: an outgoing layer floating above the flood. Set layer order explicitly.
- Full-frame accent floods every scene, which overloads the palette.

_Good for: click-to-reveal, beat drops, continuous takes_

### Zoom-through transition
<sub>slug `zoom-through-transition` · aka zoom transition, push-through, zoom into detail transition, infinite zoom cut</sub>

**The camera pushes into a detail with accelerating scale until it fills the frame, then the next scene settles in from inside it.**

A zoom-through dives into one detail of the current shot (a tile, a pixel, a word, a dot) until the detail becomes the whole screen, and the next scene starts from there. It says "look closer" and reads like going one level deeper into a product or story.

The key is an exponential scale ramp: scale doubling at a steady rate feels like constant speed, while a linear scale ramp feels like it stalls and then lurches. Hand off at the moment the detail fills the frame, with the incoming scene starting slightly oversized and easing down to rest.

Common mistakes:

- **Linear scale interpolation.** Interpolate in log space.
- Zooming into tiny or blank points, which produces a few frames of meaningless blur.
- Zooming in and immediately back out. Pick a direction and keep it.
- Rasterized content. Scaling bitmap UI 20x shows pixels; render vector or high-res sources at the deep end.

_Good for: app walkthroughs, hierarchical stories, drilling into detail_

### Push transition
<sub>slug `push-transition` · aka slide transition, push slide, carousel transition, page push</sub>

**The outgoing shot slides off one edge while the incoming shot slides on behind it, both moving together like pages on a strip.**

In a push, both shots move as one strip: the old one leaves as the new one arrives, with no gap. It reads as "next, in the same space", like swiping pages or moving along a timeline, so it suits sequences such as feature lists, stats and onboarding steps.

A small scale-down on the outgoing shot adds depth, and a little directional blur during the fastest middle of the move adds speed without smearing the readable frames.

Common mistakes:

- **Inconsistent direction.** Pick one direction of travel for the whole film; new content usually enters from the right.
- Ease-out only. A push needs an in-out curve, or the start jerks.
- Eating the read time. The text on both sides needs its own hold outside the transition duration.
- Generic slide-left on every scene. If every cut is a push, it becomes wallpaper. Mix with hard cuts.

_Good for: feature sequences, stat runs, UI onboarding_

### Cross-dissolve
<sub>slug `cross-dissolve` · aka crossfade, dissolve, blur dissolve, fade transition, dip to black</sub>

**Two shots overlap in opacity so one fades through the other, signaling passing time or a change of mood rather than a jump.**

A cross-dissolve blends the outgoing and incoming shots over a short overlap. It is the softest transition and means "time passes" or "the feeling shifts". It is also the most overused, which is why many motion directors ban it from product films entirely.

It works when the two shots are calm, related in tone, and the film wants a breath. A blur-dissolve, where both shots pick up a few pixels of blur at the midpoint, hides the double-exposure look. A dip to the background color is a cleaner cousin for chapter breaks.

Common mistakes:

- **The muddy midpoint.** Two busy frames at 50% each look like a mistake. Dissolve between simple compositions.
- Linear opacity on dark-to-light changes, which brightens unevenly. Ease the curve.
- Using it to avoid planning a real transition. If an element could carry over, morph it instead.
- Adding scale, blur and flash on top. Pick one.

_Good for: mood shifts, time passing, calm endings_

### Glitch cut
<sub>slug `glitch-cut` · aka glitch transition, datamosh cut, RGB split cut, digital distortion transition</sub>

**One or two frames of digital breakup, like channel split, slice offsets or pixel smear, sit exactly on a cut so the change feels like signal interference.**

A glitch cut puts a very short burst of digital damage on the cut point: red and blue channels split apart, horizontal slices offset, blocks smear. It reads as interference, tech, or a hard jump in tone. The effect belongs to the cut, not to the shot, so it should be gone almost before the viewer can name it.

It suits tech launches, music videos and edgy brand bumpers, especially paired with a click or a crunchy sound hit on the same frame.

Common mistakes:

- **Too long.** Past three or four frames it becomes an effect layer instead of a cut.
- Random glitches with no cut behind them. Tie every glitch to a real edit point.
- Breaking readable text. Readable lines should get clean frames before and after the glitch.
- Using a random seed per render. Seed the slice offsets so the result is identical every render.
- Flashing too often; check frequency against photosensitivity limits.

_Good for: tech launches, music videos, brand bumpers_

### Light leak transition
<sub>slug `light-leak-transition` · aka light leak, film burn transition, lens flare transition, flash transition</sub>

**A warm wash of overexposed color blooms across the frame, peaks over the cut point, and fades to reveal the next shot, like light hitting film.**

A light leak borrows from film cameras where stray light fogged the frame. A soft gradient of warm color (orange, red, pale yellow) drifts in from an edge, brightens to cover the cut, and fades away. It reads nostalgic, warm and organic, a gentle way to bridge two shots without a hard edge.

It fits travel, lifestyle, music and analog-themed pieces, and works best over footage or photos rather than flat UI.

Common mistakes:

- **Pure white flash.** A full-frame jump to white is a flash, not a leak. Keep the peak tinted and below full brightness, and blend with screen or add.
- Static gradients. A leak should drift and change shape a little while it passes.
- Using it on crisp product UI, where it looks like a filter slapped on top.
- Every cut getting one. One or two per film keeps them special.

_Good for: lifestyle edits, music videos, analog looks_

### J-cut and L-cut
<sub>slug `j-cut-and-l-cut` · aka J cut, L cut, split edit, audio-led cut, sound bridge</sub>

**The sound of the next scene starts before its picture (J-cut), or the current scene's sound continues after the picture changes (L-cut).**

A split edit offsets the audio cut from the picture cut. In a **J-cut**, you hear the next scene first: a voice, a click, the first note of the drop, and the picture follows. In an **L-cut**, the current sound carries over into the next picture. Either way the ear bridges the cut, so the visual change feels motivated instead of abrupt.

In code-made videos this matters most for voiceover and sound design: start the next line of narration or the incoming whoosh a few frames before the scene changes, and the edit stops feeling like slides.

Common mistakes:

- **Offsets that are too long.** A second of mismatched sound feels like a sync error. A few to a dozen frames is usually enough.
- Splitting every cut. Keep some hard, synchronous cuts for impact.
- Letting the carried-over sound clash with the new scene's music. Duck it.
- Splitting visual-sound hits that must land together, like a click on a button.

_Good for: voiceover explainers, story-driven ads, podcast clips_

## type

### Staggered letter reveal
<sub>slug `staggered-letter-reveal` · aka letter by letter animation, per-character stagger, character cascade, split text animation</sub>

**A word appears one character at a time, each letter rising and fading in a few frames after the one before it, so the word ripples into place.**

Each character is its own layer. They all run the same short entrance (a rise, a fade, sometimes a small scale), but each one starts a fixed delay after its neighbour. The eye reads it as a wave travelling through the word rather than twelve separate events.

It works best on **one short word or a name**: a brand reveal, a title card, the hero word of a scene. Past about 20 characters the wave takes too long and the viewer waits for the end before they can read it.

- Keep the per-letter move small. A 20 to 40 px rise is enough; big travel turns into noise.
- Use a total spread, not just a delay. Decide that the whole word lands in 400 to 600 ms and divide by the letter count.
- Lay out the full word first, then animate letters in their final slots. Never let kerning or centering shift while letters arrive.
- Do not mix directions. If letters come up from below, every letter comes up from below.

The common mistake is easing each letter linearly. Give every letter a strong ease-out so each one decelerates into place.

_Good for: brand names, title cards, hero words_

### Word by word reveal
<sub>slug `word-by-word-reveal` · aka word stagger, kinetic sentence, one word at a time text, spoken word captions</sub>

**A sentence builds one word at a time, each word rising out of a light blur into its final slot, paced to the voice or the beat.**

The line is laid out in full but invisible. Words then switch on one after another, each with a quick rise and fade, sometimes out of a soft blur. Because the reader gets one word per beat, the sentence feels spoken even without audio.

Use it for **headlines, punchlines, voiceover captions and manifesto lines**. It is the default for sentences, where a per-letter stagger would be too slow and too busy.

- Space words 60 to 120 ms apart for a brisk read; match exact word timestamps when there is a voice.
- Reserve every word's position first. A line that re-centres as it grows looks broken.
- Give the key word something extra: a later arrival, the accent colour, or a slightly longer hold before the next word.
- Hold the finished line long enough to read twice before it leaves.

The usual mistakes are wrapping a long sentence onto four lines (split it into cards instead) and timing words evenly when the voice does not speak evenly. Short words like "a" and "the" can arrive together with the word after them.

_Good for: captions, headlines, manifestos_

### Typewriter text
<sub>slug `typewriter-text` · aka typing animation, type on effect, typewriter effect, text typing with cursor</sub>

**Text types itself out character by character behind a caret, with an uneven human rhythm, like someone entering a prompt or a search query.**

Characters appear one at a time at the end of the line, led by a caret. Nothing moves or fades; a character is either there or not. That plainness is the point: the viewer reads it as input, as something being typed right now.

It fits **prompts, search bars, chat messages, code and terminal scenes**. It is wrong for anything the viewer must read instantly, because the message only exists once typing finishes.

- Type at 20 to 40 characters per second, and break the rhythm: short pauses after spaces and punctuation, an occasional two-character burst.
- Derive visible characters from time (`floor(progress * length)`), so scrubbing and rendering are deterministic.
- Left-align the text so the start never moves as the line grows.
- The caret stays solid while typing and blinks only while idle, at about 530 ms per phase.

Mistakes: perfectly even spacing (reads robotic), fading each character in (reads as a reveal, not typing), and typing a long paragraph the viewer gives up on. Pair it with soft key clicks if there is sound.

_Good for: prompts, search bars, code scenes_

### Text scramble decode
<sub>slug `text-scramble-decode` · aka scramble text effect, decode text animation, hacker text, glyph shuffle</sub>

**Each letter flickers through random glyphs before locking onto the right character, left to right, so the word appears to decode itself.**

Every character slot cycles through random symbols for a short while, then settles on its real letter. Slots resolve in order, usually left to right, so a readable word spreads across a field of noise. It reads as computation: data resolving, a password cracking, a signal coming through.

Use it for **tech brands, data products, labels and short titles**. Keep it to one line. On a paragraph it is unreadable and tiring.

- Use a monospace font, or fix each slot's width, so shuffling glyphs never make the line jitter sideways.
- Pick the noise set on purpose: uppercase plus a few symbols looks cleaner than the full ASCII range.
- Change glyphs every 2 frames at 30 fps, not every frame. Every-frame flicker turns to grey mush.
- Seed the randomness so every render produces the same frames.

The common mistake is resolving every letter at once at the end. The left-to-right lock is what makes it readable. A second mistake is leaving resolved letters still flickering.

_Good for: tech brands, data labels, short titles_

### Line mask text reveal
<sub>slug `line-mask-text-reveal` · aka masked text reveal, text rising from a line, clip reveal text, line lift</sub>

**Each line of text slides up from behind an invisible edge, as if rising out of a slot in the page, then stops dead on its baseline.**

Each line sits inside a clipping box the height of the line. The text starts fully below the box and slides up into view, so it seems to emerge from a hard edge rather than fade in. It looks precise and editorial, and it hides the fact that anything moved.

It suits **headlines, credits, editorial layouts and calm product films**. It is the cleanest way to bring in two or three lines without any blur or opacity.

- Make the mask about 1.15 times the line height with extra room at the bottom, or descenders get clipped.
- Travel the full line height. A half-height rise shows the cut-off top of the letters at the start.
- Use a strong ease-out, around 500 to 700 ms per line, and offset lines by 80 to 120 ms.
- Exit the same way: lines lift out through the top of the mask.

Mistakes: adding a fade on top (it muddies the hard edge), a loose mask that reveals the text before it crosses the line, and different line heights on one card so lines arrive at uneven speeds.

_Good for: headlines, credits, editorial_

### Variable font weight animation
<sub>slug `variable-font-weight-animation` · aka font weight animation, variable font motion, weight axis animation, thin to bold text</sub>

**A word swells from hairline thin to heavy black (or back) by animating a variable font's weight axis, so the letters themselves change shape.**

Instead of moving the text, you change its anatomy. A variable font exposes axes such as weight (`wght`) and width (`wdth`), and animating them makes strokes thicken or letters widen in place. A word that grows from 100 to 900 weight feels like it is gaining force.

It works for **emphasis on one word, playful identities, beat hits and breathing loops**. It is subtle and typographic, so it suits brands that would never use a bounce.

- Only use fonts that ship the axis. Faking it with stroke width or scale looks wrong immediately.
- Weight changes widen the word. Anchor it left or right, or animate width in the opposite direction to hold the footprint.
- Ease it like a physical push: fast into the heavy weight, slow back out.
- For a wave, offset the weight per letter by 30 to 50 ms.

The common mistake is letting the line reflow as the weight grows, shoving every word after it. Lay the line out at its heaviest state, or isolate the animated word in its own box with a fixed width.

_Good for: word emphasis, brand identity, beat hits_

### Text on a path
<sub>slug `text-on-a-path` · aka text along a path, circular text animation, rotating text ring, curved text animation</sub>

**A line of text runs along a curve, circle or wave and slides along it, so the words travel the shape like a train on a track.**

The text is set on a path instead of a straight baseline: a circle, an arc, a wave, the outline of a product. Animating the start offset along the path makes the words crawl around the shape. A ring of text slowly turning around a logo or a badge is the classic case.

Use it for **badges, stickers, end cards, loops and decorative frames** around a hero object. It is supporting type, not the main message: curved text is slower to read.

- Keep the phrase short and repeat it with a separator (a dot or a star) so a closed ring has no gap.
- Move slowly. One full turn every 8 to 12 seconds reads; faster becomes a blur.
- On tight curves, increase tracking a little so letters on the inside do not collide.
- For a seamless loop, make the total offset over the loop exactly one path length.

Mistakes: putting the key message on a curve, using a path with sharp corners (letters fold and overlap), and letting the text run upside down at the bottom of a circle where it matters.

_Good for: badges, loops, end cards_

### Rotating word swap
<sub>slug `rotating-word-swap` · aka word rotator, rolling text swap, changing word in headline, word carousel</sub>

**One word inside a fixed headline rolls vertically to the next option and the next, while the rest of the sentence stays perfectly still.**

A headline like "Made for designers" keeps its frame, and only the last word changes: designers, founders, teams. The outgoing word slides up and out of a mask while the new one slides up from below. The still part of the line anchors the eye, so the swap reads as a list without showing a list.

It is made for **audience lists, feature lists, use cases and time or status changes**.

- Each swap takes 350 to 500 ms; hold each word at least long enough to read it twice, around 700 ms or more.
- Mask the swap slot so words never overlap the static text.
- When the words differ in width, either left-align the slot or animate the slot width alongside the roll so the sentence does not jump.
- Keep the direction constant. Up and out, up and in, every time.

Mistakes: swapping faster than anyone can read, letting the whole line re-centre on every word, and cycling more than five or six words. Land on the final word with a slightly longer roll and a firm stop.

_Good for: audience lists, feature lists, headlines_

### Split-flap text
<sub>slug `split-flap-text` · aka split flap display, solari board animation, flip board text, departure board effect</sub>

**Letters flip like an old airport departure board, each tile rattling through the alphabet before it lands on the right character.**

Each character sits on a tile split horizontally in the middle. To change, the top half falls forward and reveals the next character, over and over, until the tile reaches its target. Tiles finish at different times, so the board settles in a ragged wave.

It suits **travel, schedules, countdowns, launch dates, scores and retro product themes**. The mechanical motion says "live update" in a way a fade never does.

- Each flip is short, around 60 to 90 ms, with the falling half accelerating as it drops.
- Darken the falling half as it tilts and add a thin gap line between halves; that shading sells the hinge.
- Give each tile a different number of flips so they land at staggered moments.
- Use a monospace or tabular font so tiles stay a fixed size.

Mistakes: flipping the whole tile as one card (it reads as a turn, not a flap), every tile stopping on the same frame, and running it on long text. Six to sixteen characters is the comfortable range. Pair each flip with a tiny click if there is sound.

_Good for: countdowns, schedules, retro themes_

### Scale punch headline
<sub>slug `scale-punch-headline` · aka punch in text, text slam, impact text, bouncy headline pop</sub>

**A headline hits the screen oversized, snaps down past its final size and settles with a small spring, landing like a punch on the beat.**

The word appears big, around 120 to 140 percent, and compresses into place in a few frames, overshooting slightly below full size before springing back. The fast shrink reads as impact. It is the type version of a drum hit.

Use it for **hooks, punchlines, short promo lines and beat drops**. One or two words per punch; it does not work on a sentence.

- Make the hit fast: 150 to 250 ms from first frame to rest, with most of the change in the first third.
- Keep overshoot small, about 3 to 6 percent. Big wobble makes the word unreadable while it settles.
- Land the moment of contact exactly on the beat or the stressed syllable, not the start of the move.
- Sell it with a companion: a one-frame flash, a short camera nudge, or a thud.

Mistakes: punching every line in a video (it stops meaning anything), scaling single letters inside a word, and scaling from the centre when the text is left-aligned. Set the transform origin to where the text is anchored.

_Good for: hooks, beat drops, punchlines_

### Tracking expand title
<sub>slug `tracking-expand-title` · aka letter spacing animation, tracking in text, cinematic title spread, expanding letters</sub>

**A title fades in with its letters slowly drifting apart, letter-spacing easing from tight to wide over several seconds, like a film opening.**

Only the space between letters animates. The title appears tight and spreads gently outward while it fades in, sometimes continuing to drift for the whole time it is on screen. It is slow, quiet and confident: the classic film-title move.

It fits **cinematic titles, trailers, luxury or calm brands and chapter cards**. It needs time, so give it at least 2 to 4 seconds of screen life.

- Use uppercase, which tolerates wide tracking. Lowercase falls apart when spread.
- Animate tracking from a small negative value to a moderate positive one, for example 0 to 0.3 em, never to absurd widths.
- Keep the centre fixed. The title should grow outward from the middle, not slide right.
- Use a slow ease-out, or keep a very slow linear drift after the fade so the shot never feels frozen.

Mistakes: animating it fast (it looks like a glitch), using it on body text, and letting the final width break out of the safe area. Lay out the end state first and check it fits.

_Good for: film titles, trailers, chapter cards_

### Outline to fill text
<sub>slug `outline-to-fill-text` · aka stroke to fill text, text outline draw, hollow to solid text, outlined text animation</sub>

**Letters first draw themselves as thin outlines, then fill in with solid colour, so a word goes from blueprint to finished type.**

The move has two beats. First the letter outlines draw on, the stroke tracing each glyph's contour. Then the fill floods in, by fading, by wiping up from the baseline, or letter by letter. The viewer sees the word being constructed before it becomes solid.

It suits **logo and wordmark reveals, design or engineering brands, and "from idea to product" stories**. It needs large display type; outlines on small text vanish.

- Convert the text to paths so each glyph has a stroke you can draw with a dash offset.
- Draw all letters together or with a 40 to 60 ms stagger, over 600 to 900 ms.
- Start the fill only after the outline is complete, with a short beat of 100 to 200 ms between them.
- Keep the stroke the same colour as the fill so the fill looks like it grows from the line, then drop the stroke once filled.

Mistakes: a stroke so thin it disappears on a phone, drawing glyphs from random start points (pick a consistent start per letter), and filling before the outline closes, which makes it look like a loading error.

_Good for: logo reveals, wordmarks, design brands_

## ui

### Cursor-led product demo
<sub>slug `cursor-led-demo` · aka animated cursor demo, fake cursor walkthrough, product walkthrough animation, click-through demo video</sub>

**A synthetic cursor glides across a recreated interface, pauses, clicks and drives each state change so the viewer follows one point of attention.**

A cursor-led demo uses a drawn pointer as the narrator. Every change on screen happens because the cursor went somewhere and did something, so the viewer never has to search the frame for what moved.

It reads well when the cursor travels on gentle curves, slows down before it arrives, rests for a few frames, then clicks. That small pause tells the eye "this is the target" before anything reacts.

It works for:

- SaaS launch videos and feature announcements
- Onboarding clips that show one flow end to end
- Social cuts where the UI has to be readable at phone size

Common mistakes:

- Moving in straight lines at constant speed, which looks like a robot replay of a screen recording
- Clicking the instant the cursor lands, so the click and the arrival blur together
- Letting the UI respond before the press finishes
- Wandering paths with no purpose between targets

Keep the cursor slightly larger than real size, and give it a soft shadow so it sits above the interface instead of inside it.

_Good for: SaaS launch, feature demo, onboarding_

### Click ripple
<sub>slug `click-ripple` · aka tap ripple, click feedback animation, material ripple, button press animation</sub>

**On click, the button dips slightly and a soft ring expands from the exact press point and fades, confirming the interaction.**

A click ripple is the visual receipt for an action. The button compresses for a moment, and a ring or filled circle grows outward from where the pointer touched, fading as it spreads.

In a video there is no real finger or mouse, so the ripple is what makes a click feel physical. Without it, a state change after a cursor arrives can look accidental.

It works best when:

- The ripple starts at the click point, not the button center
- The press and the ripple begin on the same frame
- The result of the click starts as the ripple is still fading, so cause and effect overlap

Common mistakes:

- Ripples that are too opaque or too large and cover the label
- Using a linear expansion, which looks mechanical; the ring should burst out fast and decelerate
- Adding ripples to every click in a long demo, which turns into noise

A ripple can also grow into the next scene: let it keep expanding until its color fills the frame and becomes the background of what comes next.

_Good for: button clicks, tap feedback, scene handoff_

### Auto zoom on click
<sub>slug `auto-zoom-on-click` · aka screen recording zoom, Screen Studio style zoom, zoom to cursor, smart zoom demo</sub>

**The whole interface scales up toward the area being used, follows the cursor while it works, then eases back out to show context.**

Auto zoom fixes the biggest problem of product footage: a full desktop UI is unreadable on a phone. Instead of showing everything at once, the frame pushes in on the region where the action happens, holds there while the cursor works, and pulls back out once the result needs context.

The zoom should feel like an attentive camera operator. It starts slightly before the cursor reaches its target, settles, and drifts a little with the cursor rather than staying frozen.

It works for:

- Recreated app screens and real screen recordings
- Form filling, typing in a prompt box, toggling settings
- Vertical cuts of desktop products

Common mistakes:

- Zooming on every single click, which causes motion sickness
- Zoom levels above about 2.5x, where text and borders go soft
- Snapping the zoom center to the cursor each frame, which makes the screen jitter
- Zooming out and back in within one second

Group nearby actions under one zoom and only return to the wide view when the location really changes.

_Good for: screen recordings, vertical product clips, tutorials_

### Card stack
<sub>slug `card-stack` · aka stacked cards animation, card deck animation, stacking cards, card pile reveal</sub>

**Cards arrive one after another and settle on top of each other with a small offset, shrink and dim, building a layered pile with depth.**

A card stack shows several items as a pile instead of a row. Each new card slides or rises in and lands on top, while the cards beneath step back: a little smaller, a little higher, a little darker. The result reads as depth without any 3D camera.

It is a good fit for:

- Feature lists where each card is one benefit
- Testimonials, notifications or messages piling up
- Showing a queue or history of items

The stack only reads if the offsets are consistent. Every card underneath should move by the same step, so the pile looks ordered rather than scattered.

Common mistakes:

- Leaving lower cards at full brightness, so they compete with the top card
- Offsets so small the stack looks like one thick card
- Stacking more than four visible layers; past that, hide the bottom ones
- All cards animating at once, which removes the counting rhythm

To exit, you can fan the stack apart, swipe the top card away to reveal the next, or collapse the whole pile into a single badge.

_Good for: feature lists, testimonials, message piles_

### Modal spring-in
<sub>slug `modal-spring-in` · aka dialog pop-up animation, modal open animation, popover scale in, sheet slide up</sub>

**A dialog scales up from slightly smaller with a light spring overshoot while the background dims and blurs behind it.**

Modal spring-in is how a dialog, popover or bottom sheet enters with weight. The panel starts a little smaller and transparent, grows to full size with a small overshoot, and the page behind it dims so attention moves to the front.

It reads as responsive when the modal grows from the thing that triggered it, such as the button that was clicked, rather than from the screen center.

Use it for:

- Confirmation dialogs, checkout sheets, command palettes
- Showing a detail view without cutting away from the app
- Mobile bottom sheets, using a vertical slide instead of a scale

Common mistakes:

- Starting from scale 0, which looks like a cartoon pop rather than software
- Too much bounce; real interfaces overshoot by a few percent at most
- Dimming the background after the modal lands instead of during
- Content inside the modal appearing at the same instant as the frame

Let the modal's content follow slightly behind the container. Title first, then body, then buttons, so the eye reads it top to bottom.

_Good for: dialogs, bottom sheets, command palettes_

### Skeleton to content
<sub>slug `skeleton-to-content` · aka skeleton loader animation, shimmer loading, loading placeholder reveal, skeleton screen</sub>

**Grey placeholder blocks shimmer in the shape of a layout, then real text and images fade in over them block by block.**

Skeleton to content shows a screen loading. The layout appears first as rounded grey bars and boxes, a soft highlight sweeps across them, and then real content replaces each block in reading order.

In a video this move is a way to say "it's working" or "it's generating" without a spinner. It also makes the arrival of the real content feel like a payoff.

It works for:

- AI tools generating a result
- Dashboards that fill with data
- Feeds or search results populating

The placeholders must match the final layout. If a grey bar sits where a heading lands, the swap looks intentional; if the shapes do not line up, it looks like a glitch.

Common mistakes:

- Holding the shimmer too long; one or two sweeps are enough in a video
- Replacing everything at once instead of top to bottom
- A shimmer so bright it flickers on compressed social video
- Hard cuts from grey to content with no crossfade

Keep the shimmer subtle and angled slightly, and stagger the reveal so the screen fills like it is arriving from a server.

_Good for: AI generation, dashboards, loading states_

### Toast notification
<sub>slug `toast-notification` · aka notification pop-in, toast animation, push notification animation, snackbar animation</sub>

**A small notification slides in from a screen edge with a quick spring, holds long enough to read, then slides or shrinks away.**

A toast is a short message that confirms an action or announces something new. It enters from an edge, settles with a tiny overshoot, stays still while it is read, and leaves faster than it arrived.

In product videos, toasts are useful as punctuation. After a sequence of clicks, a toast saying "Exported" or "3 new leads" closes the beat and states the result in words.

It works for:

- Confirming the outcome of a demo flow
- Simulated incoming messages or alerts
- Several notifications stacking, with older ones pushed down

Common mistakes:

- Not leaving enough reading time; count roughly 250 ms per word plus a beat
- Entering with a long fade instead of motion, which feels sluggish
- Toasts that cover the very UI element they describe
- Exits slower than entrances

When several arrive, push older toasts down and shrink them slightly so the newest one is always the clearest. Matching the app's real toast style, position and corner radius makes the demo feel authentic.

_Good for: confirmations, alerts, message beats_

### Tab indicator slide
<sub>slug `tab-indicator-slide` · aka tab underline animation, sliding tab indicator, liquid tab indicator, segmented control animation</sub>

**The active tab underline or pill glides to the newly selected tab, stretching as it travels, then snaps to the new width.**

When a tab is selected, the indicator does not jump. It travels from the old tab to the new one, and on the way its leading edge moves ahead of its trailing edge, so it stretches like a drop of liquid and contracts as it lands.

The stretch is what makes the move feel alive. It comes from animating the left and right edges separately, with the edge in the direction of travel moving first.

Use it for:

- Tabs, segmented controls, nav bars
- Filters and category pickers in app demos
- Any time you switch between views in the same screen

Common mistakes:

- Moving the indicator as a rigid box, which looks stiff
- Changing the label colors before the indicator arrives
- Overshooting so much that the pill passes the next tab
- Different durations for short and long jumps that make the motion feel inconsistent

The content below the tabs should switch as the indicator lands, ideally sliding in from the same direction the indicator moved.

_Good for: tabs, segmented controls, navigation_

### UI number ticker
<sub>slug `ui-number-ticker` · aka animated counter in app, rolling digits, odometer number animation, stat count up UI</sub>

**A number inside the interface counts or rolls to its new value, digit columns spinning like an odometer, then settles.**

A UI number ticker animates a value that lives inside an app screen: a balance, a follower count, a frame counter, a revenue figure. Instead of swapping, the number rolls to its new value so the change is felt.

There are two common styles:

- **Count up**: the value interpolates from start to end with an ease-out, so it races at first and slows near the target
- **Digit roll**: each digit is its own vertical strip that slides to the new digit, like an odometer

It works best when the number is the outcome of something the viewer just watched, such as a click, a send, or data loading.

Common mistakes:

- Proportional fonts, which make the number wobble in width as it changes; use tabular figures
- Linear counting, which hides the landing
- Counting for too long; around one second is usually enough
- Ending on an ugly value, then jumping

Add a small scale bump or color flash on the final digit so the viewer knows the count is finished.

_Good for: stats, dashboards, result reveal_

### Scroll-through screen
<sub>slug `scroll-through-screen` · aka website scroll animation, landing page scroll video, app screen scroll, page scroll mockup</sub>

**A long page or app screen scrolls past inside a frame with eased momentum, stopping on key sections before moving on.**

A scroll-through shows more of a page than fits on screen by moving it upward inside a frame, the way a person would scroll. Good scroll motion has momentum: it accelerates, glides, and settles, often with a tiny overshoot back.

The point is not to show every pixel. It is to stop on the sections that matter and move quickly between them.

It works for:

- Landing page and website showcases
- Long app screens like feeds, docs, settings
- Portfolio reels showing several pages

Common mistakes:

- Constant-speed scrolling, which looks like a screen capture of an autoscroll
- Scrolling so fast the text smears and becomes unreadable
- No pauses, so nothing lands
- Scrolling while the frame itself is also moving, which doubles the motion

Treat each scroll as a short move from one stop to the next. A light motion blur on fast segments helps hide stutter, and sections can animate into place as they enter, the way scroll-triggered sites do.

_Good for: landing pages, website showcase, long screens_

### Device frame reveal
<sub>slug `device-frame-reveal` · aka phone mockup reveal, pull back to phone, laptop mockup animation, bezel reveal</sub>

**The shot starts full-screen on the UI, then pulls back as a phone or laptop bezel grows around it, placing the app in a device.**

A device frame reveal begins inside the screen. The viewer sees the interface edge to edge, then the frame scales down and a bezel grows outward from the screen edge until a full phone or laptop is visible.

It answers "where does this run?" after the viewer has already seen the UI up close. Running it in reverse, pushing into the screen until the bezel leaves the frame, is a clean way to go from a product shot into the app.

Use it for:

- Mobile app launches
- Switching from detail to context midway through a demo
- Showing the same product on phone and desktop

Common mistakes:

- Letting the screen content shrink as a flat image while the bezel appears separately; they should be one object
- Bezel shapes that do not match a real device's corner radius
- Revealing the device and then moving straight on, with no hold
- Heavy reflections that fight the UI for attention

Add a soft floor shadow as the device appears so it sits in a space rather than floating on a flat color.

_Good for: mobile apps, product context, launch films_

### UI state morph
<sub>slug `ui-state-morph` · aka morphing UI loop, one shape becomes every component, dynamic island morph, button to loader morph</sub>

**One shape flows through a chain of interface states, button to loader to check to slider to toast, without ever cutting.**

A UI state morph takes a single element and keeps transforming it into the next component. A button squeezes into a loading dot, the dot draws a check, the check stretches into a slider, the slider becomes a toggle. Nothing appears from nowhere; every state is grown from the previous one.

This move works because it is easy to follow. The eye locks onto one object and stays with it for the whole video.

It works for:

- Short beat-synced brand loops
- Showing the breadth of a design system or component library
- Product teasers where the story is a sequence of actions

Common mistakes:

- Crossfading between states instead of reshaping, which breaks the illusion of one object
- Changing too many properties at once; width, height and radius should lead, color and labels follow
- Uneven pacing, so some states feel rushed and others drag
- A loop whose last frame does not match the first

Set each change on a musical beat and let width and corner radius ride springs, so the shape stretches and settles like something soft.

_Good for: brand loops, design systems, beat-synced teasers_

## vector

### Path draw-on
<sub>slug `path-draw-on` · aka stroke draw-on, line draw animation, stroke-dashoffset animation, self-drawing line, write-on stroke</sub>

**A vector stroke draws itself along its path from start to end, as if an invisible pen were tracing the shape in real time.**

A path draw-on reveals a stroke progressively along its own length. In code this is usually a dash pattern the size of the path, with the dash offset animated from full length to zero, or a trimmed path whose end value goes from 0 to 1.

It reads as intent: someone is drawing this right now. That makes it a strong opener for logos, diagrams, signatures, maps and one-line illustrations where the line carries the story from object to object.

Where it works best:

- Line icons and logos before a fill fades in
- Single continuous-line illustrations
- Connectors and arrows in explainers

Common mistakes:

- **Linear speed.** A constant rate looks like a progress bar. Ease the drawn length, and slow down on corners or small details.
- **Ignoring path direction.** If the path was authored right to left, it draws right to left. Reverse it or flip the offset.
- **Drawing everything at once.** Ten strokes finishing together read as a fade. Stagger them, or order them the way a hand would draw.
- **Round caps at length zero** leave a dot on screen before the draw starts. Hide the stroke until progress is above zero.

_Good for: logo reveals, line illustration, explainers, signatures_

### Shape morph
<sub>slug `shape-morph` · aka path morph, shape tween, SVG morph, shape shifting animation, shape interpolation</sub>

**One vector shape smoothly turns into another, its outline flowing from circle to square to whatever comes next without a cut.**

A shape morph interpolates the outline of one shape into another. The viewer never sees a swap, only one object changing its mind, so the eye stays locked on a single element through the whole change.

It is the backbone of continuous one-take videos: a dot becomes a button, the button becomes a card, the card becomes a chart. It also works for simple geometry sequences (circle, triangle, square, hexagon) on a beat.

To morph cleanly, both paths need the same number of points in a matching order. Resample both outlines to an equal point count and align their starting points, or use a library that does this for you. For rectangles and pills, animating width, height and corner radius is simpler and cleaner than point interpolation.

Common mistakes:

- **Mismatched start points**, which make the shape twist or turn inside out midway.
- **Morphing too far in one step.** A star into a letter is mush. Pass through an intermediate shape.
- **Even timing.** Give each morph a strong ease-in-out, or a spring with a small overshoot so it settles.
- **Changing color and shape on different curves**, which splits one gesture into two.

_Good for: one-take videos, UI state changes, logo transitions_

### Vector mask reveal
<sub>slug `vector-mask-reveal` · aka shape mask reveal, clip path reveal, matte reveal, track matte reveal, circle mask reveal</sub>

**Content appears through a growing vector shape used as a mask, so the image or scene is revealed in the silhouette of that shape.**

In a vector mask reveal, a shape acts as a window. As the shape grows, rotates or slides, it uncovers whatever sits beneath it: a photo, a UI screen, a color field, the next part of the scene.

The shape carries meaning. A circle that grows from a button tells the viewer the button caused the reveal. A mask cut from a logo or product outline ties the reveal to the brand. A plain rectangle wipe has the least character, so pick the shape on purpose.

Good uses:

- Revealing a photo inside a logo letterform or icon
- Growing a circle out of the exact spot a cursor clicked
- Uncovering a product screen through its own rounded-rect frame

Common mistakes:

- **Mask grows from the center of the frame** when the cause sits elsewhere. Anchor it to the origin of the action.
- **Mask stops exactly at the frame edge.** A circle must reach the farthest corner, not the nearest side, or corners stay hidden.
- **Static content under the mask.** Let the revealed layer scale down slightly (around 108% to 100%) as the mask opens so it feels alive.
- **Hard, aliased mask edges** at low resolution.

_Good for: photo reveals, brand intros, scene openers_

### Gooey split and merge
<sub>slug `gooey-split-merge` · aka gooey effect, liquid merge, blob split, metaball UI, dynamic island morph, liquid blob</sub>

**Shapes pull apart and fuse like drops of liquid, stretching a bridge between them before they snap into separate blobs or one.**

A gooey split and merge makes separate shapes behave like liquid. When two blobs approach, a neck forms and pulls them together. When one blob divides, it stretches, pinches thin and snaps into two. The effect is usually built with a blur followed by a hard alpha threshold, or with a signed distance field and a smooth union.

It reads as soft, physical and playful. It is ideal when one thing becomes several, or several become one: a pill splitting into three dots, notifications merging into a status bar, a loader dividing into results.

Where it works:

- Dynamic Island style status pills
- Typing indicators and loaders
- Brand marks built from round shapes

Common mistakes:

- **Threshold too low**, which leaves blurry halos instead of crisp liquid edges.
- **Applying the goo to text or icons inside the blobs.** Filter only the blob layer and draw content on top.
- **No squash.** Blobs that move fast should stretch along their direction of travel.
- **Merging at constant speed.** The bridge should snap: slow approach, quick fuse, small wobble after.

_Good for: UI pills, loaders, playful brands_

### Trim path loop
<sub>slug `trim-path-loop` · aka trim paths, line trim loop, chasing stroke, material spinner, stroke loader animation</sub>

**A stroke segment chases itself around a path: its head and tail move at different speeds, so the line grows, shrinks and loops forever.**

A trim path loop animates both ends of a visible stroke segment instead of drawing the whole path once. The head races ahead while the tail lags, then the tail catches up. Add a slow rotation of the whole path and you get the familiar loading spinner. Run it along a custom path and you get a line that endlessly travels through a logo, a route or a decorative frame.

It reads as ongoing activity. That makes it right for loaders, waiting states, energy flowing through a circuit, or an ambient loop behind a title.

The trick is giving start and end their own easing curves with an offset in time. If both ends move on the same curve, the segment just slides at a fixed length and looks mechanical.

Common mistakes:

- **Seam pops.** On closed paths, the moment the segment wraps past the path's start point can jump. Wrap the values with modulo and test that frame.
- **Segment gets too short** and vanishes into a dot. Keep a minimum length.
- **Loop length that doesn't divide the video.** Make the cycle a whole fraction of the clip so the loop is seamless.

_Good for: loaders, ambient loops, circuit and flow lines_

### Icon morph
<sub>slug `icon-morph` · aka animated icon, play pause morph, hamburger to close animation, icon transition, micro-interaction icon</sub>

**A small icon transforms into its next state, like play into pause or menu into close, with its strokes rotating and reshaping in place.**

An icon morph changes one glyph into another without a fade. The three bars of a menu rotate into an X. A play triangle splits into two pause bars. A plus spins into a check. Because the icon never disappears, the change feels like a response to the user, not a replacement.

In videos made with code, icon morphs sell product UI: they show that the interface reacts. They are also small, so they belong on a beat or right after a cursor click, not as the main event.

How to build them cleanly:

- Draw both states from the same parts. The X uses the top and bottom menu bars; the middle bar fades or shrinks.
- Rotate parts around a shared center, and keep stroke width and caps identical across states.
- Use 200 to 350 ms for the whole change.

Common mistakes:

- **Crossfading two icons** and calling it a morph.
- **Stroke widths that change** between states, which looks like a bug.
- **Too much overshoot.** A tiny settle is fine; a wobbling icon looks cheap.
- **Rotating the wrong way.** Turn in the direction that matches the action, like clockwise for forward.

_Good for: product UI, micro-interactions, app demos_

### Geometric pattern build
<sub>slug `geometric-pattern-build` · aka geometric animation, sacred geometry animation, pattern build-up, construction lines animation, mandala animation</sub>

**A geometric pattern assembles step by step from simple primitives, with lines, circles and polygons appearing in a precise construction order.**

A geometric pattern build shows how a figure is made. It starts with one primitive, such as a circle or a line, then adds copies, rotations and intersections until a full pattern stands on screen. The order is part of the design: construction lines first, then the shapes they define, then fills and color.

It reads as precise and intelligent. It suits technical brands, math explainers, music visuals and logos built from circles and grids.

What makes it work:

- **One rule repeated.** Rotate by a fixed angle, scale by a fixed ratio, offset by a fixed step.
- **A visible rhythm.** Add one ring or one copy per beat so the build feels musical.
- **Hierarchy of weight.** Thin, faint guides; bolder final shapes. Remove or dim the guides at the end.

Common mistakes:

- Adding pieces in random order, which hides the logic that makes the pattern satisfying.
- Too many elements arriving at once.
- Leaving all construction lines at full strength, so the final figure never resolves.
- Floating point drift in rotated copies, which shows up as hairline gaps. Compute every copy from the original, not from the previous copy.

_Good for: title cards, math explainers, music visuals, logo builds_

### Isometric build
<sub>slug `isometric-build` · aka isometric animation, isometric illustration animation, 2.5D isometric, isometric blocks assemble, axonometric build</sub>

**Flat isometric blocks, buildings or devices assemble piece by piece, dropping and extruding into place on a 30-degree grid.**

An isometric build animates a scene drawn on an isometric grid, where the three axes sit 120 degrees apart and nothing shrinks with distance. Blocks drop in from above, extrude up from their footprint, or slide along grid axes until a small world is complete: a city, a server stack, a desk, a product diagram.

It reads as a clear, ordered system. Because there is no perspective, every piece stays the same size wherever it sits, so it is easy to explain architectures, pipelines and processes with it.

How to keep it convincing:

- Move pieces only along the three isometric axes or straight down.
- Light it with three fixed face tones (top lightest, one side mid, the other darkest) and keep them consistent.
- Build bottom-up and back-to-front so draw order never breaks.

Common mistakes:

- **Wrong depth sorting.** A block in front drawn before the one behind it. Sort by grid position every frame.
- **Mixing perspective and isometric** elements in one scene.
- **Everything landing at once.** Stagger by 40 to 80 ms and give each landing a small squash.
- **Off-grid positions** that make edges wobble by a pixel.

_Good for: architecture diagrams, explainers, tech brands_

### Radial burst
<sub>slug `radial-burst` · aka starburst animation, burst lines, ray burst, sunburst animation, impact lines</sub>

**Short lines or shapes shoot outward from a single point in a ring, flaring and fading in a fraction of a second to mark an impact.**

A radial burst is a ring of strokes, dots or small shapes that fire outward from one point. Each element travels a short distance, shrinks or trims away, and is gone within a few hundred milliseconds. It is the vector cousin of a spark: a punctuation mark for a moment.

It reads as emphasis. Use it when something lands: a like button, a counter hitting its target, a logo snapping into place. A slower version, with long rays rotating out from a center, works as a logo flourish or a sunburst background.

How to make it feel good:

- Trim the lines from the inside out, so each ray detaches from the center and flies away.
- Use a fast ease-out. Most of the travel happens in the first third.
- Vary length or angle slightly so it doesn't look stamped.

Common mistakes:

- **Too slow.** Above about 500 ms the burst stops being an accent and becomes a distraction.
- **Too many bursts.** Once per scene is plenty; on every beat it becomes wallpaper.
- **Firing from the wrong point.** The burst must come from the exact impact spot.
- Bursts that linger after their moment.

_Good for: impact accents, button feedback, logo flourishes_

### Orbiting shapes
<sub>slug `orbiting-shapes` · aka orbit animation, orbiting icons, planet orbit loop, circular motion loop, satellite animation</sub>

**Small shapes, icons or words circle a central element on elliptical paths, giving a hub-and-satellites loop that never stops moving.**

Orbiting shapes place a central object, such as a logo, a product or a dot, and send smaller elements around it on circular or tilted elliptical paths. Each satellite has its own radius and speed, and the orbits can be drawn as thin lines or left invisible.

It reads as a system with a core: integrations around a product, features around a brand, words around an idea. It also makes a calm, endless loop for backgrounds and end cards.

How to make it read in 2D:

- Squash the orbit vertically (to around 30 to 45% height) so it reads as a tilted ring.
- Scale satellites up and brighten them on the front half, smaller and dimmer on the back half.
- Pass satellites behind the center object on the back half of the ellipse.

Common mistakes:

- **Same speed for every orbit.** Inner orbits should move faster, like real ones.
- **Satellites always in front.** Without depth sorting, the orbit reads as flat circles.
- **Rotating text that becomes upside down.** Keep labels upright while their positions orbit.
- **Loop length mismatched with the video,** so the last frame jumps.

_Good for: integrations, end cards, ambient loops, ecosystem diagrams_

### Grid tessellation
<sub>slug `grid-tessellation` · aka tile animation, tessellation animation, honeycomb animation, grid flip transition, tiling pattern animation</sub>

**A surface fills with repeating tiles such as squares, triangles or hexagons that appear, flip or rotate in waves across the grid.**

A grid tessellation builds or changes a surface made of identical tiles that fit without gaps. Tiles can pop in one by one, flip to show a new color, rotate to form a different pattern, or grow outward from a single cell into a full honeycomb.

The magic comes from the wave. Each tile runs the same small animation, but its start time depends on its position: distance from a center, a diagonal index, or a noise value. That turns a dull grid into a visible ripple.

Good uses:

- Background textures for titles
- Transitions where tiles flip from one scene to the next
- Building a logo or icon out of cells

Common mistakes:

- **Random order.** Pure random delays look like static. Use a structured wave, with a little noise if needed.
- **Visible seams.** Tiles drawn at fractional positions leave hairline gaps. Overlap each tile by half a pixel or snap to whole pixels.
- **Animating every tile at full contrast** behind text. Keep background grids low contrast.
- **Delays that grow too large.** A wave much longer than the tile animation drags. Aim for the full sweep in under a second.

_Good for: backgrounds, tile transitions, pattern openers_

### Shard assemble
<sub>slug `shard-assemble-logo` · aka low poly logo reveal, shatter assemble, pieces fly together, logo assemble animation, fragments forming logo</sub>

**Faceted polygon shards fly in from around the frame and lock together, one by one, until they form a complete logo or object.**

A shard assemble splits a logo or shape into triangles or faceted pieces, scatters them, then flies each piece back to its home position. The pieces may spin, scale and shade as they travel, then snap flush with their neighbors. Often a thin wireframe of the final shape is drawn first, so the viewer sees the target before it fills.

It reads as construction and precision: many parts becoming one thing. It suits tech and gaming logos, crystal styles, and any reveal that should feel built, not shown.

How to make it work:

- Stagger by distance from the center or along one axis so the logo fills in a clear direction.
- Bring pieces in with a strong ease-out, and let them settle with a tiny rotation correction.
- Shade each facet with a slightly different tone so the polygons read.

Common mistakes:

- **Pieces landing at the same moment**, which looks like a crossfade.
- **Visible cracks** in the final logo. On the last frames, swap the shards for the clean vector logo.
- **Pieces flying from random directions** with no pattern, which reads as chaos.
- Running long; 1 to 2 seconds is enough.

_Good for: logo reveals, tech intros, gaming_
