# Second calibration: Lesson 2's voiced film (the brief's own reference pace), same method.
import json, re
S='/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad'
SERIES='/home/user/mercurypitch/.claude/worktrees/fix/docs/plans/find-your-pitch'
P6=S+'/l6film'
def ts(x):
    h,m,r=x.split(':'); s,ms=r.split(','); return int(h)*3600+int(m)*60+int(s)+int(ms)/1000
def load(srt,script,names):
    caps=[]
    for b in open(srt).read().strip().split('\n\n'):
        ls=b.split('\n'); a,z=[ts(x.strip()) for x in ls[1].split('-->')]
        caps.append((a,z,' '.join(ls[2:])))
    ev=[]
    for l in open(script):
        m=re.match(r"- `(\d+):(\d+\.\d)` (.*)",l)
        if not m: continue
        t=int(m.group(1))*60+float(m.group(2)); rest=m.group(3)
        mm=re.match(r"\*\*([A-Z ]+):\*\* (.*)",rest)
        if mm: ev.append((t,names[mm.group(1)],mm.group(2)))
        else: ev.append((t,None,rest))
    lines=[]
    for i,(t,who,text) in enumerate(ev):
        if who is None: continue
        t1=ev[i+1][0] if i+1<len(ev) else 1e9
        cs=[c for c in caps if c[0]>=t-0.06 and c[0]<t1-0.06 and not c[2].startswith('[')]
        if not cs: print('no caps',t,text[:40]); continue
        lines.append((who,len(text.split()),max(c[1] for c in cs)-min(c[0] for c in cs),len(text)))
    return lines
L2=load(SERIES+'/lessons/02-twelve-notes/captions/lesson-02.en.srt',SERIES+'/lessons/02-twelve-notes/SCRIPT.md',{'BLUE MERC':'MERC','ORANGE MERC':'TAVI','MERC':'MERC','TAVI':'TAVI'})
L4=load(SERIES+'/lessons/04-major-scale/captions/lesson-04.en.srt',S+'/l4film/SCRIPT.md',{'MERC':'MERC','TAVI':'TAVI'})
s=json.load(open(P6+'/script.json')); c=json.load(open(P6+'/cues.json'))
wd={'MERC':0,'TAVI':0}; sp=0
for e in s['events']:
    if e['type']=='line':
        wd['MERC' if e['who']=='blue' else 'TAVI']+=len(e['text'].split()); sp+=c['cues'][e['id']]['dur']
nons=c['total']-sp
def mmss(t): return f"{int(t//60)}:{t%60:04.1f}"
for name,L in (('L2 voiced',L2),('L4 voiced',L4)):
    tot=0
    for who in ('MERC','TAVI'):
        X=[x for x in L if x[0]==who]; w=sum(x[1] for x in X); d=sum(x[2] for x in X)
        print(f"{name} {who}: {len(X)} lines {w} words {d:.1f} s {w/d*60:.1f} wpm; mean words/line {w/len(X):.1f}")
        tot+=wd[who]/(w/d)
    print(f"  -> L6 at this pace: speech {tot:.1f} s, total {nons+tot:.1f} = {mmss(nons+tot)}")
