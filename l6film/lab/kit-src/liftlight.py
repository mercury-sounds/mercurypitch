#!/usr/bin/env python3
"""The lift, measured as kit critic 01 measured it (LEAD-ANSWERS 69), before and after the fix round.

  python3 -I lab/kit-src/liftlight.py BEFORE.mp4 BEFORE_MEASURE_DIR AFTER.mp4 AFTER_MEASURE_DIR

BEFORE is the lift lab's clip as the critic measured it (30 fps, the shadow); AFTER the fix round's (60 fps,
light). Each MEASURE_DIR is measure.py's output for that clip (motion.csv, summary.md). Writes
lab/kit-lift/LIGHT.md and lab/kit-lift/light-<t>.png crops. Three readings, the critic's:
  1. the pixels under and on the line at x 416 (on the flat between beads 1 and 2, at F-lift), at rest (0.50)
     and at the off's end (0.85): the critic read the ground under the line going 28 to 21 (the shadow);
  2. measure.py's 0.1 s samples through the off (0.6 to 0.9): mean change and largest change (noise is 16);
  3. the hover: measure.py's samples through it (the critic's 3.8 to 4.6 in the old lab; 3.7 to 5.6 in the new,
     the hover at its film length), mean and largest change, and the holds measure.py reports there.
Frames come from the clips through ffmpeg (one frame each, light work).
"""
import csv
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
X = 416                      # the critic's column: the flat between beads 1 and 2 (beads at x 320 and 512, y 790)
BEAD3 = (704, 538)           # bead 3 at F-lift (world (740, 535)): its centre's luma
ROWS = (980, 1000, 600, 760)  # x0, x1, y0, y1: a patch of rows away from beads, arrows and type (x 980 to 1000)


def frame(clip, t):
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, 'f.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.4f}', '-i', clip, '-frames:v', '1', out], check=True)
        im = Image.open(out).convert('RGB')
        return np.asarray(im, dtype=np.float32), im.copy()


def luma(a):
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def column(a):
    col = luma(a)[740:830, X - 2:X + 3].mean(axis=1)
    top = int(np.argmax(col))
    return col, 740 + top


def read_motion(d):
    rows = []
    with open(os.path.join(d, 'motion.csv')) as f:
        for r in csv.DictReader(f):
            rows.append((float(r['t']), float(r['mean_change']), int(r['largest_change'])))
    return rows


def span(rows, a, b):
    sel = [r for r in rows if a - 1e-6 <= r[0] <= b + 1e-6]
    if not sel:
        return 'none', 0, 0
    return (f'{sel[0][0]:.1f} to {sel[-1][0]:.1f}', max(r[1] for r in sel), max(r[2] for r in sel), min(r[1] for r in sel),
            min(r[2] for r in sel))


def holds(d):
    s = open(os.path.join(d, 'summary.md')).read()
    inside = re.search(r'\*\*Inside the film:\*\* ([^\n]*)', s)
    table = s.split('## Holds')[-1].split('## Low motion')[0]
    return (inside.group(1) if inside else '-'), re.findall(r'^\| ([\d.]+) s \| ([\d.]+) s \| ([^|]*)\|$', table, re.M)


