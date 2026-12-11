#!/bin/bash
# sheet.sh <clip> <t0> <t1> <step_frames> <cols> <tile_w> <out.jpg> [crop=w:h:x:y]
clip=$1; t0=$2; t1=$3; step=$4; cols=$5; tw=$6; out=$7; crop=${8:-}
fps=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$clip" | awk -F/ '{print $1/$2}')
n0=$(python3 -c "print(round($t0*$fps))"); n1=$(python3 -c "print(round($t1*$fps))")
cnt=$(( (n1 - n0) / step + 1 )); rows=$(( (cnt + cols - 1) / cols ))
vf="select='between(n\,$n0\,$n1)*not(mod(n-$n0\,$step))'"
[ -n "$crop" ] && vf="$vf,crop=$crop"
vf="$vf,scale=$tw:-2,drawtext=text='%{pts\:flt}':x=6:y=6:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.6,tile=${cols}x${rows}"
ffmpeg -v error -y -i "$clip" -vf "$vf" -frames:v 1 -fps_mode passthrough -q:v 3 "$out"
echo "$out: $cnt frames, ${cols}x${rows}"
