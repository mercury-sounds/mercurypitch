"""LEAD-ANSWERS 185, step 4: which pieces' records no longer match their inputs.

  python3 -I lab/final-run/pieces-stale.py

Reads renders/pieces/piece-NNN.json (each piece's scene files, the hosts' passes those scenes play, index.html and the
kit, by sha256, as render-pieces.sh wrote them) and hashes the same files as they stand now. Prints each piece with
what differs, and last a line `stale: <i> ...` (the pieces to render again). Writes nothing.
"""
import glob, hashlib, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sha = lambda p: hashlib.sha256(open(os.path.join(ROOT, p), 'rb').read()).hexdigest()
kit = hashlib.sha256()
for e in sorted(os.listdir(os.path.join(ROOT, 'assets/lib'))):
    kit.update(e.encode() + b'\0' + open(os.path.join(ROOT, 'assets/lib', e), 'rb').read())
kit = kit.hexdigest()
stale = []
for j in sorted(glob.glob(os.path.join(ROOT, 'renders/pieces/piece-[0-9][0-9][0-9].json'))):
    r = json.load(open(j))
    diff = [p for p, h in {**r['scenes'], **r['passes']}.items() if sha(p) != h]
    if sha('index.html') != r['index.html']:
        diff.append('index.html')
    if kit != r['assets/lib']:
        diff.append('assets/lib')
    print(f"piece {r['piece']:2d} frames {r['frames'][0]:5d}-{r['frames'][1]:5d} ({r['film_s'][0]:.1f} to {r['film_s'][1]:.1f} s): "
          + ('differs: ' + ', '.join(os.path.basename(d) for d in diff) if diff else 'matches'))
    if diff:
        stale.append(r['piece'])
print('stale:', ' '.join(str(i) for i in stale))
