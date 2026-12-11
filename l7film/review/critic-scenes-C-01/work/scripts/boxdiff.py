# boxdiff.py video t0 t1 step x0 y0 x1 y1 : max abs diff and mean luma in box per sample
import subprocess, sys
v=sys.argv[1]; t0=float(sys.argv[2]); t1=float(sys.argv[3]); st=float(sys.argv[4])
x0,y0,x1,y1=map(int,sys.argv[5:9]); w=x1-x0; h=y1-y0
prev=None; t=t0
while t<=t1+1e-6:
    d=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.4f}','-i',v,'-frames:v','1','-vf',f'crop={w}:{h}:{x0}:{y0},format=gray','-f','rawvideo','-'],capture_output=True).stdout
    mean=sum(d)/len(d)
    if prev is not None:
        md=max(abs(a-b) for a,b in zip(d,prev))
        print(f'{t:7.3f} mean {mean:6.2f} maxdiff_prev {md}')
    else:
        print(f'{t:7.3f} mean {mean:6.2f}')
    prev=d; t+=st
