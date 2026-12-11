#!/bin/bash
# Part A, a look after the checks: S8's two clearance failures at scene 54.95 (the mix-up card's panel against
# "middle" and "the ends"), as PNG shots of the scene page (lab/s08-middle/probe.mjs --shots --png, the hosts hidden)
# either side of it. The shots are moved to lab/final-run/checks-A/s08-middle/shots/ and the probe's folder, which
# this run makes, is removed. Waits for run-checks-A.sh (its lock).
#   setsid nohup timeout 30m bash lab/final-run/run-extra-A.sh > lab/final-run/logs/05-run-extra-A.out 2>&1 &
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l7film" || exit 1
exec 7> lab/final-run/run-extra-A.lock
flock -n 7 || { echo "another run-extra-A.sh is running"; exit 1; }
flock lab/final-run/run-checks-A.lock true
ST=lab/final-run/run-extra-A.state
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
note "start (pid $$)"
[ -e lab/s08-middle/probe ] && { note "lab/s08-middle/probe exists already: stop"; exit 1; }
"$S/bin/heavy" node lab/s08-middle/probe.mjs s08-middle 54.8,54.85,54.9,54.95,55,55.1,55.3,55.65 --shots --png > lab/final-run/checks-A/s08-middle/shots.txt 2>&1
note "s08 shots exit $?"
mkdir -p lab/final-run/checks-A/s08-middle/shots
mv lab/s08-middle/probe/*.png lab/final-run/checks-A/s08-middle/shots/ && rmdir lab/s08-middle/probe
note "finished"
