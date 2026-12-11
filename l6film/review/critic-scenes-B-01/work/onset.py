import sys, subprocess, numpy as np
def series(clip,t0,t1,box):
    x0,y0,x1,y1=box; w,h=x1-x0,y1-y0; fps=60.0
    n0=round(t0*fps); n1=round(t1*fps)
    cmd=['ffmpeg','-hide_banner','-loglevel','error','-i',clip,'-vf',f"select='between(n\\,{n0}\\,{n1})',crop={w}:{h}:{x0}:{y0}",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','gray','-']
    raw=subprocess.run(cmd,capture_output=True).stdout
    n=len(raw)//(w*h); fr=np.frombuffer(raw[:n*w*h],dtype=np.uint8).reshape(n,h,w).astype(float)
    return n0,fr
def onset(clip,name,exp,box,pre=0.6,post=0.9,out=False):
    n0,fr=series(clip,max(0,exp-pre),exp+post,box)
    base=fr[0] if not out else fr[-1]
    v=np.array([np.clip(f-base,0,None).sum() for f in fr])
    hi=np.median(v[-6:]) if not out else np.median(v[:6])
    if hi<=0: print(f'{name:34s} no change'); return
    r=v/hi
    ts=(n0+np.arange(len(r)))/60.0
    def cross(level):
        idx=np.where(r>=level)[0] if not out else np.where(r<=level)[0]
        return ts[idx[0]] if len(idx) else float('nan')
    if not out: t05,t50,t95=cross(0.05),cross(0.5),cross(0.95)
    else: t05,t50,t95=cross(0.95),cross(0.5),cross(0.05)
    # linearity: fraction at the time midpoint between t05 and t95
    mid=(t05+t95)/2; im=int(round(mid*60))-n0; fm=r[im] if 0<=im<len(r) else float('nan')
    print(f'{name:34s} expected {exp:6.2f}  starts {t05:6.3f} ({t05-exp:+.3f})  half {t50:6.3f}  full {t95:6.3f}  ramp {t95-t05:.3f}s  level at ramp midpoint {fm:.2f}')
    return t05,t95
