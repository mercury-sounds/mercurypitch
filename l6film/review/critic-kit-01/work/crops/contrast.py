import sys
from PIL import Image
import numpy as np
def lum(c):
    c=np.asarray(c,float)/255.0
    c=np.where(c<=0.03928,c/12.92,((c+0.055)/1.055)**2.4)
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def contrast(path,box):
    x0,y0,x1,y1=box
    reg=np.asarray(Image.open(path).convert('RGB'),float)[y0:y1,x0:x1].reshape(-1,3)
    Ls=reg.mean(axis=1)
    order=np.argsort(Ls)
    n=len(order)
    bg=reg[order[:max(1,n//4)]].mean(axis=0)
    fg=reg[order[-max(1,n//100):]].mean(axis=0)
    a,b=lum(fg),lum(bg)
    return bg.round(), fg.round(), round((max(a,b)+0.05)/(min(a,b)+0.05),2)
if __name__=='__main__':
    p=sys.argv[1]; box=tuple(map(int,sys.argv[2].split(',')))
    print(contrast(p,box))
