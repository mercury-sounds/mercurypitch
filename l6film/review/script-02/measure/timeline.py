import json, wave, sys, os, re
P6='/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film'
s=json.load(open(P6+'/script.json'))
c=json.load(open(P6+'/cues.json'))
cues=c['cues']
def wavdur(p):
    w=wave.open(p); d=w.getnframes()/w.getframerate(); w.close(); return d
def mmss(t):
    return f"{int(t//60)}:{t%60:04.1f}"
rows=[]
t=0.0
maxdiff=0
types={}
for e in s['events']:
    types[e['type']]=types.get(e['type'],0)+1
print(types)
print('event keys', set(k for e in s['events'] for k in e))
# rebuild
prev_end=0.0
for e in s['events']:
    cid=e['id']; cu=cues.get(cid)
    gap=e.get('gap', s.get('gap'))
    if e['type']=='line':
        wp=P6+f"/assets/voice/{cid}.wav"
        wd=wavdur(wp) if os.path.exists(wp) else None
    else:
        wd=None
    rows.append((cid,e,cu,gap,wd))
out=[]
for cid,e,cu,gap,wd in rows:
    if cu is None:
        out.append(f"MISSING cue {cid}"); continue
    start=cu['start']; end=cu['end']; dur=cu['dur']
    realgap=start-prev_end
    extra=''
    if e['type']=='line':
        nw=len(e['text'].split())
        extra=f"{e['who']:6s} {nw:2d}w {nw/dur*60:5.0f}wpm wav={wd:.2f} | {e['text']}"
    elif e['type']=='sound':
        extra=f"SOUND {e.get('sound')} dur={e.get('dur')}"
    else:
        extra=e['type'].upper()+f" dur={e.get('dur')}"
    out.append(f"{mmss(start):>7}-{mmss(end):>7} gap {realgap:5.2f} (authored {gap}) dur {dur:6.2f} {cid:10s} {extra}")
    prev_end=end
out.append(f"TOTAL {c['total']} = {mmss(c['total'])}; last end {prev_end}")
open(P6+'/review/script-02/measure/timeline.txt','w').write('\n'.join(out)+'\n')
print('\n'.join(out))
