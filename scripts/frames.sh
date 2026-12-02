#!/usr/bin/env bash
# Extract full-res candidate frames: <outname> <timestamp-seconds>
set -euo pipefail
VID=/home/aakil/workout-guide/dl/video.webm
OUT=/home/aakil/workout-guide/work/raw
mkdir -p "$OUT"
while read -r name t; do
  [ -z "$name" ] && continue
  ffmpeg -nostdin -loglevel error -y -ss "$t" -i "$VID" -frames:v 1 -q:v 2 "$OUT/$name.png"
done < "$1"
# overview sheet of everything extracted, labelled
ffmpeg -nostdin -loglevel error -y -pattern_type glob -i "$OUT/*.png" \
  -vf "scale=480:-1,tile=3x8" -frames:v 1 /home/aakil/workout-guide/work/picks.jpg
ls "$OUT"
