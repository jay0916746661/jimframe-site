#!/bin/bash
# stage.sh "訊息" 42 43 ... → 複製 S1 配樂版到 js2、commit、push
msg=$1; shift; cd /home/claude/js2; mkdir -p social/media/theguitarstory101
for e in "$@"; do f=$(ls /home/claude/s1g/out/六弦101_EP${e}_*_S1_配樂版.mp4) && cp "$f" social/media/theguitarstory101/gs_ep$e.mp4; done
git add --sparse social/media/theguitarstory101/ && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -q -m "$msg

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_014b4MV9KbE2jydwfvx86pzF" && git show --stat HEAD | tail -1 && /home/claude/s1g/push.sh
