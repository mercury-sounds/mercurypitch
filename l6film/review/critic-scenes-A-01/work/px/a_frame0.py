import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, grab
from PIL import Image
l6 = grab.at(sys.argv[2], 0.0); 
l5clip = sys.argv[3]
out = sys.argv[4]
for t in (541.0, 542.0, 543.5):
    l5 = grab.at(l5clip, t)
    d = np.abs(l6.astype(int)-l5.astype(int)).max(axis=2)
    print(f"L5 t={t}: mean diff {d.mean():.2f}; diff>24 share {100*(d>24).mean():.2f}%")
l5 = grab.at(l5clip, 542.0)
Image.fromarray(l5).save(out+'/l5-542.png'); Image.fromarray(l6).save(out+'/l6-0.png')
d = np.abs(l6.astype(int)-l5.astype(int)).max(axis=2)
Image.fromarray(np.clip(d*4,0,255).astype(np.uint8)).save(out+'/diff-l5-l6.png')
# bead centroids: L6 chrome beads (bright, low saturation), L5 blue beads
def centroid(img, cx, cy, r=34, mode='bright'):
    y0,y1,x0,x1 = cy-r,cy+r,cx-r,cx+r
    sub = img[y0:y1,x0:x1].astype(float)
    if mode=='bright': m = grab.luma(sub) > 150
    else: m = (sub[...,2] > 200) & (sub[...,0] < 140)
    ys,xs = np.nonzero(m)
    if len(xs)==0: return None
    return (x0+xs.mean(), y0+ys.mean(), (xs.max()-xs.min()+1), (ys.max()-ys.min()+1), len(xs))
pts = [(420,745),(580,745),(740,535),(900,535),(1060,475),(1220,475),(1380,535)]
for (cx,cy) in pts:
    a = centroid(l6,cx,cy,34,'bright'); b = centroid(l5,cx,cy,34,'blue')
    print((cx,cy), 'L6', None if a is None else tuple(round(v,1) for v in a), 'L5', None if b is None else tuple(round(v,1) for v in b))
# dashed copies: compare ring pixels (ink-2-ish) in both
for (cx,cy) in pts:
    cy2 = cy-180
    for name,img in (('L6',l6),('L5',l5)):
        sub = grab.luma(img[cy2-30:cy2+30, cx-30:cx+30])
        m = sub > 110
        ys,xs = np.nonzero(m)
        print(name, (cx,cy2), 'ring bbox', (cx-30+xs.min(), cx-30+xs.max(), cy2-30+ys.min(), cy2-30+ys.max()) if len(xs) else None, end=' | ')
    print()
# rows extent: horizontal profile at a row centre away from beads (y=625 +-3) and vertical profile at x=1000
for name,img in (('L6',l6),('L5',l5)):
    L = grab.luma(img)
    prof = L[300:306, :].mean(axis=0)  # inside top row (y 280-310)
    base = np.median(prof[200:320]);
    xs = np.nonzero(prof > base+2.0)[0]
    print(name,'row y300 x-extent', xs.min(), xs.max(), 'bg', round(base,1), 'row', round(np.median(prof[400:1400]),1))
    col = L[:, 980:1000].mean(axis=1)
    print(name,'col x990 luma y270..290', [round(v,1) for v in col[274:288]], ' y755..766', [round(v,1) for v in col[754:766]])
# the "?" bbox
for name,img in (('L6',l6),('L5',l5)):
    L = grab.luma(img[300:400,1410:1490]); ys,xs = np.nonzero(L>110)
    print(name,'? bbox x',1410+xs.min(),1410+xs.max(),'y',300+ys.min(),300+ys.max())
