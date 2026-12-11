#!/bin/bash
# Group B's fix round: frame-exact stills by snapshot (no hosts: trap 5) into lab/<scene>/fix/<set>/, through the heavy
# helper. A still of the same name already in lab/<scene>/ is set aside first and put back after, so nothing there is
# overwritten. Run from the film's root:  bash lab/s05-shape/fix-snap.sh <scene> <set> <t,t,...>
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
n=$1; set=$2; times=$3
out=lab/$n/fix/$set; stash=lab/$n/fix/.stash-$$; mkdir -p "$out" "$stash"
names=(); for t in ${times//,/ }; do names+=("$(printf 'still-%.2f.png' "$t")"); done
for f in "${names[@]}"; do [ -f "lab/$n/$f" ] && mv "lab/$n/$f" "$stash/$f"; done
$S/bin/heavy node tools/lab.mjs "$n" "$times" 2>&1 | grep -E "rror" || true
for f in "${names[@]}"; do [ -f "lab/$n/$f" ] && mv "lab/$n/$f" "$out/$f"; done
for f in "$stash"/*.png; do [ -f "$f" ] && mv "$f" "lab/$n/$(basename "$f")"; done
rmdir "$stash"
echo "$n $set: $(ls "$out" | wc -l) stills in $out"
