# light along a rect outline or a horizontal rule: per frame, lit ranges of the path parameter (px) over the window's min
import sys, glob, os
import numpy as np
from PIL import Image
d, kind = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = [int(v) for v in sys.argv[3].split(',')]   # rect outline (or rule: x0..x1 at y0, y1 ignored)
thr = int(sys.argv[4]); off = float(sys.argv[5]); band = int(sys.argv[6]) if len(sys.argv) > 6 else 4
step = int(sys.argv[7]) if len(sys.argv) > 7 else 1
fs = sorted(glob.glob(os.path.join(d, 't*.png')), key=lambda p: float(os.path.basename(p)[1:-4]))
def samples(a):
    v = []
    if kind == 'rule':
        for x in range(x0, x1 + 1): v.append(a[y0 - band:y0 + band + 1, x].max())
    else:
        for x in range(x0, x1): v.append(a[y0 - band:y0 + band + 1, x].max())          # top, L to R
        for y in range(y0, y1): v.append(a[y, x1 - band:x1 + band + 1].max())          # right, down
        for x in range(x1, x0, -1): v.append(a[y1 - band:y1 + band + 1, x].max())      # bottom, R to L
        for y in range(y1, y0, -1): v.append(a[y, x0 - band:x0 + band + 1].max())      # left, up
    return np.array(v, dtype=np.int16)
S = np.stack([samples(np.asarray(Image.open(f).convert('L'), dtype=np.int16)) for f in fs[::step]])
mn = S.min(axis=0)
P = len(mn)
for f, s in zip(fs[::step], S):
    t = float(os.path.basename(f)[1:-4])
    lit = np.nonzero(s - mn > thr)[0]
    segs = []
    if len(lit):
        st = lit[0]; pv = lit[0]
        for i in lit[1:]:
            if i - pv > 6: segs.append((int(st), int(pv))); st = i
            pv = i
        segs.append((int(st), int(pv)))
    print(f'{t:8.4f} film {t+off:8.3f} max {int((s-mn).max()):3d} lit {len(lit):4d} of {P} {segs}')
