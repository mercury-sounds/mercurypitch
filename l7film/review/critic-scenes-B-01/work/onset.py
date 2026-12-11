"""When does each region start to change, against the time the board keys it to?

python3 -I onset.py <clip.mp4> <clip_start_film_time> <events.json>
events.json: [[name, expected_film_time, x, y, w, h], ...] in full-size pixels.
For each event: the region's mean absolute change against the frame 0.6 s before the expected time, frame by
frame from 0.6 s before to 1.0 s after; the onset is the first frame at 10 % of the window's largest change,
the landing the first at 90 %.
"""
import json, subprocess, sys
import numpy as np

clip, start, evf = sys.argv[1], float(sys.argv[2]), sys.argv[3]
events = json.load(open(evf))
W, H = 960, 540
fps = eval(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate',
                           '-of', 'csv=p=0', clip], capture_output=True, text=True).stdout.strip())
proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', clip, '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt',
                         'gray', '-'], stdout=subprocess.PIPE)
frames = []
while True:
    b = proc.stdout.read(W * H)
    if len(b) < W * H:
        break
    frames.append(np.frombuffer(b, np.uint8).reshape(H, W))
n = len(frames)
for name, te, x, y, w, h in events:
    x0, y0, x1, y1 = x // 2, y // 2, (x + w) // 2, (y + h) // 2
    i_ref = int(round((te - 0.6 - start) * fps))
    i_end = int(round((te + 1.0 - start) * fps))
    if i_ref < 0 or i_end >= n:
        print(f'{name:28s} outside the clip')
        continue
    ref = frames[i_ref][y0:y1, x0:x1].astype(float)
    ds = [np.abs(frames[i][y0:y1, x0:x1].astype(float) - ref).mean() for i in range(i_ref, i_end + 1)]
    mx = max(ds)
    on = next(k for k, d in enumerate(ds) if d >= 0.1 * mx)
    land = next(k for k, d in enumerate(ds) if d >= 0.9 * mx)
    t_on = start + (i_ref + on) / fps
    t_land = start + (i_ref + land) / fps
    print(f'{name:28s} expected {te:8.3f}  onset {t_on:8.3f} ({t_on - te:+.3f})  90% {t_land:8.3f} ({t_land - te:+.3f})  peak change {mx:5.1f}')
