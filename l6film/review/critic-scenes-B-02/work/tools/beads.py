# beads.py CLIP t [t...]: centroids of bright round blobs (beads) in the bands' region
import sys, subprocess, io
import numpy as np
from PIL import Image
clip, *ts = sys.argv[1:]
def frame(t):
    r = subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',clip,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True)
    return np.asarray(Image.open(io.BytesIO(r.stdout)).convert('L')).astype(float)
from collections import deque
for t in ts:
    a = frame(float(t))
    m = a > 200
    m[:, :150] = False; m[:, 1850:] = False
    seen = np.zeros_like(m); out = []
    ys, xs = np.nonzero(m)
    for y0, x0 in zip(ys, xs):
        if seen[y0, x0]: continue
        q = deque([(y0, x0)]); seen[y0, x0] = True; pts = []
        while q:
            y, x = q.popleft(); pts.append((y, x))
            for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                yy, xx = y+dy, x+dx
                if 0 <= yy < m.shape[0] and 0 <= xx < m.shape[1] and m[yy, xx] and not seen[yy, xx]:
                    seen[yy, xx] = True; q.append((yy, xx))
        if len(pts) > 150:
            p = np.array(pts); h = np.ptp(p[:,0])+1; w = np.ptp(p[:,1])+1
            if 0.7 < h/w < 1.4:
                out.append((round(p[:,1].mean(),1), round(p[:,0].mean(),1), len(pts)))
    out.sort()
    print(t, out)
