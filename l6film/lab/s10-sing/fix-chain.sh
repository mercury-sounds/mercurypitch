#!/bin/bash
# Group D's fix round proof chain (LEAD-ANSWERS 129): S11's probe again, both scenes' 60 fps clips with measure.py,
# contrast, clearance, seek order on pixels, the cuts on pixels, the root check. Run from the film's root:
#   bash lab/s10-sing/fix-chain.sh        (log: lab/s10-sing/fix-chain.log)
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
step() { echo "$(date +%H:%M:%S) $*" >> lab/s10-sing/fix-chain.log; }
step start
"$S/bin/heavy" node lab/s10-sing/probe.mjs s10-sing > lab/s10-sing/probe.log 2>&1; step "s10 probe: $(tail -1 lab/s10-sing/probe.log)"
"$S/bin/heavy" node lab/s10-sing/seekorder.mjs s10-sing "10,0.36" "20,3.2" > lab/s10-sing/seekorder-snap.log 2>&1; python3 -I lab/s10-sing/seekorder.py s10-sing > lab/s10-sing/seekorder-snap.out 2>&1; step "s10 still at 0.36 and 3.2: $(grep -c png lab/s10-sing/seekorder-snap.log)"
bash lab/s10-sing/prove.sh s10-sing 0,0.36,1.4,2.4,2.62,2.65,2.9,3.2,4.2,4.8,12.3,16.0,19.6,21.6,27.2,28.0,28.6,29.1,30.1 > lab/s10-sing/prove.log 2>&1; step "s10 prove: $(grep -h 'Inside\|Final' lab/s10-sing/prove.log | tr '\n' ' ')"
bash lab/s10-sing/contrast.sh s10-sing > lab/s10-sing/contrast.log 2>&1; step "s10 contrast done"
bash lab/s10-sing/prove.sh s11-your-turn 0,2.4,5.5,8.0,11.0,11.7,12.4,17.5,17.6,17.7,18.6,22.0,24.6,26.3,28.0,31.9,32.05,32.1,32.6,33.3,38.0,44.0,47.6,49.95,50.1,51.0,56.6,57.9,58.2 > lab/s11-your-turn/prove.log 2>&1; step "s11 prove: $(grep -h 'Inside\|Final' lab/s11-your-turn/prove.log | tr '\n' ' ')"
bash lab/s10-sing/contrast.sh s11-your-turn > lab/s11-your-turn/contrast.log 2>&1; step "s11 contrast done"
"$S/bin/heavy" node tools/clearance.mjs s10-sing > lab/s10-sing/clearance.log 2>&1; step "s10 clearance: $(tail -1 lab/s10-sing/clearance.log)"
"$S/bin/heavy" node tools/clearance.mjs s11-your-turn > lab/s11-your-turn/clearance.log 2>&1; step "s11 clearance: $(tail -1 lab/s11-your-turn/clearance.log)"
"$S/bin/heavy" node lab/s10-sing/seekorder.mjs s10-sing "29.45,10,30.59" "2,25.6" "28,29.1" "20,3.2" > lab/s10-sing/seekorder.log 2>&1
python3 -I lab/s10-sing/seekorder.py s10-sing >> lab/s10-sing/seekorder.log 2>&1; step "s10 seek order done"
"$S/bin/heavy" node lab/s10-sing/seekorder.mjs s11-your-turn "40,5.5" "50,12.4" "5,38.0" "20,44.0" "58.43,3,47.6" "10,58.43" > lab/s11-your-turn/seekorder.log 2>&1
python3 -I lab/s10-sing/seekorder.py s11-your-turn >> lab/s11-your-turn/seekorder.log 2>&1; step "s11 seek order done"
python3 -I lab/s10-sing/cuts.py > lab/s10-sing/cuts.log 2>&1; step "cuts done"
"$S/bin/heavy" npx --yes hyperframes@0.8.97 check > lab/s10-sing/ROOT-CHECK.log 2>&1; step "root check: $(grep -i 'error' lab/s10-sing/ROOT-CHECK.log | tail -2 | tr '\n' ' ')"
step "fix chain done"
