import sys, numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('L'), dtype=float)
b = np.asarray(Image.open(sys.argv[2]).convert('L'), dtype=float)
def shift(x0,y0,x1,y1):
    A = a[y0:y1, x0:x1]; B = b[y0:y1, x0:x1]
    A = A - A.mean(); B = B - B.mean()
    win = np.outer(np.hanning(A.shape[0]), np.hanning(A.shape[1]))
    F = np.fft.fft2(A*win) * np.conj(np.fft.fft2(B*win))
    r = np.fft.ifft2(F / (np.abs(F)+1e-9)).real
    iy, ix = np.unravel_index(np.argmax(r), r.shape)
    if iy > A.shape[0]//2: iy -= A.shape[0]
    if ix > A.shape[1]//2: ix -= A.shape[1]
    return -ix, -iy, r.max(), np.abs(A).mean()
for box in [(1500,300,1740,680),(1500,0,1900,220),(0,0,500,90),(300,860,1700,1080),(560,860,1500,1000),(1450,700,1740,840)]:
    print(box, shift(*box))
