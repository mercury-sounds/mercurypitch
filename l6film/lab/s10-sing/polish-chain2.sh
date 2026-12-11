#!/bin/bash
# Group D's polish pass, S11 again after the reading band went to 10 % (its travel under measure.py's 16 levels at 8 %):
# the probe, the 60 and 30 fps clips with stills and measure.py, the swaps' ink, clearance, contrast, the cuts, S11's last
# frame against S12's first, the root check. From the film's root, after polish-chain.sh is done.
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
export S HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
step() { echo "$(date +%H:%M:%S) $*" >> lab/s10-sing/polish-chain.log; }
step "chain 2 start"
"$S/bin/heavy" node lab/s10-sing/probe.mjs s11-your-turn > lab/s11-your-turn/probe.log 2>&1; step "s11 probe: $(grep 'pass;' lab/s11-your-turn/probe.log)"
bash lab/s10-sing/prove.sh s11-your-turn 0,17.4,17.525,17.6,32.0,32.06,42.775,24.775,26.375,28.175,50.0,50.025,50.1,50.475,50.775,51.075,51.6,58.2 > lab/s11-your-turn/prove.log 2>&1; step "s11 prove: $(grep -h 'Inside\|Final' lab/s11-your-turn/prove.log | tr '\n' ' ')"
python3 -I lab/s11-your-turn/polish/ink.py lab/s11-your-turn/clip-60.mp4 lab/s11-your-turn/polish/ink-after > lab/s11-your-turn/polish/ink-after.log 2>&1; step "s11 ink: $(grep -v heavy lab/s11-your-turn/polish/ink-after.log | tr '\n' ' ')"
"$S/bin/heavy" node tools/clearance.mjs s11-your-turn > lab/s11-your-turn/clearance.log 2>&1; step "s11 clearance: $(grep -m1 'failure' lab/s11-your-turn/CLEARANCE.md)"
bash lab/s10-sing/contrast.sh s11-your-turn > lab/s11-your-turn/contrast.log 2>&1; step "s11 contrast: $(cut -c1-110 lab/s11-your-turn/CONTRAST.txt | grep contrast | tr '\n' ' ')"
python3 -I lab/s10-sing/cuts.py > lab/s10-sing/cuts.log 2>&1; step "cuts done"
"$S/bin/heavy" python3 -I lab/s11-your-turn/polish/cut12.py "$S/l6-pre-D-polish/lab-s11/clip-still-last-before.png" > lab/s11-your-turn/polish/cut12.log 2>&1; step "cut12: $(tr '\n' ' ' < lab/s11-your-turn/polish/cut12.log)"
"$S/bin/heavy" npx --yes hyperframes@0.8.97 check > lab/s10-sing/ROOT-CHECK.log 2>&1; step "root check: $(grep -i 'error' lab/s10-sing/ROOT-CHECK.log | tail -2 | tr '\n' ' ')"
step "polish chain 2 done"
