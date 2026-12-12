"""LEAD-ANSWERS 187, item 1: the wink left in the film, per host, from the shot files: every `listen` (one eye shut on
the speaker, sim-choreo.ts) from its cue to the next, in film time, and the other host's lines it falls in.

  python3 -I lab/final-run/wink-count.py <shots dir> [<shots dir> ...]

A pass's cue runs to the next cue, the last to the pass's end. Tavi's passes are m-orange and m01-orange, Merc's
m-blue and m01-blue (Merc speaks the `blue` lines, Tavi the `orange` ones). A line counts when a `listen` covers
0.2 s or more of it; the seconds are the `listen` time itself (from the lean-in to the next cue), counted once where
two passes of one host overlap. Also lists, per host, the lines inside b29's start to b53's end and b51 that keep a
`listen` (LEAD-ANSWERS 187 wants none). Reads only.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = json.load(open(os.path.join(ROOT, 'cues.json')))
C = C.get('cues', C)
LINES = {k: c for k, c in C.items() if c.get('type') == 'line'}
SPAN = (C['b29']['start'], C['b53']['end'])
HOST = {'m-orange': 'Tavi', 'm01-orange': 'Tavi', 'm-blue': 'Merc', 'm01-blue': 'Merc'}
OTHER = {'Tavi': 'blue', 'Merc': 'orange'}


def merge(iv):
    out = []
    for a, b in sorted(iv):
        if out and a <= out[-1][1] + 1e-9:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def count(d):
    listen = {'Tavi': [], 'Merc': []}
    for f in sorted(os.listdir(d)):
        pid = f[:-5]
        if pid not in HOST:
            continue
        s = json.load(open(os.path.join(d, f)))
        fs, end = s['filmStart'], s['filmStart'] + s['duration']
        cues = sorted(s['cues'], key=lambda c: c['t'])
        for k, c in enumerate(cues):
            if c['state'] != 'listen':
                continue
            a = fs + c['t']
            b = fs + cues[k + 1]['t'] if k + 1 < len(cues) else end
            listen[HOST[pid]].append((a, b))
    out = {}
    for h, iv in listen.items():
        iv = merge(iv)
        secs = sum(b - a for a, b in iv)
        lines, serious = [], []
        for cid, c in sorted(LINES.items(), key=lambda x: x[1]['start']):
            if c['who'] != OTHER[h]:
                continue
            cover = sum(max(0.0, min(b, c['end']) - max(a, c['start'])) for a, b in iv)
            if cover >= 0.2:
                lines.append(cid)
                if (c['start'] >= SPAN[0] - 1e-9 and c['end'] <= SPAN[1] + 1e-9) or cid == 'b51':
                    serious.append(cid)
        out[h] = (lines, secs, serious)
    return out


for d in sys.argv[1:]:
    print(f'## {os.path.relpath(os.path.abspath(d), ROOT)}')
    for h, (lines, secs, serious) in count(d).items():
        print(f'{h}: winks on {len(lines)} lines, {secs:.1f} s of `listen` in all; inside b29 to b53 and b51: {len(serious)}'
              + (f' ({", ".join(serious)})' if serious else ''))
        print('   lines: ' + ', '.join(lines))
    print()
