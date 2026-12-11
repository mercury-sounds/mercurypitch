#!/usr/bin/env python3
"""The polish pass's "+4" frames (every 60 fps frame 29.2 to 29.9: lab/s07-slide/polish/plus4-clip/, frames 1752 to
1794 of the whole scene's 60 fps render; or the snapshots in polish/plus4/): per frame, the
seventh arrow's top (the highest pixel of its stem, x 1319 to 1321, 20 levels or more over the ground, between the
ghost's bead and the line's), the first counted row's lift (x 1250 to 1290, y 300 to 320, against the row under it,
y 330 to 345) and "+4"'s ink (the brightest pixel in x 1356 to 1412, y 262 to 298, over the ground at x 1430).
Levels are against the first frame's (29.20), so the rows' own stripes and the encoder's floor drop out.
  python3 -I lab/s07-slide/polish/plus4-track.py [dir]   (from the film's root; default polish/plus4-clip)"""
import sys
import glob
import numpy as np
from PIL import Image
lum = lambda a: 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
D = sys.argv[1] if len(sys.argv) > 1 else 'lab/s07-slide/polish/plus4-clip'
print('| Scene time | Arrow 7: top of its stem (y) | Counted row 1: lift over 29.20 | "+4": brightest ink over 29.20 |')
print('| - | - | - | - |')
base = None
for f in sorted(glob.glob(f'{D}/still-*.png'), key=lambda p: float(p.split('still-')[1][:-4])):
    L = lum(np.asarray(Image.open(f).convert('RGB')).astype(float))
    g = np.median(L[262:299, 1425:1440])
    col = L[240:318, 1319:1322].max(1)
    hit = np.nonzero(col > g + 20)[0]
    top = f'{240 + hit.min()}' if len(hit) else '-'
    row = np.median(L[300:321, 1250:1291]) - np.median(L[330:346, 1250:1291])
    p4 = L[262:299, 1356:1413].max() - g
    if base is None:
        base = (row, p4)
    print(f'| {f.split("still-")[1][:-4]} | {top} | {row - base[0]:+.0f} | {p4 - base[1]:+.0f} |')
