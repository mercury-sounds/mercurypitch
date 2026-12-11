#!/bin/bash
# LEAD-ANSWERS 185's checks on the changed scenes, as run-183.sh does them, each heavy job through the heavy helper,
# one after another:
#   bash lab/final-run/run-185.sh <scene id>...   (s01-cold-open s03-promise s06-sounds now; s09-types s10-sing
#   s11-your-turn s12-recap once their host chunks are rendered again)
#   setsid nohup timeout 3h bash lab/final-run/run-185.sh s01-cold-open ... > lab/final-run/logs/185-run-185-1.out 2>&1 &
# The root's check and clock-lint once; then for each scene: the probe (the even times and the times this round's items
# name), clearance (its reports moved to checks-185/<id>/, the scene's own put back from before-185/lab-files/), the lab
# project, a 60 fps draft clip of the whole scene (clips-185/<id>-60.mp4, the extracted frames in /dev/shm/l7-final-185,
# removed after), measure.py, mholds.py (hosts masked), contrast (two groups of five even times); S6's frames at film
# 128, 141, 150 and 165 (item 2's crops); then the scene's lab project put back (or removed, where it had none).
# Never two copies (the lock). State: lab/final-run/run-185.state. Rerunning skips the scenes done.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l7film" || exit 1
exec 9> lab/final-run/run-185.lock
flock -n 9 || { echo "another run-185.sh is running"; exit 1; }
H="$S/bin/heavy"; F=lab/final-run; ST=$F/run-185.state; C=$F/checks-185
MEASURE=/home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer/scripts/measure.py
CACHE=/tmp/hyperframes-extract-cache-0
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
freemb() { df -BM --output=avail / | tail -n 1 | tr -dc 0-9; }
trap 'rm -rf /dev/shm/l7-final-185' EXIT
mkdir -p $C $F/clips-185
note "start (pid $$): $*"
[ -f $C/cache-before.txt ] || ls -A $CACHE 2>/dev/null | sort > $C/cache-before.txt
cachenew() { comm -13 $C/cache-before.txt <(ls -A $CACHE 2>/dev/null | sort) > $C/cache-new.txt; }

if [ ! -f $C/check.done ]; then
  "$H" npx --yes hyperframes@0.8.97 check > $C/check.txt 2>&1; rc=$?
  note "check exit $rc: $(grep -E 'error\(s\)|errors,' $C/check.txt | tr -s ' ' | tr '\n' ';' | cut -c1-200)"
  python3 -I tools/clock-lint.py > $C/clock-lint.txt 2>&1; note "clock-lint exit $? ($(wc -l < $C/clock-lint.txt) lines)"
  touch $C/check.done
fi

# the lab project each scene had before this round: put back from before-185/lab-files/, or removed (literal paths)
restore() {
  case $1 in
    s01-cold-open) rm -rf lab/s01-cold-open/proj ;;
    s03-promise) rm -rf lab/s03-promise/proj ;;
    s06-sounds) rm -rf lab/s06-sounds/proj ;;
    s09-types) rm -rf lab/s09-types/proj; cp -a $F/before-185/lab-files/s09-types/proj lab/s09-types/ ;;
    s10-sing) rm -rf lab/s10-sing/proj; cp -a $F/before-185/lab-files/s10-sing/proj lab/s10-sing/ ;;
    s11-your-turn) rm -rf lab/s11-your-turn/proj; cp -a $F/before-185/lab-files/s11-your-turn/proj lab/s11-your-turn/ ;;
    s12-recap) rm -rf lab/s12-recap/proj; cp -a $F/before-185/lab-files/s12-recap/proj lab/s12-recap/ ;;
  esac
}

for s in "$@"; do
  [ -f $C/$s/done ] && continue
  case $s in s01-cold-open|s03-promise|s06-sounds|s09-types|s10-sing|s11-your-turn|s12-recap) ;; *) note "$s: not a scene of this round"; continue ;; esac
  mkdir -p $C/$s
  read st D <<< "$(python3 -I -c "
