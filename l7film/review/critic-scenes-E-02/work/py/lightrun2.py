# per frame: changed pixels over window min, clustered on an 8 px grid (8-connected); prints blob boxes
import sys, glob, os
import numpy as np
from PIL import Image
d = sys.argv[1]; x0, y0, x1, y1 = [int(v) for v in sys.argv[2].split(',')]
thr = int(sys.argv[3]); off = float(sys.argv[4]); minpx = int(sys.argv[5]) if len(sys.argv) > 5 else 40
ref = sys.argv[6] if len(sys.argv) > 6 else 'min'
G = 8
fs = sorted(glob.glob(os.path.join(d, 't*.png')), key=lambda p: float(os.path.basename(p)[1:-4]))
A = np.stack([np.asarray(Image.open(f).convert('L'), dtype=np.int16)[y0:y1, x0:x1] for f in fs])
mn = A.min(axis=0) if ref == 'min' else (A[0] if ref == 'first' else A[-1])
H, Wd = A.shape[1], A.shape[2]
gh, gw = (H + G - 1) // G, (Wd + G - 1) // G
for f, a in zip(fs, A):
    t = float(os.path.basename(f)[1:-4])
    dif = a - mn
    m = dif > thr
    pad = np.zeros((gh * G, gw * G), bool); pad[:H, :Wd] = m
    g = pad.reshape(gh, G, gw, G).any(axis=(1, 3))
    seen = np.zeros_like(g); out = []
    for (r, c) in zip(*np.nonzero(g)):
        if seen[r, c]: continue
        st = [(r, c)]; seen[r, c] = True; cells = []
        while st:
            rr, cc = st.pop(); cells.append((rr, cc))
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    r2, c2 = rr + dr, cc + dc
                    if 0 <= r2 < gh and 0 <= c2 < gw and g[r2, c2] and not seen[r2, c2]:
                        seen[r2, c2] = True; st.append((r2, c2))
        rs = [x[0] for x in cells]; cs = [x[1] for x in cells]
        ra, rb, ca, cb = min(rs) * G, (max(rs) + 1) * G, min(cs) * G, (max(cs) + 1) * G
        sub = m[ra:rb, ca:cb]; k = int(sub.sum())
        if k < minpx: continue
        ys, xs = np.nonzero(sub)
        out.append(f'[x{ca+xs.min()+x0}-{ca+xs.max()+x0} y{ra+ys.min()+y0}-{ra+ys.max()+y0} n{k} max{int(dif[ra:rb, ca:cb].max())}]')
    print(f'{t:8.4f} film {t+off:8.3f} ' + ' '.join(out))
