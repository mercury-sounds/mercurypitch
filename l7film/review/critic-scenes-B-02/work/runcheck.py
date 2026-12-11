#!/usr/bin/env python3
"""For each run a-b (scene time): full-res frames every 1/30 s, hosts masked, 4x4 block mean (kills codec noise);
report the largest block change against the run's first frame and how many blocks change by >= 6 levels.
usage: runcheck.py clip a-b [a-b ...]"""
import subprocess, sys
import numpy as np
clip = sys.argv[1]
H, W = 1080, 1920
for span in sys.argv[2:]:
    a, b = map(float, span.split('-'))
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{a:.3f}', '-i', clip, '-t', f'{b - a:.3f}', '-vf', 'format=gray',
                          '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(float)
    fr[:, 560:, :260] = 0
    fr[:, 560:, 1680:] = 0
    bl = fr.reshape(len(fr), H // 4, 4, W // 4, 4).mean(axis=(2, 4))
    d = np.abs(bl - bl[0])
    worst = d.max(axis=0)
    n = int((worst >= 6).sum())
    if n:
        ys, xs = np.nonzero(worst >= 6)
        where = f'x {xs.min() * 4}-{xs.max() * 4 + 3}, y {ys.min() * 4}-{ys.max() * 4 + 3}'
    else:
        where = ''
    print(f'{a:6.2f}-{b:6.2f}: max block change {worst.max():5.1f}, blocks >=6: {n:4d} {where}')
