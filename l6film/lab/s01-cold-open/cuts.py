#!/usr/bin/env python3
"""Group A's cuts on rendered pixels: the last 60 fps frame of one scene beside the first of the next (each from its
own lab clip), and frame 0 beside the kit's frame-0 lab. Writes lab/s01-cold-open/cut-<a>-<b>.png (before | after |
difference x4) and CUTS.md: the mean and largest change over the frame and inside the carried object's box, and
the carried bead's centre where there is one. A cut's two frames are 1/60 s apart, so the hosts' passes, the dust
and the field's grain step one frame between them.

  python3 -I lab/s01-cold-open/cuts.py
"""
import os
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.dirname(HERE)
load = lambda p: np.asarray(Image.open(os.path.join(LAB, p)).convert('RGB')).astype(float)
luma = lambda a: 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def centroid(a, box, thr=150):
    """The centre of the bright disc inside box (x0, y0, x1, y1): its pixels over thr, weighted alike."""
    x0, y0, x1, y1 = box
    m = luma(a)[y0:y1, x0:x1] > thr
    if m.sum() < 20:
        return None
    ys, xs = np.nonzero(m)
    return x0 + xs.mean() + 0.5, y0 + ys.mean() + 0.5, (m.sum() / np.pi) ** 0.5


PAIRS = [
    ('frame0', 's01-cold-open/clip-still-0.00.png', 'kit-frame0/clip-still-0.00.png', 'frame 0 against the kit\'s frame-0 lab (the reference for Lesson 5\'s pixels)', (300, 240, 1540, 800), None),
    ('s1-s2', 's01-cold-open/clip-still-last.png', 's02-title/clip-still-0.00.png', 'S1 to S2 (40.70): the full-frame field', (0, 0, 1920, 1080), None),
    ('s2-s3', 's02-title/clip-still-last.png', 's03-promise/clip-still-0.00.png', 'S2 to S3 (44.30): the bead in flight over the rows at F-start', (0, 0, 1920, 760), (250, 600, 450, 780)),
    ('s3-s4', 's03-promise/clip-still-last.png', 's04-recall/clip-still-0.00.png', 'S3 to S4 (53.77): the rows and the line on C at P0; Tavi landed', (300, 130, 1540, 640), None),
    ('s4-s5', 's04-recall/clip-still-last.png', 's05-shape/clip-still-0.02.png', 'S4 to S5 (70.98, group A to B): the staircase, its letters, the heading, the four chips (group B\'s still at 0.02 s)', (300, 130, 1540, 780), None),
]
rows = ['# Group A\'s cuts, on rendered pixels', '', 'Written by `lab/s01-cold-open/cuts.py`. Each row is the last 60 fps frame of a scene\'s lab clip against the first of the next '
        '(1/60 s apart). The probes (`PROBE.md` in each scene\'s lab) hold the same cuts at one film time, where every carried mark is on the same pixels to 0.05 px.', '',
        '| Cut | Frames | Whole frame: mean, largest change (0 to 255) | In the carried object\'s box: mean, largest | Carried bead (x, y, r) before and after |', '| - | - | - | - | - |']
for name, a, b, what, box, bead in PAIRS:
    if not (os.path.exists(os.path.join(LAB, a)) and os.path.exists(os.path.join(LAB, b))):
        rows.append(f'| {what} | `{a}`, `{b}` | not rendered | - | - |')
        continue
    A, B = load(a), load(b)
    d = np.abs(luma(A) - luma(B))
    x0, y0, x1, y1 = box
    inb = d[y0:y1, x0:x1]
    c = ''
    if bead:
        ca, cb = centroid(A, bead), centroid(B, bead)
        if ca and cb:
            c = f'({ca[0]:.1f}, {ca[1]:.1f}, {ca[2]:.1f}) and ({cb[0]:.1f}, {cb[1]:.1f}, {cb[2]:.1f}): {np.hypot(ca[0] - cb[0], ca[1] - cb[1]):.1f} px, one frame of its flight'
    rows.append(f'| {what} | `{a}`, `{b}` | {d.mean():.2f}, {d.max():.0f} | {inb.mean():.2f}, {inb.max():.0f} | {c or "-"} |')
    diff = np.clip(np.abs(A - B) * 4, 0, 255)
    sheet = Image.new('RGB', (1920, 360))
    for i, im in enumerate((A, B, diff)):
        sheet.paste(Image.fromarray(im.astype(np.uint8)).resize((640, 360), Image.LANCZOS), (640 * i, 0))
    sheet.save(os.path.join(HERE, f'cut-{name}.png'))
open(os.path.join(HERE, 'CUTS.md'), 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
