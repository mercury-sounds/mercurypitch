#!/usr/bin/env python3
"""Masked holds: frame differences every 0.1 s (every 3rd frame of a 30 fps clip) at 320 px,
with the hosts' corners masked. A hold sample: mean < 0.1 and max < 16 (measure.py's rule).
Prints runs >= 0.4 s and which voiced words fall inside each.

usage: holds.py clip.mp4 scene_start cues.json [mask_left_x mask_right_x mask_top_y] [--step N]
"""
import json, subprocess, sys
import numpy as np

clip, start, cues = sys.argv[1], float(sys.argv[2]), sys.argv[3]
mlx = float(sys.argv[4]) if len(sys.argv) > 4 else 260
mrx = float(sys.argv[5]) if len(sys.argv) > 5 else 1680
mty = float(sys.argv[6]) if len(sys.argv) > 6 else 560
step = 3
W, H = 320, 180
sx = W / 1920
cmd = ['ffmpeg', '-v', 'error', '-i', clip, '-vf', f"select='not(mod(n\\,{step}))',scale={W}:{H},format=gray",
       '-fps_mode', 'passthrough', '-f', 'rawvideo', '-']
raw = subprocess.run(cmd, capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
mask = np.ones((H, W), bool)
y0 = int(mty * sx)
mask[y0:, :int(mlx * sx)] = False
mask[y0:, int(mrx * sx):] = False
d = np.abs(np.diff(fr, axis=0))
mean = np.array([x[mask].mean() for x in d])
mx = np.array([x[mask].max() for x in d])
dt = step / 30.0
t = (np.arange(len(mean)) + 1) * dt  # time of the later sample
hold = (mean < 0.1) & (mx < 16)
words = []
c = json.load(open(cues))['cues']
for k, v in c.items():
    for w in v.get('words', []) or []:
        words.append((w[1] - start, w[2] - start, w[0], k))
lines = [(v['start'] - start, v['end'] - start, k) for k, v in c.items() if v['type'] == 'line']
runs = []
i = 0
while i < len(hold):
    if hold[i]:
        j = i
        while j + 1 < len(hold) and hold[j + 1]:
            j += 1
        a, b = t[i] - dt, t[j]
        runs.append((a, b))
        i = j + 1
    else:
        i += 1
tot = sum(b - a for a, b in runs)
print(f'clip {clip}: {len(fr)} samples, masked holds total {tot:.1f} s of {t[-1]:.1f} s')
inspeech = 0.0
for a, b in runs:
    if b - a < 0.39:
        continue
    ws = [w for w in words if w[1] > a and w[0] < b]
    ln = [l[2] for l in lines if l[1] > a and l[0] < b]
    sp = 'SPEECH' if ln else 'pause'
    if ln:
        inspeech += b - a
    print(f'  {a:6.2f}-{b:6.2f} (film {a + start:7.2f}-{b + start:7.2f}) {b - a:4.1f} s {sp} {",".join(ln)}: '
          + ' '.join(w[2] for w in ws))
print(f'  runs >=0.4 s inside a line: {inspeech:.1f} s')
np.savetxt(clip.split('/')[-2] + '-masked.csv', np.c_[t, mean, mx], fmt='%.3f', delimiter=',')
