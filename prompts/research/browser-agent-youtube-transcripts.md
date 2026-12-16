# Browser-agent prompt — YouTube transcripts/chapters as text (14 tutorials)
Why: the agent's machine can't play YouTube (bot check). Owner's logged-in browser agent extracts text. Audio/picture come from files in Drive (owner runs yt-dlp locally with own cookies):
`yt-dlp --cookies-from-browser chrome -f "bv*[height<=720]+ba/b[height<=720]" --merge-output-format mp4 --write-auto-subs --sub-langs "en.*" --write-info-json -o "%(autonumber)02d_%(id)s.%(ext)s" <14 ids>` → Drive folder 164ex8WMZqphDWaapnoYFGXCdb2VfdB1I.
Prompt text: copy from the owner's chat reply of 2026-12-16 (identical structure: per video title/channel/date/description/chapters/links, full timestamped transcript, technical comments, tools named; output "=== VIDEO n/14 ===" blocks in PART n/N). Video list and titles: `training/inbox/youtube-links-2026-12-16.md`.
Audio method once files exist: measure, don't listen (ebur128 loudness/LRA/TP, spectral centroid per SFX, onset times vs visual cuts, ducking depth/attack/release, BPM/key); view contact sheets + cut frames only.
Note: downloading YouTube video is against YouTube ToS even for study; analysis only, never commit/redistribute (gitignored).

Superseded 2026-12-16: the owner used Manus (prompt v2 in manus-video-study.md); results ingested. Kept for the yt-dlp command.
