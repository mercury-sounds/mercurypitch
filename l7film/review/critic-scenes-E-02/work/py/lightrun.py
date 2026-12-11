# light-run tracker: per frame, pixels brighter than the window's per-pixel minimum by > thr, in a box
import sys, glob, os
import numpy as np
from PIL import Image
d = sys.argv[1]; box = [int(v) for v in sys.argv[2].split(',')]  # x0,y0,x1,y1
thr = int(sys.argv[3]) if len(sys.argv) > 3 else 30
off = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
fs = sorted(glob.glob(os.path.join(d, 't*.png')), key=lambda p: float(os.path.basename(p)[1:-4]))
x0, y0, x1, y1 = box
L = []
for f in fs:
    a = np.asarray(Image.open(f).convert('L'), dtype=np.int16)[y0:y1, x0:x1]
    L.append(a)
A = np.stack(L)
mn = A.min(axis=0)
for f, a in zip(fs, A):
    t = float(os.path.basename(f)[1:-4])
    m = (a - mn) > thr
    n = int(m.sum())
    if n:
        ys, xs = np.nonzero(m)
        # column clusters
        cols = np.unique(xs)
        gaps = np.nonzero(np.diff(cols) > 20)[0]
        segs = []
        st = cols[0]
        for g in gaps:
            segs.append((int(st + x0), int(cols[g] + x0))); st = cols[g + 1]
        segs.append((int(st + x0), int(cols[-1] + x0)))
        rows = np.unique(ys)
        print(f'{t:8.4f} film {t+off:8.3f} n {n:6d} x {xs.min()+x0}-{xs.max()+x0} y {ys.min()+y0}-{ys.max()+y0} max {int((a-mn).max())} segs {segs}')
    else:
        print(f'{t:8.4f} film {t+off:8.3f} n 0')
