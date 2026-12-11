"""Frozen-screen finder with the hosts masked out (the series' rule: the hosts' idle does not count).

python3 -I stills.py <clip.mp4> <scene_start_film_time> [min_len=0.3] [noise=10]
Decodes at 960x540 grey, masks both host corners (x < 300 or x > 1620, y > 560 at full size, with their
reflections), and reports runs of frames where no unmasked pixel changes by more than `noise` (0-255) against
the previous frame. Each run is printed with film time and the cue it falls in.
"""
import json, os, subprocess, sys
import numpy as np

clip, start = sys.argv[1], float(sys.argv[2])
min_len = float(sys.argv[3]) if len(sys.argv) > 3 else 0.3
noise = int(sys.argv[4]) if len(sys.argv) > 4 else 10
minpx = int(sys.argv[5]) if len(sys.argv) > 5 else 0
stats = []
W, H = 1920, 1080
probe = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate',
                        '-of', 'csv=p=0', clip], capture_output=True, text=True).stdout.strip()
num, den = probe.split('/')
fps = float(num) / float(den)
proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', clip, '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt',
                         'gray', '-'], stdout=subprocess.PIPE)
mask = np.ones((H, W), bool)
mask[560:, :300] = False
mask[560:, 1620:] = False
cues = json.load(open('/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/cues.json'))['cues']


def cue_at(t):
    names = [k for k, v in cues.items() if v['start'] - 1e-6 <= t <= v['end'] + 1e-6 and v['type'] != 'mark']
    return ','.join(names) or 'gap'


prev = None
hist = []
LAG = int(os.environ.get('LAG', '3'))
i = 0
still = []
while True:
    buf = proc.stdout.read(W * H)
    if len(buf) < W * H:
        break
    f = np.frombuffer(buf, np.uint8).reshape(H, W).astype(np.int16)
    hist.append(f)
    if len(hist) > LAG + 1:
        hist.pop(0)
    prev = hist[0] if len(hist) > LAG else None
    if prev is not None:
        d = np.abs(f - prev)[mask]
        still.append(int((d > noise).sum()) <= minpx)
        stats.append((int(d.max()), int((d > noise).sum())))
    i += 1
runs = []
s = None
for k, v in enumerate(still + [False]):
    if v and s is None:
        s = k
    if not v and s is not None:
        runs.append((s, k))
        s = None
total = 0.0
for a, b in runs:
    ln = (b - a) / fps
    if ln >= min_len - 1e-9:
        t0 = start + (a + 1) / fps
        total += ln
        print(f'film {t0:8.3f} to {t0 + ln:8.3f}  scene {(a + 1) / fps:7.3f}  {ln:5.2f} s  in {cue_at(t0 + ln / 2)}')
import os
if os.environ.get('DUMP'):
    open(os.environ['DUMP'],'w').write('\n'.join(f'{start+(k+1)/fps:.3f} {a} {b}' for k,(a,b) in enumerate(stats)))
print(f'frames {i}, fps {fps}, still runs >= {min_len}s total {total:.2f} s')
