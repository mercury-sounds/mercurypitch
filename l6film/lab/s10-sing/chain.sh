#!/bin/bash
# Group D's proof chain: both scenes' 60 fps clips with measure.py (prove.sh), then the clearance probe on each.
# Run from the film's root: bash lab/s10-sing/chain.sh
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
bash lab/s10-sing/prove.sh s10-sing 0,0.36,1.4,2.9,4.2,5.3,6.0,7.9,11.6,12.3,14.0,16.0,17.5,19.6,21.6,25.6,27.2,28.0,28.6,29.45,30.1 > lab/s10-sing/prove.log 2>&1
bash lab/s10-sing/prove.sh s11-your-turn 2.1,5.5,6.9,11.4,11.9,12.4,16.0,17.2,18.6,21.9,24.6,26.3,28.6,30.5,32.6,33.2,34.4,35.0,35.4,41.1,44.0,47.3,48.4,50.7,53.6,54.5,56.6,58.2 > lab/s11-your-turn/prove.log 2>&1
"$S/bin/heavy" node tools/clearance.mjs s10-sing > lab/s10-sing/clearance.log 2>&1
"$S/bin/heavy" node tools/clearance.mjs s11-your-turn > lab/s11-your-turn/clearance.log 2>&1
echo chain done
