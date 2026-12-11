#!/bin/bash
# Fix round (LEAD-ANSWERS 131): the times moved to the new beats (12d zoomed at 26.15, the card whole at 45.0, 13b after "note?" at 9.5).
# Group E's copy (lab/s12-recap/contrast.sh) of group D's lab/s10-sing/contrast.sh: the contrast of every settled label in
# group E's scenes:
# HyperFrames' WCAG AA pass (check --at, up to five times a run) on each scene's lab project (lab/<scene-id>/proj,
# written by tools/lab.mjs for the whole scene), at the times its labels stand settled. Writes
# lab/<scene-id>/contrast-<n>.json and a line a run to lab/<scene-id>/CONTRAST.txt.
#   bash lab/s12-recap/contrast.sh [scene-id ...]        (each check goes through the heavy helper)
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
declare -A T=(
  [s12-recap]="12.1,26.15,42.4,55.4,69.9 5.5,45.0,47.5,66.2"
  [s13-next]="1.6,3.5,5.2,8.5,9.5" [s14-end]="1.3,3.0,6.1"
)
names=("$@"); [ ${#names[@]} -eq 0 ] && names=(s12-recap s13-next s14-end)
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
