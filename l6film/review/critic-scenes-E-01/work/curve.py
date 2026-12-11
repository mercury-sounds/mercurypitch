import subprocess, sys
L='/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/'
SC={'s12':(L+'s12-recap/clip-60.mp4',442.66),'s13':(L+'s13-next/clip-60.mp4',515.13),'s14':(L+'s14-end/clip-60.mp4',524.44)}
for line in sys.stdin.read().strip().splitlines():
    sc,box,exp,name=line.split('|'); clip,t0=SC[sc]; x,y,w,h=map(int,box.split(',')); exp=float(exp)
    ss=exp-t0-0.15
    raw=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-i',clip,'-t','0.7','-vf',f'crop={w}:{h}:{x}:{y},format=gray','-f','rawvideo','-'],capture_output=True).stdout
    n=w*h; v=[sum(raw[i*n:(i+1)*n])/n for i in range(len(raw)//n)]
    lo,hi=min(v),max(v); p=[(a-lo)/(hi-lo) for a in v]
    # keep only the moving part
    s=[round(a,2) for a in p if 0.02<a<0.98]
    d=[round(s[i+1]-s[i],2) for i in range(len(s)-1)]
    print(name, 'frames in rise:',len(s),'steps:',d)
