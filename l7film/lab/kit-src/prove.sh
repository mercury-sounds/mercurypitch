#!/bin/bash
# Every proof of one kit lab page, one heavy job after another (BUILD-GUIDE § Proving a scene, for a lab page):
#   bash lab/kit-src/prove.sh <name> [steps]        steps: any of probe seek clear clip check (default: all)
# probe  lab/kit-src/probe.mjs: the board's boxes within 1 px, the page's own checks, a JPEG still per checkpoint
# seek   seek order: each of the page's cases direct and after earlier frames, 0 px (lab/kit-probe/SEEK.md)
# clear  tools/clearance.mjs: 12 px on every 60 fps frame of the page (lab/kit-<name>/CLEARANCE.md)
# clip   the page's signature move (or moves) at 60 fps (tools/lab.mjs --clip) and measure.py on it (lab/kit-<name>/measure-*/summary.md)
# check  hyperframes check on the lab's project: lint, layout and the contrast of the settled labels (contrast.json)
# Run from the film's root. Each step's log is lab/kit-<name>/prove-<step>.log; one summary line a step is printed.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
SK=${MEASURE_SKILL:-/home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer}
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1 MIX=none
export HYPERFRAMES_EXTRACT_CACHE_DIR=/dev/shm/l7kit-extract SEEK_OUT=/dev/shm/l7kit-seek
n=$1; shift; steps=${*:-probe seek clear clip check}
d=lab/kit-$n; mkdir -p $d
has() { [[ " $steps " == *" $1 "* ]]; }
if has probe || has seek; then
  args=""; has seek && args="--seek"
  $S/bin/heavy node lab/kit-src/probe.mjs $args $n > $d/prove-probe.log 2>&1
  grep -E "^probe|FAIL|console" $d/prove-probe.log | head -40
  if has seek; then python3 -I lab/kit-src/seekcmp.py $SEEK_OUT > $d/prove-seek.log 2>&1; echo "seek: $(grep -c '^| kit' $d/prove-seek.log) cases, $(awk -F'|' '/^\| kit/ && $5+0 > 0' $d/prove-seek.log | wc -l) with a difference"; awk -F'|' '/^\| kit/ && $5+0 > 0' $d/prove-seek.log; rm -rf $SEEK_OUT; fi
fi
if has clear; then
  $S/bin/heavy node tools/clearance.mjs kit:$n > $d/prove-clear.log 2>&1
  grep -E "^kit-|FAIL|12-13" $d/prove-clear.log | head -30
  rm -f $d/clearance.html
fi
spec() { python3 -I -c "
import json,sys
p=json.load(open('lab/kit-probe/results.json'))['pages'].get('$n',{})
c=p.get('clip') or []
c=c if isinstance(c,list) else [c]
print(';'.join(f\"{x['from']}:{x['len']}\" for x in c) or '-', ','.join(str(t) for t in p.get('contrast',[])))"; }
read clips at <<< "$(spec)"
if has clip && [ "$clips" != "-" ]; then
  for w in ${clips//;/ }; do
    from=${w%%:*}; len=${w##*:}
    $S/bin/heavy node tools/lab.mjs kit:$n --clip --from=$from --len=$len --fps=60 > $d/prove-clip.log 2>&1
    c=$d/clip-$(printf '%.2f' $from).mp4; [ "$from" = "0" ] || [ "$from" = "0.0" ] && c=$d/clip.mp4
    if [ -f "$c" ]; then
      out=$d/measure-$(basename $c .mp4)
      $S/bin/heavy python3 $SK/scripts/measure.py render $c --out $out > $d/prove-measure.log 2>&1
      rm -f $out/*.png $out/sheet-*.jpg
      echo "clip: $c ($(du -k $c | cut -f1) KB); $(grep -m1 'Inside the film' $out/summary.md)"
    else echo "clip: FAILED ($d/prove-clip.log)"; tail -5 $d/prove-clip.log; fi
    rm -rf /dev/shm/l7kit-extract
  done
fi
if has check; then
  node tools/lab.mjs kit:$n > /dev/null 2>&1          # the lab's project at the page's whole length (a clip's is cut to its window)
  $S/bin/heavy npx --yes hyperframes@0.8.97 check $d/proj ${at:+--at=$at} --json > $d/contrast.json 2> $d/prove-check.log
  python3 -I -c "
import json
s = open('$d/contrast.json').read(); d = json.loads(s[s.index('{'):]); c = d.get('contrast', {})
bad = c.get('findings', [])
print('check: lint', d['lint']['errorCount'], 'errors,', d['lint'].get('warningCount', '?'), 'warnings; layout', d['layout']['errorCount'], 'errors; contrast', c.get('passed'), 'of', c.get('checked'), 'pass at ${at:-no times};', len(bad), 'findings')
for f in (d['lint'].get('findings') or [])[:6]:
    if f.get('severity') == 'error': print('   lint', json.dumps(f)[:260])
for f in (d['layout'].get('findings') or [])[:6]: print('   layout', json.dumps(f)[:260])
for f in bad[:8]: print('   contrast', json.dumps(f)[:260])
" 2>&1 | head -30
fi
rm -rf $d/proj $d/snap
