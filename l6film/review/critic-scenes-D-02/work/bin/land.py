# land.py clip offset t0 t1 name:x0,y0,x1,y1 ... -> first frame where ink count passes 10% and 90% of its final value (film time)
import sys, subprocess, numpy as np
clip, off, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
regs = [(r.split(':')[0], tuple(int(v) for v in r.split(':')[1].split(','))) for r in sys.argv[5:]]
W, H = 1920, 1080
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', clip, '-ss', str(t0 - off), '-t', str(t1 - t0), '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
rows = []
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H: break
    a = np.frombuffer(b, np.uint8).reshape(H, W)
    rows.append([(a[y0:y1, x0:x1] > 110).sum() for _, (x0, y0, x1, y1) in regs])
rows = np.array(rows)
for k, (n, _) in enumerate(regs):
    c = rows[:, k]; lo = c[0]; hi = c[-1]
    def first(f):
        thr = lo + f * (hi - lo)
        idx = np.where(c >= thr)[0] if hi > lo else np.where(c <= thr)[0]
        return t0 + idx[0] / 60 if len(idx) else None
    print(n, 'start', c[0], 'end', c[-1], '10%% at %.3f, 90%% at %.3f' % (first(0.1), first(0.9)))
