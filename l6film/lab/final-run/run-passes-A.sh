#!/bin/bash
# Part A, step A3 of Lesson 6's final run, resumable: the S1 to S11 jobs at 60 fps (merc-queue.py
# --order=final --scenes=...), then the roots, the joins, the tags check for S1 to S11, verify and the sheet.
# Run detached, from anywhere (never two copies: it exits if another holds the lock):
#   setsid nohup bash lab/final-run/run-passes-A.sh > lab/final-run/logs/03-run-passes-A.out 2>&1 &
# State: lab/final-run/run-passes-A.state, one stamped line a stage. Rerunning is safe: the queue
# skips done jobs, the rest rewrite their own outputs.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l6film" || exit 1
exec 9> lab/final-run/run-passes-A.lock
flock -n 9 || { echo "another run-passes-A.sh is running"; exit 1; }
H="$S/bin/heavy"
LOG=lab/final-run/logs
ST=lab/final-run/run-passes-A.state
SCN=s01,s02,s03,s04,s05,s06,s07,s08,s09,s10,s11
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
note "start (pid $$)"
python3 -I tools/merc-queue.py --order=final --scenes=$SCN >> merc/queue.out 2>&1
if python3 -I tools/merc-queue.py --order=final --scenes=$SCN --list | grep -q '^todo'; then
  note "queue stopped with jobs left"; exit 1
fi
note "queue done"
"$H" python3 -I tools/merc-roots.py > $LOG/03-roots.txt 2>&1; note "roots exit $?"
"$H" python3 -I tools/merc-joins.py > $LOG/03-joins.txt 2>&1; note "joins exit $? (S12 to S14 are Part B's)"
: > $LOG/03-tags-check.txt
for s in s01-cold-open s02-title s03-promise s04-recall s05-shape s06-far s07-slide s08-swap s09-names s10-sing s11-your-turn; do
  echo "== $s" >> $LOG/03-tags-check.txt
  python3 -I tools/merc-tags.py "$s" --check >> $LOG/03-tags-check.txt 2>&1
  echo "exit $?" >> $LOG/03-tags-check.txt
done
note "tags check done ($(grep -c '^exit 0' $LOG/03-tags-check.txt) of 11 exit 0)"
"$H" python3 -I tools/merc-verify.py > $LOG/03-verify.txt 2>&1; note "verify exit $? (S12 to S14 are Part B's)"
note "finished"
