import sys
from PIL import Image
import numpy as np
p = sys.argv[1]
im = np.asarray(Image.open(p).convert('RGB')).astype(int)
r, g, b = im[..., 0], im[..., 1], im[..., 2]
# lit blue beads: #58a6ff-ish
mask = (b > 200) & (g > 130) & (g < 200) & (r < 130) & (r > 50)
# restrict to chart area, away from the hosts
mask[:, :300] = False
mask[780:, :] = False
from collections import deque
H, Wd = mask.shape
seen = np.zeros_like(mask)
out = []
for y in range(0, H):
    xs = np.where(mask[y] & ~seen[y])[0]
    for x in xs:
        if seen[y, x]:
            continue
        q = deque([(y, x)]); seen[y, x] = True; pts = []
        while q:
            cy, cx = q.popleft(); pts.append((cy, cx))
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ny, nx = cy + dy, cx + dx
                if 0 <= ny < H and 0 <= nx < Wd and mask[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True; q.append((ny, nx))
        if len(pts) > 300:
            ys = [p[0] for p in pts]; xs2 = [p[1] for p in pts]
            out.append((sum(xs2) / len(pts), sum(ys) / len(pts), len(pts), min(xs2), max(xs2), min(ys), max(ys)))
for o in sorted(out):
    print('centre (%.1f, %.1f) area %d  x %d-%d y %d-%d' % o)
# rows extent: brightness of a row band along x at y=745 (bead row) -> use a row between beads
row = im[760 - 8, :, :].sum(axis=1)
base = np.median(im[900, 200:300, :].sum(axis=1))
xs = np.where(row > np.median(row[:200]) + 6)[0]
print('row brighter than margin from x', xs.min() if len(xs) else None, 'to', xs.max() if len(xs) else None)
