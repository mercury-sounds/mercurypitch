#!/bin/bash
# Part A, step A4 of Lesson 7's final run, resumable: the checks with the final passes. Waits for run-passes-A.sh
# (its lock) and stops unless that ended `finished`. Then, each through the heavy helper, one after another:
#   check       hyperframes check on the root (0 errors; the old-clock `L.mercGate s12-recap` warning gone)
#   kit         lab/kit-src/probe.mjs gauge (the gauge lab page's rows, 8.7 s among them; the stills), the
#               probe step of `lab/kit-src/prove.sh gauge probe` without its last line, which removes the page's
#               lab project (lab/kit-gauge/proj, not this run's)
#   seek        tools/seek-order.mjs --dom on the new moves the scenes draw: S2's leap (its floor light from the
#               roots' floor rows) and S12's hops (the root's x and the floor light)
#   per scene   lab/s08-middle/probe.mjs at 0, (2k+1)D/16 and the last frame (S8: also the climb's start, which
#               runs the climb rows with "not least" from n 8's arrival, and the landing + 0.42 s);
#               tools/clearance.mjs (its reports moved to checks-A/<id>/, the scene's own put back from
#               before/lab-files/); the lab project (tools/lab.mjs --full); a fresh 60 fps draft clip of the
#               whole scene (clips/<id>-60.mp4, the extracted frames in /dev/shm/l7-final-A, removed after);
#               measure.py render on it; mholds.py (the hosts masked); contrast (check --at, two groups of
#               five even times)
#   end         the lab projects put back as they were (S1 to S7 had none; S8 to S14 from before/lab-files/)
# Run detached under a time limit long enough (about 3 h expected):
#   setsid nohup timeout 8h bash lab/final-run/run-checks-A.sh > lab/final-run/logs/04-run-checks-A.out 2>&1 &
# Never two copies (the lock). State: lab/final-run/run-checks-A.state, one stamped line a stage. Rerunning skips
# the stages done (checks-A/<stage>.done, checks-A/<id>/done). It stops if the disk would go under 1.5 GB free.
# Entries a render adds to /tmp/hyperframes-extract-cache-0 (none expected: the cache is moved to /dev/shm) are
# listed in checks-A/cache-new.txt, not removed here.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l7film" || exit 1
exec 9> lab/final-run/run-checks-A.lock
flock -n 9 || { echo "another run-checks-A.sh is running"; exit 1; }
flock lab/final-run/run-passes-A.lock true
H="$S/bin/heavy"; F=lab/final-run; ST=$F/run-checks-A.state; C=$F/checks-A
MEASURE=/home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer/scripts/measure.py
CACHE=/tmp/hyperframes-extract-cache-0
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
freemb() { df -BM --output=avail / | tail -n 1 | tr -dc 0-9; }
trap 'rm -rf /dev/shm/l7-final-A /dev/shm/l7-final-A-seek' EXIT
mkdir -p $C $F/clips
note "start (pid $$)"
tail -n 1 $F/run-passes-A.state | grep -q 'finished$' || { note "run-passes-A has not finished: stop"; exit 1; }
[ -f $C/cache-before.txt ] || ls -A $CACHE 2>/dev/null | sort > $C/cache-before.txt
cachenew() { comm -13 $C/cache-before.txt <(ls -A $CACHE 2>/dev/null | sort) > $C/cache-new.txt; }

if [ ! -f $C/check.done ]; then
  "$H" npx --yes hyperframes@0.8.97 check > $C/check.txt 2>&1; rc=$?
  note "check exit $rc: $(grep -cE 'mercGate' $C/check.txt) mercGate lines; $(grep -E 'error\(s\)|errors,' $C/check.txt | tr -s ' ' | tr '\n' ';' | cut -c1-200)"
  touch $C/check.done
fi

if [ ! -f $C/kit.done ]; then
  "$H" node lab/kit-src/probe.mjs gauge > $C/kit-gauge-probe.txt 2>&1; rc=$?
  mkdir -p $C/kit; cp -p lab/kit-probe/RESULTS.md lab/kit-probe/results.json lab/kit-gauge/still-*.jpg $C/kit/
  note "kit gauge probe exit $rc: $(grep -E '^probe' $C/kit-gauge-probe.txt | tail -n 1 | cut -c1-200); $(grep -c FAIL $C/kit-gauge-probe.txt) FAIL lines"
  touch $C/kit.done
fi

