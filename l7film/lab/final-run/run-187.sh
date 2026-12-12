#!/bin/bash
# LEAD-ANSWERS 187, item 2 (Fix B)'s checks on S11, as run-185.sh made them, each heavy job through the heavy helper:
#   bash lab/final-run/run-187.sh pre     the root's check and clock-lint; the probe at the even times and the times
#                                         Fix B names, with PNG stills (no hosts: a snapshot cannot show them), moved
#                                         to checks-187/s11-your-turn/probe/; clearance (its reports moved there, the
#                                         scene's own put back from before-187/lab-files/)
#   bash lab/final-run/run-187.sh clip    once the queue has rendered S11's two chunks again: the lab project, a 60 fps
#                                         draft clip (clips-187/s11-your-turn-60.mp4, frames in /dev/shm/l7-final-187,
#                                         removed after), stills at film 415.30, 415.45, 415.60, 416.00 from it, measure.py,
#                                         mholds.py (corners), contrast (two groups of five even times); the lab project
#                                         put back
#   setsid nohup timeout 2h bash lab/final-run/run-187.sh <stage> > lab/final-run/logs/187-run-187-<stage>.out 2>&1 &
# Never two copies (the lock). State: lab/final-run/run-187.state. Rerunning a stage that finished skips it.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l7film" || exit 1
exec 9> lab/final-run/run-187.lock
flock -n 9 || { echo "another run-187.sh is running"; exit 1; }
H="$S/bin/heavy"; F=lab/final-run; ST=$F/run-187.state; C=$F/checks-187; s=s11-your-turn; O=$C/$s
MEASURE=/home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer/scripts/measure.py
CACHE=/tmp/hyperframes-extract-cache-0
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
freemb() { df -BM --output=avail / | tail -n 1 | tr -dc 0-9; }
trap 'rm -rf /dev/shm/l7-final-187' EXIT
mkdir -p $O $F/clips-187
stage=$1
note "start (pid $$): $stage"
[ -f $C/cache-before.txt ] || ls -A $CACHE 2>/dev/null | sort > $C/cache-before.txt
cachenew() { comm -13 $C/cache-before.txt <(ls -A $CACHE 2>/dev/null | sort) > $C/cache-new.txt; }
read st D <<< "$(python3 -I -c "
import json; js = open('assets/scenes.js').read(); d = json.loads(js[js.index('=') + 1:].strip().rstrip(';'))['$s']
print(d['start'], round(d['end'] - d['start'], 3))")"
ft() { python3 -I -c "print(f'{$1 - $st:.4f}')"; }

