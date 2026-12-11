#!/bin/bash
# Group D's fix round: lab stills of both scenes at the fix's times. Run from the film's root.
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
"$S/bin/heavy" node tools/lab.mjs s10-sing 0.36,2.40,2.63,3.2,4.6,12.3,16.0,21.6,28.6,29.1,30.59 > lab/s10-sing/fix-stills.log 2>&1
"$S/bin/heavy" node tools/lab.mjs s11-your-turn 0,2.4,5.5,8.0,11.7,12.4,17.62,18.6,22.0,26.3,31.95,32.6,33.3,38.0,44.0,47.6,50.0,51.0,56.6,58.43 > lab/s11-your-turn/fix-stills.log 2>&1
echo stills done
