#!/bin/bash
# Group E's second proof pass on S12 after its clearance fixes (one heavy job at a time), from the film's root:
#   bash lab/s12-recap/chain2.sh > lab/s12-recap/chain2.log 2>&1
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1 MIX=voice
H="$S/bin/heavy"
echo "== probe $(date +%T)"; "$H" node lab/s12-recap/probe.mjs s12-recap 2>&1 | grep -v '^\[heavy\]'
echo "== clearance $(date +%T)"; "$H" node tools/clearance.mjs s12-recap > lab/s12-recap/clearance.log 2>&1; echo "rc=$?"; grep -v '^\[heavy\]' lab/s12-recap/clearance.log | head -12
echo "== prove $(date +%T)"; bash lab/s12-recap/prove.sh s12-recap 0.00,0.75,5.50,12.10,18.70,26.50,33.00,42.40,43.30,44.30,47.50,55.40,66.20,69.90,71.60,72.00 > lab/s12-recap/prove.log 2>&1; tail -4 lab/s12-recap/prove.log
echo "== seek order $(date +%T)"; "$H" node lab/s12-recap/seekorder.mjs s12-recap "40.0,0.0" "0.0,26.5,12.1" "71.0,42.4" "20.0,70.8" "72.4,71.8" > lab/s12-recap/seekorder.log 2>&1; python3 -I lab/s12-recap/seekorder.py s12-recap | tail -6
echo "== cuts $(date +%T)"; python3 -I lab/s12-recap/cuts.py
echo "== done $(date +%T)"
