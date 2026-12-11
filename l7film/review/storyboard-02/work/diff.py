import re, sys
def rows(p):
    t = open(p).read().split('\n## Shots\n',1)[1].split('\n## The hosts',1)[0]
    out = {}
    for l in t.split('\n'):
        m = re.match(r'\| (\d+[a-z]?)\s+\|', l)
        if m: out[m.group(1)] = l
    return out
a = rows(sys.argv[1]); b = rows(sys.argv[2])
sp = lambda s: [x.strip() for x in re.split(r'(?<=[.;:])\s+|\s\|\s', s) if len(x.strip()) > 25]
for k in a:
    if k not in b:
        print('ROW GONE', k); continue
    nb = re.sub(r'\W+', ' ', b[k]).lower()
    gone = []
    for s in sp(a[k]):
        key = re.sub(r'\W+', ' ', s).lower().strip()
        # removed if fewer than 60% of its 4-grams survive
        w = key.split()
        g = [' '.join(w[i:i+4]) for i in range(max(1, len(w)-3))]
        if sum(1 for x in g if x in nb) < 0.5 * len(g):
            gone.append(s[:170])
    if gone:
        print(f'--- {k}')
        for s in gone: print('   -', s)
for k in b:
    if k not in a: print('ROW NEW', k)
