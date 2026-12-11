#!/usr/bin/env python3
"""sheet.py MERC OUT.png 'host@T[,T...]' ...: tiles of pass frames at film times, as shown
(Tavi mirrored), over the room's colour, each labelled with host, time and chunk frame."""
import json, glob, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageOps

MERC, OUT = sys.argv[1], sys.argv[2]
specs = []
for a in sys.argv[3:]:
    h, ts = a.split('@')
    specs.append((h, [float(x) for x in ts.split(',')]))
chunks = []
for side in glob.glob(os.path.join(MERC, '*-merc.json')):
    d = json.load(open(side))
    d['file'] = side[:-5] + '.webm'
    d['host'] = 'tavi' if 'orange' in side else 'merc'
    d['name'] = os.path.basename(side)[:-10]
    d['t0'] = d['filmStart'] + d['from'] / d['fps']
    d['t1'] = d['filmStart'] + d['to'] / d['fps']
    chunks.append(d)


def find(h, T):
    best = None
    for d in chunks:
        if d['host'] == h and d['t0'] - 1e-6 <= T <= d['t1'] + 1e-6:
            # prefer the chunk whose middle is nearest (shared frames at joins)
            if best is None or abs((d['t0'] + d['t1']) / 2 - T) < abs((best['t0'] + best['t1']) / 2 - T):
                best = d
    return best


tiles = []
for h, ts in specs:
    row = []
    for T in ts:
        d = find(h, T)
        i = int(round((T - d['t0']) * d['fps']))
        W = d['drawn'][0]
        p = subprocess.run(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', d['file'], '-vf',
                            'select=eq(n\\,%d)' % i, '-vsync', '0', '-frames:v', '1', '-f', 'rawvideo',
                            '-pix_fmt', 'rgba', '-'], capture_output=True)
        f = Image.frombytes('RGBA', (W, W), p.stdout[:W * W * 4])
        if W != 225:
            f = f.resize((225, 225), Image.BILINEAR)
        if h == 'tavi':
            f = ImageOps.mirror(f)
        t = Image.new('RGBA', (225, 250), (13, 17, 23, 255))
        t.alpha_composite(f, (0, 0))
        dr = ImageDraw.Draw(t)
        dr.text((4, 228), '%s %.2f %s#%d' % (h[0].upper(), T, d['name'].replace('-merc', '')[-7:], i), fill=(220, 220, 220, 255))
        row.append(t)
    tiles.append(row)
cols = max(len(r) for r in tiles)
out = Image.new('RGB', (cols * 227, len(tiles) * 252), (40, 40, 40))
for y, r in enumerate(tiles):
    for x, t in enumerate(r):
        out.paste(t.convert('RGB'), (x * 227, y * 252))
out.save(OUT)
