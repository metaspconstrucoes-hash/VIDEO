# VideoLingo — subtitles, translation, dubbing

- Source: github.com/Huanshere/VideoLingo (Apache-2.0). Config template + HTTP API doc: `library/videolingo/`.
- Pipeline: yt-dlp download → word-level ASR + forced alignment (Qwen3-ASR local by default; ElevenLabs or
  MAI optional) → NLP + LLM subtitle segmentation → terminology (custom + AI) → translate, reflect, rewrite →
  length-limited subtitle layout → dubbing (GPT-SoVITS, OpenAI, Edge TTS, Fish Audio, CosyVoice2, F5-TTS, custom).
- Input languages: EN, RU, FR, DE, IT, ES, JA, ZH. (Portuguese is an OUTPUT/translation target via the LLM;
  as an input language it is not in the official list — test before promising PT-BR source transcription.)
- Run: `git clone https://github.com/Huanshere/VideoLingo && cd VideoLingo && uv run start.py` (Streamlit UI) or
  `uv run start.py --api` (HTTP API for agents, one job at a time, docs at localhost:8000/docs).
- LLM: any OpenAI-compatible endpoint returning the required JSON. Keys from environment secrets.
- Limits: noisy audio hurts timestamps; numbers may lack word timings; one voice for all speakers when dubbing.
  On failure read `output/gpt_log/error.json` — don't delete outputs first (caches resume work).
- Install here: `bash tools/setup.sh videolingo` (heavy: models download on first run; CPU is slow).
