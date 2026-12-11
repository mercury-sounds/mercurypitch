#!/bin/bash
# The contrast of every settled label in group C's scenes (after group A's lab/s01-cold-open/contrast.sh):
# HyperFrames' WCAG AA pass (check --at, up to five times a run) on each scene's lab project (lab/<scene-id>/proj,
# written by tools/lab.mjs for the whole scene), at the times its labels stand settled. Writes
# lab/<scene-id>/contrast-<n>.json and a line a run to lab/<scene-id>/CONTRAST.txt.
#   bash lab/s08-swap/contrast.sh [scene-id ...]        (each check goes through the heavy helper)
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
declare -A T=(
  [s08-swap]="0.05,4.8,15.3,21.0,30.85 37.8,42.4,43.0,51.0,53.0 56.5,61.5,64.5,67.8"
  [s09-names]="0.05,4.5,13.2,19.0,26.8 30.2,33.5,40.3,42.0,44.0 47.8,49.5,53.6,54.0,58.0 60.7"
)
names=("$@"); [ ${#names[@]} -eq 0 ] && names=(s08-swap s09-names)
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
