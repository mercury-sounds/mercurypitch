import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, grab
lab = sys.argv[2]
def curve(scene, name, box, t0, t1, off=0.0, t_set=None, hi=True, thr=120):
    """glyph mask from the settled frame t_set (pixels brighter than thr); print mean luma over the mask per frame, normalised"""
    clip = f"{lab}/{scene}/clip-60.mp4"
    n0 = round((t0-off)*60); n1 = round((t1-off)*60)
    fr = grab.frames(clip, n0, n1); ns = sorted(fr)
    x0,x1,y0,y1 = box
    ref = grab.luma(grab.at(clip, (t_set-off))[y0:y1,x0:x1]) if t_set is not None else grab.luma(fr[ns[-1]][y0:y1,x0:x1])
    m = ref > thr
    v = np.array([grab.luma(fr[n][y0:y1,x0:x1])[m].mean() for n in ns])
    lo, hi_ = v.min(), v.max()
    p = (v-lo)/(hi_-lo+1e-9)
    print(f"{scene} {name}: mask {int(m.sum())} px, luma {lo:.0f}..{hi_:.0f}")
    print('   ' + ' '.join(f"{(n/60+off):.3f}:{q:.2f}" for n,q in zip(ns,p)))
s1='s01-cold-open'; s3='s03-promise'; s4='s04-recall'
curve(s4,'kicker FROM LESSON 4 in',(120,425,84,114),53.77,54.10,off=53.77,t_set=55.0)
curve(s4,'D in',(408,452,486,524),55.45,55.90,off=53.77,t_set=56.2)
curve(s4,'house outline in',(468,532,466,524),55.45,55.90,off=53.77,t_set=56.2,thr=60)
curve(s4,'? over stair 3 in',(722,758,362,402),57.03,57.55,off=53.77,t_set=57.8)
curve(s4,'question in',(642,1198,655,702),56.27,56.60,off=53.77,t_set=57.0)
curve(s4,'question out (x<800, outside answer)',(642,810,655,702),60.40,60.80,off=53.77,t_set=60.0)
curve(s4,'answer mi=F# in',(830,1012,640,700),60.40,60.85,off=53.77,t_set=61.2)
curve(s4,'names move with home out',(686,1158,716,760),65.65,66.10,off=53.77,t_set=65.5)
curve(s4,'heading in (left part)',(660,800,650,680),65.95,66.40,off=53.77,t_set=66.8,thr=90)
curve(s1,'statement A out',(236,575,272,318),39.55,39.95,t_set=39.4)
curve(s1,'pill 2 text out',(700,1110,696,736),39.55,39.95,t_set=39.4)
curve(s1,'hook line 2 out',(661,1262,150,206),39.60,40.0,t_set=39.4)
curve(s1,'neq 1',(303,337,668,704),28.55,29.25,t_set=29.6,thr=150)
curve(s1,'check',(634,672,698,734),36.95,37.35,t_set=37.6)
curve(s1,'kicker out',(120,750,84,114),4.38,4.65,t_set=4.0)
