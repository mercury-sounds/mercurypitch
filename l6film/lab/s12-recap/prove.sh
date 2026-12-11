#!/bin/bash
# Group E's copy (lab/s12-recap/prove.sh) of group D's lab/s10-sing/prove.sh, unchanged but for this line.
# Group C's lab run for one scene (after group A's lab/s01-cold-open/prove.sh): the whole scene at 60 fps with its
# sound (the film's rate), the 30 fps draft as every second frame of it, stills taken from the clip (they show the
# hosts' own pass frames), the first and last frames, and measure.py on the 60 fps clip. Run from the film's root:
#   bash lab/s08-swap/prove.sh <scene-id> <still times, comma separated>
# Each heavy step goes through the scratchpad's heavy helper, one at a time (the ffmpeg steps too, since group E's polish).
set -e
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
M=${MEASURE:-/home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer/scripts/measure.py}
sid=$1; stills=$2
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1 MIX=voice
d=lab/$sid
"$S/bin/heavy" node tools/lab.mjs "$sid" --clip --full --fps=60 --stills="$stills" > "$d/render.log" 2>&1 || { tail -5 "$d/render.log"; exit 1; }
mv "$d/clip.mp4" "$d/clip-60.mp4"
"$S/bin/heavy" ffmpeg -hide_banner -loglevel error -y -i "$d/clip-60.mp4" -vf fps=30 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k "$d/clip-30.mp4"
"$S/bin/heavy" ffmpeg -hide_banner -loglevel error -y -i "$d/clip-60.mp4" -frames:v 1 "$d/clip-still-first.png"
"$S/bin/heavy" ffmpeg -hide_banner -loglevel error -y -sseof -0.03 -i "$d/clip-60.mp4" -update 1 -frames:v 1 "$d/clip-still-last.png"
"$S/bin/heavy" python3 "$M" render "$d/clip-60.mp4" --out "$d/measure-clip-60" > "$d/measure.log" 2>&1 || tail -5 "$d/measure.log"
grep -h "Inside the film\|Final hold" "$d/measure-clip-60/summary.md" || true
ls -la "$d"/clip-60.mp4 "$d"/clip-30.mp4
