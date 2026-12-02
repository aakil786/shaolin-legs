#!/usr/bin/env bash
# Build a timestamped contact sheet (1 frame / 2 s) for each chapter.
set -euo pipefail
VID=/home/aakil/workout-guide/dl/video.webm
OUT=/home/aakil/workout-guide/work
mkdir -p "$OUT"
# name start end(seconds)
while read -r name start end; do
  ffmpeg -nostdin -loglevel error -y -ss "$start" -to "$end" -i "$VID" \
    -vf "fps=1/2,scale=320:-1,drawtext=text='%{pts\:hms\:${start}}':x=5:y=5:fontsize=22:fontcolor=yellow:box=1:boxcolor=black,tile=6x6" \
    -frames:v 1 "$OUT/sheet_${name}.jpg"
done <<'EOF'
rooster_test 53 89
bow 89 155
empty 189 252
drop 252 314
kick 323 389
plum 389 453
golden 453 522
EOF
ls -la "$OUT"
