import json, re, sys
P7 = sys.argv[1]
cues = json.load(open(P7 + '/tools/board-cues.json'))['cues']
words = []
for k, v in cues.items():
    if v.get('type') == 'line':
        for w in v['words']:
            words.append((w[1], w[2], w[0], k))
sb = open(P7 + '/STORYBOARD.md').read()
shots = sb.split('\n## Shots\n', 1)[1].split('\n## The hosts', 1)[0]
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
n = bad = 0
for line in shots.split('\n'):
    m = re.match(r'\| (\d+[a-z]?)\s+\|', line)
    if not m: continue
    row = m.group(1)
    for mm in re.finditer(r'[Oo]n "([^"]+)" (?:before "[^"]+" )?\((\d+\.\d+)\)', line):
        w, t = mm.group(1), float(mm.group(2)); n += 1
        cand = [x for x in words if abs(x[0] - t) <= 0.035]
        ok = [x for x in cand if norm(x[2]) == norm(w) or norm(w) in norm(x[2]) or norm(x[2]) in norm(w)]
        if not ok:
            bad += 1
            near = sorted(words, key=lambda x: abs(x[0] - t))[:2]
            print(f'row {row}: "{w}" ({t}) -> nearest {[(x[2], round(x[0],2), x[3]) for x in near]}')
print(n, 'keys', bad, 'unmatched')
# cue starts/ends named in rows
for k in ['open','predict','twinkle-col','hook','title','act1','q0','siren','act2','q-trill','siren-trill','siren-ng','act3','act4','predict2','climb','act5','band-notes','predict3','sing','model-merc','model-tavi','breathe','turn','feel','rest','notice','recap','q1','q2','q3','break','card','next','end']:
    if k in cues: print(k, cues[k]['type'], round(cues[k]['start'],3), round(cues[k]['end'],3))
    else: print(k, 'MISSING')