if [ "$stage" = pre ] && [ ! -f $O/pre.done ]; then
  "$H" npx --yes hyperframes@0.8.97 check > $C/check.txt 2>&1; rc=$?
  note "check exit $rc: $(grep -E 'error\(s\)|errors,' $C/check.txt | tr -s ' ' | tr '\n' ';' | cut -c1-200)"
  python3 -I tools/clock-lint.py > $C/clock-lint.txt 2>&1; note "clock-lint exit $? ($(wc -l < $C/clock-lint.txt) lines)"
  ts=$(python3 -I -c "
D, st = $D, $st; t = [0.0] + [round((2 * k + 1) * D / 16, 2) for k in range(8)]
film = [414.815, 415.1, 415.3, 415.35, 415.395, 415.4, 415.45, 415.5, 415.6, 415.75, 416.0, 416.4, 416.7]
t += [round(x - st, 4) for x in film]
print(','.join(f'{x:.4f}'.rstrip('0').rstrip('.') for x in sorted(set(t))))")
  [ -e lab/$s/probe ] && { note "STOP: lab/$s/probe exists already"; exit 1; }
  "$H" node lab/s08-middle/probe.mjs $s $ts --shots --png > $O/probe.txt 2>&1; rc=$?
  mv lab/$s/probe $O/probe
  note "probe exit $rc at $ts: $(grep -cE '^\[(console error|page error|http)' $O/probe.txt) errors; $(ls $O/probe | wc -l) stills"
  "$H" node tools/clearance.mjs $s > $O/clearance.txt 2>&1; rc=$?
  for f in CLEARANCE.md clearance.json clearance.html; do [ -f lab/$s/$f ] && mv lab/$s/$f $O/; cp -p $F/before-187/lab-files/$s/$f lab/$s/; done
  note "clearance exit $rc: $(grep -E "^$s:" $O/clearance.txt | cut -c1-220)"
  touch $O/pre.done
fi

if [ "$stage" = clip ] && [ ! -f $O/clip.done ]; then
  if [ "$(freemb)" -lt 1536 ]; then note "disk under 1.5 GB free ($(freemb) MB): stop before the clip"; exit 1; fi
  node tools/lab.mjs $s --full > $O/lab.txt 2>&1 || { note "lab project FAILED"; exit 1; }
  t0=$(date +%s)
  "$H" npx --yes hyperframes@0.8.97 render lab/$s/proj --quality draft --fps 60 --workers 2 --frames-cache-dir=/dev/shm/l7-final-187 --output $F/clips-187/$s-60.mp4 > $O/render.txt 2>&1; rc=$?
  rm -rf /dev/shm/l7-final-187; cachenew
  note "clip exit $rc ($(( $(date +%s) - t0 )) s; $(du -k $F/clips-187/$s-60.mp4 2>/dev/null | cut -f1) KB; disk $(freemb) MB free; new cache entries $(wc -l < $C/cache-new.txt))"
  if [ $rc = 0 ]; then
    mkdir -p $O/stills
    for x in 415.30 415.45 415.60 416.00; do
      ffmpeg -nostdin -v error -y -ss "$(ft $x)" -i $F/clips-187/$s-60.mp4 -frames:v 1 $O/stills/f$x.png
    done
    note "stills: $(ls $O/stills | tr '\n' ' ')"
    "$H" python3 -I $MEASURE render $F/clips-187/$s-60.mp4 --out $O/measure > $O/measure.txt 2>&1
    note "measure exit $?: $(grep -m1 'Inside the film' $O/measure/summary.md 2>/dev/null | cut -c1-200)"
    "$H" python3 -I $F/mholds.py $F/clips-187/$s-60.mp4 $st cues.json corners > $O/holds.txt 2>&1
    note "holds exit $?: $(grep -m1 'masked holds' $O/holds.txt | cut -c1-200)"
  fi
  g1=$(python3 -I -c "D = $D; print(','.join(f'{D * k / 6:.2f}' for k in range(1, 6)))")
  g2=$(python3 -I -c "D = $D; print(','.join(f'{D * (2 * k + 1) / 12:.2f}' for k in range(1, 6)))")
  : > $O/contrast.txt; i=0
  for at in $g1 $g2; do
    i=$((i + 1))
    "$H" npx --yes hyperframes@0.8.97 check lab/$s/proj --at="$at" --json > $O/contrast-$i.json 2> $O/contrast-$i.err
    python3 -I -c "
import json
s = open('$O/contrast-$i.json').read(); d = json.loads(s[s.index('{'):]); c = d.get('contrast', {})
bad = c.get('findings', [])
print('$s at $at: lint', d['lint']['errorCount'], 'errors; layout', d['layout']['errorCount'], 'errors; contrast', c.get('passed'), 'of', c.get('checked'), 'pass;', len(bad), 'findings')
for f in bad[:12]: print('   ', json.dumps(f)[:300])
" >> $O/contrast.txt 2>&1
  done
  note "contrast: $(grep -E '^s' $O/contrast.txt | cut -d: -f2 | tr '\n' ' ' | cut -c1-240)"
  rm -rf lab/s11-your-turn/proj; cp -a $F/before-187/lab-files/s11-your-turn/proj lab/s11-your-turn/
  note "lab project put back"
  touch $O/clip.done
fi
note "finished: $stage"