def main():
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    b_clip, b_dir, a_clip, a_dir = sys.argv[1:]
    out = ['# The lift, measured as kit critic 01 measured it', '',
           'Written by `lab/kit-src/liftlight.py` (LEAD-ANSWERS 69). **Before**: the lift lab\'s clip the critic '
           'measured (`review/critic-kit-01/work/m-lift`; 30 fps; the shadow, black at 35 %). **After**: this '
           'round\'s (`lab/kit-lift/clip.mp4`, 60 fps; light: 10 units up, 15 % brighter, the rows at 40 %, the hover\'s '
           '5-unit bob). Both at F-lift for S1 (the lift from 0.60: off to 0.85, travel to 1.65, settle to 2.00).', '',
           '## 1. On and under the line at x 416 (luma, 0 to 255)', '',
           'The critic: "Under the moving line it changes the ground by about 7 levels (28 to 21 at x 416)." A column '
           '5 px wide at x 416, y 740 to 830 (the flat between beads 1 and 2), at rest (0.50) and at the off\'s end (0.85).', '',
           '| | Line: peak luma, its y | Ground 10 to 20 px under the line | Bead 3\'s centre | The rows (x 980 to 1000, y 600 to 760) |',
           '| - | - | - | - | - |']
    for name, clip in (('Before', b_clip), ('After', a_clip)):
        vals = []
        for t in (0.50, 0.85):
            a, im = frame(clip, t)
            col, y = column(a)
            under = float(col[(y - 740) + 10:(y - 740) + 21].mean())
            L = luma(a)
            b3 = float(L[BEAD3[1] - 4:BEAD3[1] + 5, BEAD3[0] - 4:BEAD3[0] + 5].mean())
            x0, x1, y0, y1 = ROWS
            rows = float(L[y0:y1, x0:x1].mean())
            vals.append((float(col.max()), y, under, b3, rows))
            im.crop((220, 440, 820, 840)).save(os.path.join(ROOT, 'lab/kit-lift', f'light-{name.lower()}-{t:.2f}.png'))
        (p0, y0_, u0, b0, r0), (p1, y1_, u1, b1, r1) = vals
        out.append(f'| {name} | {p0:.0f} at y {y0_} to {p1:.0f} at y {y1_} ({y1_ - y0_:+d} px) | {u0:.1f} to {u1:.1f} '
                   f'({u1 - u0:+.1f}) | {b0:.0f} to {b1:.0f} ({(b1 / b0 - 1) * 100:+.0f} %) | {r0:.1f} to {r1:.1f} '
                   f'({(r1 - r0):+.1f}) |')
    out += ['', 'The crops (`light-<before|after>-<t>.png`) are x 220 to 820, y 440 to 840: beads 1 to 4 and the rows.', '',
            '## 2. The off phase in measure.py (0.1 s samples, 0.7 to 0.9)', '',
            'The critic: "The off phase registers only as a global dim: largest change 9 to 12, under measure.py\'s '
            'noise level" (16: a sample counts as a hold when no pixel changes by 16 or more).', '',
            '| | Samples | Mean change (largest of them) | Largest change |', '| - | - | - | - |']
    bm, am = read_motion(b_dir), read_motion(a_dir)
    for name, rows in (('Before', bm), ('After', am)):
        s, mx, lg, *_ = span(rows, 0.7, 0.9)
        out.append(f'| {name} | {s} s | {mx:.3f} | {lg} |')
    out += ['', '## 3. The hover in measure.py', '',
            'The critic: "The P7 hover measures as a hard hold (lab 3.8 to 4.6: mean <= 0.026, largest <= 6)". The old lab '
            'hovered about 1.0 s (the critic read 3.8 to 4.6); the new one hovers at its film length, 1.97 s (3.65 to 5.62, as 180.65 to '
            '182.62), and its samples run on through the hand-over to the travel (to 5.8).', '',
            '| | Samples | Mean change (least to most) | Largest change (least to most: under 16 with a mean under 0.1 is a hold) | Holds measure.py reports in the clip |',
            '| - | - | - | - | - |']
    for name, rows, a, b, d in (('Before', bm, 3.8, 4.6, b_dir), ('After', am, 3.8, 5.8, a_dir)):
        s, mx, lg, mn, lmin = span(rows, a, b)
        inside, hl = holds(d)
        listed = '; '.join(f'{x} s for {l} s' for x, l, _ in hl) or 'none'
        out.append(f'| {name} | {s} s | {mn:.3f} to {mx:.3f} | {lmin} to {lg} | {inside} ({listed}) |')
    out += ['', 'Every 0.1 s of the new hover and its hand-over to the travel moves a pixel by 16 or more (measure.py\'s '
            'threshold for a hold: it compares frames 0.1 s apart at 320 px wide), so none of it measures as a hold. The holds '
            'measure.py still lists in the new clip are the lab\'s own rests: its start (0 to 0.6), S1 after the settle to the '
            'lab\'s cut (2.0 to 3.1; in the film 1g\'s singing starts 0.1 s after the settle), P7 before the lift (3.3; in the '
            'film Merc is talking and the hosts idle) and its end. measure.py\'s own summaries: `review/critic-kit-01/work/m-lift/summary.md` (before) and '
            '`lab/kit-lift/measure-clip/summary.md` (after).']
    open(os.path.join(ROOT, 'lab/kit-lift/LIGHT.md'), 'w').write('\n'.join(out) + '\n')
    print('\n'.join(out))


if __name__ == '__main__':
    main()
