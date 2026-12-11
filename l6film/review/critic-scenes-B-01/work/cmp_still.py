import sys, numpy as np
from PIL import Image
# compare a lab still (no hosts) with a clip frame, ignoring host regions
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int)
b=np.asarray(Image.open(sys.argv[2]).convert('RGB')).astype(int)
d=np.abs(a-b).max(axis=2)
m=np.ones(d.shape,bool)
m[560:1080,0:260]=False; m[560:1080,1660:1920]=False
dd=d*m
print(sys.argv[1].split('/')[-1],'vs',sys.argv[2].split('/')[-1],'mean %.3f max %d n>=40: %d'%(dd.mean(),dd.max(),(dd>=40).sum()))
ys,xs=np.where(dd>=40)
if len(ys):
    from collections import Counter
    c=Counter(((x//60)*60,(y//40)*40) for x,y in zip(xs,ys))
    print('  hot:', [(int(k[0]),int(k[1]),v) for k,v in sorted(c.items(), key=lambda kv:-kv[1])[:16]])
