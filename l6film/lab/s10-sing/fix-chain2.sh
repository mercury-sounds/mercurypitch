#!/bin/bash
# Group D's fix round, S11 again after the capsules' type switch (contrast through the light): probe, the 60 and 30 fps
# clips with measure.py, contrast, clearance, seek order on pixels, the cuts. Run from the film's root.
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
step() { echo "$(date +%H:%M:%S) $*" >> lab/s10-sing/fix-chain.log; }
step "chain 2 start"
python3 -I lab/s10-sing/seekorder.py s10-sing > lab/s10-sing/seekorder.out 2>&1
"$S/bin/heavy" node lab/s10-sing/probe.mjs s11-your-turn > lab/s11-your-turn/probe.log 2>&1; step "s11 probe: $(tail -1 lab/s11-your-turn/probe.log)"
bash lab/s10-sing/prove.sh s11-your-turn 0,2.4,5.5,8.0,11.0,11.7,12.4,17.5,17.6,17.7,18.6,22.0,24.6,26.3,28.0,31.9,32.05,32.1,32.6,33.3,38.0,44.0,47.6,49.95,50.1,51.0,56.6,57.9,58.2 > lab/s11-your-turn/prove.log 2>&1; step "s11 prove: $(grep -h 'Inside\|Final' lab/s11-your-turn/prove.log | tr '\n' ' ')"
bash lab/s10-sing/contrast.sh s11-your-turn > lab/s11-your-turn/contrast.log 2>&1; step "s11 contrast: $(cut -c1-110 lab/s11-your-turn/CONTRAST.txt | grep contrast | tr '\n' ' ')"
"$S/bin/heavy" node tools/clearance.mjs s11-your-turn > lab/s11-your-turn/clearance.log 2>&1; step "s11 clearance: $(grep -m1 'failures' lab/s11-your-turn/CLEARANCE.md)"
"$S/bin/heavy" node lab/s10-sing/seekorder.mjs s11-your-turn "40,5.5" "50,12.4" "5,38.0" "20,44.0" "58.43,3,47.6" "10,58.43" > lab/s11-your-turn/seekorder.log 2>&1
python3 -I lab/s10-sing/seekorder.py s11-your-turn >> lab/s11-your-turn/seekorder.log 2>&1; step "s11 seek order done"
python3 -I lab/s10-sing/cuts.py > lab/s10-sing/cuts.log 2>&1; step "cuts done"
python3 -I lab/s10-sing/fix-sheets.py > lab/s10-sing/fix-sheets.log 2>&1; step "sheets done"
step "fix chain 2 done"
