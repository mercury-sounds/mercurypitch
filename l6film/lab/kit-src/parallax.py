#!/usr/bin/env python3
"""Does a slow push show its parallax, with no change of light? (LEAD-ANSWERS 73 and 88; kit critics 01 and 02,
item 5, by their method.)

  python3 -I lab/kit-src/parallax.py

For each slow push in lab/kit-src/room.html (the two 6 % pushes and the 3 % end push), the still at rest before it
and the still at its middle. Three measures:
  separation  the far layer against the chart mid-push: the stave lines' y in a column at the frame's left (x 20 to
              200, away from the chart), at rest and in the middle frame warped back by the chart's (the mid
              layer's) own transform, so a line that moved with the chart reads 0; also the layers' geometry from
              the rig (the far and near layers' worst corner against the chart, px)
  light       the top band's (y 0 to 250, above the chart, the frame-fixed label masked out) 99th-percentile luma
              in the raw frames, at rest and mid-push: a slow push changes no light (LEAD-ANSWERS 88)
  difference  the middle frame warped back, less the rest frame, over the top band: mean, 99th percentile, the
              share of pixels 4 levels or more apart (what moved against the chart: staves, bokeh, dust)
The same for lab/kit-src/room-before.html (the kit before LEAD-ANSWERS 73 and 88: far 0.25 and near 1.6 throughout,
no light). Both sets are snapshots:
  node tools/lab.mjs kit:room 8.1,12.2,18.1,22.5,29.9,33.1   and the same for kit:room-before. Writes
lab/kit-room/PARALLAX.md and lab/kit-room/parallax-<push>.png (rest | middle warped | difference x 8).
"""
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
F = {'F-two': (1.06, -42.8, -28.6), 'F-swap': (1.06, -51.6, -49.2), 'F-end': (1.03, -28.8, -16.2)}
# (name, framing, rest still, middle still, progress at the middle): L.steady's middle is 0.5; sine.inOut's too
PUSHES = [('6 % push to F-two', 'F-two', 8.1, 12.2, 0.5), ('6 % push to F-swap', 'F-swap', 18.1, 22.5, 0.5),
          ('3 % push to F-end', 'F-end', 29.9, 33.1, 0.5)]
BAND = (0, 250)
MASK = [(1420, 70, 1800, 140)]                 # the lab's frame-fixed label


def load(lab, t, clip):
    names = [f'clip-still-{t:.2f}.png', f'still-{t:.2f}.png'] if clip else [f'still-{t:.2f}.png']
    for n in names:
        p = os.path.join(ROOT, 'lab', lab, n)
        if os.path.exists(p):
            return np.asarray(Image.open(p).convert('L'), dtype=np.float32), p
    sys.exit(f'missing still {t} in lab/{lab}')


def warp_back(img, s, ox, oy):
    """img is the frame at framing (s, ox, oy) for the mid layer: sample it at s p + o for each rest pixel p."""
    h, w = img.shape
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    X, Y = s * xs + ox, s * ys + oy
    x0, y0 = np.floor(X).astype(int), np.floor(Y).astype(int)
    fx, fy = X - x0, Y - y0
    x0c, y0c = np.clip(x0, 0, w - 2), np.clip(y0, 0, h - 2)
    a = img[y0c, x0c] * (1 - fx) + img[y0c, x0c + 1] * fx
    b = img[y0c + 1, x0c] * (1 - fx) + img[y0c + 1, x0c + 1] * fx
    return a * (1 - fy) + b * fy


def staves(img):
    """The stave lines in a column profile at the frame's left (x 20 to 200, y 0 to 560, away from the chart and
    the label): each local peak at least 0.6 over its +-12 px median, as (y, contrast)."""
    p = img[0:560, 20:200].mean(axis=1)
    out = []
    for y in range(2, len(p) - 2):
        m = float(np.median(p[max(0, y - 12):y + 12]))
        if p[y] >= p[y - 1] and p[y] > p[y + 1] and p[y] - m > 0.6:
            out.append((y, float(p[y] - m)))
    return out


def lines(lab):
    """Per push: the stave lines at rest and in the middle frame warped back by the chart's transform: the first
    three lines' y from y 150 down, and their mean shift against the chart (px)."""
    out = []
    for name, fr, t0, t1, u in PUSHES:
        rest, _ = load(lab, t0, False)
        mid, _ = load(lab, t1, False)
        s1, ox1, oy1 = F[fr]
        back = warp_back(mid, 1 + (s1 - 1) * u, ox1 * u, oy1 * u)
        a, w = staves(rest), staves(back)
        ya, yw = [y for y, _ in a if y > 150][:3], [y for y, _ in w if y > 150][:3]
        sep = float(np.mean([abs(q - p) for p, q in zip(ya, yw)])) if ya and yw else float('nan')
        out.append((ya, yw, sep))
    return out


def geometry(k_far, k_near, fr, u):
    """The rig's own numbers mid-push from F0: each layer's worst corner (and centre) against the chart's, px."""
    s1, ox1, oy1 = F[fr]
    s, ox, oy = 1 + (s1 - 1) * u, ox1 * u, oy1 * u
    worst = {}
    for nm, k in (('far', k_far), ('near', k_near)):
        a, e, f = 1 + (s - 1) * k, k * ox, k * oy
        d = 0.0
        for X, Y in ((0, 0), (1920, 0), (0, 1080), (1920, 1080), (960, 540)):
            d = max(d, float(np.hypot(a * X + e - (s * X + ox), a * Y + f - (s * Y + oy))))
        worst[nm] = d
    return worst


