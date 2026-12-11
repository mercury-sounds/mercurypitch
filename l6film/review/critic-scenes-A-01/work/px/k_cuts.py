import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, grab
from PIL import Image
lab=sys.argv[2]; out=sys.argv[3]
def lastframes(sc,k=3):
    clip=f'{lab}/{sc}/clip-60.mp4'
    import subprocess
    nb=int(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',clip],capture_output=True,text=True).stdout.strip())
    fr=grab.frames(clip,nb-k,nb-1); return nb,fr
def firstframes(sc,k=3):
    return grab.frames(f'{lab}/{sc}/clip-60.mp4',0,k-1)
def cmp(a,b,name):
    d=np.abs(a.astype(int)-b.astype(int)).max(axis=2)
    print(f'{name}: mean diff {d.mean():.2f}, px>24 {100*(d>24).mean():.3f}%, max {d.max()}')
    Image.fromarray(np.concatenate([a,b],axis=1)).resize((1920,540)).save(f'{out}/{name}.jpg',quality=90)
    return d
# S1 -> S2
nb1,l1=lastframes('s01-cold-open'); f2=firstframes('s02-title')
print('S1 frames',nb1,'-> dur',nb1/60)
d=cmp(l1[nb1-1],f2[0],'cut-s1-s2')
print('   mean luma: S1 last-2,last-1,last =',[round(float(grab.luma(l1[k]).mean()),2) for k in sorted(l1)],' S2 first 3 =',[round(float(grab.luma(f2[k]).mean()),2) for k in sorted(f2)])
# frame-to-frame diffs around the cut for reference
ks=sorted(l1); print('   S1 last inter-frame mean diffs', [round(float(np.abs(l1[ks[i+1]].astype(int)-l1[ks[i]].astype(int)).mean()),3) for i in range(len(ks)-1)], ' cut', round(float(np.abs(f2[0].astype(int)-l1[ks[-1]].astype(int)).mean()),3), ' S2 first', [round(float(np.abs(f2[i+1].astype(int)-f2[i].astype(int)).mean()),3) for i in range(2)])
# S2 -> S3 : bead in flight
nb2,l2=lastframes('s02-title',6); f3=firstframes('s03-promise',6)
def bead(img):
    L=grab.luma(img); m=L>170; ys,xs=np.nonzero(m)
    return (round(float(xs.mean()),2), round(float(ys.mean()),2), int(m.sum()), int(xs.max()-xs.min()+1))
print('S2 frames',nb2,'dur',nb2/60)
tr=[(f'S2 f{k}',)+bead(l2[k]) for k in sorted(l2)]+[(f'S3 f{k}',)+bead(f3[k]) for k in sorted(f3)]
for i,t in enumerate(tr):
    step='' if i==0 else f' step dx {t[1]-tr[i-1][1]:+.2f} dy {t[2]-tr[i-1][2]:+.2f}'
    print('  ',t,step)
d=cmp(l2[nb2-1],f3[0],'cut-s2-s3')
# S3 -> S4
nb3,l3=lastframes('s03-promise'); f4=firstframes('s04-recall')
print('S3 frames',nb3,'dur',nb3/60)
d=cmp(l3[nb3-1],f4[0],'cut-s3-s4')
ys,xs=np.nonzero(d>24); 
if len(xs): print('   big-diff bbox x',xs.min(),xs.max(),'y',ys.min(),ys.max())
# where: split regions
print('   diff px>24 in kicker box (120-430,84-114):',int((d[84:114,120:430]>24).sum()),' Tavi box (1640-1920,600-1000):',int((d[600:1000,1640:]>24).sum()),' chart box (340-1500,145-625):',int((d[145:625,340:1500]>24).sum()))
