# Gaze-proof version (dark pixels counted only inside the body's outline): in each host's face, take the dark (eye) pixels'
# column profile, split it at the gap between the two eyes, and read each
# eye's height (its tallest column). An open eye is tall, a shut eye is a
# thin line, so a wink is one eye under 45 % of its open height while the
# other is over 75 %. Reports runs of 0.3 s or more, and the longest run.
import subprocess, sys, numpy as np
film, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
Y0, Y1 = 600, 900
f0, n = round(t0*60), round((t1-t0)*60)
p = subprocess.Popen(['ffmpeg','-v','error','-ss',str(f0/60),'-i',film,'-frames:v',str(n),
                      '-vf',f'crop=1920:{Y1-Y0}:0:{Y0}','-f','rawvideo','-pix_fmt','rgb24','-'], stdout=subprocess.PIPE)
size = 1920*(Y1-Y0)*3
rows = []; i = 0
def eyes(img, cx, cy):
    box = img[max(0,cy-75):cy-5, max(0,cx-90):cx+90]
    s = box.sum(axis=2)
    body = s > 250
    dark = s < 120
    inside = np.zeros_like(dark)
    for r in range(box.shape[0]):
        bc = np.nonzero(body[r])[0]
        if len(bc) >= 2: inside[r, bc[0]+3:bc[-1]-2] = True
    prof = (dark & inside).sum(axis=0)
    # each eye is a run of columns holding dark pixels, 8 or more wide; a shut
    # eye is a thin arc, so its run is as wide but only a few pixels tall
    segs, s0 = [], None
    for k, v in enumerate(list(prof) + [0]):
        if v >= 1 and s0 is None: s0 = k
        if v < 1 and s0 is not None:
            if k - s0 >= 8: segs.append((s0, k))
            s0 = None
    if len(segs) < 2: return np.nan, np.nan
    two = sorted(sorted(segs, key=lambda q: q[1] - q[0])[-2:])
    return prof[two[0][0]:two[0][1]].max(), prof[two[1][0]:two[1][1]].max()
while True:
    buf = p.stdout.read(size)
    if len(buf) < size: break
    img = np.frombuffer(buf, np.uint8).reshape(Y1-Y0, 1920, 3).astype(np.int16)
    sub = img[::4, ::4]; r, g, b = sub[...,0], sub[...,1], sub[...,2]
    out = []
    for mask in ((b > 170) & (r < 140) & (b - r > 60), (r > 200) & (b < 120) & (r - b > 100)):
        ys, xs = np.nonzero(mask)
        if len(xs) < 20: out += [np.nan, np.nan]; continue
        out += list(eyes(img, int(np.median(xs))*4, int(np.median(ys))*4))
    rows.append([(f0+i)/60] + out); i += 1
a = np.array(rows, float)
print(f'frames read {len(a)} ({a[0,0]:.3f} to {a[-1,0]:.3f} s)')
for name, (cl, cr) in (('Merc', (1, 2)), ('Tavi', (3, 4))):
    L, R = a[:, cl], a[:, cr]
    bl, br = np.nanpercentile(L, 90), np.nanpercentile(R, 90)
    ol, orr = L/bl, R/br
    one = ((ol < 0.45) & (orr > 0.75)) | ((orr < 0.45) & (ol > 0.75))
    shut = (ol < 0.45) & (orr < 0.45)
    def runs(m):
        out, s = [], None
        for k, v in enumerate(list(m) + [False]):
            if v and s is None: s = k
            if not v and s is not None: out.append((round(a[s,0],3), round((k-s)/60,3))); s = None
        return out
    o, sh = runs(one), runs(shut)
    print(f'{name}: open eye height left {bl:.0f} px, right {br:.0f} px; unread frames {int(np.isnan(L).sum())}')
    print(f'   one-eyed runs {len(o)}, longest {max([l for _,l in o], default=0)} s; >= 0.3 s: {[x for x in o if x[1] >= 0.3]}; >= 0.1 s: {[x for x in o if x[1] >= 0.1]}')
    print(f'   both-shut runs (blinks) {len(sh)}, longest {max([l for _,l in sh], default=0)} s')
