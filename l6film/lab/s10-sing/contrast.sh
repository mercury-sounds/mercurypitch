#!/bin/bash
# Group D's copy (lab/s10-sing/contrast.sh) of group C's lab/s08-swap/contrast.sh: the contrast of every settled label in
# group D's scenes:
# HyperFrames' WCAG AA pass (check --at, up to five times a run) on each scene's lab project (lab/<scene-id>/proj,
# written by tools/lab.mjs for the whole scene), at the times its labels stand settled. Writes
# lab/<scene-id>/contrast-<n>.json and a line a run to lab/<scene-id>/CONTRAST.txt.
#   bash lab/s10-sing/contrast.sh [scene-id ...]        (each check goes through the heavy helper)
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
declare -A T=(
  [s10-sing]="0.05,3.2,12.3,16.0,21.9 24.0,28.7,30.5"
  [s11-your-turn]="2.1,5.5,7.0,14.0,19.5 22.5,26.0,27.0,29.0,33.2 34.0,41.0,44.0,48.0,51.3 56.6,58.0"
)
names=("$@"); [ ${#names[@]} -eq 0 ] && names=(s10-sing s11-your-turn)
for n in "${names[@]}"; do
  d=lab/$n
  [ -d "$d/proj" ] || { echo "$n: no $d/proj"; continue; }
  : > "$d/CONTRAST.txt"
  i=0
  for at in ${T[$n]}; do
    i=$((i + 1))
    "$S/bin/heavy" npx --yes hyperframes@0.8.97 check "$d/proj" --at="$at" --json > "$d/contrast-$i.json" 2> "$d/contrast-$i.err"
    python3 -I -c "
import json
s = open('$d/contrast-$i.json').read(); d = json.loads(s[s.index('{'):]); c = d.get('contrast', {})
bad = c.get('findings', [])
print('$n: contrast', c.get('passed'), 'of', c.get('checked'), 'pass at $at;', len(bad), 'findings; lint', d['lint']['errorCount'], 'errors,', d['lint']['warningCount'], 'warnings; layout', d['layout']['errorCount'], 'errors,', d['layout'].get('totalIssueCount'), 'issues; runtime', d['runtime']['errorCount'], 'errors')
for f in bad[:12]: print('   ', json.dumps(f)[:300])
for f in d['layout'].get('findings', [])[:12]: print('    layout', json.dumps(f)[:300])
" | tee -a "$d/CONTRAST.txt"
  done
done
