# Drive — where the agent's big/binary files live (nothing lives only in chat)
Owner's folder: https://drive.google.com/drive/folders/164ex8WMZqphDWaapnoYFGXCdb2VfdB1I   (folder id `164ex8WMZqphDWaapnoYFGXCdb2VfdB1I`; private — do not publish)
Access: Google Drive connector (`search_files` with `'164ex8WMZqphDWaapnoYFGXCdb2VfdB1I' in ancestors`, `download_file_content`). Git holds text/scripts; Drive holds binaries (audio, video, PDFs, reference files).
Rule: whenever the agent receives a file in chat that a future session may need, (1) text/script → commit under `training/inbox/` or the right folder, (2) binary → upload to this Drive folder and add a row below, (3) record it in `memory/sources.md`.

| File (Drive title) | What | Source/date | Checksum (sha256 first 12) | Needed for |
| --- | --- | --- | --- | --- |
| film002_VO_Keren_elevenlabs_v3.mp3 (id 1zL5274R20zTDS1-qPnCoAdNdVe9DxJUn) | owner's ElevenLabs v3 take, voice Keren | owner, 2026-12-16 | caca5ffad2c5 | rebuild film 002 (`ffmpeg … vo/keren.wav`) |
| film002_VO_Matheus_elevenlabs_v3.mp3 (id 1AuR4t_zPLmacZQ0VFd9rPe4qZxtMUzFb) | take, voice Matheus | owner, 2026-12-16 | effb39a437fa | rebuild film 002 |
| film002_VO_Raquel_elevenlabs_v3.mp3 (id 1S62lHINFrXP-nBaQjrHTTzliysBFb-MS) | take, voice Raquel | owner, 2026-12-16 | 033bd3140af1 | rebuild film 002 |
| ref-highlevel-events_reference_promo.mp4 (id 10FbDKYVlofSRJ3V6HuJC_rqH345VagCa) | the owner's reference promo (HighLevel "Events", 41 s) | owner, 2026-12-16 | 5c66aca0db1f | re-run `tools/reverse` / `projects/ref-highlevel-events-001` |
| metasp-film-002_{keren,matheus,raquel}_9x16_small.mp4 (ids 15YPWAprpEIU60ajlXoUrOqXtrSiFTL63 / 1ClDEneColJOL23qtiRosHcedfAwREhO0 / 1yWU5dAbZkpExCUWeGZt_f-FkQyKi9J2O) | approved Phase-0 deliverables (quality baseline for A/B against Phase-1 sound) | agent, 2026-12-16 | d1b406b4e919 / 3532b86685be / ccac613ac73b | before/after comparison, parity test |
| perplexity_ref_master.m4a (id 1x9NMvJmXokY3D5n_vg02XTwGJd_f2p5x) | output of the Perplexity reference mix (−16.1 LUFS, 20 s) | owner, 2026-12-16 | 4a48db4e4fcb | listening/metric baseline for `tools/sound/synth_lib.py` |
| (not uploaded) perplexity_ref_premaster_float.wav, 7.7 MB | exceeds the connector's 10 MB request limit; regenerate with `python3 -I training/inbox/perplexity_sound_ref_mix.py` (deterministic, seed 7) | — | 67cb46dac393 | — |

Upload notes: the connector limit is ≈ 7.5 MB of file per call; reference uploads from `/root/.claude/uploads/` can fail, so copy the file to the scratchpad first and use `base64Content: "sha256:<hex>:<abs path>"`.
Licensed Mixkit audio is NOT stored (licence): re-fetch with `fetch.py`.
