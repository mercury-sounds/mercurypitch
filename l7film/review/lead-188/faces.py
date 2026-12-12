# For each time given, decode that frame, find each host by colour in the
# lower half (Merc: blue-cyan, Tavi: orange-red), and write a 2x-enlarged
# crop of both faces side by side as a PPM.
import subprocess, sys, numpy as np, os
film, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
def frame(f):
    raw = subprocess.run(['ffmpeg','-v','error','-ss',str(f/60),'-i',film,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(1080,1920,3).astype(int)
def centroid(mask):
    ys, xs = np.nonzero(mask)
    if len(xs) < 200: return None
    return int(np.median(xs)), int(np.median(ys))
def crop(img, c, w=200, h=180):
    x, y = c; y0 = max(0, y-h//2-20); x0 = min(max(0, x-w//2), 1920-w)
    return img[y0:y0+h, x0:x0+w]
for i, t in enumerate(sys.argv[3:], 1):
    f = round(float(t)*60); img = frame(f)
    low = np.zeros(img.shape[:2], bool); low[480:,:] = True
    r,g,b = img[...,0], img[...,1], img[...,2]
    merc = centroid(low & (b > 170) & (r < 140) & (b - r > 60))
    tavi = centroid(low & (r > 200) & (b < 120) & (r - b > 100))
    tiles = []
    for c in (merc, tavi):
        tiles.append(np.zeros((180,200,3),int) if c is None else crop(img, c))
    both = np.concatenate([tiles[0], np.full((180,6,3),255), tiles[1]], axis=1)
    both = both.repeat(2, axis=0).repeat(2, axis=1).astype(np.uint8)
    name = f'{out}/{i:02d}-t{t}-f{f}.ppm'
    with open(name,'wb') as fh:
        fh.write(f'P6 {both.shape[1]} {both.shape[0]} 255\n'.encode()); fh.write(both.tobytes())
    print(name, 'merc', merc, 'tavi', tavi)
