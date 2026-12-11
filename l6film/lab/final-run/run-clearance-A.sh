#!/bin/bash
# Part A: tools/clearance.mjs on S1 to S11 (DOM reads, every 1/60 s), through heavy. Old records: before/clearance/.
#   setsid nohup bash lab/final-run/run-clearance-A.sh > lab/final-run/logs/05-clearance.out 2>&1 &
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l6film" || exit 1
exec 9> lab/final-run/run-clearance-A.lock
flock -n 9 || { echo "another run-clearance-A.sh is running"; exit 1; }
ST=lab/final-run/run-clearance-A.state
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
note "start (pid $$)"
for s in s01-cold-open s02-title s03-promise s04-recall s05-shape s06-far s07-slide s08-swap s09-names s10-sing s11-your-turn; do
  "$S/bin/heavy" node tools/clearance.mjs $s > lab/final-run/logs/05-clearance-$s.txt 2>&1; note "$s exit $?"
done
note "finished"
