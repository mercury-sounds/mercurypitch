#!/usr/bin/env python3
"""grab.py: exact frames from a clip as numpy arrays (via ffmpeg rawvideo)."""
import subprocess, numpy as np, json, sys
def fps_of(clip):
    r = subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=r_frame_rate','-of','csv=p=0',clip],capture_output=True,text=True).stdout.strip()
    a,b = r.split('/'); return float(a)/float(b)
def frames(clip, n0, n1, step=1, w=1920, h=1080):
    """return dict n -> HxWx3 uint8 for frames n0..n1 inclusive"""
    sel = f"select='between(n\\,{n0}\\,{n1})*not(mod(n-{n0}\\,{step}))'"
    cmd = ['ffmpeg','-v','error','-i',clip,'-vf',sel,'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-']
    raw = subprocess.run(cmd,capture_output=True).stdout
    k = len(raw)//(w*h*3)
    arr = np.frombuffer(raw[:k*w*h*3],dtype=np.uint8).reshape(k,h,w,3)
    return {n0+i*step: arr[i] for i in range(k)}
def at(clip, t):
    f = fps_of(clip); n = round(t*f); return frames(clip,n,n)[n]
def luma(a): return 0.2126*a[...,0].astype(float)+0.7152*a[...,1]+0.0722*a[...,2]
