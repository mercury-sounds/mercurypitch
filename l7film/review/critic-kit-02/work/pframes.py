#!/usr/bin/env python3
"""pframes.py <chunk-json> <out.png> T1,T2,... [scale] : tiles of a pass at film times, as shown (orange mirrored), on grey, labelled."""
import json, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
side, out, ts = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split(',')]
sc = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
d = json.load(open(side)); webm = side[:-5] + '.webm'; W = d['drawn'][0]
idx = [round((T - d['filmStart']) * d['fps']) - d['from'] for T in ts]
want = set(idx); frames = {}
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', webm, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], stdout=subprocess.PIPE)
i = 0
while len(frames) < len(want):
    b = p.stdout.read(W * W * 4)
    if len(b) < W * W * 4: break
    if i in want: frames[i] = np.frombuffer(b, np.uint8).reshape(W, W, 4).copy()
    i += 1
p.kill()
S = int(W * sc)
sheet = Image.new('RGB', (S * len(ts), S + 18), (40, 44, 52))
dr = ImageDraw.Draw(sheet)
for k, (T, j) in enumerate(zip(ts, idx)):
    f = frames.get(j)
    if f is None: continue
    im = Image.fromarray(f, 'RGBA')
    if 'orange' in webm: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    im = im.resize((S, S), Image.BICUBIC)
    bg = Image.new('RGBA', (S, S), (40, 44, 52, 255)); bg.alpha_composite(im)
    sheet.paste(bg.convert('RGB'), (k * S, 18))
    dr.text((k * S + 4, 2), f'{T:.3f} f{j + d["from"]}', fill=(255, 255, 0))
sheet.save(out)
