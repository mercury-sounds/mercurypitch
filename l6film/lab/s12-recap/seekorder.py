#!/usr/bin/env python3
"""Compare the pairs lab/s12-recap/seekorder.mjs saved: python3 -I lab/s12-recap/seekorder.py <scene-id>
Writes lab/<scene-id>/SEEK-ORDER.md: per target time, the pixels that differ between the frame seeked to directly and
the same frame reached after other times (any channel, by 1 or more and by 16 or more), and the largest difference."""
import glob, os, sys
import numpy as np
from PIL import Image
sid = sys.argv[1]
d = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), sid, 'seekorder')
rows = [f'# Seek order: {sid}', '', 'Written by `lab/s12-recap/seekorder.py` from the pairs `lab/s12-recap/seekorder.mjs` saved (Chromium, the hosts\' videos hidden). '
        'Each frame is seeked to directly on a fresh page, and again on a fresh page after other times.', '',
        '| Scene time | Pixels that differ | By 16 or more | Largest difference (0 to 255) |', '| - | - | - | - |']
for a in sorted(glob.glob(os.path.join(d, '*-direct.png'))):
    b = a.replace('-direct.png', '-after.png')
    A, B = (np.asarray(Image.open(p).convert('RGB')).astype(int) for p in (a, b))
    df = np.abs(A - B).max(axis=2)
    name = os.path.basename(a).replace('-direct.png', '')
    name = name[3:] + ', twice in straight order from 0 (every 1/30 s)' if name.startswith('seq') else name[1:] + ', direct against after other times'
    rows.append(f'| {name} | {(df > 0).sum()} | {(df >= 16).sum()} | {df.max()} |')
open(os.path.join(os.path.dirname(d), 'SEEK-ORDER.md'), 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
