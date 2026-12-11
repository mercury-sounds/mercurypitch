import sys, subprocess, numpy as np
clip, t0, dur, x, y, w, h = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), *map(int, sys.argv[4:8])
raw = subprocess.run(['ffmpeg','-v','error','-ss',f'{t0:.4f}','-i',clip,'-t',f'{dur:.4f}','-vf',f'crop={w}:{h}:{x}:{y},format=gray','-f','rawvideo','-'],capture_output=True).stdout
n = len(raw)//(w*h); a = np.frombuffer(raw,dtype=np.uint8)[:n*w*h].reshape(n,h,w).astype(float)
# measure the mean of the brightest 5% pixels per frame (text ink) 
vals=[np.sort(f.ravel())[-max(1,int(f.size*0.05)):].mean() for f in a]
base=vals[0]; top=max(vals)
for i,v in enumerate(vals): print(f"{t0+i/60:.3f} {v:6.1f} {'#'*int((v-base)/(top-base+1e-9)*40)}")
