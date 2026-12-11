import sys, numpy as np
from PIL import Image
def lum(c):
    c=np.asarray(c,float)/255; c=np.where(c<=0.03928,c/12.92,((c+0.055)/1.055)**2.4); return 0.2126*c[...,0]+0.7152*c[...,1]+0.0722*c[...,2]
def contrast(im,box,name=''):
    x0,y0,x1,y1=box; reg=im[y0:y1,x0:x1].reshape(-1,3).astype(float)
    L=lum(reg); # text = brightest 3%, bg = median
    order=np.argsort(L); bg=reg[order[len(order)//2]]; fg=reg[order[int(len(order)*0.995)]]
    lb,lf=lum(bg),lum(fg); cr=(max(lb,lf)+0.05)/(min(lb,lf)+0.05)
    print(f'{name:38s} box {box} fg {tuple(int(v) for v in fg)} bg {tuple(int(v) for v in bg)} contrast {cr:.1f}:1')
def ink(im,box,thr=110,name=''):
    x0,y0,x1,y1=box; reg=im[y0:y1,x0:x1].astype(float).mean(axis=2)
    ys,xs=np.where(reg>thr)
    if len(xs)==0: print(name,'no ink'); return None
    r=(x0+xs.min(),y0+ys.min(),x0+xs.max(),y0+ys.max()); print(f'{name:38s} ink x {r[0]}..{r[2]} y {r[1]}..{r[3]}'); return r
def load(p): return np.asarray(Image.open(p).convert('RGB'))
