#!/usr/bin/env python3
"""Track the S7 bracket's two end beads along x 962 in a clip; prints y of each per frame (every Nth).
usage: beads.py clip t0_film [every]"""
import subprocess, sys
import numpy as np
clip, t0 = sys.argv[1], float(sys.argv[2])
every = int(sys.argv[3]) if len(sys.argv) > 3 else 6
W, H = 30, 1080
x0 = 947
probe = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of',
                        'csv=p=0', clip], capture_output=True, text=True).stdout.strip()
num, den = probe.split('/')
fps = float(num) / float(den)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', clip, '-vf', f'crop={W}:{H}:{x0}:0,format=gray', '-f', 'rawvideo', '-'],
                     capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(float)
# row score: mean over x 955..969 (bead r 8 spans 954..970), minus nothing
cols = slice(955 - x0, 970 - x0)
out = []
for i, f in enumerate(fr):
    s = f[:, cols].mean(axis=1)
    res = []
    for lo, hi in ((30, 330), (520, 820)):
        seg = s[lo:hi]
        w = np.clip(seg - 110, 0, None)
        if w.sum() == 0:
            res.append(float('nan'))
        else:
            # centroid of the brightest blob
            k = int(np.argmax(seg))
            a, b = max(0, k - 12), min(len(seg), k + 13)
            ww = w[a:b]
            res.append(lo + a + (ww * np.arange(len(ww))).sum() / max(ww.sum(), 1e-9))
    out.append((t0 + i / fps, res[0], res[1]))
for i, (t, a, b) in enumerate(out):
    if i % every == 0:
        print(f'{t:8.3f}  top {a:7.1f} ({a - 120:+6.1f})  foot {b:7.1f} ({b - 727:+6.1f})')
np.savetxt('beads.csv', np.array(out), fmt='%.3f', delimiter=',')
