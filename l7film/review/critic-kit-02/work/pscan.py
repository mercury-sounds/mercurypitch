#!/usr/bin/env python3
"""My own per-frame scan of every pass, as a scene shows it (orange mirrored).
cols: chunk host i T arcL arcR bodycx eyedx top feet mass diff W"""
import glob, json, os, subprocess, sys
import numpy as np
MERC, OUT = sys.argv[1], sys.argv[2]
out = open(OUT, 'w')
out.write('chunk,host,i,T,arcL,arcR,bodycx,eyedx,top,feet,mass,diff,W\n')
for side in sorted(glob.glob(os.path.join(MERC, '*-merc.json'))):
    d = json.load(open(side)); webm = side[:-5] + '.webm'
    W = d['drawn'][0]; mir = 'orange' in webm
    name = os.path.basename(webm)[:-10]
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', webm, '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], stdout=subprocess.PIPE)
    xs = np.arange(W) - (W - 1) / 2.0
    prev = None; i = 0
    while True:
        b = p.stdout.read(W * W * 4)
        if len(b) < W * W * 4: break
        f = np.frombuffer(b, np.uint8).reshape(W, W, 4)
        if mir: f = f[:, ::-1]
        a = f[..., 3].astype(np.float32); rgb = f[..., :3].astype(np.float32)
        body = a >= 128
        rws = np.where(body.any(1))[0]
        top, bot = (int(rws[0]), int(rws[-1])) if rws.size else (-1, -1)
        bc = float((xs[None, :] * body).sum() / max(body.sum(), 1))
        band = 0.335 * W
        aL = float(a[:, xs < -band].sum() / 255); aR = float(a[:, xs > band].sum() / 255)
        dark = (a >= 230) & (rgb.max(-1) < 70)
        if rws.size:
            dark[:top] = False; dark[int(top + 0.75 * (bot - top)):] = False
        ex = float((xs[None, :] * dark).sum() / dark.sum()) if dark.sum() > 20 else float('nan')
        fi = f.astype(np.int16)
        df = float(np.abs(fi - prev).mean()) if prev is not None else float('nan')
        prev = fi
        T = d['filmStart'] + (d['from'] + i) / d['fps']
        out.write(f"{name},{'tavi' if mir else 'merc'},{i},{T:.4f},{aL:.1f},{aR:.1f},{bc:.2f},{(ex-bc) if ex==ex else float('nan'):.2f},{top},{bot},{a.sum()/255:.0f},{df:.3f},{W}\n")
        i += 1
    p.wait(); print(name, i, file=sys.stderr)
out.close()
