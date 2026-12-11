#!/bin/bash
# Group D's third pass, after S10's type-layout fix: S10's 60 fps clip and measure, its contrast, the cuts on pixels,
# S11's probe again, and the root check. Run from the film's root: bash lab/s10-sing/chain3.sh
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
bash lab/s10-sing/prove.sh s10-sing 0,0.36,1.4,2.9,4.2,5.3,5.95,6.5,7.9,11.6,12.3,14.0,16.0,17.5,19.6,21.6,25.6,27.2,28.0,28.6,29.45,30.1 > lab/s10-sing/prove.log 2>&1
bash lab/s10-sing/contrast.sh s10-sing > lab/s10-sing/contrast.log 2>&1
python3 -I lab/s10-sing/cuts.py > lab/s10-sing/cuts.log 2>&1
"$S/bin/heavy" node lab/s10-sing/probe.mjs s11-your-turn > lab/s11-your-turn/probe.log 2>&1
"$S/bin/heavy" npx --yes hyperframes@0.8.97 check > lab/s10-sing/ROOT-CHECK.log 2>&1
echo chain3 done
