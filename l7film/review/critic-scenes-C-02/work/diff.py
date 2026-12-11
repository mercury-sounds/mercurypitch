import sys, numpy as np
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int); b=np.asarray(Image.open(sys.argv[2]).convert('RGB')).astype(int)
d=np.abs(a-b).max(axis=2)
for th in (0,8,32):
    m=d>th
    n=m.sum()
    if n:
        ys,xs=np.nonzero(m); print(f'>{th}: {n} px, bbox x{xs.min()}-{xs.max()} y{ys.min()}-{ys.max()}')
    else: print(f'>{th}: 0 px')
# region split: hosts at edges (x<400 or x>1520)
mid=d[:, 400:1520]; print('mid >8:', (mid>8).sum(), 'max', mid.max())
