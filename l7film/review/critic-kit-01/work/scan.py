#!/usr/bin/env python3
"""Per-frame metrics of every pass: arcs either side (as shown: Tavi mirrored), eye offset (facing),
lowest opaque row (feet), alpha mass. Writes scan.csv."""
import glob, json, os, subprocess, sys
import numpy as np

MERC = sys.argv[1]
OUT = sys.argv[2]
rows = []
for side in sorted(glob.glob(os.path.join(MERC, '*-merc.json'))):
    d = json.load(open(side))
    webm = side[:-5] + '.webm'
    W = d['drawn'][0]
    mirror = 'orange' in os.path.basename(webm)
    host = 'tavi' if mirror else 'merc'
    chunk = os.path.basename(webm)[:-10]
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', webm, '-f', 'rawvideo',
                          '-pix_fmt', 'rgba', '-'], stdout=subprocess.PIPE)
    n = W * W * 4
    i = 0
    xs = np.arange(W) - (W - 1) / 2.0
    band = 0.335 * W
    prev = None
    while True:
        buf = p.stdout.read(n)
        if len(buf) < n:
            break
        f = np.frombuffer(buf, np.uint8).reshape(W, W, 4)
        if mirror:
            f = f[:, ::-1]
        a = f[..., 3].astype(np.float32)
        rgb = f[..., :3].astype(np.float32)
        seen = a >= 32
        left = float(a[:, xs < -band].sum() / 255.0)
        right = float(a[:, xs > band].sum() / 255.0)
        body = a >= 128
        cols = np.where(body.any(0))[0]
        rws = np.where(body.any(1))[0]
        bx = float((xs[None, :] * body).sum() / max(body.sum(), 1))
        # eyes: opaque and dark, in the upper two thirds of the body
        dark = (a >= 230) & (rgb.max(-1) < 70)
        if rws.size:
            top, bot = rws[0], rws[-1]
            dark[: top, :] = False
            dark[int(top + 0.75 * (bot - top)):, :] = False
        ex = float((xs[None, :] * dark).sum() / dark.sum()) if dark.sum() > 20 else float('nan')
        diff = float(np.abs(f.astype(np.int16) - prev).mean()) if prev is not None else float('nan')
        prev = f.astype(np.int16)
        T = d['filmStart'] + (d['from'] + i) / d['fps']
        rows.append((chunk, host, i, round(T, 4), round(left, 1), round(right, 1), round(bx, 2),
                     round(ex - bx, 2) if ex == ex else '', int(rws[-1]) if rws.size else -1,
                     int(rws[0]) if rws.size else -1, round(float(a.sum() / 255.0), 1), round(diff, 3) if diff == diff else '', W))
        i += 1
    p.wait()
    print(chunk, i, file=sys.stderr)
with open(OUT, 'w') as fh:
    fh.write('chunk,host,i,T,arcL,arcR,bodyx,eyedx,feet,top,mass,diff,W\n')
    for r in rows:
        fh.write(','.join(str(x) for x in r) + '\n')
