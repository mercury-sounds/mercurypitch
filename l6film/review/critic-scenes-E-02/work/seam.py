import subprocess, sys, numpy as np
P='/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/'
def grab(clip, t0, n):
    out=subprocess.run(['ffmpeg','-v','error','-ss',f'{t0:.4f}','-i',P+clip,'-frames:v',str(n),'-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    return np.frombuffer(out,np.uint8).reshape(-1,1080,1920)
def blobs(f, x0,x1,y0,y1,thr=200):
    m=f[y0:y1,x0:x1]>thr
    pts=set(zip(*np.nonzero(m)))
    res=[]
    while pts:
        st=[pts.pop()]; comp=[]
        while st:
            y,x=st.pop(); comp.append((y,x))
            for dy in (-1,0,1):
                for dx in (-1,0,1):
                    q=(y+dy,x+dx)
                    if q in pts: pts.remove(q); st.append(q)
        if len(comp)>=20:
            ys=np.array([c[0] for c in comp]); xs=np.array([c[1] for c in comp])
            res.append((round(xs.mean()+x0,1),round(ys.mean()+y0,1),len(comp)))
    return sorted(res)
which=sys.argv[1]
if which=='1213':
    seq=[('s12-recap/clip-60.mp4',72.40,5),('s13-next/clip-60.mp4',0.0,5)]; reg=(250,1180,300,900)
else:
    seq=[('s13-next/clip-60.mp4',10.13,6),('s14-end/clip-60.mp4',0.0,5)]; reg=(250,1800,30,800)
for clip,t0,n in seq:
    fr=grab(clip,t0,n)
    for i,f in enumerate(fr):
        print(clip.split('/')[0], f'{t0+i/60:.3f}', blobs(f,*reg))
