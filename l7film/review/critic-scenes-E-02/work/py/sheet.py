# sheet.py <dir> <t0> <t1> <off> <out> [crop x0,y0,x1,y1] [scale] [cols] [step]
import sys, glob, os
from PIL import Image, ImageDraw
d, t0, t1, off, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
crop = [int(v) for v in sys.argv[6].split(',')] if len(sys.argv) > 6 and sys.argv[6] != '-' else [0, 0, 1920, 1080]
sc = float(sys.argv[7]) if len(sys.argv) > 7 else 0.25
cols = int(sys.argv[8]) if len(sys.argv) > 8 else 5
step = int(sys.argv[9]) if len(sys.argv) > 9 else 1
fs = sorted(glob.glob(os.path.join(d, 't*.png')), key=lambda p: float(os.path.basename(p)[1:-4]))
fs = [f for f in fs if t0 - 1e-6 <= float(os.path.basename(f)[1:-4]) <= t1 + 1e-6][::step]
w, h = int((crop[2] - crop[0]) * sc), int((crop[3] - crop[1]) * sc)
rows = (len(fs) + cols - 1) // cols
S = Image.new('RGB', (cols * w, rows * h), (60, 0, 0))
for i, f in enumerate(fs):
    im = Image.open(f).convert('RGB').crop(crop).resize((w, h), Image.LANCZOS)
    dr = ImageDraw.Draw(im); dr.rectangle((0, 0, 70, 12), fill=(0, 0, 0)); dr.text((2, 1), f'{float(os.path.basename(f)[1:-4]) + off:.3f}', fill=(255, 255, 0))
    S.paste(im, ((i % cols) * w, (i // cols) * h))
S.save(out); print(out, len(fs), S.size)
