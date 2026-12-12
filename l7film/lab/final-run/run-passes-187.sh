#!/bin/bash
# LEAD-ANSWERS 187, item 1 (Fix A), resumable: the 9 chunks the new shots change (tools/merc-inputs.py against
# lab/final-run/before-187/merc/shots, logs/187-merc-inputs.txt), scene by scene, each through the heavy helper by the
# queue itself; then the roots, the joins, the tags check and margins in the project; then, as run-view-185.sh did,
# verify, the extents, PASSES.md and the sheets on the view root (lab/final-run/view-root/: merc/lab/dump/ in the
# project still holds the 3 December dumps), after checking its dump links are this run's. The view's outputs are
# installed by hand after they are read. Run detached, under a time limit long enough for the queue (about 2 h alone):
#   setsid nohup timeout 5h bash lab/final-run/run-passes-187.sh > lab/final-run/logs/187-run-passes.out 2>&1 &
# Never two copies: it exits if another holds the lock. State: lab/final-run/run-passes-187.state, one stamped line a
# stage. Rerunning is safe: the queue skips done jobs, and every later stage rewrites its own outputs.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l7film" || exit 1
exec 9> lab/final-run/run-passes-187.lock
flock -n 9 || { echo "another run-passes-187.sh is running"; exit 1; }
H="$S/bin/heavy"
LOG=lab/final-run/logs
V=lab/final-run/view-root
ST=lab/final-run/run-passes-187.state
JOBS=m-orange-s10,m-blue-s11,m-orange-s11,m-blue-s12,m-orange-s12,m-blue-s13,m-orange-s13,m-blue-s14,m-orange-s14
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
note "start (pid $$)"
HEAVY="$H" python3 -I tools/merc-queue.py --jobs=$JOBS >> merc/queue.out 2>&1
if python3 -I tools/merc-queue.py --list | grep -q '^todo'; then
  note "queue stopped with jobs left"; exit 1
fi
note "queue done"
"$H" python3 -I tools/merc-roots.py > $LOG/187-roots.txt 2>&1; note "roots exit $?"
"$H" python3 -I tools/merc-joins.py > $LOG/187-joins.txt 2>&1; note "joins exit $?"
python3 -I tools/merc-tags.py --check > $LOG/187-tags-check.txt 2>&1; note "tags check exit $? ($(tail -n 1 $LOG/187-tags-check.txt))"
python3 -I tools/merc-tags.py --margins > $LOG/187-tags-margins.txt 2>&1; note "tags margins exit $?"
[ -d $V/merc/lab/dump ] || { note "STOP: no view root at $V"; exit 1; }
n=$(ls $V/merc/lab/dump | wc -l); bad=$(find $V/merc/lab/dump -xtype l | wc -l)
new=$(find merc/lab/dump -maxdepth 1 -type f -newer lab/final-run/run-start.stamp -printf '%f\n' | sort | comm -23 - lab/final-run/view-dumps.txt | wc -l)
note "view: $n dump links, $bad broken; $new dump files written since the run began that the view lacks"
[ "$bad" = 0 ] && [ "$new" = 0 ] || { note "STOP: the view's dumps are not this run's"; exit 2; }
"$H" python3 -I $V/tools/merc-verify.py > $LOG/187-verify.txt 2>&1; note "verify exit $? ($(tail -n 1 $LOG/187-verify.txt))"
"$H" python3 -I $V/tools/merc-extents.py > $LOG/187-extents.txt 2>&1; note "extents exit $?"
python3 -I $V/tools/merc-passes.py > $LOG/187-passes.txt 2>&1; note "passes (PASSES.md) exit $?"
"$H" python3 -I $V/tools/merc-sheet.py > $LOG/187-sheet.txt 2>&1; note "sheet exit $?"
"$H" python3 -I $V/tools/merc-sheet.py --hops > $LOG/187-sheet-hops.txt 2>&1; note "sheet --hops exit $?"
note "finished"
