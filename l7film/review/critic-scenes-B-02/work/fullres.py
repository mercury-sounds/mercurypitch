#!/usr/bin/env python3
"""Full-resolution check of a run: every frame from a to b (scene time) of a clip, hosts masked;
per frame step the count of pixels changing by > 12 and where (bbox), and the overall first-to-last diff.
usage: fullres.py clip a b [mlx mrx mty]
"""
import subprocess, sys
import numpy as np
clip, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
mlx = int(sys.argv[4]) if len(sys.argv) > 4 else 260
mrx = int(sys.argv[5]) if len(sys.argv) > 5 else 1680
mty = int(sys.argv[6]) if len(sys.argv) > 6 else 560
W, H = 1920, 1080
cmd = ['ffmpeg', '-v', 'error', '-ss', f'{a:.3f}', '-i', clip, '-t', f'{b - a:.3f}', '-vf', 'format=gray',
       '-f', 'rawvideo', '-']
raw = subprocess.run(cmd, capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
mask = np.ones((H, W), bool)
mask[mty:, :mlx] = False
mask[mty:, mrx:] = False
print(f'{len(fr)} frames {a}-{b}')
for i in range(1, len(fr)):
    d = np.abs(fr[i] - fr[i - 1]) * mask
    n = int((d > 12).sum())
    if n:
        ys, xs = np.nonzero(d > 12)
        print(f'  f{i:3d} t~{a + i / 30:.3f}: {n:6d} px >12, max {d.max():3d}, bbox x {xs.min()}-{xs.max()} y {ys.min()}-{ys.max()}')
    else:
        print(f'  f{i:3d} t~{a + i / 30:.3f}: still (max {d.max()})')
d = np.abs(fr[-1] - fr[0]) * mask
ys, xs = np.nonzero(d > 12)
print('first->last', int((d > 12).sum()), 'px', (xs.min(), xs.max(), ys.min(), ys.max()) if len(xs) else '')
