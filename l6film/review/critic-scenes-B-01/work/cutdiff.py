import sys, numpy as np
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('L')).astype(int)
b=np.asarray(Image.open(sys.argv[2]).convert('L')).astype(int)
d=np.abs(a-b)
print(sys.argv[1].split('/')[-1], sys.argv[2].split('/')[-1], 'mean %.3f max %d'%(d.mean(), d.max()), 'px>=24: %d (%.4f%%)'%((d>=24).sum(), 100*(d>=24).mean()))
ys,xs=np.where(d>=24)
if len(ys):
    # cluster by coarse grid
    from collections import Counter
    c=Counter(((x//80)*80,(y//60)*60) for x,y in zip(xs,ys))
    print('  hot cells (x,y,count):', sorted(c.items(), key=lambda kv:-kv[1])[:14])
if len(sys.argv)>3:
    Image.fromarray(np.clip(d*6,0,255).astype('uint8')).save(sys.argv[3])
