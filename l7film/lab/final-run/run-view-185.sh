#!/bin/bash
# LEAD-ANSWERS 185, item 1's merc checks: run-passes-185.sh's last four stages again on the view root, as Part A did
# (run-view-A.sh): merc/lab/dump/ still holds the 210 files of the 3 December passes, so in the project verify read
# 11 false problems ("9 dumped frames, the queue dumps 6") and merc-passes' feet() an index outside the chunks
# (IndexError), which stopped extents, PASSES.md and the sheet (logs/185-verify.txt and the rest). The view,
# lab/final-run/view-root/, is Part A's: the project linked, merc/ real, its merc/lab/dump/ the links to the 336 dump
# files this run's passes write (the 185 queue rewrote the 12 changed chunks' dumps under the same names; none new).
# Nothing in the project is written; the outputs are installed by hand after they are read.
#   setsid nohup timeout 1h bash lab/final-run/run-view-185.sh > lab/final-run/logs/185b-run-view.out 2>&1 &
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P=$S/l7film
cd "$P" || exit 1
exec 8> lab/final-run/run-view-185.lock
flock -n 8 || { echo "another run-view-185.sh is running"; exit 1; }
H="$S/bin/heavy"; V=lab/final-run/view-root; LOG=lab/final-run/logs; ST=lab/final-run/run-view-185.state
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
note "start (pid $$)"
[ -d $V/merc/lab/dump ] || { note "STOP: no view root at $V"; exit 1; }
n=$(ls $V/merc/lab/dump | wc -l); bad=$(find $V/merc/lab/dump -xtype l | wc -l)
new=$(find merc/lab/dump -maxdepth 1 -type f -newer lab/final-run/run-start.stamp -printf '%f\n' | sort | comm -23 - lab/final-run/view-dumps.txt | wc -l)
note "view: $n dump links, $bad broken; $new dump files written since the run began that the view lacks"
[ "$bad" = 0 ] && [ "$new" = 0 ] || { note "STOP: the view's dumps are not this run's"; exit 2; }
"$H" python3 -I $V/tools/merc-verify.py > $LOG/185b-verify.txt 2>&1; note "verify exit $? ($(tail -n 1 $LOG/185b-verify.txt))"
"$H" python3 -I $V/tools/merc-extents.py > $LOG/185b-extents.txt 2>&1; note "extents exit $?"
python3 -I $V/tools/merc-passes.py > $LOG/185b-passes.txt 2>&1; note "passes (PASSES.md) exit $?"
"$H" python3 -I $V/tools/merc-sheet.py > $LOG/185b-sheet.txt 2>&1; note "sheet exit $?"
"$H" python3 -I $V/tools/merc-sheet.py --hops > $LOG/185b-sheet-hops.txt 2>&1; note "sheet --hops exit $?"
note "finished"
