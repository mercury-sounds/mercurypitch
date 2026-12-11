"""How far a host's picture reaches in its pass's frame, by what the host is doing: measured on every
frame of every rendered pass, for the scenes' keep-outs (HANDOFFS § Shared formulas, Keep-out).

  python3 -I tools/merc-extents.py          writes merc/review/extents.md and merc/review/extents.json

New for Lesson 6 (tools/CHANGES.md). Decodes each WebM of assets/merc/ once (ffmpeg, libvpx-vp9, alpha
kept: run it through the heavy helper), and on every frame takes the box of the pixels a viewer sees
(alpha of SEEN or more: the body, its glow and the sound arcs) and of the solid body (alpha of BODY or
more). Each frame is filed under what the shot says the host does on it (merc/shots/<pass>.json: the
state, and whether the sound arcs are on), and each group keeps its widest reach on each side.

Reaches are fractions of the shown size S, from the feet point a scene stands the host on (the box's
middle, the feet line of merc/PASSES.md): left and right of it as the scene shows the pass (Tavi's
passes mirrored), and above it. The second table turns them into screen pixels at HANDOFFS' places.
The renderer's root x is cancelled on every frame, as merc/PASSES.md has every scene cancel it (only
Merc's hops move it, and it eases back to 0 for about 0.6 s after the second, into b53): a hop's
reach is from the point the scene's carry has reached, and his reach after the hops is from 1290.

Reads merc/shots/*.json, assets/merc/*-merc.webm and their sidecars, and tools/merc-passes.py (the
feet line). Writes merc/review/extents.md and extents.json. It leaves no __pycache__ in tools/.
"""
import glob
import importlib.util
import json
import os
import subprocess
import sys

sys.dont_write_bytecode = True

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MERC = os.path.join(ROOT, 'assets', 'merc')
OUT = os.path.join(ROOT, 'merc', 'review')
SEEN, BODY = 32, 128      # alpha levels of 255: what a viewer sees over the room; the solid body
BATCH = 120
_spec = importlib.util.spec_from_file_location('merc_passes', os.path.join(HERE, 'merc-passes.py'))
_mp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mp)
SOLE = _mp.sole_line()
PXU = _mp.PX_PER_UNIT     # shown px per world unit, per px of the shown frame (the root's x as a share)

# HANDOFFS § Shared formulas: the places a host stands, (feet x, shown size)
PLACES = {
    'blue': [('Corners', 110, 300), ('Small', 100, 240), ('Merc right', 1290, 300), ('End', 1290, 400)],
    'orange': [('Corners', 1800, 300), ('Small', 1820, 240), ('End', 1610, 400)],
}


def group(shot, t):
    """What the host does at shot time t: the state, with the arcs for `sing`."""
    st = [c['state'] for c in shot['cues'] if c['t'] <= t + 1e-9][-1]
    if st == 'ride':
        return 'ride a siren, arcs on'
    if st != 'sing':
        return {'celebrate': 'leap or end-card hop (`celebrate`)', 'hop': 'hop', 'listen': 'listen', 'idle': 'idle'}[st]
    arcs = shot['arcs']
    v = arcs[-1]['v']
    if t <= arcs[0]['t']:
        v = arcs[0]['v']
    else:
        for a, b in zip(arcs, arcs[1:]):
            if t < b['t']:
                v = a['v'] + (b['v'] - a['v']) * (t - a['t']) / (b['t'] - a['t'])
                break
    return 'sing, arcs on' if v > 0.75 else 'talk, arcs at half' if v > 0.01 else 'sing, no arcs (a breath in, or between sounds)'


def boxes(webm, w, h):
    """Per frame: (x0, x1, y0, y1) at SEEN and at BODY, in pixels, x1 and y1 past the last one, and
    whether the frame holds a body at all."""
    p = subprocess.Popen(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-c:v', 'libvpx-vp9', '-i', webm,
                          '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], stdout=subprocess.PIPE)
    n = w * h * 4
    out = []
    while True:
        raw = p.stdout.read(n * BATCH)
        if not raw:
            break
        a = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 4)[..., 3]
        for lv in (SEEN, BODY):
            m = a >= lv
            cols, rows = m.any(axis=1), m.any(axis=2)
            x0, x1 = cols.argmax(axis=1), w - cols[:, ::-1].argmax(axis=1)
            y0, y1 = rows.argmax(axis=1), h - rows[:, ::-1].argmax(axis=1)
            ok = cols.any(axis=1)
            out.append((lv, np.stack([x0, x1, y0, y1], axis=1), ok))
    p.wait()
    seen = np.concatenate([b for lv, b, ok in out if lv == SEEN])
    body = np.concatenate([b for lv, b, ok in out if lv == BODY])
    full = np.concatenate([ok for lv, b, ok in out if lv == SEEN]) & np.concatenate([ok for lv, b, ok in out if lv == BODY])
    return seen, body, full


