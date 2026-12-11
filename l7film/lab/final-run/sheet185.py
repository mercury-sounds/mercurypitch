"""A contact sheet of probe JPEGs: python3 -I lab/final-run/sheet185.py <out.jpg> <cols> <scale> <img> [<img> ...]"""
import sys
from PIL import Image, ImageDraw
out, cols, sc = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
ims = [(Image.open(p).convert('RGB'), p.split('/')[-1]) for p in sys.argv[4:]]
w, h = int(ims[0][0].width * sc), int(ims[0][0].height * sc)
rows = (len(ims) + cols - 1) // cols
S = Image.new('RGB', (w * cols, (h + 18) * rows), (0, 0, 0))
d = ImageDraw.Draw(S)
for i, (im, name) in enumerate(ims):
    x, y = (i % cols) * w, (i // cols) * (h + 18)
    S.paste(im.resize((w, h), Image.LANCZOS), (x, y))
    d.text((x + 4, y + h + 3), name, fill=(255, 255, 0))
S.save(out, quality=88)
print(out, S.size)
