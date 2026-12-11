import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, grab
clip = sys.argv[2]
n0=round(22.60*60); n1=round(24.25*60)
fr=grab.frames(clip,n0,n1); ns=sorted(fr)
xs0=[320,512,704,896,1088,1280,1472]; ys0=[790,790,538,538,466,466,538]
def cen(img,cx,ylo,yhi):
    L=grab.luma(img[ylo:yhi, cx-30:cx+31])
    m=L>185
    if m.sum()<200: return None
    yy,xx=np.nonzero(m)
    # keep only the big blob: rows where count >= 12
    rows=np.bincount(yy,minlength=yhi-ylo); good=np.nonzero(rows>=14)[0]
    if len(good)==0: return None
    sel=np.isin(yy,good)
    return (cx-30+xx[sel].mean(), ylo+yy[sel].mean(), int(sel.sum()))
prev=None
print('t      bead1(x,y)      bead3        bead5        bead7     | dy from start | spread of dy across 7 beads | row luma')
base=None
for n in ns:
    img=fr[n]; c=[]
    for cx,cy in zip(xs0,ys0):
        c.append(cen(img,cx,cy-250,cy+34))
    if any(v is None for v in c): print(f'{n/60:.3f} missing'); continue
    ysn=np.array([v[1] for v in c]); xsn=np.array([v[0] for v in c])
    if base is None: base=(xsn.copy(),ysn.copy())
    dy=ysn-base[1]; dx=xsn-base[0]
    rowl=grab.luma(img[300:330, 600:640]).mean()
    print(f'{n/60:.3f} b1=({xsn[0]:.1f},{ysn[0]:.1f}) b7=({xsn[6]:.1f},{ysn[6]:.1f}) dy mean {dy.mean():7.2f} spread {dy.max()-dy.min():.2f} dx spread {dx.max()-dx.min():.2f} area b1 {c[0][2]} rows {rowl:.1f}')
