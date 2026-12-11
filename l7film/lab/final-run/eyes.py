"""LEAD-ANSWERS 185, item 1: an eye-asymmetry measure on a host's pass chunk, frame by frame, over a span of film time.

  python3 -I lab/final-run/eyes.py <chunk dir> <chunk id> <t0> <t1> [<t0> <t1> ...] [--step=1] [--out=<file>]

Each frame is decoded with its alpha (libvpx-vp9), and the face's dark marks are found: the pixels of the body (alpha
over 200) whose every channel is under 70, joined 8-way into blobs of 4 px or more, in the face's box (x 15 % to 85 %,
y 15 % to 75 % of the drawn square). An open eye is a blob of OPEN px or more; the frame reads:
  - `open`   two open eyes at about one height (the smaller at least RATIO of the larger);
  - `shut`   no open eye (a blink, both eyes shut);
  - `ONE`    one open eye and no second at its height: one eye shut (a wink) or hidden.
A held asymmetric eye is a run of `ONE` frames of HELD s or more. Prints, for each span, the frames by class, every
`ONE` run and every `shut` run (a blink) with its length. Reads only; writes only the --out file.
"""
import json
import os
import subprocess
import sys
from collections import deque

import numpy as np

OPEN = 60          # px at the drawn size (225): an open eye is about 300 to 500 px, a shut one (an arc) under 40
RATIO = 0.3
HELD = 0.3


def blobs(mask):
    H, W = mask.shape
    seen = np.zeros_like(mask)
    out = []
    ys, xs = np.nonzero(mask)
    for y0, x0 in zip(ys, xs):
        if seen[y0, x0]:
            continue
        q = deque([(y0, x0)])
        seen[y0, x0] = True
        pts = []
        while q:
            y, x = q.popleft()
            pts.append((y, x))
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < H and 0 <= xx < W and mask[yy, xx] and not seen[yy, xx]:
                        seen[yy, xx] = True
                        q.append((yy, xx))
        if len(pts) >= 4:
            a = np.array(pts)
            out.append({'n': len(pts), 'cy': a[:, 0].mean(), 'cx': a[:, 1].mean(), 'h': np.ptp(a[:, 0]) + 1})
    return out


def classify(f):
    H, W = f.shape[:2]
    y0, y1, x0, x1 = int(H * 0.15), int(H * 0.75), int(W * 0.15), int(W * 0.85)
    c = f[y0:y1, x0:x1]
    mask = (c[..., 3] > 200) & (c[..., 0] < 70) & (c[..., 1] < 70) & (c[..., 2] < 70)
    bl = sorted(blobs(mask), key=lambda b: -b['n'])
    eyes = [b for b in bl if b['n'] >= OPEN]
    if not eyes:
        return 'shut', bl[:3]
    e1 = eyes[0]
    two = any(b is not e1 and b['n'] >= RATIO * e1['n'] and abs(b['cy'] - e1['cy']) < max(6, 0.6 * e1['h']) for b in eyes)
    return ('open' if two else 'ONE'), bl[:3]


def frames(cdir, cid, t0, t1):
    s = json.load(open(os.path.join(cdir, f'{cid}-merc.json')))
    W, H = s['drawn']
    fps = s['fps']
    k0 = max(0, round((t0 - s['filmStart']) * fps - s['from']))
    k1 = min(s['frames'] - 1, round((t1 - s['filmStart']) * fps - s['from']))
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', os.path.join(cdir, f'{cid}-merc.webm'),
                          '-vf', f'select=between(n\\,{k0}\\,{k1})', '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'],
                         stdout=subprocess.PIPE)
    n = W * H * 4
    k = k0
    while k <= k1:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield s['filmStart'] + (s['from'] + k) / fps, np.frombuffer(b, np.uint8).reshape(H, W, 4), fps
        k += 1
    p.stdout.close()
    p.wait()


def runs(rows, cls, fps, step):
    out, cur = [], None
    for t, c in rows:
        if c == cls:
            cur = [cur[0], t] if cur else [t, t]
        elif cur:
            out.append(cur)
            cur = None
    if cur:
        out.append(cur)
    return [(a, b + step / fps) for a, b in out]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    step = int(next((a[7:] for a in sys.argv if a.startswith('--step=')), '1'))
    outp = next((a[6:] for a in sys.argv if a.startswith('--out=')), None)
    cdir, cid = args[0], args[1]
    spans = [(float(args[i]), float(args[i + 1])) for i in range(2, len(args), 2)]
    L = [f'# eyes: {cid} in {cdir} (step {step} frame{"s" if step > 1 else ""}; open eye >= {OPEN} px, second >= {RATIO} of it, held >= {HELD} s)']
    held_total = 0
    for t0, t1 in spans:
        rows = []
        fps = 60
        for i, (t, f, fps) in enumerate(frames(cdir, cid, t0, t1)):
            if i % step == 0:
                rows.append((t, classify(f)[0]))
        cnt = {c: sum(1 for _, x in rows if x == c) for c in ('open', 'shut', 'ONE')}
        one = runs(rows, 'ONE', fps, step)
        shut = runs(rows, 'shut', fps, step)
        held = [(a, b) for a, b in one if b - a >= HELD - 1e-9]
        held_total += len(held)
        L.append(f'{t0:.3f} to {t1:.3f}: {len(rows)} frames: open {cnt["open"]}, shut {cnt["shut"]}, ONE {cnt["ONE"]}; '
                 f'ONE runs {len(one)} ({len(held)} held >= {HELD} s); shut runs (blinks) {len(shut)}')
        L += [f'   ONE  {a:.3f}-{b:.3f} ({b - a:.3f} s){"  HELD" if b - a >= HELD - 1e-9 else ""}' for a, b in one]
        L += [f'   shut {a:.3f}-{b:.3f} ({b - a:.3f} s)' for a, b in shut]
    L.append(f'held asymmetric runs in all: {held_total}')
    text = '\n'.join(L) + '\n'
    if outp:
        open(outp, 'w').write(text)
    print(text, end='')


if __name__ == '__main__':
    main()
