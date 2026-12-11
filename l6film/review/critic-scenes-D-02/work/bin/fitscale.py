# fitscale.py a.png b.png cx cy x0,y0,x1,y1 ... : best scale m (about cx,cy) mapping a onto b in each region
import sys
from PIL import Image
import numpy as np
A = Image.open(sys.argv[1]).convert('L'); B = np.asarray(Image.open(sys.argv[2]).convert('L')).astype(float)
cx, cy = float(sys.argv[3]), float(sys.argv[4])
for reg in sys.argv[5:]:
    x0, y0, x1, y1 = [int(v) for v in reg.split(',')]
    best = []
    for m in np.arange(0.98, 1.42, 0.01):
        # output pixel p maps to input (p - c)/m + c
        a = 1 / m
        T = A.transform(A.size, Image.AFFINE, (a, 0, cx - a * cx, 0, a, cy - a * cy), resample=Image.BILINEAR)
        T = np.asarray(T).astype(float)[y0:y1, x0:x1]
        b = B[y0:y1, x0:x1]
        t = T - T.mean(); bb = b - b.mean()
        corr = (t * bb).sum() / np.sqrt((t * t).sum() * (bb * bb).sum() + 1e-9)
        best.append((corr, m))
    best.sort(reverse=True)
    print(reg, 'best m %.2f corr %.3f' % (best[0][1], best[0][0]), ' m=1.00 corr %.3f' % [c for c, m in best if abs(m - 1) < 1e-6][0])
