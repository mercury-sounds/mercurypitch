# fade.py CLIP FPS T0 T1 X0 Y0 X1 Y1 : per frame, the 99.5th percentile luma in a box (a title's ink level)
import sys, subprocess
import numpy as np
clip, fps, t0, t1 = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
x0, y0, x1, y1 = map(int, sys.argv[5:9])
p = subprocess.Popen(['ffmpeg','-v','error','-ss',str(t0),'-i',clip,'-t',str(t1-t0),'-f','rawvideo','-pix_fmt','gray','-'], stdout=subprocess.PIPE)
n = 0
while True:
    b = p.stdout.read(1920*1080)
    if len(b) < 1920*1080: break
    a = np.frombuffer(b, np.uint8).reshape(1080,1920)[y0:y1, x0:x1]
    print(f'{t0+n/fps:7.3f} {np.percentile(a,99.5):6.1f}'); n += 1
