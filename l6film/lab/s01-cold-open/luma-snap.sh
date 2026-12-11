#!/bin/bash
# The frame's mean luma through the pass, on snapshots (a quick look while tuning; the proof is luma.py on the
# 60 fps clip): bash lab/s01-cold-open/luma-snap.sh
S=${S:-/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad}
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
T=$(python3 -c "print(','.join(f'{39.8 + i / 30:.3f}' for i in range(28)))")
"$S/bin/heavy" node tools/lab.mjs s01-cold-open "$T" > /dev/null 2>&1
python3 -I - <<'PY'
import glob, numpy as np
from PIL import Image
for p in sorted(glob.glob('lab/s01-cold-open/still-*.png'), key=lambda s: float(s.split('still-')[1][:-4])):
    a = np.asarray(Image.open(p).convert('RGB')).astype(float)
    print(p.split('still-')[1][:-4], round((0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]).mean(), 2))
PY
