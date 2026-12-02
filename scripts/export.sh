#!/usr/bin/env bash
# Export final frames as phone-sized JPEGs into site/img, plus a check sheet.
set -euo pipefail
VID=/home/aakil/workout-guide/dl/video.webm
OUT=/home/aakil/workout-guide/site/img
mkdir -p "$OUT"
while read -r name t; do
  [ -z "$name" ] && continue
  ffmpeg -nostdin -loglevel error -y -ss "$t" -i "$VID" -frames:v 1 -vf "scale=960:-1" -q:v 4 "$OUT/$name.jpg"
done < "$1"
ffmpeg -nostdin -loglevel error -y -pattern_type glob -i "$OUT/*.jpg" \
  -vf "scale=360:-1,tile=3x7" -frames:v 1 /home/aakil/workout-guide/work/final_check.jpg
du -sh "$OUT"
