#!/usr/bin/env bash
# usage: bash evals/run_gate.sh file.mp4 [platform]   — delivery gate: QC + audio QA + loudness
set -u
f="${1:?file}"; p="${2:-reels}"; rc=0
python3 tools/qc.py "$f" --platform "$p" || rc=1
python3 tools/audio_qa.py "$f" --platform "$p" | python3 -c "import sys,json;j=json.load(sys.stdin);print('audio_qa',j['overall']);[print('  FAIL',c['check'],c['value'],c['threshold']) for c in j['checks'] if c['result']=='FAIL']" || rc=1
bash tools/hooks/loudness_gate.sh "$f" || rc=1
[ $rc -eq 0 ] && echo "GATE PASS" || echo "GATE FAIL"; exit $rc
