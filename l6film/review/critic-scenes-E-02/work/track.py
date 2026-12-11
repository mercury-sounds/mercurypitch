import subprocess, sys, numpy as np
# track.py clip t0 t1 x0 x1 y0 y1 [thr]: per frame, the bright-pixel count, the y centroid and top/bottom of bright pixels
clip,t0,t1,x0,x1,y0,y1=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),*map(int,sys.argv[4:8])
thr=int(sys.argv[8]) if len(sys.argv)>8 else 90
w,h=x1-x0,y1-y0
out=subprocess.run(['ffmpeg','-v','error','-ss',f'{t0:.4f}','-i',clip,'-t',f'{t1-t0:.4f}','-vf',f'crop={w}:{h}:{x0}:{y0}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
a=np.frombuffer(out,np.uint8).reshape(-1,h,w).astype(float)
for i,f in enumerate(a):
    m=f>thr
    n=m.sum()
    if n:
        ys=np.nonzero(m)[0]
        wts=f[m]-thr
        cy=(np.nonzero(m)[0]*wts).sum()/wts.sum()+y0
        print(f'{t0+i/60:8.3f} n={n:6d} cy={cy:7.1f} top={ys.min()+y0:4d} bot={ys.max()+y0:4d} peak={f.max():.0f}')
    else:
        print(f'{t0+i/60:8.3f} n=0 peak={f.max():.0f}')
