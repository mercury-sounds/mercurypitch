"""Part B: prove that the new final shots leave every S1 to S11 chunk frame as Part A rendered it.

A pass frame is a pure function of the shot's state changes before it (merc-pass.mjs). So for each pass, over
every frame of every S1 to S11 chunk, this compares what merc-pass.mjs evaluates: the cue state in force (and every
cue up to the last frame), the bias and the arcs as merc-pass interpolates them, and each voice entry that has
started (its path, offset, gain and the envelope file's contents). It also compares the shot's settings and the
S1 to S11 chunks' frame ranges. `light` is reported, not compared: it is new on m-orange, and its only slot,
`stops`, lights only a hop's floor marks (merc-orange.js: uLight[4] is read only under uStops.w, which only the
hop sets), and Tavi has no hop before S14.

Usage: python3 -I lab/final-run/prove-shots.py   (from the film's root)
"""
import json
import os
import sys

OLD = 'lab/final-run/shots-A'
NEW = 'merc/shots'
OLD_TALK = 'lab/final-run/before-B/merc/talk'
LATE = ('s12', 's13', 's14')


def bias_at(bias, t):
    if t <= bias[0]['t']:
        b = bias[0]
        return (b.get('yaw', 0), b.get('lookX', 0), b.get('lookY', 0))
    for a, b in zip(bias, bias[1:]):
        if t < b['t']:
            u = (t - a['t']) / (b['t'] - a['t'])
            e = u * u * (3 - 2 * u)
            return tuple(a.get(k, 0) + (b.get(k, 0) - a.get(k, 0)) * e for k in ('yaw', 'lookX', 'lookY'))
    b = bias[-1]
    return (b.get('yaw', 0), b.get('lookX', 0), b.get('lookY', 0))


def arcs_at(arcs, t):
    if not arcs:
        return 1
    if t <= arcs[0]['t']:
        return arcs[0]['v']
    for a, b in zip(arcs, arcs[1:]):
        if t < b['t']:
            return a['v'] + (b['v'] - a['v']) * ((t - a['t']) / (b['t'] - a['t']))
    return arcs[-1]['v']


def env_text(path, old):
    if path.startswith('merc/talk/'):
        p = os.path.join(OLD_TALK if old else 'merc/talk', os.path.basename(path))
    else:
        p = path                      # assets/voice/<id>.env.json: only the six were re-imported
    return open(p).read()


bad = 0
for name in sorted(os.listdir(OLD)):
    o = json.load(open(os.path.join(OLD, name)))
    n = json.load(open(os.path.join(NEW, name)))
    pid = o['id']
    problems = []
    for k in sorted(set(o) | set(n)):
        if k in ('duration', 'chunks', 'cues', 'voice', 'arcs', 'bias', 'light'):
            continue
        if o.get(k) != n.get(k):
            problems.append(f'setting {k}: {o.get(k)!r} -> {n.get(k)!r}')
    early_o = [c for c in o.get('chunks', []) if not c['scene'].startswith(LATE)]
    early_n = [c for c in n.get('chunks', []) if not c['scene'].startswith(LATE)]
    if early_o != early_n:
        problems.append(f'S1 to S11 chunks differ: {early_o} vs {early_n}')
    if early_o:
        frames = [f for c in early_o for f in range(c['from'], c['to'] + 1)]
    else:                              # an unchunked pass (m01): its whole span
        frames = list(range(0, int(round(o['duration'] * o['fps'])) + 1))
    fps = o['fps']
    tmax = max(frames) / fps
    co = [c for c in o['cues'] if c['t'] <= tmax + 1e-9]
    cn = [c for c in n['cues'] if c['t'] <= tmax + 1e-9]
    if co != cn:
        i = next((j for j, (a, b) in enumerate(zip(co, cn)) if a != b), min(len(co), len(cn)))
        problems.append(f'cues differ from #{i}: {co[i:i+2]} vs {cn[i:i+2]}')
    worst_b = worst_a = 0.0
    for f in frames:
        t = f / fps
        if o.get('bias'):
            bo, bn = bias_at(o['bias'], t), bias_at(n['bias'], t)
            worst_b = max(worst_b, max(abs(x - y) for x, y in zip(bo, bn)))
        worst_a = max(worst_a, abs(arcs_at(o.get('arcs', []), t) - arcs_at(n.get('arcs', []), t)))
    if worst_b > 0 or worst_a > 0:
        problems.append(f'bias differs by {worst_b:.2e}, arcs by {worst_a:.2e} on an S1 to S11 frame')
    vo = [v for v in o.get('voice', []) if v.get('offset', 0) <= tmax + 1e-9]
    vn = [v for v in n.get('voice', []) if v.get('offset', 0) <= tmax + 1e-9]
    if vo != vn:
        problems.append(f'voice entries differ: {len(vo)} vs {len(vn)}')
    else:
        for v in vo:
            if 'env' in v and env_text(v['env'], True) != env_text(v['env'], False):
                problems.append(f'envelope {v["env"]} differs')
    note = f"light {o.get('light')} -> {n.get('light')}" if o.get('light') != n.get('light') else 'light same'
    late = [(c['id'], c['from'], c['to'], c['size']) for c in n.get('chunks', []) if c['scene'].startswith(LATE)]
    print(f'{pid}: {len(frames)} S1 to S11 frames (to shot time {tmax:.3f}), {len(co)} cues, {len(vo)} voice entries; '
          f'{"SAME" if not problems else "DIFFERS"}; {note}; duration {o["duration"]} -> {n["duration"]}; late chunks {late}')
    for p in problems:
        print('   ', p)
    bad += bool(problems)
print('every S1 to S11 frame proved the same' if not bad else f'{bad} pass(es) differ')
sys.exit(1 if bad else 0)
