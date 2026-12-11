"""A strip of a pass's frames, as a scene shows them (over the room's obsidian, Tavi mirrored), with each frame's
film time under it. Lesson 7's final run, a lab helper (writes only the PNG it is given).

  python3 -I lab/final-run/strip.py <webm> <out.png> <first>:<last>[:<step>] [--mirror] [--scale=0.67]

<first> and <last> are frame indices in the WebM; the film time of index k is the sidecar's
filmStart + (from + k) / fps.
"""
import json
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

webm, out, rng = sys.argv[1], sys.argv[2], sys.argv[3]
mirror = '--mirror' in sys.argv
scale = next((float(a[8:]) for a in sys.argv[4:] if a.startswith('--scale=')), 0.67)
a, b, *st = [int(x) for x in rng.split(':')]
step = st[0] if st else 1
side = json.load(open(webm[:-5] + '.json'))
W, H = side['drawn']
raw = subprocess.run(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', webm, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'],
                     capture_output=True, check=True).stdout
n = len(raw) // (W * H * 4)
fr = np.frombuffer(raw, np.uint8).reshape(n, H, W, 4).astype(np.float32)
ground = np.array([16, 20, 24], np.float32)
idx = list(range(a, min(b, n - 1) + 1, step))
tw, th = int(W * scale), int(H * scale)
sheet = Image.new('RGB', (tw * len(idx), th + 16), (16, 20, 24))
d = ImageDraw.Draw(sheet)
for j, k in enumerate(idx):
    f = fr[k]
    rgb = f[..., :3] + (1 - f[..., 3:4] / 255) * ground
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))
    if mirror:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    sheet.paste(im.resize((tw, th)), (j * tw, 0))
    t = side['filmStart'] + (side['from'] + k) / side['fps']
    d.text((j * tw + 4, th + 2), f'{t:.3f}', fill=(200, 200, 200))
sheet.save(out)
print(out, len(idx), 'frames of', n)
