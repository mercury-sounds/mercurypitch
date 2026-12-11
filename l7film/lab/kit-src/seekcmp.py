#!/usr/bin/env python3
"""Seek order (KIT-HYGIENE's proof; Lesson 6's kit pass): for each case lab/kit-src/probe.mjs --seek wrote, the pixels
that differ between the frame reached directly and the same frame reached after earlier frames. 0 everywhere is the
pass. Rows go to lab/kit-probe/SEEK.md (a page's rows replace its old ones); the PNGs are removed.
  python3 -I lab/kit-src/seekcmp.py <dir with name/t*-direct.png> [name ...]"""
import glob, os, re, sys
import numpy as np
from PIL import Image
d = sys.argv[1]
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
md = os.path.join(ROOT, 'lab', 'kit-probe', 'SEEK.md')
HEAD = ['# Seek order on every kit lab page', '',
        'Written by `lab/kit-src/seekcmp.py` from `lab/kit-src/probe.mjs --seek`: each case is one late frame rendered on a fresh page directly, '
        'and on a fresh page after the earlier frames named, in Chromium with the film\'s fonts and the kit. '
        'A frame must not depend on the frames before it: 0 pixels is the pass.', '',
        '| Page | Frame (s) | After (s) | Pixels that differ | By 16 or more | Largest |', '| - | - | - | - | - | - |']
old = []
if os.path.exists(md):
    old = [l for l in open(md).read().split('\n') if l.startswith('| kit')]
rows, bad = [], 0
for a in sorted(glob.glob(os.path.join(d, '*', '*-direct.png'))):
    name = os.path.basename(os.path.dirname(a))
    A, B = (np.asarray(Image.open(p).convert('RGB')).astype(int) for p in (a, a.replace('-direct', '-after')))
    df = np.abs(A - B).max(axis=2)
    t = os.path.basename(a)[1:-11]
    cases = {}
    try:
        import json
        res = json.load(open(os.path.join(ROOT, 'lab', 'kit-probe', 'results.json')))
        for c in res.get('pages', {}).get(name, {}).get('seek', []):
            cases[f'{c[0]:.2f}'] = ', '.join(f'{v:g}' for v in c[1:])
    except Exception:
        pass
    n = int((df > 0).sum())
    where = ''
    if n:
        ys, xs = np.nonzero(df)
        where = f' (in x {xs.min()} to {xs.max()}, y {ys.min()} to {ys.max()})'
    bad += n > 0
    rows.append((name, f'| kit-{name} | {t} | {cases.get(t, "?")} | {n}{where} | {int((df >= 16).sum())} | {int(df.max())} |'))
    os.remove(a); os.remove(a.replace('-direct', '-after'))
done = {n for n, _ in rows}
keep = [l for l in old if l.split('|')[1].strip()[4:] not in done]
out = HEAD + sorted(keep + [r for _, r in rows])
open(md, 'w').write('\n'.join(out) + '\n')
for _, r in rows:
    print(r)
sys.exit(1 if bad else 0)
