import sys, glob, os, re
from PIL import Image, ImageDraw
d, out = sys.argv[1], sys.argv[2]
cols = int(sys.argv[3]) if len(sys.argv) > 3 else 3
tw = int(sys.argv[4]) if len(sys.argv) > 4 else 640
th = tw * 9 // 16
fs = sorted(glob.glob(d + '/still-*.jpg'), key=lambda f: float(re.search(r'still-([\d.]+)\.jpg', f).group(1)))
rows = (len(fs) + cols - 1) // cols
im = Image.new('RGB', (cols * (tw + 4), rows * (th + 4)), (255, 255, 255))
for k, f in enumerate(fs):
    t = Image.open(f).convert('RGB').resize((tw, th), Image.LANCZOS)
    ImageDraw.Draw(t).text((6, 4), os.path.basename(f), fill=(255, 255, 0))
    im.paste(t, ((k % cols) * (tw + 4), (k // cols) * (th + 4)))
im.save(out)
print(out, len(fs))
