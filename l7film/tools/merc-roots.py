"""Write assets/merc/roots.js: every rendered chunk's renderer root, for the scenes' hosts layer.

  python3 tools/merc-roots.py            writes assets/merc/roots.js and prints each chunk's root range

    window.MERC_ROOTS = { '<chunk id>': { frames: [[x, y], ...], t0, fps }, ... }

One entry a chunk (m-blue-s12, m-orange-s06, ...) and one a pass without chunks (m01-blue,
m01-orange), named as its file (assets/merc/<id>-merc.webm) and as tools/merc-tags.py names the
chunk it gives a scene: a pass's chunk for scene sNN-... is `<pass>-sNN`. `frames` is the sidecar's
`root`, Merc's root [x, y] in world units on each frame of the chunk (the renderer's uRoot); `t0` is
the film time of frames[0] (filmStart + from / fps, to 9 decimals, so a frame index taken from film
time never rounds a frame early); `fps` the pass's. L.mercGate({ root: MERC_ROOTS['m-blue-s12'] })
(assets/lib/hosts.js) cancels the x, 0.4353 x the shown size px a world unit (merc/PASSES.md).

Fix round 02 (LEAD-ANSWERS 128): a chunk rendered with `floorOff` (S2's leaps, S12's hops) also carries `floor`,
from its sidecar: `off`, the runs of frames drawn without the floor light, and `rows`, the renderer's floor
uniforms on each of them and one either side, both counted from the chunk's first frame as `frames` is; with
the light's floor slots, the view, the foot constants and the drawn square. L.mercGate draws the floor light
on those frames (assets/lib/hosts.js L.HOSTS.floorLight).

Only Merc's hops move a root's x (Lesson 6: m-blue-s12, in `break`: 0 to +0.38 a hop, back to 0 after). The leaps and
Tavi's end-card hop are `celebrate` jumps in place, which move only y; every other state holds the
root at [0, 0], so an idle, talking, listening or singing chunk's frames are all zeros, and that is
right. Run after every render (tools/merc-queue.py's chunks); a chunk not rendered yet is left out.

A lab's chunks (the film's roots.js untouched): `--shots=<dir>` reads the shot files there instead of
merc/shots/, `--merc=<dir>` the sidecars there instead of assets/merc/, and the table is written to
<that dir>/roots.js (or `--out=<file>`). Without them nothing changes.
"""
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
_opt = lambda name, default: next((a[len(name) + 3:] for a in sys.argv[1:] if a.startswith(f'--{name}=')), default)
SHOTS_DIR = os.path.abspath(_opt('shots', os.path.join(ROOT, 'merc', 'shots')))
MERC_DIR = os.path.abspath(_opt('merc', os.path.join(ROOT, 'assets', 'merc')))
OUT = os.path.abspath(_opt('out', os.path.join(MERC_DIR, 'roots.js')))


def main():
    out = {}
    rows = []
    for path in sorted(glob.glob(os.path.join(SHOTS_DIR, '*.json'))):
        shot = json.load(open(path))
        fps = shot['fps']
        P = round(shot['filmStart'] * fps)
        parts = shot.get('chunks') or [{'id': shot['id'], 'from': 0, 'to': round(shot['duration'] * fps) - 1}]
        for c in parts:
            sp = os.path.join(MERC_DIR, c['id'] + '-merc.json')
            if not os.path.exists(sp):
                rows.append(f"{c['id']:14s} not rendered")
                continue
            side = json.load(open(sp))
            assert side['from'] == c['from'] and side['to'] == c['to'] and side['fps'] == fps, c['id']
            fr = side['root']
            assert len(fr) == c['to'] - c['from'] + 1 and all(f is not None for f in fr), c['id']
            out[c['id']] = {'t0': round((P + c['from']) / fps, 9), 'fps': fps, 'frames': fr}
            fl = side.get('floor')
            if fl:
                assert fl['off'] == c.get('floorOff'), (c['id'], fl['off'], c.get('floorOff'))
                a = c['from']
                out[c['id']]['floor'] = {
                    'off': [[x - a, y - a] for x, y in fl['off']],
                    'rows': {str(r[0] - a): [r[0] - a] + r[1:] for r in fl['frames']},
                    'light': fl['light'], 'view': fl['view'], 'footC': fl['footC'], 'footR': fl['footR'],
                    'drawn': side['drawn'][0],
                }
                need = {i for x, y in fl['off'] for i in range(x, y + 1)}
                assert need <= {r[0] for r in fl['frames']}, c['id']
            elif c.get('floorOff'):
                sys.exit(f"{c['id']}: the shot asks for floorOff but its sidecar has no floor table (render it again)")
            xs = [f[0] for f in fr]
            ys = [f[1] for f in fr]
            moving = [i for i, x in enumerate(xs) if abs(x) > 1e-4]
            rows.append(f"{c['id']:14s} {len(fr):5d} frames  x {min(xs):+.4f} to {max(xs):+.4f}  y {min(ys):+.4f} to {max(ys):+.4f}"
                        + (f"  floor light off on {out[c['id']]['floor']['off']}" if 'floor' in out[c['id']] else '')
                        + (f"  x moves on {len(moving)} frames, film {out[c['id']]['t0'] + moving[0] / fps:.3f} to "
                           f"{out[c['id']]['t0'] + moving[-1] / fps:.3f}" if moving else '  x at rest throughout'))
    body = json.dumps(out, separators=(',', ':'))
    js = ('// Generated by tools/merc-roots.py from the chunks\' sidecars. Do not edit.\n'
          '// Each chunk\'s renderer root [x, y] a frame, t0 the film time of frames[0] (merc/PASSES.md); a lifted\n'
          '// chunk\'s `floor`, the frames drawn without the floor light and its uniforms (fix round 02).\n'
          'window.MERC_ROOTS = ' + body + ';\n')
    open(OUT, 'w').write(js)
    print('\n'.join(rows))
    print(f'{os.path.relpath(OUT, ROOT)}: {len(out)} chunks, {len(js) // 1024} KB')


if __name__ == '__main__':
    main()
