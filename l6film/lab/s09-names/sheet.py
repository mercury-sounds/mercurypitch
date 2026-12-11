#!/usr/bin/env python3
"""A contact sheet of lab stills: python3 lab/s01-cold-open/sheet.py <out.png> <cols> <still.png> ..."""
import sys
from PIL import Image
out, cols, names = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
ims = [Image.open(n).convert('RGB').resize((960, 540), Image.LANCZOS) for n in names]
rows = (len(ims) + cols - 1) // cols
sheet = Image.new('RGB', (960 * cols, 540 * rows))
for i, im in enumerate(ims):
    sheet.paste(im, ((i % cols) * 960, (i // cols) * 540))
sheet.save(out)
