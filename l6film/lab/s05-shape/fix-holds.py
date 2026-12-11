#!/usr/bin/env python3
"""Every hold measure.py lists for a scene's clip, with what is on the sound track then (the cue, its speaker and the
word, or the gap between cues), and the totals: python3 -I lab/s05-shape/fix-holds.py <scene-id> <measure dir> [from]
(from: the clip's start in scene seconds, for a window; default 0). Reads cues.json and assets/scenes.js."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sid, mdir = sys.argv[1], sys.argv[2]
off = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
js = open(os.path.join(ROOT, 'assets/scenes.js')).read()
T0 = json.loads(js[js.index('=') + 1:].strip().rstrip(';'))[sid]['start']
cues = json.load(open(os.path.join(ROOT, 'cues.json')))['cues']
WHO = {'blue': 'Merc', 'orange': 'Tavi'}
def what(T):
    for cid, c in cues.items():
        if c['start'] <= T <= c['end'] and c['type'] != 'mark':
            if c['type'] == 'line':
                w = max((w for w in c['words'] if w[1] <= T), key=lambda w: w[1], default=c['words'][0])
                return f"{cid} ({WHO.get(c.get('who'), c.get('who'))}, \"{w[0]}\")"
            return f"{cid} ({c['type']})"
    prev = max((c for c in cues.items() if c[1]['end'] <= T), key=lambda c: c[1]['end'], default=None)
    return f'the gap after {prev[0]} (+{T - prev[1]["end"]:.2f} s)' if prev else 'before the first cue'
md = open(os.path.join(mdir, 'summary.md')).read()
head = re.search(r'\*\*Inside the film:\*\* ([^\n]*)', md)
rows = re.findall(r'^\| ([\d.]+) s \| ([\d.]+) s \|', md.split('## Holds', 1)[1].split('\n## ', 1)[0], re.M)
print(f'{sid} {os.path.basename(mdir)}: {head.group(1) if head else "?"}')
for a, n in rows:
    t = float(a) + off
    print(f'  {t:6.2f} s (film {T0 + t:7.2f}), {float(n):.1f} s: {what(T0 + t + float(n) / 2)}')
