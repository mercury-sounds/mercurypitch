#!/bin/bash
# LEAD-ANSWERS 185, item 1, resumable: the 12 chunks the new shots change (tools/merc-inputs.py, logs/185-merc-inputs.md),
# scene by scene (Merc's S8 and S9 first, then each scene's pair), each through the heavy helper by the queue itself;
# then the roots, the joins, verify, the extents, the tags check and margins, PASSES.md and the passes' sheet.
# Run detached, from anywhere, under a time limit long enough for the queue (about 2.5 h alone):
#   setsid nohup timeout 6h bash lab/final-run/run-passes-185.sh > lab/final-run/logs/185-run-passes.out 2>&1 &
# Never two copies: it exits if another holds the lock. State: lab/final-run/run-passes-185.state, one stamped line a
# stage. Rerunning is safe: the queue skips done jobs, and every later stage rewrites its own outputs.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l7film" || exit 1
exec 9> lab/final-run/run-passes-185.lock
flock -n 9 || { echo "another run-passes-185.sh is running"; exit 1; }
H="$S/bin/heavy"
LOG=lab/final-run/logs
ST=lab/final-run/run-passes-185.state
JOBS=m-blue-s08,m-blue-s09,m-blue-s10,m-orange-s10,m-blue-s11,m-orange-s11,m-blue-s12,m-orange-s12,m-blue-s13,m-orange-s13,m-blue-s14,m-orange-s14
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
note "start (pid $$)"
HEAVY="$H" python3 -I tools/merc-queue.py --jobs=$JOBS >> merc/queue.out 2>&1
if python3 -I tools/merc-queue.py --list | grep -q '^todo'; then
  note "queue stopped with jobs left"; exit 1
fi
note "queue done"
"$H" python3 -I tools/merc-roots.py > $LOG/185-roots.txt 2>&1; note "roots exit $?"
"$H" python3 -I tools/merc-joins.py > $LOG/185-joins.txt 2>&1; note "joins exit $?"
"$H" python3 -I tools/merc-verify.py > $LOG/185-verify.txt 2>&1; note "verify exit $?"
"$H" python3 -I tools/merc-extents.py > $LOG/185-extents.txt 2>&1; note "extents exit $?"
python3 -I tools/merc-tags.py --check > $LOG/185-tags-check.txt 2>&1; note "tags check exit $? ($(tail -n 1 $LOG/185-tags-check.txt))"
python3 -I tools/merc-tags.py --margins > $LOG/185-tags-margins.txt 2>&1; note "tags margins exit $?"
python3 -I tools/merc-passes.py > $LOG/185-passes.txt 2>&1; note "passes (PASSES.md) exit $?"
"$H" python3 -I tools/merc-sheet.py > $LOG/185-sheet.txt 2>&1; note "sheet exit $?"
note "finished"
