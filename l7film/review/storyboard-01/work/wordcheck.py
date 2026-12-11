import json,re,sys
d=json.load(open('tools/board-cues.json'))
c=d['cues']
allw=[]
for k,v in c.items():
    for w in v.get('words',[]):
        allw.append((w[1],w[2],w[0],k))
txt=open('STORYBOARD.md').read().split('\n')
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower().replace('“','').replace('”','').replace('’',"'"))
bad=0;n=0
for i,line in enumerate(txt,1):
    if not line.startswith('|'): continue
    for m in re.finditer(r'[Oo]n "([^"]+)" (?:before "[^"]+" )?\((\d+\.\d+)\)', line):
        n+=1
        word,t=m.group(1),float(m.group(2))
        # nearest word by start
        near=min(allw,key=lambda w:abs(w[0]-t))
        ok = abs(near[0]-t)<=0.03 and (norm(word) in norm(near[2]) or norm(near[2]) in norm(word))
        if not ok:
            bad+=1
            # find by text within 3s
            cands=[w for w in allw if norm(word)==norm(w[2]) and abs(w[0]-t)<4]
            print(f"L{i}: \"{word}\" ({t}) nearest={near[2]}@{near[0]} in {near[3]}; same-text nearby: {[(w[2],w[0],w[3]) for w in cands]}")
print('checked',n,'bad',bad)
