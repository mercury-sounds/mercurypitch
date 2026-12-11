#!/bin/bash
# LEAD-ANSWERS 185, step 4: the seek rule again at every piece start inside a scene this round changed (S1, S3, S6, S9,
# S10, S11, S12) and in S8 (its host chunk changed), as run-seek-B.sh proved them: each start reached directly against
# the same frame after t - 0.1 and after t - 1/60 (tools/seek-order.mjs, the hosts' videos hidden; 0 px is the pass),
# S8's two also after the landing and the pull. Each scene's cases in one heavy slot.
#   setsid nohup timeout 1h bash lab/final-run/run-seek-185.sh > lab/final-run/logs/185-seek.out 2>&1 &
# Never two copies (the lock). State: lab/final-run/run-seek-185.state. Output: lab/final-run/seek-185/.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l7film" || exit 1
exec 9> lab/final-run/run-seek-185.lock
flock -n 9 || { echo "another run-seek-185.sh is running"; exit 1; }
F=lab/final-run; ST=$F/run-seek-185.state; O=$F/seek-185
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
export SEEK_OUT=/dev/shm/l7-seek-185
trap 'rm -rf /dev/shm/l7-seek-185' EXIT
mkdir -p $O
note "start (pid $$)"
case3() { python3 -I -c "
import sys
for t in sys.argv[1:]:
    x = float(t); print(f'{x:.4f},{x - 0.1:.4f},{x - 1 / 60:.4f}'.replace('.0000', ''))" "$@"; }

run() {   # run <name> <scene> <cases...>
  local name=$1 scene=$2; shift 2
  [ -f $O/$name.txt ] && grep -q '^exit ' $O/$name.txt && return
  "$S/bin/heavy" node tools/seek-order.mjs $scene "$@" > $O/$name.txt 2>&1; local rc=$?
  echo "exit $rc" >> $O/$name.txt
  note "$name ($scene, $# cases) exit $rc: $(grep -c ' 0 px differ' $O/$name.txt) at 0 px, $(grep -cE ' [1-9][0-9]* px differ' $O/$name.txt) differing"
}

run starts-s01 s01-cold-open $(case3 30.0)
run starts-s03 s03-promise $(case3 7.69)
run starts-s06 s06-sounds $(case3 9.9 39.9)
run starts-s08 s08-middle $(case3 13.985 43.985) 13.985,0,13.9683 43.985,33.2,33.4,35.0,43.9683
run starts-s09 s09-types $(case3 7.13 37.13)
run starts-s10 s10-sing $(case3 15.085)
run starts-s11 s11-your-turn $(case3 9.305 39.305 69.305 99.305)
run starts-s12 s12-recap $(case3 18.015 48.015 78.015)
note "finished"
