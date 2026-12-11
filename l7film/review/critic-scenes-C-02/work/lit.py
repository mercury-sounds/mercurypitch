# per-frame lit pixel count in a region: python3 lit.py video t0 t1 fps x0 y0 x1 y1 [thr]
import sys, subprocess, numpy as np
v,t0,t1,fps=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])
x0,y0,x1,y1=map(int,sys.argv[5:9]); thr=int(sys.argv[9]) if len(sys.argv)>9 else 45
w,h=x1-x0,y1-y0
cmd=['ffmpeg','-v','error','-ss',str(t0),'-i',v,'-t',str(t1-t0),'-vf',f'crop={w}:{h}:{x0}:{y0},format=gray','-f','rawvideo','-']
raw=subprocess.run(cmd,capture_output=True).stdout
n=len(raw)//(w*h)
a=np.frombuffer(raw[:n*w*h],np.uint8).reshape(n,h,w)
for i in range(n):
    f=a[i]; print(f'{t0+i/fps:8.3f} lit>{thr}: {int((f>thr).sum()):7d}  >90: {int((f>90).sum()):7d}  max {f.max():3d}')
