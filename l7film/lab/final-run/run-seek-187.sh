#!/bin/bash
# LEAD-ANSWERS 187, item 2 (Fix B): the seek rule again at S11's four piece starts (film 360, 390, 420 and 450), the one
# scene this round changed (Fix A changed only the hosts' chunks, which seek-order hides), as run-seek-185.sh proved
# them: each start reached directly against the same frame after t - 0.1 and after t - 1/60 (tools/seek-order.mjs;
# 0 px is the pass). run-seek-185.sh copied; changed only its name, lock, state, output folder and cases.
#   setsid nohup timeout 1h bash lab/final-run/run-seek-187.sh > lab/final-run/logs/187-seek.out 2>&1 &
# Never two copies (the lock). State: lab/final-run/run-seek-187.state. Output: lab/final-run/seek-187/.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l7film" || exit 1
exec 9> lab/final-run/run-seek-187.lock
flock -n 9 || { echo "another run-seek-187.sh is running"; exit 1; }
F=lab/final-run; ST=$F/run-seek-187.state; O=$F/seek-187
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
export SEEK_OUT=/dev/shm/l7-seek-187
trap 'rm -rf /dev/shm/l7-seek-187' EXIT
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

run starts-s11 s11-your-turn $(case3 9.305 39.305 69.305 99.305)
note "finished"
