#!/bin/bash
# Part B, step 2 of Lesson 6's final run, resumable: the final shots on the clock with the six, the proof that
# S1 to S11's chunks are unchanged, the S12 to S14 jobs at 60 fps, then roots, joins, tags, verify and the sheet
# on the whole film. Run detached (never two copies: it exits if another holds the lock):
#   setsid nohup bash lab/final-run/run-B2.sh > lab/final-run/logs/B2-run.out 2>&1 &
# State: lab/final-run/run-B2.state, one stamped line a stage. On a rerun, a stage already in the state is
# skipped (the shots and the touch are never redone once done: the touch must follow the proof only).
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l6film" || exit 1
exec 9> lab/final-run/run-B2.lock
flock -n 9 || { echo "another run-B2.sh is running"; exit 1; }
H="$S/bin/heavy"
LOG=lab/final-run/logs
ST=lab/final-run/run-B2.state
SCN=s12,s13,s14
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
done_() { grep -q " $1\$" "$ST" 2>/dev/null; }
note "start (pid $$)"
if ! done_ "shots done"; then
  python3 -I tools/merc-shots.py --final > $LOG/B2-shots.txt 2>&1 || { note "shots failed"; exit 1; }
  note "shots done"
fi
if ! done_ "proof done"; then
  python3 -I lab/final-run/prove-shots.py > $LOG/B2-prove.txt 2>&1 || { note "proof failed: S1 to S11 would change"; exit 1; }
  note "proof done"
fi
if ! done_ "touch done"; then
  # the proof holds, so S1 to S11's chunks stay: newer than the rewritten shots (merc-queue's and merc-verify's test)
  ls assets/merc/m01-*-merc.* assets/merc/m-*-s0[1-9]-merc.* assets/merc/m-*-s1[01]-merc.* > $LOG/B2-touched.txt
  xargs touch < $LOG/B2-touched.txt
  note "touch done"
fi
python3 -I tools/merc-queue.py --order=final --scenes=$SCN >> merc/queue.out 2>&1
if python3 -I tools/merc-queue.py --order=final --scenes=$SCN --list | grep -q '^todo'; then
  note "queue stopped with jobs left"; exit 1
fi
note "queue done"
"$H" python3 -I tools/merc-roots.py > $LOG/B2-roots.txt 2>&1; note "roots exit $?"
"$H" python3 -I tools/merc-joins.py > $LOG/B2-joins.txt 2>&1; note "joins exit $?"
python3 -I tools/merc-tags.py s12-recap > $LOG/B2-tags-s12.txt 2>&1; note "tags s12 exit $?"
python3 -I tools/merc-tags.py s13-next > $LOG/B2-tags-s13.txt 2>&1; note "tags s13 exit $?"
python3 -I tools/merc-tags.py s14-end > $LOG/B2-tags-s14.txt 2>&1; note "tags s14 exit $?"
: > $LOG/B2-tags-check.txt
for s in s01-cold-open s02-title s03-promise s04-recall s05-shape s06-far s07-slide s08-swap s09-names s10-sing s11-your-turn s12-recap s13-next s14-end; do
  echo "== $s" >> $LOG/B2-tags-check.txt
  python3 -I tools/merc-tags.py "$s" --check >> $LOG/B2-tags-check.txt 2>&1
  echo "exit $?" >> $LOG/B2-tags-check.txt
done
note "tags check done ($(grep -c '^exit 0' $LOG/B2-tags-check.txt) of 14 exit 0)"
"$H" python3 -I tools/merc-verify.py > $LOG/B2-verify.txt 2>&1; note "verify exit $?"
"$H" python3 -I tools/merc-sheet.py > $LOG/B2-sheet.txt 2>&1; note "sheet exit $?"
note "finished"
