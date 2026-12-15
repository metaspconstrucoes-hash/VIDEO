# Playbook — localisation (subtitles, translation, dubbing)

1. Decide: subtitles only · voice-over (off-screen voice) · dub (replace voice) · lip-sync (HeyGen `video-translate`, paid).
2. VideoLingo (`uv run start.py --api`): ASR + alignment → segmentation → terminology file (brand names,
   technical terms: "laje", "alvenaria", "habite-se") → translate + reflect + rewrite → length-limited subs → dub.
   Check: PT as a SOURCE language isn't in its official ASR list — test first or transcribe with another ASR.
3. Localise on-screen text in the source project (re-render), don't overlay translations on burned text.
4. Native review of every language before delivery (names, units, currency, tone, legal lines).
5. Files: `name.pt-BR.srt`, `name.en.srt`, `name.es.srt`; video files suffixed `_PT/_EN/_ES`. QC each.
