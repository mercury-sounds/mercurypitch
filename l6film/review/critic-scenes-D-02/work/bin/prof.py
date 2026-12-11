# prof.py img x y0 y1 : vertical profile (8-px wide median) RGB and luminance contrast vs local min
import sys
from PIL import Image
import numpy as np
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
x, y0, y1 = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
def lum(c):
    c = c / 255.0
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]
col = np.median(im[y0:y1, x - 4:x + 4], axis=1)
L = lum(col)
base = np.percentile(L, 20)
for i, (c, l) in enumerate(zip(col, L)):
    r = (l + 0.05) / (base + 0.05)
    if r > 1.15:
        print(y0 + i, c.astype(int), '%.2f:1' % r)
print('ground', np.percentile(col, 20, axis=0).astype(int))
