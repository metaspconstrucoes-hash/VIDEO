#!/bin/bash
# mix_vo.sh — final mix: recorded VO (lead) + music bed (sidechain-ducked by the voice) + SFX bus -> loudness-normalised AAC muxed onto the picture.
# usage: mix_vo.sh PICTURE.mp4 VO.(m4a|wav) BED.wav SFX.wav OUT.mp4 [BED_DB=-3]
#  voice chain: HPF 70 Hz, gentle 2.5:1 compression, presence +1.5 dB @3 kHz;  bed: extra duck 4:1 keyed by the voice;  SFX: -0;  final: loudnorm I=-14 LUFS, TP -1.5 (social).
#  The VO is never time-stretched: the picture was cut to its timestamps (align with tools/align_words.py and re-time spec["words"] if the real file differs from the transcript).
set -e
PIC=$1; VO=$2; BED=$3; SFX=$4; OUT=$5; BG=${6:--3}
ffmpeg -y -v error -i "$PIC" -i "$VO" -i "$BED" -i "$SFX" -filter_complex "
[1:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=3,equalizer=f=3000:t=q:w=1:g=1.5,asplit=2[vo][vk];
[2:a]volume=${BG}dB[bed0];[bed0][vk]sidechaincompress=threshold=0.03:ratio=4:attack=15:release=350[bed];
[3:a]aresample=48000[sfx];
[vo][bed][sfx]amix=inputs=3:normalize=0:duration=longest,loudnorm=I=-13.5:TP=-1.5:LRA=9,aresample=48000[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$OUT"
echo "mixed -> $OUT"; ffmpeg -v info -nostats -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|LRA:|Peak:)" | tr '\n' ' '; echo
