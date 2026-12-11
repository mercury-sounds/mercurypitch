#!/usr/bin/env python3
"""Masked holds on a clip of any frame rate (the final run's copy of critic B-02's `work/holds.py`, the method the
kit pass and LEAD-ANSWERS 177 used): frame differences every 0.1 s at 320 px with the hosts' places masked; a hold
sample has mean < 0.1 and max < 16 (measure.py's rule). Prints the total, every run of 0.4 s or more with the words
inside it, and the runs inside a line. Writes nothing.

  python3 -I lab/final-run/mholds.py <clip.mp4> <scene start, film s> <cues.json> [<mask>]

<mask>: `corners` (x < 260 and x >= 1680, y >= 560: Corners and Small), `right` (x >= 1150, y >= 560: Right and End,
both hosts right of the column), `all` (both of those: S12, where Merc hops from his corner to the right), or `none`.
Default `corners`.
"""
import json
import subprocess
import sys

import numpy as np

clip, start, cues = sys.argv[1], float(sys.argv[2]), sys.argv[3]
kind = sys.argv[4] if len(sys.argv) > 4 else 'corners'
fps = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate',
                      '-of', 'csv=p=0', clip], capture_output=True, text=True, check=True).stdout.strip()
n_, d_ = fps.split('/')
fps = float(n_) / float(d_)
step = max(1, round(fps / 10))
W, H = 320, 180
sx = W / 1920
cmd = ['ffmpeg', '-v', 'error', '-i', clip, '-vf', f"select='not(mod(n\\,{step}))',scale={W}:{H},format=gray",
       '-fps_mode', 'passthrough', '-f', 'rawvideo', '-']
raw = subprocess.run(cmd, capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
mask = np.ones((H, W), bool)
y0 = int(560 * sx)
if kind == 'corners':
    mask[y0:, :int(260 * sx)] = False
    mask[y0:, int(1680 * sx):] = False
elif kind == 'right':
    mask[y0:, int(1150 * sx):] = False
elif kind == 'all':
    mask[y0:, :int(260 * sx)] = False
    mask[y0:, int(1150 * sx):] = False
d = np.abs(np.diff(fr, axis=0))
mean = np.array([x[mask].mean() for x in d])
mx = np.array([x[mask].max() for x in d])
dt = step / fps
t = (np.arange(len(mean)) + 1) * dt
hold = (mean < 0.1) & (mx < 16)
c = json.load(open(cues))['cues']
words = [(w[1] - start, w[2] - start, w[0], k) for k, v in c.items() for w in (v.get('words') or [])]
lines = [(v['start'] - start, v['end'] - start, k) for k, v in c.items() if v['type'] == 'line']
runs, i = [], 0
while i < len(hold):
    if hold[i]:
        j = i
        while j + 1 < len(hold) and hold[j + 1]:
            j += 1
        runs.append((t[i] - dt, t[j]))
        i = j + 1
    else:
        i += 1
tot = sum(b - a for a, b in runs)
print(f'clip {clip}: {fps:g} fps, a sample every {dt:.3f} s, mask {kind}: masked holds {tot:.1f} s of {t[-1]:.1f} s '
      f'({tot * 30 / t[-1]:.2f} s per 30 s)')
inspeech = 0.0
for a, b in runs:
    if b - a < 0.39:
        continue
    ws = [w for w in words if w[1] > a and w[0] < b]
    ln = [l[2] for l in lines if l[1] > a and l[0] < b]
    if ln:
        inspeech += b - a
    print(f'  {a:6.2f}-{b:6.2f} (film {a + start:7.2f}-{b + start:7.2f}) {b - a:4.1f} s {"SPEECH" if ln else "pause"} '
          f'{",".join(ln)}: ' + ' '.join(w[2] for w in ws))
print(f'  runs of 0.4 s or more inside a line: {inspeech:.1f} s')
