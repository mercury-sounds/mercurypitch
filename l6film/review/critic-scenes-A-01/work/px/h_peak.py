import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, grab
lab = sys.argv[2]
def peak(scene, name, box, t0, t1, off=0.0, thr=70):
    clip = f"{lab}/{scene}/clip-60.mp4"
    n0 = round((t0-off)*60); n1 = round((t1-off)*60)
    fr = grab.frames(clip, n0, n1); ns = sorted(fr)
    x0,x1,y0,y1 = box
    out=[]
    for n in ns:
        L = grab.luma(fr[n][y0:y1,x0:x1])
        p = np.percentile(L, 99.7)
        ys,xs = np.nonzero(L > max(thr, 0.5*p))
        bb = (x0+xs.min(), x0+xs.max(), y0+ys.min(), y0+ys.max()) if len(xs)>30 else None
        out.append((n/60+off, p, bb))
    lo = min(o[1] for o in out); hi = max(o[1] for o in out)
    print(f"{scene} {name}: peak luma {lo:.0f}..{hi:.0f}")
    for t,p,bb in out:
        print(f"   {t:.3f} a={(p-lo)/(hi-lo):.2f} bbox={None if bb is None else tuple(int(v) for v in bb)}")
s3='s03-promise'; s4='s04-recall'; s1='s01-cold-open'
peak(s4,'question in',(600,1240,640,720),56.30,56.62,off=53.77)
peak(s3,'step or leap in',(800,1180,530,620),45.68,46.02,off=44.30)
peak(s3,'intervals by tunes in',(700,1400,140,220),47.91,48.25,off=44.30)
peak(s3,'one phrase in',(740,1370,565,630),50.83,51.17,off=44.30)
