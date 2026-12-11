#!/bin/bash
# The contrast of every settled label in group A's scenes: HyperFrames' WCAG AA pass (check --at, up to five times a
# run) on each scene's lab project (lab/<scene-id>/proj, written by tools/lab.mjs for the whole scene), at the times
# its labels stand settled. Writes lab/<scene-id>/contrast-<n>.json and a line a run to lab/<scene-id>/CONTRAST.txt.
#   bash lab/s01-cold-open/contrast.sh [scene-id ...]        (each check goes through the heavy helper)
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
declare -A T=(
  [s01-cold-open]="3.0,7.5,11.7,20.0,22.0 29.9,31.2,35.5,38.9,39.5"
  [s02-title]="1.6,2.3"
  [s03-promise]="0.9,2.0,4.5,7.5,8.75"
  [s04-recall]="3.9,5.5,9.5,11.6,13.3 16.5"
)
names=("$@"); [ ${#names[@]} -eq 0 ] && names=(s01-cold-open s02-title s03-promise s04-recall)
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
