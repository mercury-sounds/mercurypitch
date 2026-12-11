import json, re
P6='/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film'
s=json.load(open(P6+'/script.json')); c=json.load(open(P6+'/cues.json')); cues=c['cues']; tot=c['total']
ev=s['events']
def mmss(t): return f"{int(t//60)}:{t%60:04.1f}"
out=[]
P=out.append
# sung sounds
snd=[(cues[e['id']]['start'],cues[e['id']]['end'],e['id']) for e in ev if e['type']=='sound']
P(f"sung sounds: {len(snd)} cues, total {sum(z-a for a,z,_ in snd):.1f} s ({sum(z-a for a,z,_ in snd)/tot*100:.1f} % of {tot:.1f})")
P("-- stretches with no sung sound > 30 s")
prev=0
for a,z,i in snd+[(tot,tot,'END')]:
    if a-prev>30: P(f"  {mmss(prev)} to {mmss(a)}  {a-prev:.1f} s (before {i})")
    prev=z
# words
for who in ('blue','orange'):
    L=[e for e in ev if e['type']=='line' and e['who']==who]
    w=sum(len(e['text'].split()) for e in L); d=sum(cues[e['id']]['dur'] for e in L)
    P(f"{who}: {len(L)} lines {w} words {d:.1f} s {w/d*60:.0f} wpm")
W=sum(len(e['text'].split()) for e in ev if e['type']=='line')
D=sum(cues[e['id']]['dur'] for e in ev if e['type']=='line')
P(f"all: {W} words, speech {D:.1f} s = {D/tot*100:.1f} % of film, {W/D*60:.0f} wpm; Merc share of words {sum(len(e['text'].split()) for e in ev if e['type']=='line' and e['who']=='blue')/W*100:.1f} %")
P("-- Tavi lines, gap since her previous line")
last=0
for e in ev:
    if e['type']=='line' and e['who']=='orange':
        cu=cues[e['id']]
        P(f"  {mmss(cu['start'])} {e['id']:5s} since last Tavi end {cu['start']-last:6.1f} s | {e['text']}")
        last=cu['end']
P(f"  after last Tavi line to end: {tot-last:.1f} s")
# Merc runs
run=[];best=[]
for e in ev:
    if e['type']!='line': continue
    if e['who']=='blue': run.append(e['id'])
    else:
        if len(run)>len(best): best=run
        run=[]
if len(run)>len(best): best=run
P(f"longest run of Merc lines: {len(best)} lines, {mmss(cues[best[0]]['start'])} to {mmss(cues[best[-1]]['end'])}")
P("-- pauses")
for e in ev:
    if e['type']=='pause': P(f"  {mmss(cues[e['id']]['start'])} {e['id']:9s} {e['dur']} s")
P("-- lines over 9 s")
for e in ev:
    if e['type']=='line' and cues[e['id']]['dur']>9: P(f"  {mmss(cues[e['id']]['start'])} {e['id']} {cues[e['id']]['dur']:.1f} s {len(e['text'].split())}w")
P("-- lines of 23 words or more")
for e in ev:
    if e['type']=='line' and len(e['text'].split())>=23: P(f"  {mmss(cues[e['id']]['start'])} {e['id']} {len(e['text'].split())}w | {e['text']}")
# section sums
marks=[(cues[e['id']]['start'],e['id']) for e in ev if e['type']=='mark']
P(str(marks))
bounds=[('cold open',0,cues['title']['start']),('title+promise+recall+words',cues['title']['start'],cues['act1']['start']),('ch1 shape',cues['act1']['start'],cues['act2']['start']),('ch2 far',cues['act2']['start'],cues['act3']['start']),('ch3 slide',cues['act3']['start'],cues['act4']['start']),('ch4 swap',cues['act4']['start'],cues['act5']['start']),('ch5 names',cues['act5']['start'],cues['sing']['start']),('sing+turn',cues['sing']['start'],cues['recap']['start']),('recap',cues['recap']['start'],cues['break']['start']),('practise',cues['break']['start'],cues['next']['start']),('next+end',cues['next']['start'],tot)]
P("-- per section: dur, words, speech, sound, pause")
for name,a,z in bounds:
    w=sp=so=pa=0
    for e in ev:
        cu=cues[e['id']]
        if not (a<=cu['start']<z): continue
        if e['type']=='line': w+=len(e['text'].split()); sp+=cu['dur']
        elif e['type']=='sound': so+=cu['dur']
        elif e['type']=='pause': pa+=cu['dur']
    P(f"  {name:28s} {mmss(a)}-{mmss(z)} {z-a:6.1f} s {w:4d} words speech {sp:5.1f} sound {so:5.1f} pause {pa:4.1f} other {z-a-sp-so-pa:4.1f}")
# sounds, pauses, stings sum
P(f"sounds+pauses+stings = {sum(cues[e['id']]['dur'] for e in ev if e['type'] in ('sound','pause','sting')):.1f}; authored gaps = {tot-D-sum(cues[e['id']]['dur'] for e in ev if e['type'] in ('sound','pause','sting')):.1f}")
# times the first-line tune is heard
tl=[e['id'] for e in ev if e['type']=='sound']
P('sound cues: '+' '.join(tl))
# word timing: b39's 'Uncomfortable?'
for lid,word in (('b39','Uncomfortable?'),('b39','listen'),('b40a','Effortful'),('b2','What'),('o2','So')):
    for w in cues[lid]['words']:
        if w[0].startswith(word): P(f"word {lid} '{w[0]}' at {mmss(w[1])} ({w[1]:.2f})")
P(f"b39 end {cues['b39']['end']:.2f}; rest {cues['rest']['start']:.2f}-{cues['rest']['end']:.2f}; b40 start {cues['b40']['start']:.2f}; sing-f {cues['sing-f']['start']:.2f}; turn-f {cues['turn-f']['start']:.2f}-{cues['turn-f']['end']:.2f}")
P(f"b40a {cues['b40a']['start']:.2f}-{cues['b40a']['end']:.2f}; feel {cues['feel']['start']:.2f}-{cues['feel']['end']:.2f}; b41 {cues['b41']['start']:.2f}-{cues['b41']['end']:.2f}; recap mark {cues['recap']['start']:.2f}")
P(f"b37 end {cues['b37']['end']:.2f}; sing-d {cues['sing-d']['start']:.2f}; hook o2 {cues['o2']['start']:.2f}-{cues['o2']['end']:.2f}; b3a {cues['b3a']['start']:.2f}-{cues['b3a']['end']:.2f}; title {cues['title']['start']:.2f}; b4 {cues['b4']['start']:.2f}-{cues['b4']['end']:.2f}")
P(f"fifth-2 end {cues['fifth-2']['end']:.2f}; auld start {cues['auld']['start']:.2f}; first fifth {cues['fifth']['end']:.2f}")
P(f"compare {cues['compare']['start']:.2f}-{cues['compare']['end']:.2f}; swapped {cues['swapped']['start']:.2f}-{cues['swapped']['end']:.2f}; swapped-q {cues['swapped-q']['start']:.2f}")
P(f"practise beat1 {cues['b48']['start']:.2f}-{cues['b50']['start']:.2f} = {cues['b50']['start']-cues['b48']['start']:.1f} s; beat2 {cues['b50']['start']:.2f}-{cues['card']['end']:.2f} = {cues['card']['end']-cues['b50']['start']:.1f} s")
P(f"s13 {cues['next']['start']:.2f} to end sting {cues['end']['start']:.2f}; end {tot}")
open(P6+'/review/script-02/measure/aggregates.txt','w').write('\n'.join(out)+'\n')
print('\n'.join(out))
