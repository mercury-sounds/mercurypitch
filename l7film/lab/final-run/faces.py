"""Zoomed faces of a pass at given film times (the final run's look at items 4 to 6): the face's crop of each frame,
as a scene shows it (over obsidian, Tavi mirrored), 2.5 times, with its film time. Writes only the PNG it is given.

  python3 -I lab/final-run/faces.py <out.png> <chunk id> <t,t,...> [--mirror] [--cut=<t>] [<chunk id after the cut>]
"""
import json
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

out, cid, ts = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split(',')]
mirror = '--mirror' in sys.argv
cut = next((float(a[6:]) for a in sys.argv[4:] if a.startswith('--cut=')), None)
after = next((a for a in sys.argv[4:] if not a.startswith('--')), None)
G = np.array([16, 20, 24], np.float32)


def frame(c, t):
    s = json.load(open(f'assets/merc/{c}-merc.json'))
    W, H = s['drawn']
    k = round((t - s['filmStart']) * s['fps'] - s['from'])
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-ss', f'{k / s["fps"]:.6f}', '-i', f'assets/merc/{c}-merc.webm',
                          '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True, check=True).stdout
    f = np.frombuffer(raw, np.uint8)[:W * H * 4].reshape(H, W, 4).astype(np.float32)
    rgb = f[..., :3] + (1 - f[..., 3:4] / 255) * G
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))
    if mirror:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    box = (int(W * 0.18), int(H * 0.2), int(W * 0.82), int(H * 0.68))
    im = im.crop(box)
    return im.resize((int(im.width * 2.5), int(im.height * 2.5)), Image.LANCZOS), s['filmStart'] + (s['from'] + k) / s['fps']


tiles = [(frame(after if (cut is not None and after and t >= cut) else cid, t), t) for t in ts]
tw, th = tiles[0][0][0].size
cols = min(len(tiles), 8)
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new('RGB', (tw * cols, (th + 16) * rows), (16, 20, 24))
d = ImageDraw.Draw(sheet)
for i, ((im, ft), t) in enumerate(tiles):
    x, y = (i % cols) * tw, (i // cols) * (th + 16)
    sheet.paste(im, (x, y))
    d.text((x + 4, y + th + 2), f'{ft:.3f}' + (' after the cut' if cut is not None and t >= cut else ''), fill=(220, 220, 220))
sheet.save(out)
print(out, sheet.size)
