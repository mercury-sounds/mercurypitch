# regions.py video offset regions.json : per region, list onset times (film time) where region changes
import subprocess, sys, json
import numpy as np
v=sys.argv[1]; off=float(sys.argv[2]); regs=json.load(open(sys.argv[3]))
W,H=1920,1080
p=subprocess.Popen(['ffmpeg','-v','error','-i',v,'-vf','format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
prev=None; i=0; fps=30.0
series={k:[] for k in regs}
while True:
    b=p.stdout.read(W*H)
    if len(b)<W*H: break
    f=np.frombuffer(b,dtype=np.uint8).reshape(H,W).astype(np.int16)
    if prev is not None:
        for k,(x0,y0,x1,y1) in regs.items():
            d=np.abs(f[y0:y1,x0:x1]-prev[y0:y1,x0:x1])
            series[k].append((i/fps, float((d>12).mean()), int(d.max())))
    prev=f; i+=1
json.dump(series,open(sys.argv[4],'w'))
