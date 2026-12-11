import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, grab
clip = sys.argv[2]
def ring_track(cx, cy, t_on, label, r0=24, dirs=('E','W','N','S')):
    n0 = round((t_on-0.05)*60); n1 = round((t_on+0.62)*60)
    fr = grab.frames(clip,n0,n1)
    base = grab.luma(fr[n0])
    print(label, 'centre', (cx,cy))
    for n,img in fr.items():
        L = grab.luma(img) - base
        out=[]
        for d in dirs:
            if d=='E': prof = L[cy-2:cy+3, cx+r0+3:cx+70].mean(axis=0)
            if d=='W': prof = L[cy-2:cy+3, cx-70:cx-r0-2].mean(axis=0)[::-1]
            if d=='N': prof = L[cy-70:cy-r0-2, cx-2:cx+3].mean(axis=1)[::-1]
            if d=='S': prof = L[cy+r0+3:cy+70, cx-2:cx+3].mean(axis=1)
            k = int(np.argmax(prof)); v = prof[k]
            # outer ink edge: last index where prof > max(3, 0.25*v)
            idx = np.nonzero(prof > max(2.5, 0.25*v))[0]
            outer = (idx.max()+r0+3) if (len(idx) and v>2.5) else None
            out.append((d, k+r0+3 if v>2.5 else None, round(float(v),1), outer))
        print('  t=%.3f'%(n/60), out)
ring_track(1472, 322, 27.22, 'moved bead 7 (1g)')
ring_track(1280, 250, 26.72, 'moved bead 6 (1g)')
