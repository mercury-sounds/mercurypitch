#!/bin/bash
# Group B's clips: each scene whole at the film's 60 fps with its sound (MIX=voice), one render at a time through
# the heavy helper. Run from the film's root:  bash lab/s05-shape/render-b.sh [scene ...]
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1 MIX=voice
declare -A ST=(
  [s05-shape]=0.02,0.3,1.5,2.7,3.2,5.0,6.4,7.0,8.6,25.8,26.2,11.5,14.5,17.4,20.0,22.4,27.6,29.65,33.2,36.5,38.9,39.13
  [s06-far]=0.02,0.3,1.5,2.9,3.4,5.3,7.5,9.5,10.95,12.4,13.3,14.3,16.0,17.0,20.0,25.0,25.5,26.3,27.0,27.64,27.8,30.0,28.2,29.2,30.6,31.9,33.5,34.5,36.56,37.1,38.9,41.82,42.2,43.6,44.4,45.57,46.1,47.6,51.32,51.7,52.3,54.2,54.34
  [s07-slide]=0.02,0.3,1.5,2.8,3.6,5.0,7.3,10.0,11.1,13.2,14.5,16.16,17.5,18.63,19.6,20.4,21.08,23.5,26.5,28.4,28.6,29.9,30.0,31.58,32.5,33.2,34.04,34.7,35.7,35.92,36.5,38.0,42.0,42.96,44.6,45.4,47.1,50.3,52.6,53.1,53.705,54.2,54.6,56.0,58.2,59.0,59.69
)
names=("$@"); [ ${#names[@]} -eq 0 ] && names=(s07-slide s06-far s05-shape)
for n in "${names[@]}"; do
  echo "== $n $(date +%T)"
  $S/bin/heavy node tools/lab.mjs "$n" --clip --full --fps=60 --stills="${ST[$n]}" 2>&1 | grep -E "^clip|^still|rror|rendered in" || true
  [ -f "lab/$n/clip.mp4" ] && mv "lab/$n/clip.mp4" "lab/$n/clip-60fps.mp4"
  echo "== $n done $(date +%T)"
done
