#!/bin/bash
# Group B's clips, cut from each scene's whole 60 fps render (lab/<scene>/clip-60fps.mp4, lab/s05-shape/render-b.sh):
# the 60 fps windows of each move and signature moment, the 30 fps draft (every second frame of the 60 fps render: the
# same sample times a 30 fps render takes) whole or in parts of 40 s or less, and measure.py on every one.
# Run from the film's root:  bash lab/s05-shape/cut-b.sh [scene ...]
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
MEASURE=/home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer/scripts/measure.py
# name:from:to (scene seconds)
declare -A WIN=(
  [s05-shape]="grow:4.0:6.0 sweep:5.4:8.7 sung:15.7:20.3 stretch:25.0:27.2 trace:32.2:35.4"
  [s06-far]="shrink:2.2:3.9 panel:12.0:17.5 push:17.2:25.7 pull:27.2:30.4 leap:30.1:32.6 travel1:36.1:37.6 travel2:41.3:42.8 travel3:44.0:46.6"
  [s07-slide]="rise:2.2:3.6 7e-7h:15.6:37.4 arrows:27.0:30.6 visits:52.3:54.9"
)
declare -A PARTS=(
  [s05-shape]=""
  [s06-far]="part1:0:27.4 part2:27.4:54.365"
  [s07-slide]="part1:0:33.4 part2:33.4:59.715"
)
ENC="-c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k"
names=("$@"); [ ${#names[@]} -eq 0 ] && names=(s05-shape s06-far s07-slide)
for n in "${names[@]}"; do
  d=lab/$n; raw=$d/clip-60fps.mp4
  [ -f "$raw" ] || { echo "$n: no $raw"; continue; }
  for w in ${WIN[$n]}; do
    IFS=: read nm a b <<<"$w"
    ffmpeg -hide_banner -loglevel error -y -ss "$a" -i "$raw" -t "$(python3 -c "print($b-$a)")" $ENC "$d/clip-60-$nm.mp4"
    $S/bin/heavy python3 $MEASURE render "$d/clip-60-$nm.mp4" --out "$d/measure-60-$nm" >/dev/null 2>&1
    echo "$n clip-60-$nm.mp4 ($a to $b s): $(grep -m1 'Inside the film' $d/measure-60-$nm/summary.md)"
  done
  # the 30 fps draft: every second frame of the 60 fps render, the sample times a 30 fps render takes (all three)
  ffmpeg -hide_banner -loglevel error -y -i "$raw" -vf "select='not(mod(n\,2))',setpts=N/30/TB" -r 30 $ENC "$d/clip-30fps.mp4"
  for w in ${PARTS[$n]}; do
    IFS=: read nm a b <<<"$w"
    ffmpeg -hide_banner -loglevel error -y -ss "$a" -i "$d/clip-30fps.mp4" -t "$(python3 -c "print($b-$a)")" $ENC "$d/clip-30fps-$nm.mp4"
  done
  for c in clip-30fps clip-60fps; do
    [ -d "$d/measure-$c" ] && [ "$d/measure-$c/summary.md" -nt "$d/$c.mp4" ] && continue
    $S/bin/heavy python3 $MEASURE render "$d/$c.mp4" --out "$d/measure-$c" >/dev/null 2>&1
    echo "$n $c.mp4: $(grep -m1 'Inside the film' $d/measure-$c/summary.md)"
  done
done
