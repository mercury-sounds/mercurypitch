#!/usr/bin/env python3
"""One table of every kit lab page's proofs, read from the files each proof wrote (run from the film's root):
    python3 -I lab/kit-src/summary.py            writes lab/kit-probe/PROOFS.md
Probe: lab/kit-probe/results.json. Seek: lab/kit-<name>/prove-seek.log. Clearance: lab/kit-<name>/clearance.json.
Clips: lab/kit-<name>/clip*.mp4 and measure-*/summary.md. Check: lab/kit-<name>/contrast.json.
A proof older than the page or than the newest kit file it could read is marked (the time of each is given)."""
import glob, json, os, re, time
PAGES = ['column', 'slice', 'chart', 'bench', 'range', 'gauge', 'bands', 'guide', 'turn', 'cards', 'folds', 'room', 'hops', 'leaps', 'legacy']
res = json.load(open('lab/kit-probe/results.json'))
hm = lambda p: time.strftime('%H:%M', time.localtime(os.path.getmtime(p)))
UNLOADED = {'tune.js', 'gap.js', 'stairs.js', 'specimen.js', 'board.js', 'tease.js'}      # loaded by the legacy page alone
kit_t = max(os.path.getmtime(f) for f in glob.glob('assets/lib/*.js'))
kit_f = max(glob.glob('assets/lib/*.js'), key=os.path.getmtime)
out = ['# Kit labs: every proof, one row a page', '',
       'Written by `lab/kit-src/summary.py` from the files each proof wrote. The pages are `lab/kit-src/<name>.html`; a',
       "page's stills (`still-<t>.jpg`, one a checkpoint), clips and logs are in `lab/kit-<name>/`. Probe: boxes read from",
       "the DOM against `tools/board-geom.py`'s, and the page's own checks (`RESULTS.md`). Seek: a late frame direct and",
       'after earlier frames (`SEEK.md`). Clearance: `tools/clearance.mjs`, every 1/60 s of the page. Clips: 60 fps,',
       'through measure.py (the hold inside the clip; the longest). Check: `hyperframes check` on the lab project.', '',
       f'The newest kit file is `{kit_f}` ({hm(kit_f)}). A time in brackets is when that proof ran.', '',
       '| Page | Probe | Seek | Clearance | Clips | Check |', '| - | - | - | - | - | - |']
notes = []
for n in PAGES:
    d = f'lab/kit-{n}'
    rows = [r for r in res['rows'] if r['page'] == n and not r.get('info')]         # as probe.mjs counts: a row that is a note is not a row
    ok = sum(1 for r in rows if r['pass'])
    big = max([r['d'] for r in rows if r.get('still') != 'check' and isinstance(r.get('d'), (int, float))] or [0])   # from a board box; a page's own checks have their own units
    stills = len(glob.glob(f'{d}/still-*.jpg'))
    probe = f'{ok}/{len(rows)}, largest {big:.2f} px from a board box, {stills} stills ({hm(d + "/prove-probe.log")})' if rows else '-'
    seek = '-'
    if os.path.exists(f'{d}/prove-seek.log'):
        s = [l for l in open(f'{d}/prove-seek.log') if l.startswith('| kit')]
        bad = [l for l in s if float(l.split('|')[4].split()[0] or 0) > 0]
        seek = f'{len(s)} cases, {len(bad)} with a difference ({hm(d + "/prove-seek.log")})'
    clear = '-'
    if os.path.exists(f'{d}/clearance.json'):
        c = json.load(open(f'{d}/clearance.json'))
        close = '; '.join(f"{r['a'].split(' #')[0]} {r['min']:.1f} px" for r in c.get('close', []))
        clear = f"{c['frames']} frames over {c['D']} s, {len(c['fails'])} failures" + (f'; nearest: {close}' if close else '') + f' ({hm(d + "/clearance.json")})'
    clips = []
    for f in sorted(glob.glob(f'{d}/clip*.mp4')):
        m = f'{d}/measure-{os.path.basename(f)[:-4]}/summary.md'
        hold = '?'
        if os.path.exists(m):
            t = open(m).read()
            dur = re.search(r'Duration \| ([\d.]+) s', t); h = re.search(r'\*\*Inside the film:\*\* ([\d.]+) s .*?longest ([\d.]+) s', t)
            hold = f'{dur.group(1) if dur else "?"} s, hold {h.group(1)} s, longest {h.group(2)} s' if h else '?'
        clips.append(f'`{os.path.basename(f)}` ({os.path.getsize(f) // 1024} KB; {hold}; {hm(f)})')
    check = '-'
    if os.path.exists(f'{d}/contrast.json'):
        t = open(f'{d}/contrast.json').read(); j = json.loads(t[t.index('{'):]); c = j.get('contrast', {})
        check = f"lint {j['lint']['errorCount']} errors, layout {j['layout']['errorCount']} errors, contrast {c.get('passed')}/{c.get('checked')} ({hm(d + '/contrast.json')})"
    out.append(f'| `{n}` | {probe} | {seek} | {clear} | {"<br>".join(clips) or "-"} | {check} |')
    src = os.path.getmtime(f'lab/kit-src/{n}.html')
    for what, f in [('probe', f'{d}/prove-probe.log'), ('seek', f'{d}/prove-seek.log'), ('clearance', f'{d}/clearance.json'), ('check', f'{d}/contrast.json')] + [('clip ' + os.path.basename(c), c) for c in sorted(glob.glob(f'{d}/clip*.mp4'))]:
        if not os.path.exists(f): continue
        newer = [k for k in sorted(glob.glob('assets/lib/*.js'), key=os.path.getmtime) if os.path.getmtime(k) > os.path.getmtime(f) and os.path.basename(k) not in UNLOADED]
        if os.path.getmtime(f) < src: newer.append(f'lab/kit-src/{n}.html')
        if newer: notes.append(f'- `{n}`, {what} ({hm(f)}): older than ' + ', '.join(f'`{os.path.basename(k)}` ({hm(k)})' for k in newer))
real = [r for r in res['rows'] if not r.get('info')]; tot = len(real); okt = sum(1 for r in real if r['pass'])
out += ['', f'Probe, all pages: {okt} of {tot} rows pass.', '']
out += ['## Proofs older than what they prove', ''] + (notes or ['None.']) + ['']
open('lab/kit-probe/PROOFS.md', 'w').write('\n'.join(out))
print('\n'.join(out))
