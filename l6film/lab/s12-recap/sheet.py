#!/usr/bin/env python3
"""Group E: a contact sheet of lab stills, each labelled with its file name.
  python3 -I lab/s12-recap/sheet.py <out.png> <cols> <width> <png> [<png> ...]"""
import sys
from PIL import Image, ImageDraw
out, cols, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
ims = [(p, Image.open(p).convert('RGB')) for p in sys.argv[4:]]
h = round(w * 1080 / 1920)
rows = (len(ims) + cols - 1) // cols
sheet = Image.new('RGB', (cols * w, rows * (h + 18)), (40, 40, 40))
d = ImageDraw.Draw(sheet)
for i, (p, im) in enumerate(ims):
    x, y = (i % cols) * w, (i // cols) * (h + 18)
    sheet.paste(im.resize((w, h), Image.LANCZOS), (x, y + 18))
    d.text((x + 4, y + 3), p.split('/')[-1], fill=(255, 255, 0))
sheet.save(out)
