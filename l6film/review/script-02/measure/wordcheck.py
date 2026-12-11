import json, re
P6='/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film'
s=json.load(open(P6+'/script.json')); ev=s['events']
draft=open(P6+'/SCRIPT-DRAFT.md').read()
pics=re.findall(r"_Picture:_ (.*)",draft)
out=[];P=out.append
banned=['wrong','failed','bad','tone deaf','tone-deaf','everyone','we all','most people','perfect pitch','relative pitch','absolute pitch','unison','half step','whole step','higher','louder','longer','as high as','mozart','harder','purest','mistake','correct','incorrect','rainbow','birthday','bride','above and below','score','scored','listens','hears','checks','best','widest','support']
for b in banned:
    hits=[(e['id'],e['text']) for e in ev if e['type']=='line' and re.search(r'\b'+re.escape(b)+r'\b',e['text'],re.I)]
    ph=[(i,m.start()) for i,p in enumerate(pics) for m in re.finditer(r'\b'+re.escape(b)+r'\b',p,re.I)]
    if hits or ph:
        P(f"{b!r}: lines {len(hits)}, picture notes {len(ph)}")
        for i,t in hits: P(f"    line {i} | {t}")
        for i,pos in ph: P(f"    picture {i+1}: ...{pics[i][max(0,pos-70):pos+70]}...")
# Tavi lines: all questions?
P('--- Tavi lines end with ?')
for e in ev:
    if e['type']=='line' and e['who']=='orange': P(f"  {e['id']} {e['text'].strip().endswith('?')} | {e['text']}")
# coach-tagged lines
P('--- lines tagged [coach] in script.json facts')
for e in ev:
    if '[coach]' in (e.get('facts') or ''): P(f"  {e['id']:8s} {e['type']:5s} {e.get('text', e.get('sound',''))}")
# SCRIPT.md vs script.json line parity
sm=open(P6+'/SCRIPT.md').read()
miss=[e['id'] for e in ev if e['type']=='line' and e['text'] not in sm]
P(f"lines of script.json not found verbatim in SCRIPT.md: {miss}")
# every line's facts field present
P(f"lines with empty facts: {[e['id'] for e in ev if e['type']=='line' and not e.get('facts')]}")
# words on practise frames from the picture notes: rough count of quoted strings in s12 notes
for i,p in enumerate(pics):
    q=re.findall(r'"([^"]+)"',p)
    P(f"picture {i+1}: {len(p.split())} words of notes; quoted on-screen strings {len(q)}, {sum(len(x.split()) for x in q)} words")
open(P6+'/review/script-02/measure/wordcheck.txt','w').write('\n'.join(out)+'\n')
print('\n'.join(out))
