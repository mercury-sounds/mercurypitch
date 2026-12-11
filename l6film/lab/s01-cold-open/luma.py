#!/usr/bin/env python3
"""The frame's mean luma (0 to 255, Rec. 709 on the encoded values) frame by frame.

  python3 -I lab/s01-cold-open/luma.py <clip.mp4> [--from=<s>] [--to=<s>] [--t0=<film time of the clip's first frame>]
  python3 -I lab/s01-cold-open/luma.py <dir of frames named <scene>-<t>.jpg>

Prints t, mean luma and the change from the frame before, then the least and the largest; with --md writes a table.
"""
import glob
import os
import subprocess
import sys

import numpy as np
from PIL import Image

args = [a for a in sys.argv[1:] if not a.startswith('--')]
opt = lambda n, d=None: next((a[len(n) + 3:] for a in sys.argv[1:] if a.startswith(f'--{n}=')), d)
src = args[0]
rows = []
if os.path.isdir(src):
    for p in sorted(glob.glob(os.path.join(src, '*.jpg')), key=lambda s: (os.path.basename(s).rsplit('-', 1)[0], float(os.path.basename(s).rsplit('-', 1)[1][:-4]))):
        a = np.asarray(Image.open(p).convert('RGB')).astype(float)
        rows.append((os.path.basename(p)[:-4], (0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]).mean()))
else:
    t0, a, b = float(opt('t0', 0)), opt('from'), opt('to')
    fps = eval(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', src]).decode().strip())
    cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-i', src, '-vf', 'scale=480:270:flags=area', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-']
    raw = np.frombuffer(subprocess.check_output(cmd), dtype=np.uint8).reshape(-1, 270, 480, 3).astype(float)
    for i, f in enumerate(raw):
        t = i / fps
        if (a is None or t >= float(a) - 1e-6) and (b is None or t <= float(b) + 1e-6):
            rows.append((f'{t0 + t:.3f}', (0.2126 * f[..., 0] + 0.7152 * f[..., 1] + 0.0722 * f[..., 2]).mean()))
prev = None
for name, v in rows:
    print(f'{name}\t{v:.2f}\t{"" if prev is None else f"{v - prev:+.2f}"}')
    prev = v
vals = [v for _, v in rows]
print(f'least {min(vals):.2f}, largest {max(vals):.2f}, largest fall between frames {min([b - a for a, b in zip(vals, vals[1:])] or [0]):+.2f}')