if [ ! -f $C/seek.done ]; then
  export SEEK_OUT=/dev/shm/l7-final-A-seek
  "$H" node tools/seek-order.mjs s02-title "3.1,0,2.0" "3.4,3.1,0" "2.95,3.5" "3.25,2.8" --dom > $C/seek-s02-title.txt 2>&1
  note "seek s02 exit $?"
  "$H" node tools/seek-order.mjs s12-recap "39.2,0,30" "39.9,39.2,10" "40.5,39.0,20" "38.95,39.7" --dom > $C/seek-s12-recap.txt 2>&1
  note "seek s12 exit $?"
  rm -rf /dev/shm/l7-final-A-seek
  touch $C/seek.done
fi

for s in s01-cold-open s02-title s03-promise s04-recall s05-siren s06-sounds s07-range s08-middle s09-types s10-sing s11-your-turn s12-recap s13-next s14-end; do
  [ -f $C/$s/done ] && continue
  mkdir -p $C/$s
  read st D <<< "$(python3 -I -c "
import json; js = open('assets/scenes.js').read(); d = json.loads(js[js.index('=') + 1:].strip().rstrip(';'))['$s']
print(d['start'], round(d['end'] - d['start'], 3))")"
  ts=$(python3 -I -c "
import math
D = $D; t = [0.0] + [round((2 * k + 1) * D / 16, 2) for k in range(8)] + [math.floor((D - 1 / 60) * 60) / 60]
if '$s' == 's08-middle': t += [26.3, 33.72]   # the climb's start (film 222.315) and its landing + 0.42 s
print(','.join(f'{x:.4f}'.rstrip('0').rstrip('.') for x in sorted(set(t))))")
  "$H" node lab/s08-middle/probe.mjs $s $ts > $C/$s/probe.txt 2>&1
  note "$s probe exit $? at $ts: $(grep -cE '^\[(console error|page error|http)' $C/$s/probe.txt) errors, $(grep -c FAIL $C/$s/probe.txt) FAIL lines"

  "$H" node tools/clearance.mjs $s > $C/$s/clearance.txt 2>&1; rc=$?
  for f in CLEARANCE.md clearance.json clearance.html; do [ -f lab/$s/$f ] && mv lab/$s/$f $C/$s/; [ -f $F/before/lab-files/$s/$f ] && cp -p $F/before/lab-files/$s/$f lab/$s/; done
  note "$s clearance exit $rc: $(grep -E "^$s:" $C/$s/clearance.txt | cut -c1-220)"

  if [ "$(freemb)" -lt 1536 ]; then note "disk under 1.5 GB free ($(freemb) MB): stop before $s's clip"; exit 1; fi
  node tools/lab.mjs $s --full > $C/$s/lab.txt 2>&1 || { note "$s lab project FAILED"; continue; }
  t0=$(date +%s)
  "$H" npx --yes hyperframes@0.8.97 render lab/$s/proj --quality draft --fps 60 --workers 2 --frames-cache-dir=/dev/shm/l7-final-A --output $F/clips/$s-60.mp4 > $C/$s/render.txt 2>&1; rc=$?
  rm -rf /dev/shm/l7-final-A; cachenew
  note "$s clip exit $rc ($(( $(date +%s) - t0 )) s; $(du -k $F/clips/$s-60.mp4 2>/dev/null | cut -f1) KB; disk $(freemb) MB free; new cache entries $(wc -l < $C/cache-new.txt))"
  [ $rc = 0 ] || continue
  "$H" python3 -I $MEASURE render $F/clips/$s-60.mp4 --out $C/$s/measure > $C/$s/measure.txt 2>&1
  note "$s measure exit $?: $(grep -m1 -iE 'hold' $C/$s/measure/summary.md 2>/dev/null | cut -c1-200)"
  case $s in s01-cold-open|s13-next|s14-end) mask=right ;; s12-recap) mask=all ;; *) mask=corners ;; esac
  "$H" python3 -I $F/mholds.py $F/clips/$s-60.mp4 $st cues.json $mask > $C/$s/holds.txt 2>&1
  note "$s holds exit $?: $(head -n 1 $C/$s/holds.txt | cut -c1-200)"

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
  rm -rf lab/s01-cold-open/proj lab/s02-title/proj lab/s03-promise/proj lab/s04-recall/proj lab/s05-siren/proj lab/s06-sounds/proj lab/s07-range/proj
  rm -rf lab/s08-middle/proj lab/s09-types/proj lab/s10-sing/proj lab/s11-your-turn/proj lab/s12-recap/proj lab/s13-next/proj lab/s14-end/proj
  for s in s08-middle s09-types s10-sing s11-your-turn s12-recap s13-next s14-end; do cp -a $F/before/lab-files/$s/proj lab/$s/; done
  note "lab projects put back"
  touch $C/restore.done
fi
note "finished"
