# segs.py <dir> x0 x1 y0 y1 axis(x|y) [thr] [ref=first|min]: per frame, where it is brighter than the reference frame
import sys, glob, numpy as np
from PIL import Image
d=sys.argv[1]; x0,x1,y0,y1=map(int,sys.argv[2:6]); ax=sys.argv[6]; thr=int(sys.argv[7]) if len(sys.argv)>7 else 25
fs=sorted(glob.glob(d+'/*.png'), key=lambda f: float(f.split('/t')[-1][:-4]))
L=lambda f: np.asarray(Image.open(f).convert('L')).astype(int)[y0:y1,x0:x1]
frames=[L(f) for f in fs]
ref=np.minimum.reduce(frames)
for f,a in zip(fs,frames):
    t=float(f.split('/t')[-1][:-4])
    m=(a-ref)>thr
    ys,xs=np.nonzero(m)
    if not len(xs): print(f"{t:.3f} film {t+451.36:.3f} -"); continue
    v=np.sort(np.unique(xs+x0 if ax=='x' else ys+y0))
    gaps=np.nonzero(np.diff(v)>20)[0]; segs=[]; s=0
    for g in list(gaps)+[len(v)-1]: segs.append((int(v[s]),int(v[g]))); s=g+1
    print(f"{t:.3f} film {t+451.36:.3f} n={len(xs)} {ax}-segs={segs}")
