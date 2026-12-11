import json
P6='/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film'
a=json.load(open(P6+'/review/draft-1/script.json'))['events']
b=json.load(open(P6+'/script.json'))['events']
A={e['id']:e for e in a}; B={e['id']:e for e in b}
out=[]
def desc(e):
    if e['type']=='line': return f"{e['who']}: {e['text']}"
    return f"{e['type']} {e.get('sound','')} dur={e.get('dur')} gap={e.get('gap')}"
for e in b:
    i=e['id']
    if i not in A: out.append(f"NEW      {i}: {desc(e)}")
    else:
        o=A[i]
        if desc(o)!=desc(e) or o.get('who')!=e.get('who'):
            out.append(f"CHANGED  {i}:\n   was: {desc(o)}\n   now: {desc(e)}")
for e in a:
    if e['id'] not in B: out.append(f"DROPPED  {e['id']}: {desc(e)}")
# order check
out.append('order draft2: '+' '.join(e['id'] for e in b))
open(P6+'/review/script-02/measure/diff-draft1-draft2.txt','w').write('\n'.join(out)+'\n')
print('\n'.join(out))
