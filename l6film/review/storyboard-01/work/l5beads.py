import sys
from PIL import Image
import numpy as np
im=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int)
r,g,b=im[...,0],im[...,1],im[...,2]
m=(abs(r-0x58)<40)&(abs(g-0xa6)<40)&(b>215)
exp=[(420,745),(580,745),(740,535),(900,535),(1060,475),(1220,475),(1380,535)]
print('blue bead centroids vs board frame-0 places:')
for (ex,ey) in exp:
    sub=m[ey-40:ey+40, ex-40:ex+40]
    ys,xs=np.where(sub)
    if len(xs): print('  expected',(ex,ey),'found',(round(xs.mean()+ex-40,1),round(ys.mean()+ey-40,1)),'area',len(xs),'r~',round((len(xs)/3.1416)**.5,1))
    else: print('  expected',(ex,ey),'none')
col=im[:, 345:375].mean(axis=(1,2)); bg=im[60:200, 345:375].mean()
ys=[y for y in range(200,900) if col[y]>bg+2.5]
print('rows y extent approx',ys[0],ys[-1],'bg',round(bg,1))
rowp=im[283:306,:].mean(axis=(0,2)); bgx=im[283:306,100:250].mean()
xs=[x for x in range(250,1700) if rowp[x]>bgx+2.5]
print('rows x extent approx',xs[0],xs[-1])
q=(im[300:400,1410:1500].mean(axis=2)>110)
yy,xx=np.where(q); print('"?" bbox x',xx.min()+1410,xx.max()+1410,'y',yy.min()+300,yy.max()+300)
# dashed copies: ring pixels around expected copy positions
for (ex,ey) in exp:
    cy=ey-180
    sub=im[cy-30:cy+30, ex-30:ex+30].mean(axis=2)
    yy,xx=np.where(sub>95)
    if len(xx): print('  copy at',(ex,cy),'ring bbox',xx.min()+ex-30,xx.max()+ex-30,yy.min()+cy-30,yy.max()+cy-30)
# hook text bbox
t=(im[60:230,300:1650].mean(axis=2)>150); yy,xx=np.where(t); print('hook bbox x',xx.min()+300,xx.max()+300,'y',yy.min()+60,yy.max()+60)
