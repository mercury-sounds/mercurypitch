import subprocess, sys
L='/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/'
SC={'s12':(L+'s12-recap/clip-60.mp4',442.66),'s13':(L+'s13-next/clip-60.mp4',515.13),'s14':(L+'s14-end/clip-60.mp4',524.44)}
items=[l.split('|') for l in sys.stdin.read().strip().splitlines()]
for sc,box,exp,name in items:
    clip,t0=SC[sc.strip()]; x,y,w,h=map(int,box.split(',')); exp=float(exp)
    ss=max(0,exp-t0-0.7)
    cmd=['ffmpeg','-v','error','-ss',str(ss),'-i',clip,'-t','1.6','-vf',f'crop={w}:{h}:{x}:{y},format=gray','-f','rawvideo','-']
    raw=subprocess.run(cmd,capture_output=True).stdout; n=w*h
    # exact frame times: ffmpeg -ss seeks to nearest frame at or before; use 60fps grid
    f0=round(ss*60)
    vals=[sum(raw[i*n:(i+1)*n])/n for i in range(len(raw)//n)]
    lo,hi=min(vals[:10]),max(vals)
    def cross(p):
        thr=lo+(hi-lo)*p
        for i,v in enumerate(vals):
            if v>=thr: return t0+(f0+i)/60
    a,b=cross(0.1),cross(0.9)
    print(f'{name.strip():34s} expect {exp:7.2f}  10% {a:7.2f}  90% {b:7.2f}  (start-exp {a-exp:+.2f}) rise {hi-lo:.1f}')
