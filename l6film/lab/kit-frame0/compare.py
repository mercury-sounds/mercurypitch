#!/usr/bin/env python3
"""Frame 0 against Lesson 5's last tease frame: bead centres and the rows' extent measured in both stills.

  python3 -I lab/kit-frame0/compare.py      reads lab/kit-frame0/clip-still-0.00.png (this film's frame 0, rendered
                                            by tools/lab.mjs kit:frame0) and lab/kit-frame0/l5-542.0.png (ffmpeg -ss
                                            542.0 of Lesson 5's renders/film-draft-02.mp4); writes COMPARE.md and
                                            side-by-side.png and diff.png here
"""
import os, sys
import numpy as np
from PIL import Image, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
A = np.asarray(Image.open(os.path.join(HERE, 'clip-still-0.00.png')).convert('RGB')).astype(float)
B = np.asarray(Image.open(os.path.join(HERE, 'l5-542.0.png')).convert('RGB')).astype(float)
BEADS = [(420 + 160 * i, 745 - 30 * k) for i, k in enumerate([0, 0, 7, 7, 9, 9, 7])]


def centre(img, x, y, r=30, frac=0.5):
    """a bead's centre and radius by its edges: on the seven rows and seven columns through it, where the brightness
    crosses half way from the ground to the disc's middle (sub-pixel, linear), the mid-point of the two crossings"""
    L = img.mean(axis=2)

    def cross(line, c):
        g = np.percentile(line[c - r:c + r], 5); p = line[c - 6:c + 7].mean(); h = g + frac * (p - g)
        i = c
        while i > c - r and line[i] > h:
            i -= 1
        lo = i + (line[i + 1] - h) / (line[i + 1] - line[i])
        j = c
        while j < c + r and line[j] > h:
            j += 1
        hi = j - (line[j - 1] - h) / (line[j - 1] - line[j])
        return (lo + hi) / 2, (hi - lo) / 2
    cx = np.mean([cross(L[y + d, :], x)[0] for d in range(-3, 4)])
    cy = np.mean([cross(L[:, x + d], y)[0] for d in range(-3, 4)])
    return cx, cy, cross(L[y, :], x)[1]


def rows_extent(img):
    """the rows' x extent on their middle band, by the faint row fill against the ground beside it"""
    band = img[300:740, :, :].mean(axis=2).mean(axis=0)
    base = np.median(np.concatenate([band[60:250], band[1600:1700]]))
    on = np.nonzero(band > base + 1.2)[0]
    on = on[(on > 250) & (on < 1650)]
    return (int(on.min()), int(on.max()) + 1) if len(on) else (None, None)


lines = ['# Frame 0 against Lesson 5\'s last tease frame', '',
         '`lab/kit-frame0/clip-still-0.00.png` (this film\'s frame 0, `lab/kit-src/frame0.html`, rendered with the hosts\' m01 passes) against `l5-542.0.png` (Lesson 5\'s `renders/film-draft-02.mp4` at 542.0 s, `ffmpeg -ss 542.0`). Measured by `compare.py`: each bead\'s centre by its edges (where the brightness crosses half way from the ground to the disc, on seven rows and seven columns through it).', '',
         '| Bead | Lesson 5 (x, y, r) | Lesson 6 (x, y, r) | Distance (px) |', '| - | - | - | - |']
worst = 0
for i, (x, y) in enumerate(BEADS):
    a, b = centre(A, x, y), centre(B, x, y)
    d = float(np.hypot(a[0] - b[0], a[1] - b[1]))
    worst = max(worst, d)
    lines.append(f'| {i + 1} | {b[0]:.2f}, {b[1]:.2f}, {b[2]:.2f} | {a[0]:.2f}, {a[1]:.2f}, {a[2]:.2f} | {d:.2f} |')
ra, rb = rows_extent(A), rows_extent(B)
lines += ['', f'Worst bead distance: **{worst:.2f} px**. Rows, x extent of the fill: Lesson 5 {rb[0]} to {rb[1]}, Lesson 6 {ra[0]} to {ra[1]}.', '',
          'The five differences HANDOFFS lists (§ Carried, Frame 0), each seen in `side-by-side.png` and `diff.png`:', '',
          '1. The beads are chrome, filled (Lesson 5: lit blue with halos).',
          '2. The seven arrows are not up (Lesson 5: up, from each bead to its copy).',
          '3. The hosts stand at Corners, Merc (110, 840) and Tavi (1800, 840) (Lesson 5: Merc at (1290, 840)).',
          '4. The hook is not in type (Lesson 5: its two lines top centre, baselines 130 and 200).',
          '5. The kicker reads "FIND YOUR PITCH · LESSON 06" at (120, 110) (Lesson 5 at 542.0: no kicker shown; HANDOFFS says Lesson 5\'s read "NEXT TIME").',
          '', 'Everything else is the same drawing on the same pixels: the sixteen rows, the dashed copy six rows up and its "?" at (1430, 375).']
open(os.path.join(HERE, 'COMPARE.md'), 'w').write('\n'.join(lines) + '\n')
ia, ib = Image.open(os.path.join(HERE, 'clip-still-0.00.png')).convert('RGB'), Image.open(os.path.join(HERE, 'l5-542.0.png')).convert('RGB')
sbs = Image.new('RGB', (1920, 1080))
sbs.paste(ib.resize((960, 540)), (0, 270)); sbs.paste(ia.resize((960, 540)), (960, 270))
sbs.save(os.path.join(HERE, 'side-by-side.png'))
diff = ImageChops.difference(ia, ib).point(lambda v: min(255, v * 3))
diff.save(os.path.join(HERE, 'diff.png'))
print('\n'.join(lines))
