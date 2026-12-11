#!/usr/bin/env python3
"""Stills for tools/sync-check.py: one scene's frames rendered through tools/lab.mjs at the times the check asks
for, kept small under review/sound-01/sync/stills/<scene>/still-<t>.png (640x360).

lab.mjs runs, unchanged, from a mirror of the project's root outside the project (default
<project>/../sound-work-l7/labroot, or $LAB_MIRROR): a copy of tools/lab.mjs, hyperframes.json and package.json,
with compositions/ and assets/ linked to the live ones. So it reads the scenes and the kit as they are now and
writes its proj/ and snap/ there, never in the project's lab/, where other steps render at the same time.

A still asked for at t shows the frame floor(30 t) / 30 (hyperframes' snapshot seeks on its canonical 30 fps grid);
sync-check.py reads it there. A time whose frame a still here already shows is not rendered again. When the scene's
file, assets/scenes.js or any kit file under assets/lib/ is newer than a still, the scene's stills are all made
again. Renders go through the scratch folder's bin/heavy when it is there ($HEAVY overrides).

  python3 tools/sync-check.py --scene <scene> --times > times.txt
  python3 tools/sync-stills.py <scene> times.txt
  python3 tools/sync-check.py review/sound-01/sync/stills/<scene> --scene <scene> --stills
"""
import math
import os
import shutil
import subprocess
import sys
from decimal import Decimal, ROUND_HALF_UP

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIRROR = os.environ.get('LAB_MIRROR') or os.path.join(os.path.dirname(ROOT), 'sound-work-l7', 'labroot')
_heavy = os.environ.get('HEAVY') or os.path.join(os.path.dirname(ROOT), 'bin', 'heavy')
HEAVY = [_heavy] if os.access(_heavy, os.X_OK) else []
BATCH = 60


def tag(t):
    """lab.mjs's name for a time: JavaScript's toFixed(2), half up on the exact binary value."""
    return str(Decimal(t).quantize(Decimal('0.01'), ROUND_HALF_UP))


def frame(t):
    return math.floor(t * 30 + 1e-9)


def mirror():
    os.makedirs(os.path.join(MIRROR, 'tools'), exist_ok=True)
    shutil.copyfile(os.path.join(ROOT, 'tools/lab.mjs'), os.path.join(MIRROR, 'tools/lab.mjs'))
    for f in ('hyperframes.json', 'package.json'):
        if os.path.exists(os.path.join(ROOT, f)):
            shutil.copyfile(os.path.join(ROOT, f), os.path.join(MIRROR, f))
    for d in ('compositions', 'assets'):
        link = os.path.join(MIRROR, d)
        if not os.path.islink(link):
            os.symlink(os.path.join(ROOT, d), link)


def sources(scene):
    yield os.path.join(ROOT, 'compositions', f'{scene}.html')
    yield os.path.join(ROOT, 'assets/scenes.js')
    for base, _, files in os.walk(os.path.join(ROOT, 'assets/lib')):
        for f in files:
            yield os.path.join(base, f)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    scene, tf = sys.argv[1], sys.argv[2]
    want = [float(l) for l in open(tf) if l.strip()]
    out = os.path.join(ROOT, 'review/sound-01/sync/stills', scene)
    os.makedirs(out, exist_ok=True)
    have = [f for f in os.listdir(out) if f.startswith('still-') and f.endswith('.png')]
    newest = max(os.path.getmtime(p) for p in sources(scene) if os.path.exists(p))
    if have and min(os.path.getmtime(os.path.join(out, f)) for f in have) < newest:
        for f in have:
            os.remove(os.path.join(out, f))
        print(f'{scene}: the scene or the kit is newer than its stills; all made again')
        have = []
    times = []
    for t in sorted(set(round(x, 4) for x in want)):
        while any(tag(t) == tag(u) for u in times):
            t = round(t + 0.001, 4)
        times.append(t)
    shown = {frame(float(f[6:-4])) for f in have}
    times = [t for t in times if frame(t) not in shown]
    mirror()
    lab = os.path.join(MIRROR, 'lab', scene)
    for i in range(0, len(times), BATCH):
        part = times[i:i + BATCH]
        subprocess.run(HEAVY + ['node', 'tools/lab.mjs', scene, ','.join(f'{t:.4f}' for t in part)],
                       cwd=MIRROR, check=True, stdin=subprocess.DEVNULL)
        for t in part:
            src = os.path.join(lab, f'still-{tag(t)}.png')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', 'scale=640:360:flags=area',
                            os.path.join(out, f'still-{t:.4f}.png')], check=True)
            os.remove(src)
    for d in ('proj', 'snap'):
        shutil.rmtree(os.path.join(lab, d), ignore_errors=True)
    print(f'{scene}: {len(times)} stills rendered, {len(have)} kept, in {os.path.relpath(out, ROOT)}')


if __name__ == '__main__':
    main()
