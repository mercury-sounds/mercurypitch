import json,sys
P='/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/tools/board-cues.json'
d=json.load(open(P))['cues']
for k,v in d.items():
    extra=''
    if v['type']=='line':
        extra=v['who'][0]+': '+' '.join(f"{w[0]}@{w[1]:.2f}" for w in v['words'])
    print(f"{k:12s} {v['start']:8.3f} {v['end']:8.3f} {v['dur']:6.2f} {v['type']:6s} {extra}")
