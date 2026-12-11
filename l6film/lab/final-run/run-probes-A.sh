#!/bin/bash
# Part A, the probes on S1 to S11 (DOM reads: no pass frames needed), each scene's own probe tool, through heavy.
#   setsid nohup bash lab/final-run/run-probes-A.sh > lab/final-run/logs/04-probes.out 2>&1 &
# State: lab/final-run/run-probes-A.state. The old records are in lab/final-run/before/probes/.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l6film" || exit 1
exec 9> lab/final-run/run-probes-A.lock
flock -n 9 || { echo "another run-probes-A.sh is running"; exit 1; }
H="$S/bin/heavy"; ST=lab/final-run/run-probes-A.state; LOG=lab/final-run/logs
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
note "start (pid $$)"
for s in s01-cold-open s02-title s03-promise s04-recall; do "$H" node lab/s01-cold-open/probe.mjs $s > $LOG/04-probe-$s.txt 2>&1; note "$s exit $?"; done
"$H" node lab/s05-shape/probe.mjs s05-shape s06-far > $LOG/04-probe-s05-s06.txt 2>&1; note "s05-shape s06-far exit $?"
"$H" node lab/s07-slide/probe.mjs s07-slide > $LOG/04-probe-s07-slide.txt 2>&1; note "s07-slide exit $?"
for s in s08-swap s09-names; do "$H" node lab/s08-swap/probe.mjs $s > $LOG/04-probe-$s.txt 2>&1; note "$s exit $?"; done
for s in s10-sing s11-your-turn; do "$H" node lab/s10-sing/probe.mjs $s > $LOG/04-probe-$s.txt 2>&1; note "$s exit $?"; done
note "finished"
