#!/bin/bash
# Part A, step A4: the checks on S1 to S11 with the final passes. Waits for run-passes-A.sh (its lock), then:
#   the probes that read the roots or were re-keyed (S3, S4, S10, S11) again; seek order on S3 and S4 (Merc's gate);
#   per scene: the lab project (tools/lab.mjs --full), a fresh 60 fps draft clip of the whole scene with the frames
#   cache in /dev/shm (cleared after each, a failed one included), measure.py render on it; contrast (check --at) at
#   the builders' times re-keyed to the new clock (lab/final-run/rekey.py; S5 and S6 had none: five even times).
#   setsid nohup bash lab/final-run/run-checks-A.sh > lab/final-run/logs/06-checks.out 2>&1 &
# State: lab/final-run/run-checks-A.state (a scene whose measure/summary.md exists is skipped on a rerun).
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l6film" || exit 1
exec 9> lab/final-run/run-checks-A.lock
flock -n 9 || { echo "another run-checks-A.sh is running"; exit 1; }
flock lab/final-run/run-passes-A.lock true          # wait for the queue, roots, joins, tags check, verify
H="$S/bin/heavy"; F=lab/final-run; ST=$F/run-checks-A.state; LOG=$F/logs
MEASURE=/home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer/scripts/measure.py
CACHE=/tmp/hyperframes-extract-cache-0; SHM=/dev/shm/l6-final-A
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_EXTRACT_CACHE_MAX_MB=8192
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
cleanup() { rm -rf "$SHM"; if [ -f $F/cache-before.txt ]; then comm -13 $F/cache-before.txt <(ls -A $CACHE 2>/dev/null | sort) | while read -r e; do [ -n "$e" ] && rm -rf "$CACHE/$e"; done; fi; }
trap 'cleanup' EXIT
note "start (pid $$)"
grep -q '^.*finished$' $F/run-passes-A.state || { note "run-passes-A has not finished: stop"; exit 1; }
"$H" node lab/s01-cold-open/probe.mjs s03-promise > $LOG/06-probe-s03-promise.txt 2>&1; note "probe s03 exit $?"
"$H" node lab/s01-cold-open/probe.mjs s04-recall > $LOG/06-probe-s04-recall.txt 2>&1; note "probe s04 exit $?"
"$H" node lab/s10-sing/probe.mjs s10-sing > $LOG/06-probe-s10-sing.txt 2>&1; note "probe s10 exit $?"
"$H" node lab/s10-sing/probe.mjs s11-your-turn > $LOG/06-probe-s11-your-turn.txt 2>&1; note "probe s11 exit $?"
"$H" node lab/s12-recap/seekorder.mjs s03-promise "9.7,0,8.60" "2,9.0,8.80" "5,9.77" > $LOG/06-seek-s03.txt 2>&1 && python3 -I lab/s12-recap/seekorder.py s03-promise >> $LOG/06-seek-s03.txt 2>&1; note "seek s03 exit $?"
"$H" node lab/s12-recap/seekorder.mjs s04-recall "20,0.50" "10,2,1.00" > $LOG/06-seek-s04.txt 2>&1 && python3 -I lab/s12-recap/seekorder.py s04-recall >> $LOG/06-seek-s04.txt 2>&1; note "seek s04 exit $?"
declare -A T=(
  [s01-cold-open]="3.0,7.5,11.7,20.0,22.0 29.9,31.2,35.5,38.9,39.5" [s02-title]="1.6,2.3" [s03-promise]="0.9,2.0,4.5,7.5,8.75"
  [s04-recall]="3.9,5.5,9.5,11.6,13.3 16.5" [s07-slide]="19.48,25.0,33.0,35.6,38.5 50.0,55.0"
  [s08-swap]="0.05,15.3,30.85,31.75,33.1 36.74,37.8,42.4,45.0,53.0 61.5,67.8"
  [s09-names]="0.05,4.5,9.5,13.2,18.6 20.5,26.8,33.5,42.0,47.8 53.6,58.0,60.7"
  [s10-sing]="0.05,12.3,16.0,21.9,24.0 26.5,28.7,30.5" [s11-your-turn]="2.1,7.0,19.5,23.9,25.5 27.9,28.9,34.0,44.0,51.3 56.6,58.0"
)
mkdir -p $F/clips $F/measure $F/contrast
for s in s01-cold-open s02-title s03-promise s04-recall s05-shape s06-far s07-slide s08-swap s09-names s10-sing s11-your-turn; do
  if [ ! -f $F/measure/$s/summary.md ]; then
    node tools/lab.mjs $s --full > $LOG/06-lab-$s.txt 2>&1 || { note "$s lab project FAILED"; continue; }
    ls -A $CACHE 2>/dev/null | sort > $F/cache-before.txt
    t0=$(date +%s)
    "$H" npx --yes hyperframes@0.8.97 render lab/$s/proj --quality draft --fps 60 --workers 2 --frames-cache-dir=$SHM --output $F/clips/$s-60.mp4 > $LOG/06-clip-$s.txt 2>&1
    rc=$?; cleanup; note "$s clip exit $rc ($(( $(date +%s) - t0 )) s; disk $(df -h / | awk 'NR==2{print $4}'))"
    [ $rc = 0 ] || continue
    "$H" python3 $MEASURE render $F/clips/$s-60.mp4 --out $F/measure/$s > $LOG/06-measure-$s.txt 2>&1; note "$s measure exit $?"
  fi
  if [ ! -f $F/contrast/$s.txt ]; then
    [ -d lab/$s/proj ] || node tools/lab.mjs $s --full > $LOG/06-lab-$s.txt 2>&1
    D=$(python3 -c "import json;sj=open('assets/scenes.js').read();d=json.loads(sj[sj.index('=')+1:].strip().rstrip(';'))['$s'];print(d['end']-d['start'])")
    groups="${T[$s]}"
    if [ -z "$groups" ]; then groups=$(python3 -c "D=$D;print(','.join(f'{D*k/6:.2f}' for k in range(1,6)))"); else
      new=""; for g in $groups; do new="$new $(python3 -I $F/rekey.py $s $g)"; done; groups=$new; fi
    : > $F/contrast/$s.part; i=0
    for at in $groups; do
      i=$((i + 1))
      "$H" npx --yes hyperframes@0.8.97 check lab/$s/proj --at="$at" --json > $F/contrast/$s-$i.json 2> $F/contrast/$s-$i.err
      python3 -I -c "
import json
s = open('$F/contrast/$s-$i.json').read(); d = json.loads(s[s.index('{'):]); c = d.get('contrast', {})
bad = c.get('findings', [])
print('$s: contrast', c.get('passed'), 'of', c.get('checked'), 'pass at $at;', len(bad), 'findings')
for f in bad[:12]: print('   ', json.dumps(f)[:300])
" >> $F/contrast/$s.part 2>&1
    done
    mv $F/contrast/$s.part $F/contrast/$s.txt; note "$s contrast: $(tr '\n' ' ' < $F/contrast/$s.txt | cut -c1-200)"
  fi
done
note "finished"
