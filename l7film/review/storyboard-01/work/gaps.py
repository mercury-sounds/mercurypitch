import json,re
d=json.load(open('tools/board-cues.json'))
c=d['cues']
# silent spans: gaps between words >= 0.3 s inside lines; gaps between consecutive cues (line/sound/pause/sting)
spans=[]
items=[(k,v) for k,v in c.items() if v['type']!='mark']
voiced=[]  # (start,end) of speech words
for k,v in items:
    if v['type']=='line':
        ws=v['words']
        for i in range(len(ws)-1):
            g=ws[i+1][1]-ws[i][2]
            if g>=0.3: spans.append((ws[i][2],ws[i+1][1],f"in {k} after '{ws[i][0]}'"))
# between cues
prev=None
for k,v in items:
    if prev:
        pe = prev[1]['words'][-1][2] if prev[1]['type']=='line' else prev[1]['end']
        ns = v['words'][0][1] if v['type']=='line' else v['start']
        if ns-pe>=0.3: spans.append((pe,ns,f"between {prev[0]} and {k}"))
    prev=(k,v)
# board events: every time in the Shots rows
txt=open('STORYBOARD.md').read()
shots=txt.split('## Shots')[1].split("## The hosts' performances")[0]
ev=[]
for m in re.finditer(r'(\d{1,3}\.\d{2,3})(?:\s*(?:to|-)\s*(\d{1,3}\.\d{2,3}))?', shots):
    a=float(m.group(1)); b=float(m.group(2)) if m.group(2) else None
    ev.append((a,b))
# pauses and sounds are covered by their own movers
cover=[(v['start'],v['end'],k) for k,v in items if v['type'] in('pause','sound','sting')]
def events_in(t0,t1):
    out=[]
    for a,b in ev:
        if b is None:
            # a point event: lasts ~0.2-0.3 s
            if a<t1 and a+0.3>t0: out.append((a,))
        else:
            if b-a<=12 and a<t1 and b>t0: out.append((a,b))
    return sorted(set(out))
spans.sort()
for t0,t1,why in spans:
    e=events_in(t0,t1)
    cov=[k for a,b,k in cover if a<t1 and b>t0]
    # uncovered length: crude
    print(f"{t0:8.2f}-{t1:8.2f} {t1-t0:4.2f}s {why:38s} events={e[:6]} {cov}")
