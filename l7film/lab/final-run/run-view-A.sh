#!/bin/bash
# Part A, step A3's last four stages again, on a view of the project that holds only this run's dumped frames.
# merc/lab/dump/ also holds 210 files from the 3 December passes (30 fps frame numbers, not this run's, not to be
# removed by this run): merc-verify compared them with this run's frames (11 "looks like" problems, "9 dumped
# frames, the queue dumps 6") and merc-passes' feet() read a root index outside the new chunks (IndexError), which
# stopped extents, PASSES.md and the sheet. Lesson 6's final run met the same and ran these tools on a view root.
# The view, lab/final-run/view-root/: every entry of the project linked, except merc/, which is real: its shots,
# talk and notes linked, merc/lab/dump/ holding links to the dumps written since this run started (09:27 UTC), and
# merc/review/ and merc/PASSES.md written fresh there (the tools take their root from their own path). Nothing in
# the project is written; the outputs are installed by hand after they are read.
#   setsid nohup timeout 1h bash lab/final-run/run-view-A.sh > lab/final-run/logs/03b-run-view-A.out 2>&1 &
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P=$S/l7film
cd "$P" || exit 1
exec 8> lab/final-run/run-view-A.lock
flock -n 8 || { echo "another run-view-A.sh is running"; exit 1; }
H="$S/bin/heavy"; V=lab/final-run/view-root; LOG=lab/final-run/logs; ST=lab/final-run/run-view-A.state
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
note "start (pid $$)"
if [ ! -d $V ]; then
  mkdir -p $V/merc/lab/dump $V/merc/review
  for e in "$P"/* "$P"/.[!.]*; do
    b=$(basename "$e"); case $b in merc|lab|'.[!.]*') continue ;; esac
    ln -s "$e" $V/"$b"
  done
  for b in shots talk NOTES.md final-report.md render.log queue.out; do ln -s "$P/merc/$b" $V/merc/$b; done
  touch -d '2026-12-11 09:27:05 UTC' lab/final-run/run-start.stamp
  find merc/lab/dump -maxdepth 1 -type f -newer lab/final-run/run-start.stamp -printf '%f\n' | sort > lab/final-run/view-dumps.txt
  while read -r f; do ln -s "$P/merc/lab/dump/$f" $V/merc/lab/dump/$f; done < lab/final-run/view-dumps.txt
  note "view built: $(wc -l < lab/final-run/view-dumps.txt) dump files linked, $(ls merc/lab/dump | wc -l) in the folder"
fi
"$H" python3 -I $V/tools/merc-verify.py > $LOG/03b-verify.txt 2>&1; note "verify exit $? ($(tail -n 1 $LOG/03b-verify.txt))"
"$H" python3 -I $V/tools/merc-extents.py > $LOG/03b-extents.txt 2>&1; note "extents exit $?"
python3 -I $V/tools/merc-passes.py > $LOG/03b-passes.txt 2>&1; note "passes (PASSES.md) exit $?"
"$H" python3 -I $V/tools/merc-sheet.py > $LOG/03b-sheet.txt 2>&1; note "sheet exit $?"
"$H" python3 -I $V/tools/merc-sheet.py --hops > $LOG/03b-sheet-hops.txt 2>&1; note "sheet --hops exit $?"
note "finished"
