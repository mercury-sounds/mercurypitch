import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, grab
clip = sys.argv[2]
chips = {'interval':(566,747,14.07),'step':(771,885,14.61),'leap':(909,1023,15.07),'transpose':(1047,1274,15.51)}
rest = grab.at(clip, 17.0)
def bbox(img, x0,x1,y0,y1, thr=60):
    L = grab.luma(img[y0:y1,x0:x1]); ys,xs = np.nonzero(L>thr)
    if len(xs)==0: return None
    return (x0+xs.min(), x0+xs.max(), y0+ys.min(), y0+ys.max())
# heading ink bottom at rest
hb = bbox(rest, 640,1200,640,684, 90); print('heading bbox at rest', hb)
for name,(a,b,t) in chips.items():
    r = bbox(rest, a-12,b+12,684,772, 45); print(name,'rest bbox',r,'w',r[1]-r[0]+1,'h',r[3]-r[2]+1)
    n0 = round((t-0.05)*60); n1 = round((t+0.9)*60)
    fr = grab.frames(clip,n0,n1)
    best=None
    rows=[]
    for n,img in fr.items():
        bb = bbox(img, a-14,b+14,680,776, 45)
        if bb is None: rows.append((n,None)); continue
        w = bb[1]-bb[0]+1; h = bb[3]-bb[2]+1
        rows.append((n,bb,w,h))
        if best is None or w>best[2]: best=(n,bb,w,h)
    rw = r[1]-r[0]+1; rh = r[3]-r[2]+1
    print('  peak frame', best[0], 't=%.3f'%(best[0]/60), 'bbox',best[1],'w',best[2],'h',best[3], 'scale by w %.3f by h %.3f'%(best[2]/rw, best[3]/rh))
    # clearance heading bottom to chip top at the peak
    img = fr[best[0]]; hb2 = bbox(img, 640,1200,640,684, 90)
    print('  heading ink bottom', hb2[3], 'chip top', best[1][2], 'gap px', best[1][2]-hb2[3]-1)
    # first visible frame & timeline of widths
    vis = [(n,x[2]) for n,*x in [(q[0],)+tuple(q[1:]) for q in rows] if x[0] is not None]
    print('  first visible frame t=%.3f'%(vis[0][0]/60), ' widths:', [w for _,w in vis[:14]], '...', [w for _,w in vis[-4:]])
