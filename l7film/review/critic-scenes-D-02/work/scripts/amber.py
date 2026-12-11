import subprocess, sys
import numpy as np
# usage: amber.py clip.mp4 fps x y w h [offset] [start] [dur]
f, fps, x, y, w, h = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7])
off = float(sys.argv[7]) if len(sys.argv) > 7 else 0.0
pre = []
if len(sys.argv) > 9:
    pre = ['-ss', sys.argv[8], '-t', sys.argv[9]]
    off += float(sys.argv[8])
cmd = ['ffmpeg', '-v', 'error', *pre, '-i', f, '-vf', f'fps={fps},crop={w}:{h}:{x}:{y}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
d = subprocess.run(cmd, capture_output=True).stdout
a = np.frombuffer(d, np.uint8).reshape(-1, h, w, 3).astype(np.int16)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
m = (r > 120) & (r - b > 60) & (g > 50)
hot = m & (r > 200)
for i in range(a.shape[0]):
    print(f'{off + i/float(fps):.2f} {int(m[i].sum())} {int(hot[i].sum())}')
