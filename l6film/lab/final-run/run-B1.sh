#!/bin/bash
# Part B step 1: rerun-six.sh as written, with a state file.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
ST=$S/l6film/lab/final-run/run-B1.state
exec 9>$S/l6film/lab/final-run/run-B1.lock; flock -n 9 || { echo "already running"; exit 1; }
echo "started $(date -u +%FT%TZ)" > $ST
if bash $S/l6-voices/rerun-six.sh; then echo "finished $(date -u +%FT%TZ)" >> $ST; else rc=$?; echo "failed rc=$rc $(date -u +%FT%TZ)" >> $ST; exit $rc; fi
