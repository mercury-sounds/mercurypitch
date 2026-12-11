#!/usr/bin/env python3
"""A contact sheet of a lab folder's stills: python3 -I lab/s05-shape/sheet-b.py <lab dir> <prefix> <out.jpg> [cols] [lo:hi]"""
import sys, glob, math
from PIL import Image
d, prefix, out = sys.argv[1], sys.argv[2], sys.argv[3]
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 3
key = lambda f: float(f.split(prefix)[1][:-4])
fs = sorted(glob.glob(f'{d}/{prefix}*.png'), key=key)
if len(sys.argv) > 5:
    lo, hi = map(float, sys.argv[5].split(':'))
    fs = [f for f in fs if lo <= key(f) <= hi]
W, H = 640, 360
sheet = Image.new('RGB', (cols * W, math.ceil(len(fs) / cols) * H))
for i, f in enumerate(fs):
    sheet.paste(Image.open(f).convert('RGB').resize((W, H)), ((i % cols) * W, (i // cols) * H))
sheet.save(out, quality=85)
print(len(fs), 'stills ->', out)
