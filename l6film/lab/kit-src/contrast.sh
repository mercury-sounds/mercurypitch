#!/bin/bash
# The contrast of every settled label: HyperFrames' WCAG AA pass (check --at, up to five times a run) on each kit
# lab's project (lab/kit-<name>/proj, written by tools/lab.mjs), at the times its labels stand settled. Writes
# lab/kit-<name>/contrast.json and one line a page to lab/kit-probe/CONTRAST.txt. Run from the film's root inside the heavy helper:
#   $S/bin/heavy bash lab/kit-src/contrast.sh [name ...]
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
declare -A T=(
  [tune]=1.5,3.5,4.5,5.5,6.5
  [open]=3.0
  [stairs]=1.5,3.5,5.0
  [gap]=3.2
  [specimen]=1.9,2.5,3.5,4.5,7.25
  [mixup]=0.9,1.5,2.9
  [board]=0.5,1.5,2.9,3.5
  [guide]=0.5,1.95,3.5
  [turn]=0.5,1.95,2.5,3.5,5.5
  [recap]=1.6,2.7,3.5,4.3
  [column]=1.95,3.45,4.2,6.45
  [frame0]=0.0
  [lift]=2.5,7.5
  [coldopen]=0.2,1.7
  [swap]=0.4,1.0
)
names=("$@"); [ ${#names[@]} -eq 0 ] && names=(tune lift open coldopen stairs gap specimen mixup board guide turn recap column frame0 swap)
[ $# -eq 0 ] && : > lab/kit-probe/CONTRAST.txt      # a full run starts the summary again; a partial run replaces its pages' lines
touch lab/kit-probe/CONTRAST.txt
for n in "${names[@]}"; do
  d=lab/kit-$n
  [ -d "$d/proj" ] || { echo "$n: no lab/kit-$n/proj (render its stills first)"; continue; }
  awk -v n="$n:" 'index($0, n) == 1 { skip = 1; next } skip && /^ / { next } { skip = 0; print }' lab/kit-probe/CONTRAST.txt > lab/kit-probe/CONTRAST.tmp && mv lab/kit-probe/CONTRAST.tmp lab/kit-probe/CONTRAST.txt
  npx --yes hyperframes@0.8.97 check "$d/proj" --at="${T[$n]}" --json > "$d/contrast.json" 2> "$d/contrast.err"
  python3 -I -c "
import json, sys
s = open('$d/contrast.json').read(); d = json.loads(s[s.index('{'):]); c = d.get('contrast', {})   # a media line may come first
bad = [f for f in c.get('findings', [])]
print('$n: contrast', c.get('passed'), 'of', c.get('checked'), 'pass at ${T[$n]};', len(bad), 'findings; lint', d['lint']['errorCount'], 'errors; layout', d['layout']['errorCount'], 'errors')
for f in bad[:12]: print('   ', json.dumps(f)[:300])
" | tee -a lab/kit-probe/CONTRAST.txt
done