def main():
    acc = {}      # (host, group) -> {'left', 'right', 'up', 'down' at SEEN; 'bleft', 'bright', 'bup' at BODY; 'frames', 'at'}
    for path in sorted(glob.glob(os.path.join(ROOT, 'merc', 'shots', '*.json'))):
        shot = json.load(open(path))
        fps, mirror = shot['fps'], shot.get('mirror')
        parts = shot.get('chunks') or [{'id': shot['id'], 'from': 0}]
        done = set()
        for c in parts:
            sp = os.path.join(MERC, c['id'] + '-merc.json')
            if not os.path.exists(sp):
                print(f"{c['id']}: not rendered", file=sys.stderr)
                continue
            side = json.load(open(sp))
            w, h = side['drawn']
            seen, body, full = boxes(os.path.join(MERC, c['id'] + '-merc.webm'), w, h)
            assert len(seen) == side['frames'], (c['id'], len(seen), side['frames'])
            for i in range(len(seen)):
                f = c['from'] + i
                if f in done or not full[i]:     # a frame two chunks share counts once
                    continue
                done.add(f)
                g = (shot['variant'], group(shot, f / fps))
                x0, x1, y0, y1 = (int(v) for v in seen[i])
                bx0, bx1, by0, by1 = (int(v) for v in body[i])
                # as a share of the frame from the feet point, the renderer's root x cancelled (the
                # scene shifts the box by -root x PXU x S); mirrored passes swap their sides
                sx = side['root'][i][0] * PXU
                left, right = 0.5 - x0 / w + sx, x1 / w - 0.5 - sx
                bleft, bright = 0.5 - bx0 / w + sx, bx1 / w - 0.5 - sx
                if mirror:
                    left, right, bleft, bright = right, left, bright, bleft
                r = {'left': left, 'right': right, 'up': SOLE - y0 / h, 'down': y1 / h - SOLE,
                     'bleft': bleft, 'bright': bright, 'bup': SOLE - by0 / h}
                a = acc.setdefault(g, {'frames': 0, 'at': {}})
                a['frames'] += 1
                for k, v in r.items():
                    if v > a.get(k, -9):
                        a[k] = v
                        a['at'][k] = round(shot['filmStart'] + f / fps, 3)
            print(f"{c['id']}: {len(seen)} frames", flush=True)
    order = ['idle', 'listen', 'talk, arcs at half', 'sing, arcs on', 'ride a siren, arcs on',
             'sing, no arcs (a breath in, or between sounds)',
             'leap or end-card hop (`celebrate`)', 'hop']
    name = {'blue': 'Merc', 'orange': 'Tavi'}
    L = ['# How far the hosts reach in their passes', '',
         'Generated by `tools/merc-extents.py` from every frame of every pass in `assets/merc/`. Do not edit.',
         f'"Seen" is alpha {SEEN} of 255 or more (the body, its glow, the sound arcs, the floor light); "body" is alpha',
         f'{BODY} or more. Reaches are shares of the shown size S from the feet point (x 0.5 S, the feet line at',
         f'{SOLE:.3f} S), as a scene shows the pass (Tavi mirrored, the renderer\'s root x cancelled): left, right, up.',
         'The film time of each widest frame is in `extents.json`. HANDOFFS\' body box is 0.265 S either side and',
         '0.64 S tall.', '',
         '| Host | Doing | Frames | Seen: left | Seen: right | Seen: up | Seen: below the feet | Body: left | Body: right | Body: up |',
         '| ---- | ----- | ------ | ---------- | ----------- | -------- | -------------------- | ---------- | ----------- | -------- |']
    for who in ('blue', 'orange'):
        for g in order:
            a = acc.get((who, g))
            if not a:
                continue
            L.append(f"| {name[who]} | {g} | {a['frames']} | {a['left']:.3f} | {a['right']:.3f} | {a['up']:.3f} | {a['down']:.3f} | "
                     f"{a['bleft']:.3f} | {a['bright']:.3f} | {a['bup']:.3f} |")
    L += ['', '## In screen pixels, at HANDOFFS\' places', '',
          'The widest seen reach of each kind, with the feet at (x, 840): x from the left reach to the right',
          'reach, and the top y. "Standing" is idle, listening and talking; "singing" has the full arcs (a tune',
          'sung or a siren ridden); "in the',
          'air" is a leap or a hop where the host stands (the scene\'s carry moves the box, not these numbers).', '',
          '| Host | Place | Feet x, size | Standing: x | Standing: top y | Singing: x | Singing: top y | In the air: x | In the air: top y |',
          '| ---- | ----- | ------------ | ----------- | --------------- | ---------- | -------------- | ------------- | ----------------- |']
    kinds = {'stand': ('idle', 'listen', 'talk, arcs at half', 'sing, no arcs (a breath in, or between sounds)'),
             'sing': ('sing, arcs on', 'ride a siren, arcs on'),
             'air': ('leap or end-card hop (`celebrate`)', 'hop')}
    for who in ('blue', 'orange'):
        for place, fx, S in PLACES[who]:
            cells = []
            for kind in ('stand', 'sing', 'air'):
                gs = [acc[(who, g)] for g in kinds[kind] if (who, g) in acc]
                if not gs:
                    cells += ['-', '-']
                    continue
                l, r, u = max(a['left'] for a in gs), max(a['right'] for a in gs), max(a['up'] for a in gs)
                cells += [f'{round(fx - l * S)} to {round(fx + r * S)}', f'{round(840 - u * S)}']   # round(): no "-0"
            L.append(f"| {name[who]} | {place} | {fx}, {S} | " + ' | '.join(cells) + ' |')
    L.append('')
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, 'extents.md'), 'w').write('\n'.join(L) + '\n')
    json.dump({f'{who}: {g}': a for (who, g), a in acc.items()}, open(os.path.join(OUT, 'extents.json'), 'w'), indent=1)
    print('\n'.join(L))


if __name__ == '__main__':
    main()
