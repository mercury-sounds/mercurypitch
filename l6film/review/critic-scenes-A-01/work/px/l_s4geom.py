import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, grab
clip=sys.argv[2]
img=grab.at(clip,17.15); L=grab.luma(img)
# treads: for each stair column centre, scan down the column centre x for the bright tread line (first row from top where luma jumps)
exp=[535,475,415,385,325,265,205,175]
for n in range(8):
    cx=500+120*n
    col=L[150:620, cx-20:cx+20].mean(axis=1)
    # tread line = brightest row near expected
    seg=col[exp[n]-150-8:exp[n]-150+9]; k=int(np.argmax(seg)); y=exp[n]-8+k
    # column edges: scan a row 20 px below the tread for rim lines
    row=L[exp[n]+20:exp[n]+26, cx-70:cx+70].mean(axis=0); 
    med=np.median(row); xs=np.nonzero(row>med+12)[0]
    print(f'stair {n+1}: tread brightest row y={y} (exp {exp[n]}), rim x from {cx-70+xs.min() if len(xs) else None} to {cx-70+xs.max() if len(xs) else None} (exp {cx-56}..{cx+56})')
def bbox(x0,x1,y0,y1,thr=150):
    sub=L[y0:y1,x0:x1]; ys,xs=np.nonzero(sub>thr)
    return (x0+xs.min(),x0+xs.max(),y0+ys.min(),y0+ys.max()) if len(xs) else None
print('D bbox',bbox(400,460,470,530,170),' exp right edge 448, baseline 521')
print('house bbox',bbox(462,540,455,530,170),' exp x 472..528, y 469..521')
print('E bbox',bbox(596,646,420,468,170),' exp baseline 459, centred 620')
print('F# bbox',bbox(706,776,350,408,170),' exp baseline 399, centred 740')
# names inside stairs: do in stair 1 (lit): text bbox vs stair rim
for n,name in ((0,'do'),(3,'fa'),(7,'do8')):
    cx=500+120*n
    b=bbox(cx-52,cx+52,555,608,200); print(name,'name bbox',b,' stair x',cx-56,cx+56,'foot 611 -> gaps L',b[0]-(cx-56),'R',(cx+56)-b[1],'bottom',611-b[3])
print('heading bbox',bbox(640,1200,640,684,110))
print('rows extent: x', end=' ')
row=L[150:170,:].mean(axis=0); base=np.median(row[100:300]); xs=np.nonzero(row>base+2)[0]; print(xs.min(),xs.max(),'(exp 340..1500)')
col=L[:, 380:420].mean(axis=1); print('rows top/bottom: luma at y 140..150', [round(v,1) for v in col[140:150]], ' y 620..630', [round(v,1) for v in col[620:630]])
# floor line and type-to-floor
print('lowest bright type pixel above floor:', bbox(300,1600,640,838,150))
