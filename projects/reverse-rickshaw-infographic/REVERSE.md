# Reverse engineering — "History of Rickshaw" (infographic explainer), second pass, 2026-12-26

Reference 720×562 side-by-side, 53.1 s, 30 fps; the right panel is the finished video. Studied every 3rd frame of all 1593, then every frame around each change.
The first pass read layout and missed motion. The owner's words: it "looks very flat", transitions and animations "simply missing".

## Scene changes (frame = 1/30 s)
| frame | change |
|---|---|
| 66–78 | zoom through: new scene arrives large and transparent, settles to size; old fades |
| 147–158 | new scene drops from above while the old slides down and fades |
| 197–206 | horizontal push: new from the right, old leaves left |
| 272–282 | zoom back: old shrinks to the centre, new text arrives huge and settles |
| 315–327 | new rises from below, text leaves upwards |
| 405–416, 476–482, 594–606, 645–660, 1486–1497 | horizontal push |
| 718–729 | shrink to centre, then full-bleed photo that becomes a rounded card in ~7 frames |
| 871–878 | card slides out left and fades, new scene from the right |
| 933–937 | object turns (front → side) and becomes another object |
| 1398–1406 | card fades to white, text arrives from the right, large → small |

## Text
- Hero word typed letter by letter while rising (frames 0–12).
- Every other line appears word by word, in step with the narration, each rising and sharpening.
- Giant words (Asia, India, Kolkata, jin-riki-sha) sit BEHIND the landmark/object and fade out towards the bottom.
- Last title arrives letter by letter on a curved path (1489–1497).

## Elements
- Flag coins flip in one at a time around the object on an arc line that draws itself (476–540).
- Map pins pop one by one (321–370); route lines draw across the map (405–430).
- Counter 1869→1880 while the object slides in from the left (555–590); counter 1930→1947 while copies of the object pile up in rows (1105–1260).
- An object stays on screen while the background landmark changes (645–660).
- After landing, the composition eases slightly back (never completely still).

## In the engine (METASP_0, video/src)
Implemented: the six scene moves (`anim.tin/tout`), `settle` loop, word/letter reveal synced to the voice, giant word with bottom fade, `badges` + drawn arc, `stack`, `swap`, object slide, `pins`, card morph and photo burst.
Not implemented: curved letter path, object held across a background change, route lines over maps as a script option, true 3D turntable (the swap is a flat flip).

## Lesson for the next reverse engineering
Read motion, not just layout: frame strips at every change and every element entrance, before writing any code.
