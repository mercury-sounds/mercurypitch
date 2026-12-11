# Calibrate the final voices' pace from Lesson 4's voiced film (captions + voiced SCRIPT.md),
# then predict Lesson 6's voiced length line by line.
import json, re, wave, os
S='/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad'
SERIES='/home/user/mercurypitch/.claude/worktrees/fix/docs/plans/find-your-pitch'
P6=S+'/l6film'
def ts(x):
    h,m,r=x.split(':'); s,ms=r.split(','); return int(h)*3600+int(m)*60+int(s)+int(ms)/1000
caps=[]
blk=open(SERIES+'/lessons/04-major-scale/captions/lesson-04.en.srt').read().strip().split('\n\n')
for b in blk:
    ls=b.split('\n')
    a,z=[ts(x.strip()) for x in ls[1].split('-->')]
    caps.append((a,z,' '.join(ls[2:])))
ev=[]
for l in open(S+'/l4film/SCRIPT.md'):
    m=re.match(r"- `(\d+):(\d+\.\d)` (.*)",l)
    if not m: continue
    t=int(m.group(1))*60+float(m.group(2)); rest=m.group(3)
    mm=re.match(r"\*\*(MERC|TAVI):\*\* (.*)",rest)
    if mm: ev.append((t,mm.group(1),mm.group(2)))
    else: ev.append((t,None,rest))
print('L4 events',len(ev),'captions',len(caps), 'L4 end of last caption', caps[-1][1])
lines=[]
for i,(t,who,text) in enumerate(ev):
    if who is None: continue
    t1=ev[i+1][0] if i+1<len(ev) else 1e9
    cs=[c for c in caps if c[0]>=t-0.06 and c[0]<t1-0.06 and not c[2].startswith('[')]
    if not cs: print('no caps for',t,text[:40]); continue
    a=min(c[0] for c in cs); z=max(c[1] for c in cs)
    lines.append((who,len(text.split()),z-a,text,len(text)))
for who in ('MERC','TAVI'):
    L=[x for x in lines if x[0]==who]
    w=sum(x[1] for x in L); d=sum(x[2] for x in L)
    print(f"L4 voiced {who}: {len(L)} lines {w} words {d:.1f} s {w/d*60:.1f} wpm")
W=sum(x[1] for x in lines); D=sum(x[2] for x in lines)
print(f"L4 voiced all: {len(lines)} lines {W} words {D:.1f} s {W/D*60:.1f} wpm")
# least squares dur = a + b*words and dur = a + b*chars per host
def fit(xs,ys):
    n=len(xs); mx=sum(xs)/n; my=sum(ys)/n
    b=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs); a=my-b*mx
    res=[y-(a+b*x) for x,y in zip(xs,ys)]
    sd=(sum(r*r for r in res)/(n-2))**.5
    return a,b,sd
models={}
for who in ('MERC','TAVI'):
    L=[x for x in lines if x[0]==who]
    models[who]={'w':fit([x[1] for x in L],[x[2] for x in L]),'c':fit([x[4] for x in L],[x[2] for x in L])}
    print(who,'dur = %.2f + %.3f*words (sd %.2f)'%models[who]['w'],'| dur = %.2f + %.4f*chars (sd %.2f)'%models[who]['c'])
# Lesson 6
s=json.load(open(P6+'/script.json')); c=json.load(open(P6+'/cues.json'))
tot=c['total']
sp={'MERC':0,'TAVI':0}; wd={'MERC':0,'TAVI':0}; n={'MERC':0,'TAVI':0}
predw={'MERC':0,'TAVI':0}; predc={'MERC':0,'TAVI':0}; var=0
perline=[]
for e in s['events']:
    if e['type']!='line': continue
    who='MERC' if e['who']=='blue' else 'TAVI'
    d=c['cues'][e['id']]['dur']; w=len(e['text'].split())
    sp[who]+=d; wd[who]+=w; n[who]+=1
    a,b,sd=models[who]['w']; pw=a+b*w
    a2,b2,sd2=models[who]['c']; pc=a2+b2*len(e['text'])
    predw[who]+=pw; predc[who]+=pc; var+=sd2*sd2
    perline.append((e['id'],who,w,d,pw,pc))
speech=sum(sp.values()); nons=tot-speech
print(f"L6 scratch: total {tot:.1f}; speech {speech:.1f}; non-speech {nons:.1f}; words {wd}; lines {n}")
for who in sp: print(f"  L6 scratch {who}: {wd[who]} words {sp[who]:.1f} s {wd[who]/sp[who]*60:.1f} wpm")
# estimate A: flat L4 voiced wpm per host
est={}
for who in ('MERC','TAVI'):
    L=[x for x in lines if x[0]==who]; r=sum(x[1] for x in L)/sum(x[2] for x in L)
    est[who]=wd[who]/r
A=nons+sum(est.values())
B=nons+sum(predw.values()); C=nons+sum(predc.values())
def mmss(t): return f"{int(t//60)}:{t%60:04.1f}"
print(f"Estimate A (flat L4 voiced wpm per host): speech {sum(est.values()):.1f} -> total {A:.1f} = {mmss(A)}")
print(f"Estimate B (per-line, words model):       speech {sum(predw.values()):.1f} -> total {B:.1f} = {mmss(B)}")
print(f"Estimate C (per-line, chars model):       speech {sum(predc.values()):.1f} -> total {C:.1f} = {mmss(C)}  (line-noise sd about {var**.5:.1f} s)")
json.dump(perline,open(P6+'/review/script-02/measure/perline-pred.json','w'))
# L4 scratch vs voiced: its script.json has Kokoro speeds; is there a scratch clock to compare? no.
