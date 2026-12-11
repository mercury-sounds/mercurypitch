#!/bin/bash
# The kit edit's check (LEAD-ANSWERS 116, L.SPECIMEN.travel's optional duration): the same frames of every scene that
# calls L.SPECIMEN (s06-far, s07-slide), snapped before and after the edit, the scene files unchanged between.
# Run from the film's root:  bash lab/s06-far/fix/kit-snap.sh before|after
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
tag=$1; [ -n "$tag" ] || { echo "usage: kit-snap.sh before|after"; exit 2; }
declare -A AT=([s06-far]=30.0,36.4,42.1,45.5,46.0 [s07-slide]=1.0,2.6)
for n in s06-far s07-slide; do
  out=lab/s06-far/fix/kit-$tag/$n; mkdir -p "$out"
  $S/bin/heavy node tools/lab.mjs "$n" "${AT[$n]}" 2>&1 | grep -E "^still|rror" || true
  for t in ${AT[$n]//,/ }; do f=$(printf 'still-%.2f.png' "$t"); mv "lab/$n/$f" "$out/$f"; done
done
