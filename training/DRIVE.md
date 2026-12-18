# Drive — where the agent's big/binary files live (nothing lives only in chat)
Root: https://drive.google.com/drive/folders/164ex8WMZqphDWaapnoYFGXCdb2VfdB1I  (name "V agent", id `164ex8WMZqphDWaapnoYFGXCdb2VfdB1I`; private — never publish). Machine-readable ids: `training/drive_map.json`. Reorganised 2026-12-17; human map also on Drive as `00_README.txt`.
Access: Google Drive connector (`search_files` with `'<folderId>' in ancestors`, `download_file_content`, `create_file`, `update_file` with `parentId` to move). The connector can only move/trash files IT created or copied; owner-uploaded files can be COPIED (`copy_file`) but not moved.
Git holds text/code/knowledge; Drive holds binaries. Licensed Mixkit audio is never stored (re-fetch with `fetch.py`). Third-party videos = analysis only.

## Tree
```
V agent/
  00_README.txt
  01_INBOX/                 owner drops files here; agent triages (see procedure) and logs in _processed-log.txt
  02_CLIENTS/
    METASP-Construcoes/      one folder per client (any niche); copy this 4-folder pattern for a new one
      01_brand/  02_voiceovers/film-002_architecture/  03_source-assets/  04_deliveries/film-002_architecture/
  03_REFERENCE_LIBRARY/      niche-independent
    videos-to-reverse-engineer/  audio-references/  tutorial-studies/  research-exports/
  04_ARCHIVE/                superseded files, never delete
```
## Files (id — sha256 first 12 where known)
| Folder | File | id | Needed for |
| --- | --- | --- | --- |
| 02_CLIENTS/METASP/01_brand | metasp_logo_ORIGINAL_owner-supplied_IMG_1347.png | 1B8jZjw2gHj5OIgV2GmopH4pUKbIS9Faz (copy of owner's 1ocrup0IZUZsG9u32pfSdWnSH0eXobwun) | the ONLY logo allowed (owner rule) |
| ″ | metasp_logo-mark_agent-processed.png (f8987d232b51) / …wordmark-light_agent-processed.png (b1863fcd42ce) | 1c9qVhiLaS4_xskm_UT67v9MGd9dumZTl / 1NXCNk2LxRXhuP-taZ_jX2Hc8TgXnLzcx | same files as `projects/metasp-film-002/hf/assets/img/` |
| …/02_voiceovers/film-002_architecture | film002_VO_Keren_elevenlabs_v3.mp3 (caca5ffad2c5) | 1zL5274R20zTDS1-qPnCoAdNdVe9DxJUn | rebuild film 002 → `ffmpeg -i x.mp3 -ar 48000 -ac 1 vo/keren.wav` |
| ″ | …Matheus… (effb39a437fa) | 1AuR4t_zPLmacZQ0VFd9rPe4qZxtMUzFb | ″ |
| ″ | …Raquel… (033bd3140af1) | 1S62lHINFrXP-nBaQjrHTTzliysBFb-MS | ″ |
| …/04_deliveries/film-002_architecture | metasp-film-002_keren_9x16_small.mp4 (d1b406b4e919) | 15YPWAprpEIU60ajlXoUrOqXtrSiFTL63 | approved Phase-0 baseline (A/B vs Phase 1) |
| ″ | …matheus… (3532b86685be) | 1ClDEneColJOL23qtiRosHcedfAwREhO0 | ″ |
| ″ | …raquel… (ccac613ac73b) | 1yWU5dAbZkpExCUWeGZt_f-FkQyKi9J2O | ″ |
| 03_REFERENCE_LIBRARY/videos-to-reverse-engineer | ref-highlevel-events_reference_promo.mp4 (5c66aca0db1f) | 10FbDKYVlofSRJ3V6HuJC_rqH345VagCa | `projects/ref-highlevel-events-001`, `tools/reverse` |
| …/audio-references | perplexity_ref_master.m4a (4a48db4e4fcb) | 1x9NMvJmXokY3D5n_vg02XTwGJd_f2p5x | metric baseline for `tools/sound/synth_lib.py` |
| …/tutorial-studies | manus_step1_transcripts_all14.zip (2b9b31fbcca4) | 1R8sKSbG8FDYj-l0gjC_cawUOEcLYTCtd | = `training/inbox/youtube-study-2026-12-16/` |
| ″ | manus_step2_analysis_and_synthesis.zip (fdd558c23aa3) | 1DY29CQTR8ffkRgjlec9D3iefbIPIEnUr | ″ |
| ″ | manus_youtube_step1_14_videos_owner-upload.zip | 1LDbZhJULjIhkfUmmJQvpQgOTdD4fFojE (copy; original `youtube_step1_14_videos.zip` id 1k37FRwU6DaJjyot4oxp_WiboDAQ-i_46 stays in root, owner may delete) | earlier Manus step-1 output, not yet diffed against the other zips |
Not stored: `perplexity_ref_premaster_float.wav` (7.7 MB > connector limit) → regenerate `python3 -I training/inbox/perplexity_sound_ref_mix.py`.
## 04_Projects — the owner's COMPLETED projects (REAL assets; use these, never self-made stand-ins) — added 2026-12-18
Folder `04_Projects` id `1SljbKs1ghNrLVBY3EnqaFwaPJr2gc4s2` (owner link). Read-only for us unless asked.
| Project | Folder id | What it is |
|---|---|---|
| **P0 Catedral** | `1ROWQWPaLajGTKmZwbWDpNbBatZb3K8_T` | A-frame church. Subfolders: 01 Desenhos técnicos (PDF e DXF) `1lC54ePokRJc2L04X0yUfyckY3n8fCjcP` · 02 Folhas individuais (PDF) `1miJ7WCz0AfkmmOYr0q1GKRklT-sPzmiK` (01_planta_baixa `1q0qLcefu-gq0uxJ6sr4h6wy6znZBO3QH`, 02_planta_humanizada `1s0gKPJ7z6sDnSXdEWdUI2kEQLQce5xje`, 03_planta_cotagem `1yJtoc4xUJpdVVEkaX_mnCpKIYFoj1A_a`) · 03 Modelo 3D (DXF, IFC, GLB, OBJ) `1BPrhWEemHkLv8RAS376bg6xo9FMsJYbh` · 04 Renders `1wT2BHvESsmL0EkMC9VmPtM0lkWoPSg2D` (render_p07 `1ZoyZIYdzrq15xnQWYqd69z6zj6-9zSF7`, render_p11 `1s4_seMe1GF0KrtIEvV0sNwuudmWbFoSk`, render_p13 `1_XNGpO2DL8OvYjspLdCmHBNHdewJku4R`, render_p16 `1-ZqyT3GNBlfDrMycdyrweufVby1ANQlj`, render_interior `1BtwKDFcpUcBL5jdbYkUW30T6uMkUpPty`, +more on page 2) · 06 For socials `11ZKk8doko_bYZK8ccicx1afkEEE9qgv2` (P0_E1..E5.jpg) |
| **P1 Residencial** | `1mt_mGWdeFAQ989Li9RkpJPaElRnMw0vF` | Single-storey house, mono-pitch roofs, timber ceiling, pool. 01 Desenhos técnicos `1jiMjDS367iBJe97dGwAaJLT6IokpbkPE` · 02 Folhas individuais (PDF) `1qedmj1m3t64o7hjWL_nyMi1-uUGg1jdh` (01_planta_baixa `1XabGTpP4Zw2jarbGPVIUjlhsolC5vlnf`, **02_planta_humanizada `1N9z8J8bJPndxk8ydmnab-93qGI3C1bpd`**, 03_planta_cotagem `1knmcR7TD1h6-bXZ9SPisGvjtGKeNuyzm`, 04_planta_locacao_cobertura `1lhc3qiVCUbY20br50PrDFoV_GqemrGw6`, 09_planta_instalacoes_electricas `1EtEmvp3tClFI4JnbvQMrpkKdRE0Pp24h`, 10_piscina_planta `1hHULKeicfOzgQF-wUD5s2ouh9W74PkH4`) · 04 Renders `1wQpMxmrzha2VLFCw4KtuQ5ARot-W1-4U` (E1 `148M_dAWVXYnr1pocjQxynLxm1H2O5xOo` alçado norte, E2 `1SFsa1ERlxh_DGHi3oWuMFonB4AG3NN8k`, E3 `1DInAgAOeV2qqodP7RdU22lD6Y3cban2f`, E4 `1e_wSPpA-Uhsz8ijKvrIkydk3SMwBTJtg`, I1 `1bVw7nvgBhimYqmGbqQLzrZpHmTjxkT79` interior sala, +more on page 2) · 05 Demonstrativo (catálogo) `19bRZF3gC0oEhJi3vVz3Pxv9DDrLiuHBU` · 06 For socials `1T_qWyWbpRVg85dYSz0meEB40GOnPi-5C` |
| ~~ADD - apagar estes (ficheiros desactualizados)~~ | `1Q9njZxMzjpbhAlFPF2JQ4QJKrK_c41ba` | **OUTDATED files the owner marked for deletion: NEVER use.** |
Facts learned from the real files: renders are 1920×1280 (P1) / 1284×1283 (P0 p13); they have **burned-in** top-left label ("E1 · Alçado norte"), bottom-left disclaimer "ESTUDO PRÉVIO – NÃO VÁLIDO PARA CONSTRUÇÃO" and a bottom-right logo glyph → crop them out of framed shots or keep the disclaimer visible via our own badge; large empty ground area in the lower half → crop to content. Plans are vector PDFs → `pdftoppm -r 200 -png`. Downloads via the Drive tool land in `/root/.claude/projects/.../tool-results/*.jpg|pdf` (copy to scratchpad).

## 05_TEMPLATES (id `1vs8ZVAh75n6bKYtcikUNXWwJl_InNyb0`, under the V agent root) — added 2026-12-18
| File | Drive id | Notes |
|---|---|---|
| metasp_templates_source_2026-12-18.zip (3.3 MB) | `1ADNukclshO0ogUEGdPCM5RZ80-lPv1NU` | source pack: templates/project-explainer + templates/showcase + toolkit/motion|fonts|blender + tools (asset_intake, align_words, track_pin) + knowledge 17–19. No renders/assets. Repo is the source of truth. |
| project-explainer_casa-catalogo_9x16_preview.mp4 (3.7 MB) | `1AZsxDJALIgXhNXiR9Ow_fxEpAKt7EOm5` | 28 s, real P1 renders + catalog plan; no audio yet |
| …_1x1_preview.mp4 (2.7 MB) | `1QcL2f1fhFyj1R6Yn1J2nrFaX71P9YOop` | ″ |
| …_4x5_preview.mp4 (3.0 MB) | `1FUUKuZgQrU747hFpsKSKBPm9FCwBWgiX` | ″ |
| …_16x9_preview.mp4 (4.6 MB) | `1u2uyJ6oNy8uBSp6x3YpPj-pcXySjO7m6` | ″ (renders full-bleed + lower thirds) |
| showcase_explainer-3d_9x16_preview.mp4 (1.6 MB) | `1dFJ04mkVw_e2cZhytafrDIC-e6qPPqZb` | 14 s, Blender mograph elements (coin, bars, device, check) + overlays + captions; checked, 0 errors |

## Folder ids
root 164ex8WMZqphDWaapnoYFGXCdb2VfdB1I · 01_INBOX 1TGZBGx2HFt6DsiyGz8YVTWK--M5Sf08W · 02_CLIENTS 1mL1Yrf1EifDt6ClH3Zkbf90wzvfnZ-qx · METASP 10VhpPzWbg4_EE1BMQEg7g-qLElYEwNux (01_brand 1ABwIZmjAqGI3PHpmKyRzjUIi-Hp89Bsx, 02_voiceovers 1qHHvbLiCgIXxYFBrdgVeskOlI_Mv0DJz → film-002 1J-qP2q7PYuoR1Xa5Nq3_7ojHS1IGiE21, 03_source-assets 1WeQwVs6QBO8hIwwua01b63dKB9YZCo4Y, 04_deliveries 1d7fhf24lYGXKPFVyMqzmV7cILbpPjW7w → film-002 1hKS_ovJq4dTH8SHvehAK88ff85AWOgmV) · 03_REFERENCE_LIBRARY 1bt046RqUq90NUNLhPIxHY8OM1Sk7b2KW (videos-to-reverse-engineer 16wVMYLPvA3BeqML0Fhlnloi6Ybs-3B1Y, audio-references 1WOYZqmtKLYrZ-shkSqSCEMC4gbR34YB3, tutorial-studies 1ESSIftzXncyeDQ-C8BQiO_JQBOQWmLW1, research-exports 1PdgHfdlBgr6iJBHWXuKCjOMGbcmvTLxj) · 04_ARCHIVE 1LZs6XncxxTLjAWGWPDvJz3zevX_8eTiT.
## Procedures
- **Inbox triage (every session start):** `search_files parentId='1TGZBGx2HFt6DsiyGz8YVTWK--M5Sf08W'` → for each file: identify (download+inspect), move (`update_file parentId` if movable, else `copy_file` into place) to the right folder, rename to the convention `<client>_<project>_<what>_<variant>_<aspect>_<length>.<ext>`, add a row above + `drive_map.json`, append a line to `01_INBOX/_processed-log.txt`, text-ify anything the agent needs (store in git under `training/inbox/`).
- **New client:** create `02_CLIENTS/<Name>/{01_brand,02_voiceovers,03_source-assets,04_deliveries}`, add `memory/brands/<name>.md`, rows here.
- **After every delivered film:** upload the light mp4 to `04_deliveries/<film>/`, VO takes to `02_voiceovers/<film>/`, rows here. Upload trick: copy file to the scratchpad, `base64Content: "sha256:<hex>:<abs path>"`, `disableConversionToGoogleType:true`; limit ≈ 7.5 MB per call.

## P1 promo — 3 proposals (2026-12-18), in `05_TEMPLATES` (9:16 previews, picture + synthesised music/SFX, NO voice yet)
- A "Luz" — `1c9ZK-sXU3d4aiEZjcPOzuYSczmyNekxZ` (6.0 MB)
- B "Do traço à obra" — `1Skc7A87pPSgAep1E-dVuyaLc1aXqfDVk` (7.0 MB)
- C "Ritmo" — `1X1MJ2sA_Aug6JwU6aZLX5b5_GEYbvvUs` (6.8 MB)
Rebuild: `projects/p1-promo-casa-catalogo/` (`make_proposals.py`, `make_sound.py`, `proposals.md`, `log.md`). Voice file "Humpata 9.m4a" NOT yet received (only its transcript).

## P1 promo — FINAL 9:16 with the owner's voice "Humpata 9" (2026-12-18), in `05_TEMPLATES` (supersede the no-voice previews above)
- A "Luz" — `1tXba5oriopYSJi8Hmc03qz4DgUOeCh-O` (6.6 MB) · B "Do traço à obra" — `18TU5WcsJcH-sxjOwa_ERv2HZ-PMeFPCB` (5.4 MB) · C "Ritmo" — `1vbPCi-dvqEvk72FOA8HreTYvYkw6r3FZ` (6.7 MB). All -14.3 LUFS, TP -1.3..-1.5 dBTP.
