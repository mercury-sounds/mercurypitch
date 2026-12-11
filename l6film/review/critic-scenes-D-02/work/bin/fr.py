# fr.py clip t0 t1 x0,y0,x1,y1[;...] [thr]  -> per-frame count of pixels with luma>thr in each region
import sys, subprocess, numpy as np
clip, t0, t1, regs = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
thr = int(sys.argv[5]) if len(sys.argv) > 5 else 90
regs = [tuple(int(v) for v in r.split(',')) for r in regs.split(';')]
W, H = 1920, 1080
# accurate seek: decode from start
cmd = ['ffmpeg', '-v', 'error', '-i', clip, '-ss', str(t0), '-t', str(t1 - t0), '-f', 'rawvideo', '-pix_fmt', 'gray', '-']
p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
i = 0
fps = 60
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H: break
    a = np.frombuffer(b, np.uint8).reshape(H, W)
    out = []
    for (x0, y0, x1, y1) in regs:
        r = a[y0:y1, x0:x1]
        out.append('%6d/%3d' % ((r > thr).sum(), r.max()))
    print('%.3f' % (t0 + i / fps), ' '.join(out))
    i += 1
