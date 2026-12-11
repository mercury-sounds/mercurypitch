#!/bin/bash
# The pass on rendered pixels (LEAD-ANSWERS 104): S1 from 39.5 to its end and S2's first second, joined at 60 fps,
# each from its own lab clip (lab/<scene>/clip-60.mp4, written by prove.sh); measure.py on the join, two frame-exact
# dense sheets, and the frame's mean luma frame by frame.
#   bash lab/s01-cold-open/pass.sh          (measure.py goes through the heavy helper)
# Writes lab/s01-cold-open/clip-pass-s1-s2-60.mp4 (132 frames: film 39.50 to 41.70), measure-clip-pass-s1-s2/,
# dense-pass/ and LUMA-PASS.txt.
set -e
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
M=${MEASURE:-/home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer/scripts/measure.py}
d=lab/s01-cold-open
out=$d/clip-pass-s1-s2-60.mp4
ffmpeg -hide_banner -loglevel error -y -ss 39.5 -i "$d/clip-60.mp4" -t 1.0 -i lab/s02-title/clip-60.mp4 \
  -filter_complex "[0:v]setpts=PTS-STARTPTS[v0];[1:v]setpts=PTS-STARTPTS[v1];[0:a]asetpts=PTS-STARTPTS[a0];[1:a]asetpts=PTS-STARTPTS[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" -r 60 -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k "$out"
rm -rf "$d/measure-clip-pass-s1-s2" "$d/dense-pass"
"$S/bin/heavy" python3 "$M" render "$out" --out "$d/measure-clip-pass-s1-s2" > /dev/null 2>&1
"$S/bin/heavy" python3 "$M" dense "$out" --out "$d/dense-pass" --at 0.75,1.45 --window 0.7 --fps 60 > /dev/null 2>&1
{
  echo "# The frame's mean luma through the pass, 60 fps (lab/s01-cold-open/luma.py on clip-pass-s1-s2-60.mp4)"
  echo "# film time, mean luma (0 to 255, Rec. 709 on the encoded values), change from the frame before"
  echo "# S1 to 40.683; S2 from 40.700 (the cut)"
  python3 -I "$d/luma.py" "$out" --t0=39.5
} > "$d/LUMA-PASS.txt"
grep -h "Inside the film\|Final hold" "$d/measure-clip-pass-s1-s2/summary.md"
tail -1 "$d/LUMA-PASS.txt"
ls -la "$out"
