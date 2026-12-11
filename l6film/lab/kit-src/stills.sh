#!/bin/bash
# Every kit lab's stills through tools/lab.mjs (HyperFrames snapshot), one page after another, and the clips
# the brief asks for (each a short window through tools/lab.mjs --clip). Run from the film's root inside the
# heavy helper:  $S/bin/heavy bash lab/kit-src/stills.sh [name ...]
# A page with the hosts' passes (hosts) is proven from its clip's stills: a snapshot does not show a video.
set -e
export MIX=none
declare -A T=(
  [tune]=0.5,1.5,2.5,3.5,4.5,5.5,6.5,7.5,8.5,9.5,10.5,11.5
  [stairs]=0.6,1.5,3.0,3.5,5.0,6.5
  [gap]=0.25,1.0,2.4,3.2
  [specimen]=0.5,1.2,2.0,3.3,3.55,3.7,3.85,4.2,4.85,5.1,5.6,6.35,6.8,7.0,7.5,7.95,8.7,9.5
  [mixup]=0.5,1.5,2.5,3.5,5.0,6.0,6.6,7.3,8.5
  [board]=0.5,1.5,2.5,3.5,4.5,4.8,5.3,6.0
  [guide]=0.5,1.5,2.5,3.5,4.5,5.5,6.5,8.0,10.3,10.7
  [turn]=0.5,1.5,2.5,3.5,4.5,5.5
  [recap]=0.5,1.5,2.5,3.5,4.5,5.5,6.5
  [column]=0.5,1.5,2.5,3.5,4.5,5.5
  [swap]=0.4,0.56,0.62,0.69,1.0
)
# Lesson 6's fix round (LEAD-ANSWERS 71, 89): every module that moves is clipped at the film's 60 fps, 3 to 4 s (or its
# whole page), and each clip goes through measure.py (lab/kit-src/measure.sh); the room's long page too, and the
# column's carry and shrink (its page is stepped: four windows of film time). tune and frame0 are still pages
declare -A CLIP=(
  [lift]="--clip --full --fps=60 --stills=0.5,0.75,0.85,1.25,2.1,3.5,3.6,4.0,4.6,6.1,7.0,7.1,7.5"
  [room]="--clip --full --fps=60 --stills=0.2,1.5,2.8,3.2,3.6,8.0,8.1,12.2,16.4,18.1,22.5,26.82,29.4,29.7,29.9,33.1,36.5"
  [open]="--clip --full --fps=60 --stills=0.45,0.7,0.73,0.8,0.9,1.0,1.15,1.25,1.4,1.8,3.0,3.8,3.9,4.05,4.1,4.4,4.5,4.85,4.9,5.04,5.6"
  [coldopen]="--clip --len=0.7 --fps=60 --stills=0.2,0.45,0.65"
  [hosts]="--clip --full --fps=60 --stills=0.3,1.1,1.765,2.3,4.2,5.4,5.9,7.7,8.5,8.7,8.95,9.4,9.7,10.6,11.4"
  [specimen]="--clip --full --fps=60"
  [stairs]="--clip --len=3.5 --fps=60"
  [gap]="--clip --len=3.5 --fps=60"
  [guide]="--clip --from=5.5 --len=4 --fps=60"
  [turn]="--clip --from=4.0 --len=4 --fps=60"
  [mixup]="--clip --from=5.4 --len=3.2 --fps=60"
  [recap]="--clip --len=3 --fps=60"
  [board]="--clip --from=4.0 --len=3.5 --fps=60"
  [column]="--clip --len=2 --fps=60"
  [swap]="--clip --full --fps=60 --stills=0.56,0.62,0.69"
  [frame0]="--clip --len=1 --stills=0.0"
)
declare -A CLIP2=(
  [recap]="--clip --from=4.0 --len=3 --fps=60"
  [coldopen]="--clip --from=0.7 --len=3.2 --fps=60 --stills=1.7,2.7,2.95,3.15,3.25,3.3,3.4,3.8"
  [column]="--clip --from=4.5 --len=2 --fps=60"
)
names=("$@"); [ ${#names[@]} -eq 0 ] && names=(tune lift room open coldopen hosts stairs gap specimen mixup board guide turn recap column frame0 swap)
for n in "${names[@]}"; do
  [ -n "${T[$n]}" ] && { node tools/lab.mjs "kit:$n" "${T[$n]}" 2>&1 | grep -E "^still|rror" || true; }
  [ -n "${CLIP[$n]}" ] && { node tools/lab.mjs "kit:$n" ${CLIP[$n]} 2>&1 | grep -E "^clip|^still|rror" || true; }
  [ -n "${CLIP2[$n]}" ] && { node tools/lab.mjs "kit:$n" ${CLIP2[$n]} 2>&1 | grep -E "^clip|^still|rror" || true; }
done
