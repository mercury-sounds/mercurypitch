#!/usr/bin/env python3
"""Group B's polish pass (LEAD-ANSWERS 121): what crosses a chapter card's title, measured on its stills.

  python3 -I lab/s05-shape/polish-card.py <scene-id> <still.png> [...]      (from the film's root)

For each still: the title's ink box (the chrome glyphs: luma over the ground by 75 % or more of the brightest glyph
pixels' lift, not the aqua numeral, so a card still fading in is found too), and inside it, away from the glyphs
(4 px or more from those pixels), every thin stroke: a pixel brighter than the ground on both sides of it, 5 px off
across the stroke (left and right for a vertical, above and below for a horizontal), and staying so along 9 px of
its length (a film-dust speck is 6 px or less), by its luma (0.2126 R + 0.7152 G + 0.0722 B, 0 to 255). Each stroke
is named by where it stands; its level is the 98th percentile of its pixels' steps, and its mean is given too
(a lit block's fill: the median, since the chart's row lines cross it).
For S5 the lit blocks' fills are measured too: the block's inside against the ground above its top, at the same x.
Prints one Markdown table row per stroke.
"""
import sys
import numpy as np
from PIL import Image

luma = lambda a: 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]

# the strokes that stand in the cards' title boxes, by scene: (name, 'v' x0 x1 | 'h' y0 y1, from, to along it)
NAMED = {
    's07-slide': [('the specimen\'s measure and its ticks (x 1352)', 'v', 1346, 1358, None, None),
                  ('the link (x 1100 to 1180)', 'v', 1096, 1184, None, None)],
    's05-shape': [('stair 2\'s tread (y 475)', 'h', 473, 477, 564, 676), ('stair 3\'s tread (y 415)', 'h', 413, 417, 684, 796),
                  ('stair 4\'s tread (y 385)', 'h', 383, 387, 804, 916)]
                 + [(f'stair {n + 1}\'s rims (x {500 + 120 * n - 57}, {500 + 120 * n + 57})', 'v2', 500 + 120 * n - 57, 500 + 120 * n + 57, None, None) for n in range(1, 8)],
    's06-far': [],
}
LIT = {'s05-shape': [('stair 2\'s lit fill', 564, 676, 475), ('stair 3\'s lit fill', 684, 796, 415)]}


def dilate(m, r):
    out = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            out |= np.roll(np.roll(m, dy, 0), dx, 1)
    return out


def measure(scene, path):
    a = np.asarray(Image.open(path).convert('RGB')).astype(float)
    L = luma(a)
    H, W = L.shape
    band = np.zeros_like(L, bool)
    band[300:560, 520:1720] = True
    aqua = (a[..., 1] - a[..., 0]) > 40
    g0 = np.median(L[band])
    lift = np.percentile(L[band & ~aqua], 99.9) - g0
    if lift < 15:
        return path, None, []
    glyph = (L > g0 + 0.75 * lift) & ~aqua & band
    ys, xs = np.nonzero(glyph)
    box = (xs.min(), ys.min(), xs.max(), ys.max())
    x0, y0, x1, y1 = box
    ground = np.median(L[y0:y1 + 1, x0:x1 + 1])          # the glyphs are a small part of their box
    near = dilate(glyph | ((L > ground + 30) & band & ~aqua), 4)
    D, RUN = 5, 4
    # thin strokes: brighter than both sides, along 2 RUN + 1 px of their length
    v = np.minimum(L - np.roll(L, D, 1), L - np.roll(L, -D, 1))
    h = np.minimum(L - np.roll(L, D, 0), L - np.roll(L, -D, 0))
    inbox = np.zeros_like(L, bool)
    inbox[y0:y1 + 1, x0:x1 + 1] = True
    ok = inbox & ~near & ~np.roll(near, D, 1) & ~np.roll(near, -D, 1) & ~np.roll(near, D, 0) & ~np.roll(near, -D, 0)
    v = np.where(ok, v, -999.0)
    h = np.where(ok, h, -999.0)
    v = np.min([np.roll(v, k, 0) for k in range(-RUN, RUN + 1)], axis=0)
    h = np.min([np.roll(h, k, 1) for k in range(-RUN, RUN + 1)], axis=0)
    ok = (v > -999) | (h > -999)
    lit_near = near
    rows = []
    for name, kind, p0, p1, q0, q1 in NAMED.get(scene, []):
        m = np.zeros_like(L, bool)
        if kind == 'v':
            m[y0:y1 + 1, p0:p1 + 1] = True
            vals = v[m & (v > -999)]
        elif kind == 'v2':
            for p in (p0, p1):
                m[y0:y1 + 1, p - 2:p + 3] = True
            vals = v[m & (v > -999)]
        else:
            m[p0:p1 + 1, max(q0, x0):min(q1, x1) + 1] = True
            vals = h[m & (h > -999)]
        if p0 > x1 or (kind != 'h' and max(p0, p1) < x0) or (kind == 'h' and (p1 < y0 or p0 > y1)):
            rows.append((name, 'outside the box', '', ''))
            continue
        vals = vals[np.isfinite(vals)]
        if len(vals) == 0:
            rows.append((name, 'hidden by the glyphs', '', ''))
            continue
        # per position along the stroke, its strongest pixel across it; then the 98th percentile and the mean of those
        rows.append((name, f'{max(0, np.percentile(vals, 98)):.0f}', f'{max(0, vals.mean()):.1f}', f'{len(vals)} px'))
    for name, bx0, bx1, top in LIT.get(scene, []):
        xs_ = [x for x in range(bx0 + 6, bx1 - 5) if x0 <= x <= x1]
        ins, outs = [], []
        for x in xs_:
            for dy in range(6, 12):
                yi, yo = top + dy, top - dy
                if not near[yi, x] and not near[yo, x]:
                    ins.append(L[yi, x]); outs.append(L[yo, x])
        d = np.array(ins) - np.array(outs)
        # a fill: its median step (the chart's row lines cross it), and its mean
        rows.append((name + f' (inside, against the ground over its top, y {top}; the median)', f'{np.median(d):.0f}', f'{d.mean():.1f}', f'{len(d)} px'))
    # anything else: the strongest thin-stroke step left in the box, outside the named strokes' columns and rows
    s = np.maximum(v, h)
    s[~ok] = -1
    for name, kind, p0, p1, q0, q1 in NAMED.get(scene, []):
        if kind == 'v':
            s[:, p0:p1 + 1] = -1
        elif kind == 'v2':
            for p in (p0, p1):
                s[:, p - 2:p + 3] = -1
        else:
            s[p0:p1 + 1, q0:q1 + 1] = -1
    yy, xx = np.unravel_index(np.argmax(s), s.shape)
    rows.append(('the strongest other thin stroke in the box', f'{max(0, s.max()):.0f}', '', f'at ({xx}, {yy})'))
    return path, (box, ground), rows


scene = sys.argv[1]
for p in sys.argv[2:]:
    path, info, rows = measure(scene, p)
    if not info:
        print(f'| `{p}` | no title on screen | | | |')
        continue
    (x0, y0, x1, y1), g = info
    print(f'| `{p}` | title ink box x {x0} to {x1}, y {y0} to {y1}; ground luma {g:.0f} | | | |')
    for r in rows:
        print('| | ' + ' | '.join(r) + ' |')
