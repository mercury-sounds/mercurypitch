import sys; sys.path.insert(0, sys.argv[1])
from crop import frames
import numpy as np
V, t0, dur, y = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
ts, a = frames(V, t0, dur, 1330, y - 2, 100, 4)
out = []
for t, f in zip(ts, a):
    row = f.astype(float).mean(axis=0)
    xs = np.arange(len(row))
    m = row > (row.max() + row.min()) / 2
    # centroid of left and right halves of bright pixels
    idx = xs[m]
    if len(idx) < 2:
        out.append((t, float('nan'))); continue
    mid = (idx.min() + idx.max()) / 2
    L = idx[idx <= mid]; R = idx[idx > mid]
    wl = row[L]; wr = row[R]
    gl = (L * wl).sum() / wl.sum(); gr = (R * wr).sum() / wr.sum()
    out.append((t, gr - gl))
for t, g in out:
    print(f'{t:.4f} {g:.2f}')
