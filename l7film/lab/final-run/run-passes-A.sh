#!/bin/bash
# Part A, step A3 of Lesson 7's final run, resumable: every job at 60 fps in merc-queue.py's final order
# (each job through the heavy helper, by the queue itself), then the roots, the joins, verify, the extents,
# the tags check on every scene, PASSES.md and the passes' contact sheet.
# Run detached, from anywhere, under a time limit long enough for the whole queue (about 4.1 h alone):
#   setsid nohup timeout 10h bash lab/final-run/run-passes-A.sh > lab/final-run/logs/03-run-passes-A.out 2>&1 &
# Never two copies: it exits if another holds the lock. State: lab/final-run/run-passes-A.state, one stamped
# line a stage. Rerunning is safe: the queue skips done jobs (a dead job's .part.webm is rendered again
# whole), and every later stage rewrites its own outputs.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l7film" || exit 1
exec 9> lab/final-run/run-passes-A.lock
flock -n 9 || { echo "another run-passes-A.sh is running"; exit 1; }
H="$S/bin/heavy"
LOG=lab/final-run/logs
ST=lab/final-run/run-passes-A.state
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
note "start (pid $$)"
HEAVY="$H" python3 -I tools/merc-queue.py --order=final >> merc/queue.out 2>&1
if python3 -I tools/merc-queue.py --order=final --list | grep -q '^todo'; then
  note "queue stopped with jobs left"; exit 1
fi
note "queue done"
"$H" python3 -I tools/merc-roots.py > $LOG/03-roots.txt 2>&1; note "roots exit $?"
"$H" python3 -I tools/merc-joins.py > $LOG/03-joins.txt 2>&1; note "joins exit $?"
"$H" python3 -I tools/merc-verify.py > $LOG/03-verify.txt 2>&1; note "verify exit $?"
"$H" python3 -I tools/merc-extents.py > $LOG/03-extents.txt 2>&1; note "extents exit $?"
python3 -I tools/merc-tags.py --check > $LOG/03-tags-check.txt 2>&1; note "tags check exit $? ($(tail -n 1 $LOG/03-tags-check.txt))"
python3 -I tools/merc-tags.py --margins > $LOG/03-tags-margins.txt 2>&1; note "tags margins exit $?"
python3 -I tools/merc-passes.py > $LOG/03-passes.txt 2>&1; note "passes (PASSES.md) exit $?"
"$H" python3 -I tools/merc-sheet.py > $LOG/03-sheet.txt 2>&1; note "sheet exit $?"
note "finished"
