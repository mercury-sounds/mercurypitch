import json,re
P='/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/'
cues=json.load(open(P+'tools/board-cues.json'))['cues']
words=[]
for k,v in cues.items():
    if v['type']=='line':
        for w in v['words']:
            words.append((round(w[1],3),w[0],k))
starts={k:(v['start'],v['end']) for k,v in cues.items()}
txt=open(P+'STORYBOARD.md').read()
rows=[l for l in txt.split('\n') if re.match(r'\| \d+[a-z]?\s+\|',l)]
norm=lambda s:re.sub(r'[^a-z0-9#]','',s.lower().replace('♯','#'))
bad=0;n=0
for l in rows:
    rid=l.split('|')[1].strip()
    for m in re.finditer(r'[Oo]n "([^"]+?)"(?: before "[^"]+?")? \((\d+\.\d+)\)',l):
        tok,t=m.group(1),float(m.group(2)); n+=1
        first=norm(tok.split()[0])
        cands=[w for w in words if abs(w[0]-t)<=0.011]
        ok=any(norm(c[1]).startswith(first) or first.startswith(norm(c[1])) for c in cands)
        if not ok:
            near=sorted(words,key=lambda w:abs(w[0]-t))[:2]
            bad+=1; print(rid,'|',tok,t,'-> nearest',[(w[1],w[0],w[2]) for w in near])
print('checked',n,'mismatch',bad)
# row spans vs cues
for l in rows:
    rid=l.split('|')[1].strip(); col=l.split('|')[2]
    m=re.match(r'\s*(\d+\.\d+)-(\d+\.\d+)',col)
    if not m: continue
    a,b=float(m.group(1)),float(m.group(2))
    names=re.findall(r'`([^`]+)`',col)
    for nm in names:
        if nm in starts:
            s,e=starts[nm]
            if not (a-0.2<=s<=b+0.2): print('span?',rid,col.strip(),nm,s,e)
