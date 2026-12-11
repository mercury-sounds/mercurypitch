import sys, subprocess, numpy as np
clip, t0, dur, step = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
boxes = [tuple(map(int, b.split(':'))) for b in sys.argv[5:]]  # x:y:w:h
raw = subprocess.run(['ffmpeg','-v','error','-ss',f'{t0:.3f}','-i',clip,'-t',f'{dur:.3f}','-vf',f'fps={1/step},format=gray','-f','rawvideo','-'],capture_output=True).stdout
n=len(raw)//(1920*1080); a=np.frombuffer(raw,dtype=np.uint8)[:n*1920*1080].reshape(n,1080,1920)
for i,f in enumerate(a):
    out=[]
    for (x,y,w,h) in boxes:
        c=f[y:y+h,x:x+w].ravel(); out.append(np.sort(c)[-max(1,c.size//50):].mean())
    print(f"{t0+i*step:6.2f} "+' '.join(f"{v:6.1f}" for v in out))
