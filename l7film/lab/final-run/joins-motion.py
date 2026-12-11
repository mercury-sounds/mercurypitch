"""The joins in motion (Lesson 6's join-motion check, written again for Lesson 7's final run): for each join s (a
piece's first frame, from renders/pieces/piece-NNN.json), the mean luma change of each step from frame s - 3 to s + 2
of the joined picture. A repeated frame shows as a step near 0 across the join; a skipped one, about twice the
steps around it on a steady move. Run from the film's root:

  python3 -I lab/final-run/joins-motion.py renders/pieces/picture.mp4 > review/film-01/joins-motion.md
"""
import glob
import json
import subprocess
import sys

import numpy as np

PIC = sys.argv[1]
FPS, W, H = 60, 960, 540
starts = sorted(json.load(open(p))['frames'][0] for p in glob.glob('renders/pieces/piece-[0-9][0-9][0-9].json'))[1:]


def frames(k0, n):
    """Frames k0 .. k0 + n - 1 (an accurate seek: the decode starts from the key frame before and drops to k0)."""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{(k0 - 0.5) / FPS:.6f}', '-i', PIC, '-frames:v', str(n),
                          '-vf', f'scale={W}:{H}:flags=area,format=gray', '-f', 'rawvideo', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)


print('| join | film frame s | time (s) | mean change s-3 to s-2, s-2 to s-1, s-1 to s (across the join), s to s+1, '
      's+1 to s+2 | across the join / median of the others |')
print('| --- | --- | --- | --- | --- |')
worst = 0.0
for j, s in enumerate(starts, 1):
    f = frames(s - 3, 6)
    st = [float(np.abs(f[i + 1] - f[i]).mean()) for i in range(5)]
    others = sorted(st[:2] + st[3:])
    med = (others[1] + others[2]) / 2
    r = st[2] / med if med > 0 else float('inf')
    worst = max(worst, r)
    print(f"| {j} | {s} | {s / FPS:.3f} | {', '.join(f'{x:.3f}' for x in st)} | {r:.2f} |")
print(f'\nThe most a join\'s step exceeds the median step around it: {worst:.2f}x.')
