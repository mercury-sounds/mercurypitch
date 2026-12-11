import subprocess, sys, numpy as np
P='/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/'
def lum(rgb):
    c=np.asarray(rgb,float)/255; c=np.where(c<=0.03928,c/12.92,((c+0.055)/1.055)**2.4); return 0.2126*c[...,0]+0.7152*c[...,1]+0.0722*c[...,2]
for spec in sys.argv[1:]:
    name,clip,t,x,y,w,h=spec.split(':'); 
    out=subprocess.run(['ffmpeg','-v','error','-ss',t,'-i',P+clip,'-frames:v','1','-vf',f'crop={w}:{h}:{x}:{y}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(out,np.uint8).reshape(int(h),int(w),3).astype(float)
    L=lum(a); flat=L.ravel(); order=np.argsort(flat)
    fg=a.reshape(-1,3)[order[-max(5,len(order)//200):]].mean(0)   # top 0.5 % pixels: the glyph cores
    bg=np.median(a.reshape(-1,3),0)
    lf,lb=lum(fg),lum(bg); r=(max(lf,lb)+0.05)/(min(lf,lb)+0.05)
    print(f'{name:22s} fg {fg.round()} bg {bg.round()} contrast {r:.1f}:1')
