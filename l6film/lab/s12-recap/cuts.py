#!/usr/bin/env python3
"""Group E's copy (lab/s12-recap/cuts.py) of group D's lab/s10-sing/cuts.py, its pairs and paths changed. Group D's copy of group C's cuts on rendered pixels (lab/s08-swap/cuts.py, after group A's): the last 60 fps frame of one scene
beside the first of the next, each from its own lab clip. Writes lab/s12-recap/cut-<a>-<b>.png (before | after |
difference x4) and CUTS.md: the mean and largest change of luma over the frame and inside the carried object's box,
and the shift that best lines the two boxes up (a search of +-3 px each way, on the gradient of luma). A cut's two
frames are 1/60 s apart, so the hosts' passes and the dust step one frame between them; the hosts' boxes are left out
of the carried box.

  python3 -I lab/s12-recap/cuts.py        (after lab/s12-recap/prove.sh on s12-recap, s13-next and s14-end; S11's last frame is
                                           group D's lab/s11-your-turn/clip-still-last.png)
"""
import os
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.dirname(HERE)
load = lambda p: np.asarray(Image.open(os.path.join(LAB, p)).convert('RGB')).astype(float)
luma = lambda a: 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def best_shift(a, b, box, r=3):
    """The (dx, dy) in whole px, within +-r, at which b's box best matches a's (least mean absolute difference)."""
    x0, y0, x1, y1 = box
    A = luma(a)[y0:y1, x0:x1]
    best = None
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            B = luma(b)[y0 + dy:y1 + dy, x0 + dx:x1 + dx]
            e = np.abs(A - B).mean()
            if best is None or e < best[0] - 1e-9:
                best = (e, dx, dy)
    return best


PAIRS = [
    ('s11-s12', 's11-your-turn/clip-still-last.png', 's12-recap/clip-still-first.png', 'S11 to S12 (442.66, group D to E, the matched cut): the guide\'s rows on L.RECAP.FROM; the room crossfades', (1032, 150, 1800, 524)),
    ('s12-s13', 's12-recap/clip-still-last.png', 's13-next/clip-still-first.png', 'S12 to S13 (515.13): the Leap glyph\'s two beads in flight on L.COLUMN.carry', (640, 470, 860, 730)),
    ('s13-s14', 's13-next/clip-still-last.png', 's14-end/clip-still-first.png', 'S13 to S14 (525.34): the column in flight on L.COLUMN.shrink, its bracket and label fading', (440, 220, 830, 760)),
]
rows = ['# Group E\'s cuts, on rendered pixels', '', 'Written by `lab/s12-recap/cuts.py`. Each row is the last 60 fps frame of a scene\'s lab clip against the first of the next '
        '(1/60 s apart). The probes (`PROBE.md` in each scene\'s lab) hold the same cuts at one film time, mark by mark.', '',
        '| Cut | Frames | Whole frame: mean, largest change (0 to 255) | In the carried object\'s box: mean, largest | Best match of the box within 3 px (dx, dy) |', '| - | - | - | - | - |']
for name, a, b, what, box in PAIRS:
    if not (os.path.exists(os.path.join(LAB, a)) and os.path.exists(os.path.join(LAB, b))):
        rows.append(f'| {what} | `{a}`, `{b}` | not rendered | - | - |')
        continue
    A, B = load(a), load(b)
    d = np.abs(luma(A) - luma(B))
    x0, y0, x1, y1 = box
    inb = d[y0:y1, x0:x1]
    e, dx, dy = best_shift(A, B, box)
    rows.append(f'| {what} | `{a}`, `{b}` | {d.mean():.2f}, {d.max():.0f} | {inb.mean():.2f}, {inb.max():.0f} | ({dx}, {dy}), mean {e:.2f} |')
    diff = np.clip(np.abs(A - B) * 4, 0, 255)
    sheet = Image.new('RGB', (1920, 360))
    for i, im in enumerate((A, B, diff)):
        sheet.paste(Image.fromarray(im.astype(np.uint8)).resize((640, 360), Image.LANCZOS), (640 * i, 0))
    sheet.save(os.path.join(HERE, f'cut-{name}.png'))
open(os.path.join(HERE, 'CUTS.md'), 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
