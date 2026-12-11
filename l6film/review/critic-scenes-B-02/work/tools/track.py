# track.py CLIP FPS T0 T1 : per frame, gold level of the six numbers (S7 strip) and ink height of the seven letters
import sys, subprocess
import numpy as np
clip, fps, t0, t1 = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
cmd = ['ffmpeg','-v','error','-ss',str(t0),'-i',clip,'-t',str(t1-t0),'-f','rawvideo','-pix_fmt','rgb24','-']
p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
n = 0; fs = 1920*1080*3
numx = [440,600,760,920,1080,1240]; letx = [360,520,680,840,1000,1160,1320]
while True:
    b = p.stdout.read(fs)
    if len(b) < fs: break
    a = np.frombuffer(b, np.uint8).reshape(1080,1920,3).astype(int)
    t = t0 + n/fps; n += 1
    gold = []
    for x in numx:
        r = a[772:822, x-40:x+40]
        ink = r.max(axis=2) > 120
        if ink.sum() < 20: gold.append(0); continue
        px = r[ink]
        gold.append(int(((px[:,0]+px[:,1])/2 - px[:,2]).mean()))
    lets = []
    for x in letx:
        r = a[660:730, x-30:x+30].max(axis=2) > 120
        rows = np.nonzero(r.any(axis=1))[0]
        lets.append(int(np.ptp(rows)+1) if len(rows) else 0)
    print(f'{t:7.3f} gold {gold} let {lets}')
