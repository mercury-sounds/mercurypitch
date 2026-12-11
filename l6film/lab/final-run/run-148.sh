#!/bin/bash
# LEAD-ANSWERS 148's six fixes: the checks on S4, S6, S8 and S9. Probes, clearance (whole scene, 60 fps), contrast at the
# scenes' re-keyed times, seek order on the moves that changed, a fresh 60 fps clip (frames cache in /dev/shm, cleared each
# time) with measure.py, then the root check. Each heavy job through heavy.
#   setsid nohup bash lab/final-run/run-148.sh > lab/final-run/logs/148.out 2>&1 &
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l6film" || exit 1
exec 9> lab/final-run/run-148.lock
flock -n 9 || { echo "another run-148.sh is running"; exit 1; }
H="$S/bin/heavy"; F=lab/final-run; ST=$F/run-148.state; LOG=$F/logs; O=$F/c148
MEASURE=/home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer/scripts/measure.py
CACHE=/tmp/hyperframes-extract-cache-0; SHM=/dev/shm/l6-final-148
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_EXTRACT_CACHE_MAX_MB=8192
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
cleanup() { rm -rf "$SHM"; [ -f $F/cache-before.txt ] && comm -13 $F/cache-before.txt <(ls -A $CACHE 2>/dev/null | sort) | while read -r e; do [ -n "$e" ] && rm -rf "$CACHE/$e"; done; }
trap cleanup EXIT
note "start (pid $$)"
"$H" node lab/s01-cold-open/probe.mjs s04-recall > $LOG/148-probe-s04.txt 2>&1; note "probe s04 exit $?"
"$H" node lab/s05-shape/probe.mjs s06-far > $LOG/148-probe-s06.txt 2>&1; note "probe s06 exit $?"
"$H" node lab/s08-swap/probe.mjs s08-swap > $LOG/148-probe-s08.txt 2>&1; note "probe s08 exit $?"
"$H" node lab/s08-swap/probe.mjs s09-names > $LOG/148-probe-s09.txt 2>&1; note "probe s09 exit $?"
for s in s04-recall s06-far s08-swap s09-names; do "$H" node tools/clearance.mjs $s > $LOG/148-clearance-$s.txt 2>&1; note "clearance $s exit $? $(grep -o '[0-9]* failures' lab/$s/CLEARANCE.md | head -1)"; done
"$H" node lab/s12-recap/seekorder.mjs s04-recall "20,15.95" "0,10,16.05" > $LOG/148-seek-s04.txt 2>&1 && python3 -I lab/s12-recap/seekorder.py s04-recall >> $LOG/148-seek-s04.txt 2>&1; note "seek s04 exit $?"
"$H" node lab/s12-recap/seekorder.mjs s06-far "30,4.95" "0,10,5.02" > $LOG/148-seek-s06.txt 2>&1 && python3 -I lab/s12-recap/seekorder.py s06-far >> $LOG/148-seek-s06.txt 2>&1; note "seek s06 exit $?"
"$H" node lab/s12-recap/seekorder.mjs s08-swap "50,31.40" "0,20,31.90" "60,38.40" "10,38.75" > $LOG/148-seek-s08.txt 2>&1 && python3 -I lab/s12-recap/seekorder.py s08-swap >> $LOG/148-seek-s08.txt 2>&1; note "seek s08 exit $?"
"$H" node lab/s12-recap/seekorder.mjs s09-names "60,9.00" "0,30,15.00" "5,21.00" > $LOG/148-seek-s09.txt 2>&1 && python3 -I lab/s12-recap/seekorder.py s09-names >> $LOG/148-seek-s09.txt 2>&1; note "seek s09 exit $?"
declare -A T=( [s04-recall]="3.9,5.5,9.5,11.6,13.3 16.5" [s08-swap]="0.05,15.3,30.85,31.75,33.1 36.74,37.8,42.4,45.0,53.0 61.5,67.8"
  [s09-names]="0.05,4.5,9.5,13.2,18.6 20.5,26.8,33.5,42.0,47.8 53.6,58.0,60.7" )
for s in s04-recall s06-far s08-swap s09-names; do
  node tools/lab.mjs $s --full > $LOG/148-lab-$s.txt 2>&1 || { note "$s lab project FAILED"; continue; }
  ls -A $CACHE 2>/dev/null | sort > $F/cache-before.txt
  t0=$(date +%s)
  "$H" npx --yes hyperframes@0.8.97 render lab/$s/proj --quality draft --fps 60 --workers 2 --frames-cache-dir=$SHM --output $F/clips/$s-60-148.mp4 > $LOG/148-clip-$s.txt 2>&1
  rc=$?; cleanup; note "$s clip exit $rc ($(( $(date +%s) - t0 )) s; disk $(df -h / | awk 'NR==2{print $4}'))"
  [ $rc = 0 ] && { "$H" python3 $MEASURE render $F/clips/$s-60-148.mp4 --out $O/measure-$s > $LOG/148-measure-$s.txt 2>&1; note "$s measure exit $?"; }
  D=$(python3 -c "import json;sj=open('assets/scenes.js').read();d=json.loads(sj[sj.index('=')+1:].strip().rstrip(';'))['$s'];print(d['end']-d['start'])")
  groups="${T[$s]}"
  if [ -z "$groups" ]; then groups=$(python3 -c "D=$D;print(','.join(f'{D*k/6:.2f}' for k in range(1,6)))"); else
    new=""; for g in $groups; do new="$new $(python3 -I $F/rekey.py $s $g)"; done; groups=$new; fi
  : > $O/contrast-$s.txt; i=0
  for at in $groups; do
    i=$((i + 1))
    "$H" npx --yes hyperframes@0.8.97 check lab/$s/proj --at="$at" --json > $O/contrast-$s-$i.json 2> $O/contrast-$s-$i.err
    python3 -I -c "
import json
s = open('$O/contrast-$s-$i.json').read(); d = json.loads(s[s.index('{'):]); c = d.get('contrast', {})
print('$s: contrast', c.get('passed'), 'of', c.get('checked'), 'pass at $at;', len(c.get('findings', [])), 'findings')" >> $O/contrast-$s.txt 2>&1
  done
  note "$s contrast: $(tr '\n' ' ' < $O/contrast-$s.txt | cut -c1-300)"
done
"$H" npx --yes hyperframes@0.8.97 check > $LOG/148-check.txt 2>&1; note "root check exit $? $(grep -o '[0-9]* error(s), [0-9]* warning(s)' $LOG/148-check.txt | head -1)"
python3 -I tools/clock-lint.py > $LOG/148-clock-lint.txt 2>&1; note "clock-lint exit $?"
note "finished"
