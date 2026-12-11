#!/bin/bash
# LEAD-ANSWERS 183's checks on the two fixed scenes (S4: one bead pulse on "what"; S8: the column's words leave by
# SHRINK), each heavy job through the heavy helper, one after another, as run-checks-A.sh does them:
#   the root's check, clock-lint; for s04-recall and s08-middle: the probe (S8 with the climb's two times), clearance
#   (its reports moved to checks-183/<id>/, the scene's own put back from before/lab-files/), the lab project, a 60 fps
#   draft clip of the whole scene (clips-183/<id>-60.mp4, the extracted frames in /dev/shm/l7-final-183, removed
#   after), measure.py, mholds.py (hosts masked) and contrast (two groups of five even times); then the lab projects
#   put back (S4 had none; S8's from before/lab-files/).
#   setsid nohup timeout 2h bash lab/final-run/run-183.sh > lab/final-run/logs/06-run-183.out 2>&1 &
# Never two copies (the lock). State: lab/final-run/run-183.state. Rerunning skips the stages done.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l7film" || exit 1
exec 9> lab/final-run/run-183.lock
flock -n 9 || { echo "another run-183.sh is running"; exit 1; }
H="$S/bin/heavy"; F=lab/final-run; ST=$F/run-183.state; C=$F/checks-183
MEASURE=/home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer/scripts/measure.py
CACHE=/tmp/hyperframes-extract-cache-0
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
freemb() { df -BM --output=avail / | tail -n 1 | tr -dc 0-9; }
trap 'rm -rf /dev/shm/l7-final-183' EXIT
mkdir -p $C $F/clips-183
note "start (pid $$)"
[ -f $C/cache-before.txt ] || ls -A $CACHE 2>/dev/null | sort > $C/cache-before.txt
cachenew() { comm -13 $C/cache-before.txt <(ls -A $CACHE 2>/dev/null | sort) > $C/cache-new.txt; }

if [ ! -f $C/check.done ]; then
  "$H" npx --yes hyperframes@0.8.97 check > $C/check.txt 2>&1; rc=$?
  note "check exit $rc: $(grep -E 'error\(s\)|errors,' $C/check.txt | tr -s ' ' | tr '\n' ';' | cut -c1-200)"
  python3 -I tools/clock-lint.py > $C/clock-lint.txt 2>&1; note "clock-lint exit $? ($(wc -l < $C/clock-lint.txt) lines)"
  touch $C/check.done
fi

for s in s04-recall s08-middle; do
  [ -f $C/$s/done ] && continue
  mkdir -p $C/$s
  read st D <<< "$(python3 -I -c "
import json; js = open('assets/scenes.js').read(); d = json.loads(js[js.index('=') + 1:].strip().rstrip(';'))['$s']
print(d['start'], round(d['end'] - d['start'], 3))")"
  ts=$(python3 -I -c "
import math
D = $D; t = [0.0] + [round((2 * k + 1) * D / 16, 2) for k in range(8)] + [math.floor((D - 1 / 60) * 60) / 60]
if '$s' == 's08-middle': t += [26.3, 33.72]   # the climb's start (film 222.315) and its landing + 0.42 s
if '$s' == 's04-recall': t += [4.9, 5.05, 5.2]  # around \"what\" (film 67.6)
print(','.join(f'{x:.4f}'.rstrip('0').rstrip('.') for x in sorted(set(t))))")
  "$H" node lab/s08-middle/probe.mjs $s $ts > $C/$s/probe.txt 2>&1
  note "$s probe exit $? at $ts: $(grep -cE '^\[(console error|page error|http)' $C/$s/probe.txt) errors, $(grep -c FAIL $C/$s/probe.txt) FAIL lines"

  "$H" node tools/clearance.mjs $s > $C/$s/clearance.txt 2>&1; rc=$?
  for f in CLEARANCE.md clearance.json clearance.html; do [ -f lab/$s/$f ] && mv lab/$s/$f $C/$s/; [ -f $F/before/lab-files/$s/$f ] && cp -p $F/before/lab-files/$s/$f lab/$s/; done
  note "$s clearance exit $rc: $(grep -E "^$s:" $C/$s/clearance.txt | cut -c1-220)"

  if [ "$(freemb)" -lt 1536 ]; then note "disk under 1.5 GB free ($(freemb) MB): stop before $s's clip"; exit 1; fi
  node tools/lab.mjs $s --full > $C/$s/lab.txt 2>&1 || { note "$s lab project FAILED"; continue; }
  t0=$(date +%s)
  "$H" npx --yes hyperframes@0.8.97 render lab/$s/proj --quality draft --fps 60 --workers 2 --frames-cache-dir=/dev/shm/l7-final-183 --output $F/clips-183/$s-60.mp4 > $C/$s/render.txt 2>&1; rc=$?
  rm -rf /dev/shm/l7-final-183; cachenew
  note "$s clip exit $rc ($(( $(date +%s) - t0 )) s; $(du -k $F/clips-183/$s-60.mp4 2>/dev/null | cut -f1) KB; disk $(freemb) MB free; new cache entries $(wc -l < $C/cache-new.txt))"
  [ $rc = 0 ] || continue
  "$H" python3 -I $MEASURE render $F/clips-183/$s-60.mp4 --out $C/$s/measure > $C/$s/measure.txt 2>&1
  note "$s measure exit $?: $(grep -m1 'Inside the film' $C/$s/measure/summary.md 2>/dev/null | cut -c1-200)"
  "$H" python3 -I $F/mholds.py $F/clips-183/$s-60.mp4 $st cues.json corners > $C/$s/holds.txt 2>&1
  note "$s holds exit $?: $(grep -m1 'masked holds' $C/$s/holds.txt | cut -c1-200)"

  g1=$(python3 -I -c "D = $D; print(','.join(f'{D * k / 6:.2f}' for k in range(1, 6)))")
  g2=$(python3 -I -c "D = $D; print(','.join(f'{D * (2 * k + 1) / 12:.2f}' for k in range(1, 6)))")
  : > $C/$s/contrast.txt; i=0
  for at in $g1 $g2; do
    i=$((i + 1))
    "$H" npx --yes hyperframes@0.8.97 check lab/$s/proj --at="$at" --json > $C/$s/contrast-$i.json 2> $C/$s/contrast-$i.err
    python3 -I -c "
import json
s = open('$C/$s/contrast-$i.json').read(); d = json.loads(s[s.index('{'):]); c = d.get('contrast', {})
bad = c.get('findings', [])
print('$s at $at: lint', d['lint']['errorCount'], 'errors; layout', d['layout']['errorCount'], 'errors; contrast', c.get('passed'), 'of', c.get('checked'), 'pass;', len(bad), 'findings')
for f in bad[:12]: print('   ', json.dumps(f)[:300])
" >> $C/$s/contrast.txt 2>&1
  done
  note "$s contrast: $(grep -E '^s' $C/$s/contrast.txt | cut -d: -f2 | tr '\n' ' ' | cut -c1-240)"
  touch $C/$s/done
done

if [ ! -f $C/restore.done ]; then
  rm -rf lab/s04-recall/proj lab/s08-middle/proj
  cp -a $F/before/lab-files/s08-middle/proj lab/s08-middle/
  note "lab projects put back"
  touch $C/restore.done
fi
note "finished"
