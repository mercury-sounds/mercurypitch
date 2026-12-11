# usage: crop.py video t0 dur x y w h [gray|rgb] -> npy array (frames, h, w[,3]) and times
import sys, subprocess, numpy as np, json
def frames(video, t0, dur, x, y, w, h, mode='gray', fps=None):
    pix = 'gray' if mode == 'gray' else 'rgb24'
    ch = 1 if mode == 'gray' else 3
    vf = f'crop={w}:{h}:{x}:{y}'
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(t0), '-i', video, '-t', str(dur), '-vf', vf, '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', pix, '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    n = len(raw) // (w * h * ch)
    a = np.frombuffer(raw[: n * w * h * ch], np.uint8)
    a = a.reshape((n, h, w) if ch == 1 else (n, h, w, 3))
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', video], capture_output=True, text=True).stdout.strip()
    num, den = r.split('/'); f = float(num) / float(den)
    # frame times: first frame at >= t0 aligned to grid
    import math
    start = math.ceil(t0 * f - 1e-6) / f
    ts = np.array([start + i / f for i in range(n)])
    return ts, a