def band_of(img):
    band = img[BAND[0]:BAND[1], :]
    keep = np.ones_like(band, dtype=bool)
    for x0, y0, x1, y1 in MASK:
        keep[max(0, y0 - BAND[0]):max(0, y1 - BAND[0]), x0:x1] = False
    return band[keep]


def measure(lab, clip):
    out = []
    for name, fr, t0, t1, u in PUSHES:
        rest, _ = load(lab, t0, clip)
        mid, _ = load(lab, t1, clip)
        s1, ox1, oy1 = F[fr]
        s, ox, oy = 1 + (s1 - 1) * u, ox1 * u, oy1 * u
        back = warp_back(mid, s, ox, oy)
        d = np.abs(back - rest)
        v = band_of(d)
        light = (float(np.percentile(band_of(rest), 99)), float(np.percentile(band_of(mid), 99)))
        out.append((name, float(v.mean()), float(np.percentile(v, 99)), float((v >= 4).mean() * 100), light, rest, back, d))
    return out


def main():
    after = measure('kit-room', False)               # both from HyperFrames snapshots (no video compression)
    before = measure('kit-room-before', False)
    la, lb = lines('kit-room'), lines('kit-room-before')
    md = ['# Do the slow pushes show their parallax, with no change of light?', '',
          'Written by `lab/kit-src/parallax.py` (LEAD-ANSWERS 73 and 88; kit critics 01 and 02, item 5, by their method). '
          'For each slow push, the still at rest before it and the still at its middle (each push\'s progress 0.5). '
          '"Before" is `lab/kit-src/room-before.html`: the same page with the rig\'s parallax throughout (far 0.25, near 1.6) '
          'and no light, the kit before LEAD-ANSWERS 73 and 88. "Now" is `lab/kit-src/room.html`: the slow pushes at far 0 and '
          'near 2.5 (`L.SLOW_K`), no change of light. Levels 0 to 255.', '',
          '## The far layer against the chart, mid-push', '',
          'The stave lines (the far layer) in a column at the frame\'s left (x 20 to 200, away from the chart): the y of the three '
          'lines from y 150 down at rest, and in the middle frame warped back by the chart\'s transform; their mean shift is the '
          'far layer\'s separation from the chart there. The rig\'s geometry gives each layer\'s worst corner against the chart.', '',
          '| Push | Before: lines, separation | Now: lines, separation | Rig mid-push, before: far, near (px) | Rig mid-push, now: far, near (px) |',
          '| - | - | - | - | - |']
    for (name, fr, t0, t1, u), (ya, yw, sep), (yb, ywb, sepb) in zip(PUSHES, la, lb):
        g0, g1 = geometry(0.25, 1.6, fr, u), geometry(0.0, 2.5, fr, u)
        md.append(f'| {name} | y {", ".join(map(str, yb))} to {", ".join(map(str, ywb))}: {sepb:.1f} px | '
                  f'y {", ".join(map(str, ya))} to {", ".join(map(str, yw))}: {sep:.1f} px | '
                  f'{g0["far"]:.1f}, {g0["near"]:.1f} | {g1["far"]:.1f}, {g1["near"]:.1f} |')
    md += ['', '## The light: the top band\'s 99th-percentile luma', '',
           'The raw frames\' top band (y 0 to 250, the frame-fixed label masked out): at rest before the push, and mid-push.', '',
           '| Push | Before: rest, mid-push | Now: rest, mid-push |', '| - | - | - |']
    for (n, *_, l0, _r0, _b0, _d0), (_, *__, l1, _r1, _b1, _d1) in zip(before, after):
        md.append(f'| {n} | {l0[0]:.1f}, {l0[1]:.1f} | {l1[0]:.1f}, {l1[1]:.1f} |')
    md += ['', '## What moved against the chart', '',
           'The middle frame warped back by the chart\'s transform, less the rest frame, over the top band: what is left moved '
           'against the chart (the staves, the bokeh, the dust).', '',
           '| Push | Before: mean, 99th pct, pixels >= 4 | Now: mean, 99th pct, pixels >= 4 |', '| - | - | - |']
    for (n, m0, p0, s0, *_), (_, m1, p1, s1, light, rest, back, d) in zip(before, after):
        md.append(f'| {n} | {m0:.2f}, {p0:.1f}, {s0:.1f} % | {m1:.2f}, {p1:.1f}, {s1:.1f} % |')
        slug = n.split('to ')[-1].replace(' ', '-').lower()
        strip = np.concatenate([rest[:420], back[:420], np.clip(d[:420] * 8, 0, 255)], axis=0).astype(np.uint8)
        Image.fromarray(strip).resize((960, 630)).save(os.path.join(ROOT, 'lab/kit-room', f'parallax-{slug}.png'))
    md += ['', 'Each `parallax-<framing>.png`: the rest frame\'s top 420 px, the middle frame warped back, and their difference '
           'times 8 (half size), now.']
    open(os.path.join(ROOT, 'lab/kit-room/PARALLAX.md'), 'w').write('\n'.join(md) + '\n')
    print('\n'.join(md[4:]))


if __name__ == '__main__':
    main()
