# luma.py clip t0 dur [boxes...]: per-frame mean luma of the frame and of boxes x,y,w,h (full-res gray)
import subprocess, sys, struct
clip, t0, dur = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
boxes = [tuple(int(v) for v in b.split(',')) for b in sys.argv[4:]]
W, H = 1920, 1080
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(t0), '-i', clip, '-t', str(dur), '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
fps = 60.0
i = 0
prev = None
while True:
    buf = p.stdout.read(W * H)
    if len(buf) < W * H: break
    # mean over subsample
    m = sum(buf[::97]) / len(buf[::97])
    out = [f'{t0 + i / fps:7.3f}', f'mean {m:6.1f}']
    for (x, y, w, h) in boxes:
        s = 0; n = 0
        for r in range(y, y + h, 2):
            row = buf[r * W + x: r * W + x + w: 2]
            s += sum(row); n += len(row)
        out.append(f'box {s / n:6.1f}')
    if prev is not None:
        d = sum(abs(a - b) for a, b in zip(buf[::211], prev[::211])) / len(buf[::211])
        out.append(f'd {d:5.2f}')
    prev = buf
    print(' '.join(out)); i += 1
