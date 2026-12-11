#!/usr/bin/env python3
"""The polish pass's card sheet: each card's title area at 0.4, 1.2 and 2.0, the fix round's still above this round's,
plain and with its levels stretched x4 from luma 10 (so a stroke a few levels over the ground shows).
  python3 -I lab/s05-shape/polish-sheet.py <scene-id> <x0,y0,x1,y1> <out.png>   (from the film's root)"""
import sys
from PIL import Image, ImageDraw
n, box, out = sys.argv[1], tuple(int(v) for v in sys.argv[2].split(',')), sys.argv[3]
w, h = box[2] - box[0], box[3] - box[1]
k = 0.5
cw, chh = int(w * k), int(h * k)
sheet = Image.new('RGB', (4 * cw, 3 * (chh + 24)), (0, 0, 0))
dr = ImageDraw.Draw(sheet)
for r, t in enumerate(('0.40', '1.20', '2.00')):
    y = r * (chh + 24)
    for c, (src, what) in enumerate((('fix', 'fix round'), ('polish', 'polish'))):
        im = Image.open(f'lab/{n}/{src}/card/still-{t}.png').convert('RGB').crop(box)
        st = im.point(lambda v: min(255, max(0, (v - 10) * 4)))
        for j, x in enumerate((im, st)):
            sheet.paste(x.resize((cw, chh)), ((2 * j + c) * cw, y + 22))
            dr.text(((2 * j + c) * cw + 6, y + 4), f'{n} {t} {what}' + (', levels x4' if j else ''), fill=(230, 237, 243))
sheet.save(out)
print(out)
