#!/bin/bash
# LEAD-ANSWERS 185: a quick look at each changed scene after its edit: the probe (console errors, the scene's checks)
# with a JPEG of each time to lab/final-run/probe-185/<scene>/ (OUT), one Chromium at a time through the heavy helper.
#   bash lab/final-run/quick-probe-185.sh <scene> <film times, comma separated>
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l7film" || exit 1
s=$1
ts=$(python3 -I -c "
import json; js = open('assets/scenes.js').read(); d = json.loads(js[js.index('=') + 1:].strip().rstrip(';'))['$s']
D = d['end'] - d['start']; import math
out = []
for x in '$2'.split(','):
    x = x.strip()
    if x == 'last': out.append(math.floor((D - 1 / 60) * 60) / 60)
    else: out.append(round(float(x) - d['start'], 4))
print(','.join(f'{v:.4f}'.rstrip('0').rstrip('.') for v in out))")
mkdir -p lab/final-run/probe-185/$s
OUT=lab/final-run/probe-185/$s "$S/bin/heavy" node lab/s08-middle/probe.mjs $s $ts --shots > lab/final-run/probe-185/$s/probe.txt 2>&1
echo "$s exit $? at $ts: $(grep -cE '^\[(console error|page error|http)' lab/final-run/probe-185/$s/probe.txt) errors, $(grep -c FAIL lab/final-run/probe-185/$s/probe.txt) FAIL"
