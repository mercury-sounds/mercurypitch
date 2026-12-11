import json,re
d=json.load(open('tools/board-cues.json'))
c=d['cues']
items=[(k,v) for k,v in c.items() if v['type']!='mark']
spans=[]
for k,v in items:
    if v['type']=='line':
        ws=v['words']
        for i in range(len(ws)-1):
            g=ws[i+1][1]-ws[i][2]
            if g>=0.3: spans.append((ws[i][2],ws[i+1][1],f"in {k} after '{ws[i][0]}'"))
prev=None
for k,v in items:
    if prev:
        pe = prev[1]['words'][-1][2] if prev[1]['type']=='line' else prev[1]['end']
        ns = v['words'][0][1] if v['type']=='line' else v['start']
        if ns-pe>=0.3 and prev[1]['type'] not in ('pause',) : spans.append((pe,ns,f"between {prev[0]} and {k}"))
    prev=(k,v)
txt=open('STORYBOARD.md').read()
shots=txt.split('## Shots')[1].split("## The hosts' performances")[0]
ev=[]
for line in shots.split('\n'):
    if not line.startswith('| ') or line.startswith('| #') or line.startswith('| ---'): continue
    cols=[x.strip() for x in line.split('|')]
    body=' '.join(cols[3:5])
    for m in re.finditer(r'(\d{1,3}\.\d{2,3})(?:\s*(?:to|-)\s*(\d{1,3}\.\d{2,3}))?', body):
        a=float(m.group(1)); b=float(m.group(2)) if m.group(2) else None
        ev.append((a,b,cols[1]))
cover=[(v['start'],v['end'],k) for k,v in items if v['type'] in('pause','sound','sting')]
def events_in(t0,t1):
    out=[]
    for a,b,r in ev:
        if b is None:
            if a<t1 and a+0.3>t0: out.append((a,))
        else:
            if b-a<=9 and a<t1 and b>t0: out.append((a,b))
    return sorted(set(out))
spans.sort()
print("silent gaps >= 0.3 s with NO board event overlapping (hosts' mouths shut):")
for t0,t1,why in spans:
    e=events_in(t0,t1)
    cov=[k for a,b,k in cover if a<t1 and b>t0]
    if not e and not cov:
        print(f"{t0:8.2f}-{t1:8.2f} {t1-t0:4.2f}s {why}")
