import sys, subprocess, numpy as np
clip=sys.argv[1]; scene0=float(sys.argv[2])
for spec in sys.argv[3:]:
    name,exp,box=spec.split('@'); exp=float(exp); x,y,w,h=map(int,box.split(':'))
    t0=exp-scene0-0.5
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{t0:.3f}','-i',clip,'-t','1.5','-vf',f'crop={w}:{h}:{x}:{y},format=gray','-f','rawvideo','-'],capture_output=True).stdout
    n=len(raw)//(w*h); a=np.frombuffer(raw,dtype=np.uint8)[:n*w*h].reshape(n,h,w).astype(float)
    v=np.array([np.sort(f.ravel())[-max(1,f.size//50):].mean() for f in a])
    base=v[:10].mean(); top=v.max()
    on=next((i for i in range(n) if v[i]-base>0.1*(top-base) and top-base>8),None)
    full=next((i for i in range(n) if v[i]-base>0.9*(top-base)),None)
    print(f"{name:28s} word {exp:7.2f}  onset {scene0+t0+(on or 0)/60:7.3f}  90% {scene0+t0+(full or 0)/60:7.3f}  rise {top-base:5.1f}")
