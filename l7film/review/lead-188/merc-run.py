# Decode a run of frames and report, for Merc's face, a crude eye-openness
# reading: the count of dark (eye) pixels in each eye's box. Writes a strip.
import subprocess, sys, numpy as np
film, f0, f1, cx, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
n = f1 - f0 + 1
raw = subprocess.run(['ffmpeg','-v','error','-ss',str(f0/60),'-i',film,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],
                     capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1,1080,1920,3)
tiles = []
for i, img in enumerate(fr):
    c = img[690:800, cx-70:cx+70].astype(int)
    dark = (c.sum(axis=2) < 120)
    left, right = dark[:, :70].sum(), dark[:, 70:].sum()
    print(f'f{f0+i} t={(f0+i)/60:.3f}: dark px left {left:4d} right {right:4d}')
    tiles.append(c)
strip = np.concatenate([np.concatenate(tiles[k:k+10] + [np.zeros_like(tiles[0])]*(10-len(tiles[k:k+10])), axis=1) for k in range(0, len(tiles), 10)], axis=0).astype(np.uint8)
with open(out,'wb') as fh:
    fh.write(f'P6 {strip.shape[1]} {strip.shape[0]} 255\n'.encode()); fh.write(strip.tobytes())
