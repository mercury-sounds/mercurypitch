#!/usr/bin/env python3
"""The sharp as rendered (LEAD-ANSWERS 75, 78 and 86; kit critics 01 and 02, item 7 and item 3).

  python3 -I lab/kit-src/sharp.py

Two ♯ the critics read, each in its still:
  "mi = F♯"  serif italic 64 (the stairs' answer, lab/kit-stairs/still-3.50.png): stroke 0 (serif 400), 0.06 em more
             room after the italic F (LEAD-ANSWERS 86)
  "C♯"       Outfit 600 48 (the letters at P7 after the turnover, lab/kit-lift/clip-still-7.50.png): stroked 0.8 px
             in its own fill (the parent's stem)
Both at L.ACC.size, 1.06 of the type size (15 % over Lesson 5's 0.92). In a crop round each, pixels at 50 % or more
of the way from the ground to the ink are ink. The ♯'s counter is the ground enclosed by its ink (the only enclosed
ground in either crop: C, F, m, i and = enclose none); measured: its width on its middle row, its height on its middle
column, its area; and the gap from the ♯'s ink to the nearest other ink (the letter before it). Writes
lab/kit-type/SHARP.md and lab/kit-type/sharp.png (each crop at 1x and 4x).
"""
import os
from collections import deque

import numpy as np
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
CASES = [
    ('"mi = F♯", serif italic 64 (stroke 0; 0.06 em after the F)', 'lab/kit-stairs/still-3.50.png', (930, 615, 1030, 705)),
    ('"C♯" at P7, Outfit 600 48 (stroke 0.8 px)', 'lab/kit-lift/clip-still-7.50.png', (960, 650, 1050, 725)),
]


def components(mask):
    """4-connected components of a boolean mask: a label image (0 = not in the mask) and the count."""
    h, w = mask.shape
    lab = np.zeros((h, w), dtype=np.int32)
    n = 0
    for y in range(h):
        for x in range(w):
            if mask[y, x] and not lab[y, x]:
                n += 1
                q = deque([(y, x)])
                lab[y, x] = n
                while q:
                    cy, cx = q.popleft()
                    for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                        if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and not lab[ny, nx]:
                            lab[ny, nx] = n
                            q.append((ny, nx))
    return lab, n


def measure(path, box):
    im = Image.open(os.path.join(ROOT, path)).convert('L')
    L = np.asarray(im, dtype=np.float32)[box[1]:box[3], box[0]:box[2]]
    ground, ink = float(np.percentile(L, 5)), float(np.percentile(L, 99.7))
    inkm = L >= ground + 0.5 * (ink - ground)
    # enclosed ground: ground components that touch no edge of the crop
    gl, gn = components(~inkm)
    edge = set(np.unique(np.concatenate([gl[0], gl[-1], gl[:, 0], gl[:, -1]])))
    holes = [k for k in range(1, gn + 1) if k not in edge and (gl == k).sum() >= 1]
    if not holes:
        return None
    k = max(holes, key=lambda k: (gl == k).sum())
    ys, xs = np.nonzero(gl == k)
    my, mx = int(round(ys.mean())), int(round(xs.mean()))
    width = int((gl[my] == k).sum())
    height = int((gl[:, mx] == k).sum())
    area = int(len(ys))
    # the ♯'s ink: the ink component that borders the counter; the gap to the nearest other ink component
    il, inn = components(inkm)
    border = set()
    for y, x in zip(ys, xs):
        for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
            if 0 <= ny < il.shape[0] and 0 <= nx < il.shape[1] and il[ny, nx]:
                border.add(int(il[ny, nx]))
    sharp = np.isin(il, list(border))
    sy, sx = np.nonzero(sharp)
    others = (il > 0) & ~sharp
    oy, ox = np.nonzero(others)
    gap = float('nan')
    if len(oy):
        # the nearest other ink left of the ♯'s right edge (the letter before it)
        left = ox < sx.max()
        if left.any():
            P = np.stack([oy[left], ox[left]], 1).astype(np.float32)
            Q = np.stack([sy, sx], 1).astype(np.float32)
            d = np.sqrt(((P[:, None, :] - Q[None, :, :]) ** 2).sum(-1))
            gap = float(d.min()) - 1             # pixels of ground between the two inks
    return {'width': width, 'height': height, 'area': area, 'gap': gap, 'ink': (int(sx.min()) + box[0], int(sx.max()) + box[0],
            int(sy.min()) + box[1], int(sy.max()) + box[1]), 'crop': im.crop(box)}


def main():
    md = ['# The sharp as rendered', '',
          'Written by `lab/kit-src/sharp.py` (LEAD-ANSWERS 86, replacing 75\'s 2.5 px and 78\'s 1.5 px stroke): the ♯ at 1.06 '
          'of the type size (15 % over Lesson 5\'s 0.92), stroked as the parent\'s stem asks (0 in serif 400, 0.8 px in Outfit '
          '600 at 48 px), 0.06 em more room after an italic capital. In a crop round each ♯, pixels at 50 % of the way from '
          'the ground to the ink or more are ink; the counter is the ground its ink encloses, measured on its middle row and '
          'middle column; the gap is the ground between the ♯\'s ink and the letter before it.', '',
          '| ♯ | Still | Counter width x height (px) | Counter area (px) | Gap to the letter before (px) | The ♯\'s ink (x, y) |',
          '| - | - | - | - | - | - |']
    crops = []
    for name, path, box in CASES:
        r = measure(path, box)
        if r is None:
            md.append(f'| {name} | `{path}` | no enclosed counter (closed) | - | - | - |')
            continue
        i = r['ink']
        md.append(f'| {name} | `{path}` | {r["width"]} x {r["height"]} | {r["area"]} | {r["gap"]:.1f} | {i[0]} to {i[1]}, {i[2]} to {i[3]} |')
        crops.append(r['crop'])
    md += ['', 'Before (kit critic 02, item 3): in "mi = F♯" the upright ♯ stroked 1.5 px was a heavy block about 1 px from '
           'the F\'s top serif, and at Outfit 48 its counters measured about 1 x 3 px. `sharp.png`: each crop at 1x and 4x.']
    os.makedirs(os.path.join(ROOT, 'lab/kit-type'), exist_ok=True)
    open(os.path.join(ROOT, 'lab/kit-type/SHARP.md'), 'w').write('\n'.join(md) + '\n')
    if crops:
        W = sum(c.width * 5 for c in crops) + 20 * len(crops)
        H = max(c.height * 4 for c in crops)
        out = Image.new('L', (W, H), 23)
        x = 0
        for c in crops:
            out.paste(c, (x, 0))
            out.paste(c.resize((c.width * 4, c.height * 4), Image.NEAREST), (x + c.width, 0))
            x += c.width * 5 + 20
        out.save(os.path.join(ROOT, 'lab/kit-type/sharp.png'))
    print('\n'.join(md[4:]))


if __name__ == '__main__':
    main()
