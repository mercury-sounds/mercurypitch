#!/bin/bash
# Part B, step 2's checks on S12 to S14 with the final passes. Waits for run-B2.sh (its lock), then: the probes
# (lab/s12-recap/probe.mjs), clearance (tools/clearance.mjs), seek order on S13 and S14 (their gates changed),
# per scene the lab project (tools/lab.mjs --full), a fresh 60 fps draft clip with the frames cache in /dev/shm
# (cleared after each, a failed one included), measure.py render on it, and contrast (check --at) at group E's times
# re-keyed to the final clock (rekey.py). Group E's records are kept in lab/final-run/before-B/probes/.
#   setsid nohup bash lab/final-run/run-checks-B.sh > lab/final-run/logs/B2-checks.out 2>&1 &
# State: lab/final-run/run-checks-B.state (a scene whose measure-B/<scene>/summary.md exists is not rendered again).
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l6film" || exit 1
exec 9> lab/final-run/run-checks-B.lock
flock -n 9 || { echo "another run-checks-B.sh is running"; exit 1; }
flock lab/final-run/run-B2.lock true          # wait for the queue, roots, joins, tags, verify, sheet
H="$S/bin/heavy"; F=lab/final-run; ST=$F/run-checks-B.state; LOG=$F/logs
MEASURE=/home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer/scripts/measure.py
CACHE=/tmp/hyperframes-extract-cache-0; SHM=/dev/shm/l6-final-B
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_EXTRACT_CACHE_MAX_MB=8192
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
cleanup() { rm -rf "$SHM"; if [ -f $F/cache-before-B2.txt ]; then comm -13 $F/cache-before-B2.txt <(ls -A $CACHE 2>/dev/null | sort) | while read -r e; do [ -n "$e" ] && rm -rf "$CACHE/$e"; done; fi; }
trap 'cleanup' EXIT
note "start (pid $$)"
grep -q 'finished$' $F/run-B2.state || { note "run-B2 has not finished: stop"; exit 1; }
SCN="s12-recap s13-next s14-end"
for s in $SCN; do
  "$H" node lab/s12-recap/probe.mjs $s > $LOG/B2-probe-$s.txt 2>&1; note "probe $s exit $?: $(tail -1 $LOG/B2-probe-$s.txt | cut -c1-200)"
  "$H" node tools/clearance.mjs $s > $LOG/B2-clearance-$s.txt 2>&1; note "clearance $s exit $?: $(tail -1 $LOG/B2-clearance-$s.txt | cut -c1-200)"
done
"$H" node lab/s12-recap/seekorder.mjs s13-next "9.9,2.0,9.70" "5.0,9.95" > $LOG/B2-seek-s13.txt 2>&1 && python3 -I lab/s12-recap/seekorder.py s13-next >> $LOG/B2-seek-s13.txt 2>&1; note "seek s13 exit $?"
"$H" node lab/s12-recap/seekorder.mjs s14-end "0.9,0.30" "6.1,0.45" "0.2,0.70" > $LOG/B2-seek-s14.txt 2>&1 && python3 -I lab/s12-recap/seekorder.py s14-end >> $LOG/B2-seek-s14.txt 2>&1; note "seek s14 exit $?"
declare -A T=(
  [s12-recap]="12.1,26.15,42.4,55.4,69.9 5.5,45.0,47.5,66.2"
  [s13-next]="1.6,3.5,5.2,8.5,9.5" [s14-end]="1.3,3.0,6.1"
)
mkdir -p $F/clips $F/measure-B $F/contrast-B
for s in $SCN; do
  if [ ! -f $F/measure-B/$s/summary.md ]; then
    node tools/lab.mjs $s --full > $LOG/B2-lab-$s.txt 2>&1 || { note "$s lab project FAILED"; continue; }
    ls -A $CACHE 2>/dev/null | sort > $F/cache-before-B2.txt
    t0=$(date +%s)
    "$H" npx --yes hyperframes@0.8.97 render lab/$s/proj --quality draft --fps 60 --workers 2 --frames-cache-dir=$SHM --output $F/clips/$s-60-B.mp4 > $LOG/B2-clip-$s.txt 2>&1
    rc=$?; cleanup; note "$s clip exit $rc ($(( $(date +%s) - t0 )) s; disk $(df -h / | awk 'NR==2{print $4}'))"
    [ $rc = 0 ] || continue
    "$H" python3 $MEASURE render $F/clips/$s-60-B.mp4 --out $F/measure-B/$s > $LOG/B2-measure-$s.txt 2>&1; note "$s measure exit $?"
  fi
  if [ ! -f $F/contrast-B/$s.txt ]; then
    [ -d lab/$s/proj ] || node tools/lab.mjs $s --full > $LOG/B2-lab-$s.txt 2>&1
    groups=""; for g in ${T[$s]}; do groups="$groups $(python3 -I $F/rekey.py $s $g)"; done
    : > $F/contrast-B/$s.part; i=0
    for at in $groups; do
      i=$((i + 1))
      "$H" npx --yes hyperframes@0.8.97 check lab/$s/proj --at="$at" --json > $F/contrast-B/$s-$i.json 2> $F/contrast-B/$s-$i.err
      python3 -I -c "
import json
s = open('$F/contrast-B/$s-$i.json').read(); d = json.loads(s[s.index('{'):]); c = d.get('contrast', {})
bad = c.get('findings', [])
print('$s: contrast', c.get('passed'), 'of', c.get('checked'), 'pass at $at;', len(bad), 'findings')
for f in bad[:12]: print('   ', json.dumps(f)[:300])
" >> $F/contrast-B/$s.part 2>&1
    done
    mv $F/contrast-B/$s.part $F/contrast-B/$s.txt; note "$s contrast: $(tr '\n' ' ' < $F/contrast-B/$s.txt | cut -c1-300)"
  fi
done
note "finished"
