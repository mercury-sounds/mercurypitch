#!/bin/bash
# fr.sh <clip> <out_prefix> <t...>  : exact frames by index as JPEG
clip=$1; pre=$2; shift 2
fps=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$clip" | awk -F/ '{print $1/$2}')
for t in "$@"; do n=$(python3 -c "print(round($t*$fps))"); ffmpeg -v error -y -i "$clip" -vf "select=eq(n\,$n)" -frames:v 1 -fps_mode passthrough -q:v 2 "${pre}-$t.jpg"; done
