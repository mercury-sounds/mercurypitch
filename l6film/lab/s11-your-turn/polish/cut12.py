# Group D polish (LEAD-ANSWERS 133): S11's last 60 fps frame (lab clip) against S11's last frame before the polish (it
# must not change) and against S12's first (group E's lab clip): luma mean and largest change over the whole frame and
# inside the rows' box (L.RECAP.FROM, x 1032 to 1800, y 150 to 525), the hosts' corner boxes left out of the frame mean.
#   $S/bin/heavy python3 -I lab/s11-your-turn/polish/cut12.py <s11 last before.png>      (from the film's root)
import sys

import numpy as np
from PIL import Image

luma = lambda p: (lambda a: 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2])(np.asarray(Image.open(p).convert('RGB')).astype(float))
new = luma('lab/s11-your-turn/clip-still-last.png')
old = luma(sys.argv[1])
s12 = luma('lab/s12-recap/clip-still-first.png')
mask = np.ones(new.shape, bool)
mask[:, :200] = False            # the hosts' corners (Merc x 30 to 190, Tavi x 1720 to 1880)
mask[:, 1710:] = False
for name, a, b in (('S11 last, polish vs before', new, old), ('S11 last vs S12 first', new, s12)):
    d = np.abs(a - b)
    r = d[150:525, 1032:1800]
    print(f'{name}: frame (hosts out) mean {d[mask].mean():.2f}, largest {d[mask].max():.0f}; '
          f'rows box mean {r.mean():.2f}, largest {r.max():.0f}; pixels over 24: {(d[mask] > 24).mean() * 100:.3f} %')
