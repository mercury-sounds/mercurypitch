#!/usr/bin/env python3
"""Crops of a folder's stills, tiled with their times: python3 -I lab/s05-shape/fix-crops.py <dir> <x0,y0,x1,y1> <cols> <out.png> [scale]"""
import sys, glob, math
from PIL import Image, ImageDraw
d, box, cols, out = sys.argv[1], tuple(int(v) for v in sys.argv[2].split(',')), int(sys.argv[3]), sys.argv[4]
k = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
fs = sorted(glob.glob(f'{d}/still-*.png'), key=lambda f: float(f.split('still-')[1][:-4]))
w, h = int((box[2] - box[0]) * k), int((box[3] - box[1]) * k)
sheet = Image.new('RGB', (cols * w, math.ceil(len(fs) / cols) * (h + 22)), (0, 0, 0))
dr = ImageDraw.Draw(sheet)
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB').crop(box).resize((w, h))
    x, y = (i % cols) * w, (i // cols) * (h + 22)
    sheet.paste(im, (x, y + 22))
    dr.text((x + 6, y + 4), f.split('still-')[1][:-4], fill=(230, 237, 243))
sheet.save(out)
print(len(fs), 'crops ->', out)
