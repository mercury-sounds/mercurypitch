import json, sys
s=json.load(open(sys.argv[1])); off=float(sys.argv[2]); thr=float(sys.argv[3]) if len(sys.argv)>3 else 0.002
for k,ser in s.items():
    runs=[]; cur=None
    for t,share,mx in ser:
        on = share>thr
        if on and cur is None: cur=[t,t,share]
        elif on: cur[1]=t; cur[2]=max(cur[2],share)
        elif cur is not None:
            runs.append(cur); cur=None
    if cur: runs.append(cur)
    # merge runs separated by <=2 frames
    m=[]
    for r in runs:
        if m and r[0]-m[-1][1]<=0.07: m[-1][1]=r[1]; m[-1][2]=max(m[-1][2],r[2])
        else: m.append(r)
    print(k+':', '  '.join(f'{a+off:.2f}-{b+off+0.033:.2f}({c*100:.1f}%)' for a,b,c in m if c>thr*2))
