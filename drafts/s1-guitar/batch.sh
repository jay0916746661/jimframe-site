#!/bin/bash
# batch.sh 41 42 ... → 等對時檔、出縮圖、跑全流程
mkdir -p /home/claude/s1g/sheets
for e in "$@"; do
  until [ -f /home/claude/g3/out/ep${e}_s1timing.json ] && [ -f /home/claude/g3/out/ep${e}_voice.wav ]; do sleep 20; done
  sleep 3
  python3 auto.py $e thumbs sheets/s$e.jpg > /dev/null 2>&1 || echo "FAIL thumbs $e"
  ./auto_ep.sh $e 2>&1 | grep -E "^ok|FAIL|Error" | tail -2
done
echo BATCHDONE
