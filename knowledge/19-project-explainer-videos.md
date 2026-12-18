# 19 — Explainer films from the company's own project assets (plans, renders, models)
Source: owner brief 2026-12-18 (+ same-day corrections) and the builder `templates/project-explainer`. Labels: **O** = owner rule, **M** = master practice (my judgement, verify on real jobs).

## The master's questions (ask before building, answer from the repo/Drive, don't bother the owner)
1. **What is the single claim of this film?** (e.g. "a bright, single-storey house, planned room by room") — every shot must prove it. Short form = 1 claim; long form = 1 claim per chapter. **M**
2. **Which assets exist and are FINAL?** Inventory `04_Projects` (ids in training/DRIVE.md). Renders and catalog plans yes; the owner's 3D models are not finished → not used, and never the invented villa (`villa.py`) (**O**). Generic mograph 3D elements (coin, bars, device, check) are allowed (**O**). Folder "ADD - apagar" = outdated, never (**O**).
3. **What is burned into the asset?** Titles, disclaimers, logos, title blocks, empty ground. Crop them; keep honesty via our own badge "Estudo prévio". Never present a preliminary study as approved. **O/M**
4. **Is the asset big enough for each format?** Upscale >1.6× = soft. Frame it, don't full-bleed it; or ask the owner for a bigger export. (`tools/asset_intake.py`, builder warnings) **M**
5. **Which formats?** 9:16 (Reels/TikTok/Shorts), 4:5 (feed), 1:1, 16:9 (YouTube/site/long form). One spec → all four; design 9:16 safe zones first. **O**
6. **Short or long?** Short (≤45 s): hook render in 2 s, 3–5 shots, one plan beat, CTA. Long (2–8 min): chapters (exterior → interior → plan → process → team/CTA), a new visual every 4–6 s, lower-thirds, progress hairline, music bed, VO. Builder supports long by adding shots; chapter cards/progress are listed as not built.
7. **What does the viewer need to understand?** Layout flow, light, spaces. Plans: only the drawing, room names, camera travels room to room; no dimensions, no tables (**O**).
8. **Whose voice and what language?** PT-AO copy, "projecto", "WhatsApp +244 947 923 813" (only contact allowed in memory/brands/metasp.md).
9. **How will it be edited later?** Everything is one JSON spec + plain HTML; swap assets, text, crop, order without touching code. **O**
10. **What's missing for a pro finish?** Sound (SFX on each reveal), music, real VO word timing, grade consistency across renders (renders come in different exposures → shared grade `Fx.grade`), end card, thumbnail/cover frame, subtitles burned for sound-off.

## Presenting each asset type
- **Render (wide, ~3:2 or 16:9):** hero first. In 16:9 go full-bleed with lower-third and scrim; in 9:16 either scan-pan (very wide crop) or contain over blurred backdrop. Slow push toward the focus point (zoom ≤1.15). Never crop through the subject: set `focus`.
- **Interior render:** push toward the vanishing point; keep it ≥3.5 s so the eye can read the space.
- **Plan:** paper stage + faint grid, wipe reveal with scan line (it "is being drawn"), then a camera move per room: ease in-out 0.9 s, hold ≥1.2 s, highlight + name chip, zoom back out at the end. Order rooms in the walking order a visitor would follow. Never crop mid-room.
- **Before/after or evolution:** wipe left→right over ≥2 s with a hairline; label both sides.
- **Brand:** wordmark small (≈34 px tall at 1080 short side), 70 % opacity, top-left (9:16/4:5/1:1) or top of text panel (16:9), fades in at 0.9 s, never animated again. Handle optional.
- **Captions:** big enough for sound-off, bottom third inside platform safe zone; a different caption style per project is allowed (`captions.js`); timing from VO (`tools/align_words.py`) — the builder's `say` timing is a placeholder.

## Pre-show loop for these films (extends knowledge/18 §C)
`check` = 0 errors in all four aspects · snapshots at every shot in 9:16 and 16:9 · no burned-in label visible · no measurement visible except inside the owner's drawing · plan shows only the drawing · brand bug present and small · warnings reviewed · render light (CRF 23).