import json; js = open('assets/scenes.js').read(); d = json.loads(js[js.index('=') + 1:].strip().rstrip(';'))['$s']
print(d['start'], round(d['end'] - d['start'], 3))")"
  # the even times, and the film times this round's items name (as scene times)
  ts=$(python3 -I -c "
import math
D, st = $D, $st; t = [0.0] + [round((2 * k + 1) * D / 16, 2) for k in range(8)] + [math.floor((D - 1 / 60) * 60) / 60]
film = {
  's01-cold-open': [1.6, 1.8, 2.0, 4.1, 4.3, 14.0, 16.0, 43.37, 43.6],
  's03-promise': [53.66, 53.9, 56.03, 56.3, 58.45, 58.65, 58.9],
  's06-sounds': [128.0, 141.0, 150.0, 165.0],
  's09-types': [278.005, 278.505, 279.005, 279.505, 280.005, 280.505, 280.8, 281.4, 310.25, 310.83, 311.3],
  's10-sing': [314.915, 315.215],
  's11-your-turn': [415.395, 415.44, 415.6, 421.1, 421.3, 421.6, 422.3, 422.8],
  's12-recap': [512.4, 512.6, 512.8, 513.0],
}['$s']
t += [round(x - st, 4) for x in film]
print(','.join(f'{x:.4f}'.rstrip('0').rstrip('.') for x in sorted(set(t))))")
  "$H" node lab/s08-middle/probe.mjs $s $ts > $C/$s/probe.txt 2>&1
  note "$s probe exit $? at $ts: $(grep -cE '^\[(console error|page error|http)' $C/$s/probe.txt) errors, $(grep -c FAIL $C/$s/probe.txt) FAIL lines"

  "$H" node tools/clearance.mjs $s > $C/$s/clearance.txt 2>&1; rc=$?
  for f in CLEARANCE.md clearance.json clearance.html; do [ -f lab/$s/$f ] && mv lab/$s/$f $C/$s/; [ -f $F/before-185/lab-files/$s/$f ] && cp -p $F/before-185/lab-files/$s/$f lab/$s/; done
  note "$s clearance exit $rc: $(grep -E "^$s:" $C/$s/clearance.txt | cut -c1-220)"

  if [ "$(freemb)" -lt 1536 ]; then note "disk under 1.5 GB free ($(freemb) MB): stop before $s's clip"; exit 1; fi
  node tools/lab.mjs $s --full > $C/$s/lab.txt 2>&1 || { note "$s lab project FAILED"; restore $s; continue; }
  t0=$(date +%s)
  "$H" npx --yes hyperframes@0.8.97 render lab/$s/proj --quality draft --fps 60 --workers 2 --frames-cache-dir=/dev/shm/l7-final-185 --output $F/clips-185/$s-60.mp4 > $C/$s/render.txt 2>&1; rc=$?
  rm -rf /dev/shm/l7-final-185; cachenew
  note "$s clip exit $rc ($(( $(date +%s) - t0 )) s; $(du -k $F/clips-185/$s-60.mp4 2>/dev/null | cut -f1) KB; disk $(freemb) MB free; new cache entries $(wc -l < $C/cache-new.txt))"
  if [ $rc = 0 ]; then
    "$H" python3 -I $MEASURE render $F/clips-185/$s-60.mp4 --out $C/$s/measure > $C/$s/measure.txt 2>&1
    note "$s measure exit $?: $(grep -m1 'Inside the film' $C/$s/measure/summary.md 2>/dev/null | cut -c1-200)"
    # the hosts' mask as run-checks-A.sh had it for each scene (S1 right, S12 all, the rest corners)
    case $s in s01-cold-open) mask=right ;; s12-recap) mask=all ;; *) mask=corners ;; esac
    "$H" python3 -I $F/mholds.py $F/clips-185/$s-60.mp4 $st cues.json $mask > $C/$s/holds.txt 2>&1
    note "$s holds exit $?: $(grep -m1 'masked holds' $C/$s/holds.txt | cut -c1-200)"
    if [ $s = s06-sounds ]; then
      mkdir -p $C/$s/crops
      for ft in 128 141 150 165; do
        ffmpeg -nostdin -v error -y -ss "$(python3 -I -c "print(f'{$ft - $st:.4f}')")" -i $F/clips-185/$s-60.mp4 -frames:v 1 $C/$s/crops/f$ft.png
      done
      note "$s item 2's frames: $(ls $C/$s/crops | tr '\n' ' ')"
    fi
  fi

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
  restore $s; note "$s lab project put back"
  touch $C/$s/done
done
note "finished: $*"
