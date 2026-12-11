#!/bin/bash
# Group D's fix round: both scenes' probes. Run from the film's root.
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
"$S/bin/heavy" node lab/s10-sing/probe.mjs s10-sing > lab/s10-sing/probe.log 2>&1
"$S/bin/heavy" node lab/s10-sing/probe.mjs s11-your-turn > lab/s11-your-turn/probe.log 2>&1
echo probes done
