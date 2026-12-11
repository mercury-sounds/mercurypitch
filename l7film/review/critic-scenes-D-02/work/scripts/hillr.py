import subprocess, sys
import numpy as np
# hillr.py clip ss dur x y w h offset : per frame, mean R of the top 300 reddest pixels (r-b) in the box
f, ss, dur = sys.argv[1], sys.argv[2], sys.argv[3]
x, y, w, h = map(int, sys.argv[4:8]); off = float(sys.argv[8])
d = subprocess.run(['ffmpeg','-v','error','-ss',ss,'-t',dur,'-i',f,'-vf',f'crop={w}:{h}:{x}:{y}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
a = np.frombuffer(d,np.uint8).reshape(-1,h,w,3).astype(int)
for i in range(a.shape[0]):
    r=a[i,...,0].ravel(); b=a[i,...,2].ravel()
    k=np.argsort(r-b)[-300:]
    print(f'{off+float(ss)+i/30:.3f} R{r[k].mean():.0f} max{r.max()}')
