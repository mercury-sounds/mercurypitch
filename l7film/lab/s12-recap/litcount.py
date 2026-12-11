# Group E's lit-pixel count (no dips, LEAD-ANSWERS 157 item 1): for each frame, the pixels in a box whose luma
# rises 8 levels or more above a baseline frame of the empty room at the same framing.
#   python3 -I litcount.py <baseline.png> <x0,y0,x1,y1> <frame.png> ...   -> one line per frame: name, the count,
#   and the light's sum (the rises above baseline, in thousands of levels: a count with a threshold drops a faint
#   fill all at once as it fades through 8 levels, where the sum shows how smoothly the light goes)
import sys
import numpy as np
from PIL import Image

def luma(p):
    a = np.asarray(Image.open(p).convert('RGB'), dtype=np.float32)
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]

base = luma(sys.argv[1])
x0, y0, x1, y1 = (int(v) for v in sys.argv[2].split(','))
b = base[y0:y1, x0:x1]
for p in sys.argv[3:]:
    d = luma(p)[y0:y1, x0:x1] - b
    print(p.rsplit('/', 1)[-1], int((d >= 8).sum()), int(np.clip(d, 0, None).sum() / 1000))
