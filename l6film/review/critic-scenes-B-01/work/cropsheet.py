#!/usr/bin/env python3
# cropsheet.py CLIP T0 T1 X Y W H SCALE COLS OUT [STEP]: every STEP-th frame of CLIP between T0 and T1, cropped, tiled, stamped with its own time
import sys, subprocess, io, numpy as np
from PIL import Image, ImageDraw
clip,t0,t1,x,y,w,h,scale,cols,out=sys.argv[1:11]
step=int(sys.argv[11]) if len(sys.argv)>11 else 1
t0=float(t0);t1=float(t1);x,y,w,h=map(int,(x,y,w,h));scale=float(scale);cols=int(cols)
fps=60.0
n0=round(t0*fps); n1=round(t1*fps)
sw,sh=int(w*scale),int(h*scale)
cmd=['ffmpeg','-hide_banner','-loglevel','error','-i',clip,'-vf',f"select='between(n\\,{n0}\\,{n1})*not(mod(n-{n0}\\,{step}))',crop={w}:{h}:{x}:{y},scale={sw}:{sh}:flags=lanczos",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-']
raw=subprocess.run(cmd,capture_output=True).stdout
n=len(raw)//(sw*sh*3)
fr=np.frombuffer(raw[:n*sw*sh*3],dtype=np.uint8).reshape(n,sh,sw,3)
rows=(n+cols-1)//cols
sheet=Image.new('RGB',(cols*sw,rows*sh),(0,0,0))
d=ImageDraw.Draw(sheet)
for i in range(n):
    im=Image.fromarray(fr[i]); cx=(i%cols)*sw; cy=(i//cols)*sh
    sheet.paste(im,(cx,cy)); t=(n0+i*step)/fps
    d.rectangle([cx,cy,cx+62,cy+13],fill=(0,0,0)); d.text((cx+2,cy+1),f"{t:.3f}",fill=(255,255,0))
sheet.save(out,quality=88)
print(out,n,'frames',sheet.size)
