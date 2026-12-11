#!/bin/bash
# Part B, before the pieces: the brief's two seek residuals found again on the final clock, and every piece's first
# frame proved, with tools/seek-order.mjs (each case: the target on a fresh page directly, and after the earlier
# times; 0 px is the pass). Waits for run-183.sh (its lock) first; each scene's cases in one heavy slot.
#   S7: the range beads' rims (18 px at 12.4, 12.7 and 13.1 before the voices): scene 8.0 to 17.0 every 0.25 s, and
#       those three times, each after t - 0.1 and t - 1/60.
#   S8: the climb's zoom landing (33.075 on the scratch clock; 33.30 on the final clock, film 229.315) to the next
#       camera move (the pull at NEAR, 34.715): 33.20 to 38.0, each after t - 0.1 and t - 1/60.
#   Every piece start (film 30 k, k = 1 to 18, at its scene time), after t - 0.1 and t - 1/60; the two in S8 also
#       after a history through the landing and the pull.
#   setsid nohup timeout 1h bash lab/final-run/run-seek-B.sh > lab/final-run/logs/B0-seek.out 2>&1 &
# Never two copies (the lock). State: lab/final-run/run-seek-B.state. Output: lab/final-run/seek-B/.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l7film" || exit 1
exec 9> lab/final-run/run-seek-B.lock
flock -n 9 || { echo "another run-seek-B.sh is running"; exit 1; }
F=lab/final-run; ST=$F/run-seek-B.state; O=$F/seek-B
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
export SEEK_OUT=/dev/shm/l7-seek-B
trap 'rm -rf /dev/shm/l7-seek-B' EXIT
mkdir -p $O
note "start (pid $$); waiting for run-183.sh"
flock lab/final-run/run-183.lock true
note "run-183.sh done"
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

s7=$(python3 -I -c "print(' '.join(f'{8 + 0.25 * k:.2f}' for k in range(37)) + ' 12.4 12.7 13.1')")
run s07-scan s07-range $(case3 $s7)
s8=$(echo 33.20 33.25 33.30 33.32 33.35 33.45 33.6 33.8 34.0 34.2 34.4 34.6 34.65 34.70 34.75 34.8 34.9 35.0 35.3 35.6 36.0 36.5 37.0 38.0)
run s08-window s08-middle $(case3 $s8)

# every piece start, by scene (film 30 k)
run starts-s01 s01-cold-open $(case3 30.0)
run starts-s03 s03-promise $(case3 7.69)
run starts-s05 s05-siren $(case3 13.76)
run starts-s06 s06-sounds $(case3 9.9 39.9)
run starts-s07 s07-range $(case3 8.875) 8.875,0,5.0,8.8583
run starts-s08 s08-middle $(case3 13.985 43.985) 13.985,0,13.9683 43.985,33.2,33.4,35.0,43.9683
run starts-s09 s09-types $(case3 7.13 37.13)
run starts-s10 s10-sing $(case3 15.085)
run starts-s11 s11-your-turn $(case3 9.305 39.305 69.305 99.305)
run starts-s12 s12-recap $(case3 18.015 48.015 78.015)
# second pass (15:40 UTC): the S7 scan showed the rims' residual from 8.0 to 14.25 on this clock, with film 180.0 (S7
# 8.875) inside it; so the scan from S7's start, the candidate boundaries a uniform chunk grid allows there (film
# 175.0 = S7 3.875, film 200.0 = S8 3.985), and the S8 landing's last frames
s7a=$(python3 -I -c "print(' '.join(f'{0.25 * k:.2f}' for k in range(1, 32)))")
run s07-scan-early s07-range $(case3 $s7a)
run cand-s07 s07-range $(case3 3.875 3.8583) 3.875,0,3.8583 3.875,1.0,2.0,3.0,3.8583 3.875,3.5,3.6,3.7,3.8,3.8583
run cand-s08 s08-middle $(case3 3.985) 3.985,0,3.9683 3.985,1.0,2.0,3.0,3.9683
run s08-landing s08-middle $(case3 33.3167 33.3333 33.34)
note "finished"
