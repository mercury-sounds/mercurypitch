# usage: ink.py video start dur x0 y0 x1 y1 [thresh]
# prints per-frame count of pixels brighter than thresh in the box (gray), at native fps
import subprocess, sys
v, st, du = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
x0, y0, x1, y1 = map(int, sys.argv[4:8])
th = int(sys.argv[8]) if len(sys.argv) > 8 else 60
w, h = x1 - x0, y1 - y0
cmd = ['ffmpeg', '-v', 'error', '-ss', str(st), '-i', v, '-t', str(du), '-vf', f'crop={w}:{h}:{x0}:{y0},format=gray', '-f', 'rawvideo', '-']
p = subprocess.run(cmd, capture_output=True)
data = p.stdout
n = len(data) // (w * h)
fps = 30.0
import re
out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout.strip()
a, b = out.split('/'); fps = float(a) / float(b)
for i in range(n):
    fr = data[i * w * h:(i + 1) * w * h]
    c = sum(1 for px in fr if px > th)
    mx = max(fr)
    print(f'{st + i / fps:8.3f} {c:7d} max {mx}')
