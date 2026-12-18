# Log — P1 promo (Casa Catálogo)
- 2026-12-18 Owner asked for 3 VO scripts (script.md). Recorded Script A with edits as "Humpata 9.m4a" (49,56 s); only the TRANSCRIPT reached the agent (refs/humpata9-transcript.md), NOT the audio.
  Recorded text differs from the script: "Quer começar a casa dos seus sonhos…" (not "construir"), "Metasp" , adds a 2nd phone number "924 26 48 96" (spoken only; NOT shown on screen: owner rule = one contact, WhatsApp +244 947 923 813; ask/offer to show both).
- 3 proposals built to the transcript timing (make_proposals.py → build/spec.{A,B,C}.json, 9:16 first):
  A "Luz" (cinematic, gold, framed renders, soft sound) · B "Do traço à obra" (blueprint env, plan-led room tour 7–19 s, tactile pencil/tap sound) · C "Ritmo" (ember env, kinetic questions, full-bleed scan/push montage, percussive sound).
- Sound: make_sound.py → build/sound/{bed,sfx,mix}_X.wav (own synthesis, tools/sound/bed.py + auto_sfx.py); mix with VO = tools/sound/mix_vo.sh (verified on a stand-in 20 s voice: chain works, -15 LUFS on a short file).
- TODO when the audio arrives: tools/align_words.py audio script → replace words.json, shift scene starts if the real file drifts from the transcript; mix_vo.sh; QC; upload to Drive.
- Known limits: the renders are 1920 px wide; full-bleed 9:16 upscales ×2.3–2.7 (CGI is forgiving, still soft) → ask for 4K exports of E1–E4/I1. Captions are timed from transcript segments (not word-aligned). Music beds are synthesised scratch beds (swap for a licensed Mixkit track if preferred). Nothing was listened to — only measured.
