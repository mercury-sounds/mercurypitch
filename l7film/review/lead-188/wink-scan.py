# Stream frames from the final film over a span and flag held one-eyed runs
# for each host: one eye under 60 % of its open size while the other is over
# 85 %, for 0.3 s or more. Hosts are found per frame by colour.
import subprocess, sys, numpy as np
film, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
Y0, Y1 = 600, 900
f0, n = round(t0*60), round((t1-t0)*60)
p = subprocess.Popen(['ffmpeg','-v','error','-ss',str(f0/60),'-i',film,'-frames:v',str(n),
                      '-vf',f'crop=1920:{Y1-Y0}:0:{Y0}','-f','rawvideo','-pix_fmt','rgb24','-'], stdout=subprocess.PIPE)
size = 1920*(Y1-Y0)*3
rows = []
i = 0
while True:
    buf = p.stdout.read(size)
    if len(buf) < size: break
    img = np.frombuffer(buf, np.uint8).reshape(Y1-Y0, 1920, 3).astype(np.int16)
    sub = img[::4, ::4]
    r, g, b = sub[...,0], sub[...,1], sub[...,2]
    out = []
    for mask in ((b > 170) & (r < 140) & (b - r > 60), (r > 200) & (b < 120) & (r - b > 100)):
        ys, xs = np.nonzero(mask)
        if len(xs) < 20: out += [np.nan, np.nan]; continue
        cx, cy = int(np.median(xs))*4, int(np.median(ys))*4
        box = img[max(0,cy-58):cy-10, max(0,cx-60):cx+60]
        dark = box.sum(axis=2) < 120
        h = dark.shape[1]//2
        out += [dark[:, :h].sum(), dark[:, h:].sum()]
    rows.append([(f0+i)/60] + out); i += 1
a = np.array(rows, float)
print(f'frames read {len(a)} ({a[0,0]:.3f} to {a[-1,0]:.3f} s)')
for name, (cl, cr) in (('Merc', (1, 2)), ('Tavi', (3, 4))):
    L, R = a[:, cl], a[:, cr]
    bl, br = np.nanpercentile(L, 90), np.nanpercentile(R, 90)
    ol, orr = L/bl, R/br
    one = ((ol < 0.6) & (orr > 0.85)) | ((orr < 0.6) & (ol > 0.85))
    both_shut = (ol < 0.6) & (orr < 0.6)
    runs, start = [], None
    for k, v in enumerate(list(one) + [False]):
        if v and start is None: start = k
        if not v and start is not None:
            runs.append((a[start,0], (k-start)/60)); start = None
    held = [(round(s,3), round(l,3)) for s, l in runs if l >= 0.3 - 1e-9]
    shut_runs, start = [], None
    for k, v in enumerate(list(both_shut) + [False]):
        if v and start is None: start = k
        if not v and start is not None:
            shut_runs.append((a[start,0], (k-start)/60)); start = None
    print(f'{name}: open size left {bl:.0f} right {br:.0f}; one-eyed runs {len(runs)}, longest {max([l for _,l in runs], default=0):.3f} s; held >= 0.3 s: {held}')
    print(f'   both-shut runs {len(shut_runs)}, longest {max([l for _,l in shut_runs], default=0):.3f} s; over 0.3 s: {[(round(s,2), round(l,2)) for s,l in shut_runs if l >= 0.3]}')
    print(f'   one-eyed runs >= 0.1 s: {[(round(s,2), round(l,2)) for s,l in runs if l >= 0.1]}')
