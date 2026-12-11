#!/bin/bash
# Group E's proof chain, one heavy job at a time (each through the heavy helper), run from the film's root:
#   bash lab/s12-recap/chain.sh > lab/s12-recap/chain.log 2>&1
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1 MIX=voice
H="$S/bin/heavy"
echo "== probes $(date +%T)"
for s in s12-recap s13-next s14-end; do "$H" node lab/s12-recap/probe.mjs $s 2>&1 | grep -v '^\[heavy\]'; done
echo "== prove s12 $(date +%T)"
bash lab/s12-recap/prove.sh s12-recap 0.00,0.75,5.50,12.10,18.70,26.50,33.00,42.40,43.30,44.30,47.50,55.40,66.20,69.90,71.60 > lab/s12-recap/prove.log 2>&1; tail -4 lab/s12-recap/prove.log
echo "== clearance $(date +%T)"
for s in s12-recap s13-next s14-end; do "$H" node tools/clearance.mjs $s > lab/$s/clearance.log 2>&1; echo "$s rc=$?"; tail -4 lab/$s/clearance.log; done
echo "== contrast $(date +%T)"
bash lab/s12-recap/contrast.sh
echo "== seek order $(date +%T)"
"$H" node lab/s12-recap/seekorder.mjs s14-end "3.0,0.0,6.2" "6.2,0.3,3.0" "0.0,6.2,0.3" "seq:6.2" > lab/s14-end/seekorder.log 2>&1; python3 -I lab/s12-recap/seekorder.py s14-end
"$H" node lab/s12-recap/seekorder.mjs s13-next "9.2,3.0,9.3" "0.0,9.3,7.95" > lab/s13-next/seekorder.log 2>&1; python3 -I lab/s12-recap/seekorder.py s13-next
"$H" node lab/s12-recap/seekorder.mjs s12-recap "40.0,0.0" "0.0,26.5,12.1" "71.0,42.4" > lab/s12-recap/seekorder.log 2>&1; python3 -I lab/s12-recap/seekorder.py s12-recap
echo "== root check $(date +%T)"
"$H" npx --yes hyperframes@0.8.97 check > lab/s12-recap/ROOT-CHECK.log 2>&1; echo "root check rc=$?"; tail -15 lab/s12-recap/ROOT-CHECK.log
echo "== done $(date +%T)"
