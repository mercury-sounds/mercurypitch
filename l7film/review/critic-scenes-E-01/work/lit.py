# lit.py <video> <x0> <x1> <y0> <y1> <thr> [t0_offset]: per frame, pixels in the box with luma > thr, and box mean luma
import sys, subprocess, numpy as np
v=sys.argv[1]; x0,x1,y0,y1,thr=map(int,sys.argv[2:7]); off=float(sys.argv[7]) if len(sys.argv)>7 else 0
p=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=r_frame_rate','-of','csv=p=0',v],capture_output=True,text=True).stdout.strip()
n,d=map(int,p.split('/')); fps=n/d
raw=subprocess.run(['ffmpeg','-v','error','-i',v,'-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,1080,1920)
for i,f in enumerate(fr):
    b=f[y0:y1,x0:x1].astype(int)
    print(f"{off+i/fps:.4f} {int((b>thr).sum())} {b.mean():.2f}")
