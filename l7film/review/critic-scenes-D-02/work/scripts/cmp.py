import subprocess, sys
import numpy as np
from PIL import Image
clip, stilldir = sys.argv[1], sys.argv[2]
ts = sys.argv[3].split(',')
for t in ts:
    s = np.asarray(Image.open(f'{stilldir}/still-{float(t):.2f}.png').convert('L')).astype(int)
    d = subprocess.run(['ffmpeg','-v','error','-ss',str(float(t)),'-i',clip,'-frames:v','1','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    c = np.frombuffer(d,np.uint8).reshape(1080,1920).astype(int)
    diff = np.abs(s-c)
    mask = np.ones_like(diff,bool)
    mask[600:1080, 0:300] = False; mask[600:1080,1620:1920] = False  # hosts and their reflections
    dd = diff*mask
    big = dd > 40
    ys, xs = np.nonzero(big)
    bb = (xs.min(), ys.min(), xs.max(), ys.max()) if len(xs) else None
    print(t, 'pixels>40:', int(big.sum()), 'mean', round(dd[mask].mean(),2), 'bbox', bb)
