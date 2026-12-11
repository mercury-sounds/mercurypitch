import sys, glob, os
import numpy as np
from PIL import Image
d, off = sys.argv[1], float(sys.argv[2]); step = int(sys.argv[3]) if len(sys.argv) > 3 else 1
fs = sorted(glob.glob(os.path.join(d, 't*.png')), key=lambda p: float(os.path.basename(p)[1:-4]))
for f in fs[::step]:
    a = np.asarray(Image.open(f).convert('L'), dtype=int)
    a = a[:830]  # above the floor; hosts are hidden in these grabs
    print(f'{float(os.path.basename(f)[1:-4]):8.4f} film {float(os.path.basename(f)[1:-4])+off:8.3f} lit>40 {int((a>40).sum()):7d} >=95 {int((a>=95).sum()):6d} max {a.max()}')
