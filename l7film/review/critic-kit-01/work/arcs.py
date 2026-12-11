import csv, json, sys, collections
P, W = sys.argv[1], sys.argv[2]
cues = json.load(open(P + '/cues.json'))['cues']
SING = {'twinkle-col': 'merc', 'siren': 'merc', 'siren-trill': 'merc', 'siren-ng': 'merc', 'model-merc': 'merc', 'model-tavi': 'tavi'}
own = {'merc': [], 'tavi': []}
for k, v in cues.items():
    if v['type'] == 'line':
        own['merc' if v['who'] == 'blue' else 'tavi'].append((v['start'], v['end'], k, 'talk'))
    if k in SING:
        own[SING[k]].append((v['start'], v['end'], k, 'sing'))
rows = list(csv.DictReader(open(W + '/scan.csv')))
# calibrate
import statistics
def state(h, T, m=0.0):
    for s, e, k, kind in own[h]:
        if s - m <= T <= e + m:
            return k, kind
    return None, None
dist = collections.defaultdict(list)
for r in rows:
    T = float(r['T']); h = r['host']
    k, kind = state(h, T, 0.2)
    arc = float(r['arcL']) + float(r['arcR'])
    W_ = int(r['W']); arc = arc * (225.0 / W_) ** 2
    dist[kind or 'none'].append(arc)
for k, v in dist.items():
    v = sorted(v); n = len(v)
    print(k, n, 'p50 %.1f p90 %.1f p99 %.1f max %.1f' % (v[n // 2], v[int(n * .9)], v[int(n * .99)], v[-1]))
print('--- runs of arcs (>58) outside own talk/sing (+-0.2 s)')
runs = collections.defaultdict(list)
for r in rows:
    T = float(r['T']); h = r['host']
    arc = (float(r['arcL']) + float(r['arcR'])) * (225.0 / int(r['W'])) ** 2
    k, kind = state(h, T, 0.2)
    if kind is None and arc > 58:
        L = runs[h]
        if L and T - L[-1][1] < 0.1:
            L[-1][1] = T; L[-1][2] = max(L[-1][2], arc)
        else:
            L.append([T, T, arc, r['chunk']])
for h, L in runs.items():
    for s, e, m, c in L:
        print(h, c, '%.3f-%.3f' % (s, e), 'peak %.0f' % m)
print('--- own sings: arcs absent frames (<80) inside the sound')
for h in own:
    for s, e, k, kind in own[h]:
        if kind != 'sing': continue
        fr = [(float(r['T']), (float(r['arcL']) + float(r['arcR'])) * (225.0 / int(r['W'])) ** 2) for r in rows if r['host'] == h and s <= float(r['T']) <= e]
        low = [t for t, a in fr if a < 80]
        print(h, k, len(fr), 'frames; low-arc frames', len(low), (min(low), max(low)) if low else '')
