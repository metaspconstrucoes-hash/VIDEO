# Playbook: instructions → video (MVS)

Default path for any new METASP video since 2026-12-18.

1. Read the request. Collect file names (photos/renders, plan page, voice, music). Never use the Drive folder "ADD - apagar estes".
2. Write one `*.mvs.json` following METASP_0 `video/script/AGENT_GUIDE.md` (PT-AO pre-1990 spelling, only WhatsApp +244 947 923 813 on screen, no invented facts, headline ≤7 words).
3. If there is a voice-over with word timings, cut scenes with `until`; otherwise `dur` + `"fit": "voice"`.
4. `node video/tools/render.mjs x.mvs.json --check` → fix what the report says.
5. `node video/tools/render.mjs x.mvs.json --assets <dir> --format 9:16[,1:1,16:9]` → MP4 (light) + `projecto.json` + poster + report.
6. Look at a contact sheet of frames before delivering. Deliver the MP4 in chat + Drive `05_TEMPLATES`; commit the `.mvs.json` (not licensed audio).
7. Owner wants changes by hand → open `projecto.json` in the editor («Abrir ficheiro»).

Repo: METASP_0, branch `claude/video-editor`. Examples: `video/script/examples/`.

## Estilo Apple (2026-12-19)
Usar `style: apple-claro|apple-escuro` e ler METASP_0/video/script/APPLE_STYLE.md (regras, receitas, elementos 3D). Agente sem Node: entregar só o JSON; o dono cola em Instruções → Criar vídeo editável → Exportar.
