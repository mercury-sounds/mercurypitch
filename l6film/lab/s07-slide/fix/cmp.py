"""Pixel difference of two PNGs: python3 -I cmp.py a.png b.png"""
import sys
import numpy as np
from PIL import Image
a, b = (np.asarray(Image.open(f).convert('RGB')).astype(int) for f in sys.argv[1:3])
d = np.abs(a - b).max(axis=2)
print(f'{sys.argv[2].split("/")[-1]} vs {sys.argv[1].split("/")[-1]}: {int((d > 0).sum())} px differ, {int((d >= 16).sum())} by 16 or more, max {int(d.max())}')
