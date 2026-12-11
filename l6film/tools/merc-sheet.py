"""The hosts' passes' contact sheet (Lesson 6): stills of the moments the brief names, decoded from the
rendered WebMs (alpha kept) and shown as the scenes will show them (Tavi mirrored, over the room's
obsidian), and a row that stands the hosts on the floor at y 840 by merc/PASSES.md's rules (the
feet line, the mirror, the root cancelled on a hop), so the placement numbers are tested on the
picture.

  python3 -I tools/merc-sheet.py            writes merc/review/contact-sheet.png
  python3 -I tools/merc-sheet.py --hops     writes merc/review/hops.png, the two hops frame by frame

Times are film times on the voiced clock, read from the cues where a moment is anchored to one.
Uses ffmpeg (libvpx-vp9, to keep the alpha), numpy and PIL (the system python3): run it through the
heavy helper. It leaves no __pycache__ in tools/.
"""
import importlib.util
import json
import math
import os
import subprocess
import sys

sys.dont_write_bytecode = True

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
C = json.load(open(os.path.join(ROOT, 'cues.json')))['cues']
_sj = open(os.path.join(ROOT, 'assets/scenes.js')).read()
SC = json.loads(_sj[_sj.index('=') + 1:].strip().rstrip(';'))
BG = np.array([13, 17, 23], dtype=np.float32)
INK = (230, 237, 243)
INK2 = (139, 148, 158)
FONT = os.path.join(ROOT, 'assets/fonts/Outfit-wght.ttf')
_spec = importlib.util.spec_from_file_location('merc_passes', os.path.join(HERE, 'merc-passes.py'))
_mp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mp)
SOLE = _mp.sole_line()   # merc/PASSES.md's feet line, measured on the dumped frames
PXU = 0.4353       # shown px per world unit per px of the shown frame


def cue(cid, edge='start', off=0.0):
    return C[cid][edge] + off


def word(cid, w, off=0.0):
    """Film time of a line's word (its first occurrence)."""
    return next(s for x, s, e in C[cid]['words'] if x.strip('.,?!:;"').lower() == w.lower()) + off


def shot(pid):
    return json.load(open(os.path.join(ROOT, 'merc', 'shots', pid + '.json')))


_FRAMES = {}   # (chunk, frame in the chunk) -> RGBA float array, as decoded
_WANT = {}     # chunk -> the frames asked for, so one ffmpeg run a chunk serves every still


def locate(pid, t):
    """(the shot, the chunk or pass that holds film time t, the frame's index in it)."""
    s = shot(pid)
    n = round(s['duration'] * s['fps'])
    f = min(n - 1, max(0, round((t - s['filmStart']) * s['fps'])))
    src, first = s['id'], 0
    if s.get('chunks'):
        scene = next((k for k, v in SC.items() if v['start'] <= t < v['end']), None)
        fits = [c for c in s['chunks'] if c['from'] <= f <= c['to']]
        c = next((c for c in fits if c['scene'] == scene), fits[0])
        src, first = c['id'], c['from']
    return s, src, f - first


def want(pid, t):
    s, src, k = locate(pid, t)
    _WANT.setdefault(src, set()).add(k)


def decode(src):
    side = json.load(open(os.path.join(ROOT, 'assets', 'merc', src + '-merc.json')))
    w, h = side['drawn']
    ks = sorted(_WANT.get(src, ()))
    ks = [k for k in ks if (src, k) not in _FRAMES]
    if not ks:
        return
    sel = '+'.join(f'eq(n\\,{k})' for k in ks)
    raw = subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-c:v', 'libvpx-vp9',
                          '-i', os.path.join(ROOT, 'assets', 'merc', src + '-merc.webm'),
                          '-vf', f'select={sel}', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'],
                         capture_output=True, check=True).stdout
    n = w * h * 4
    assert len(raw) == n * len(ks), (src, ks, len(raw))
    for i, k in enumerate(ks):
        _FRAMES[(src, k)] = np.frombuffer(raw[i * n:(i + 1) * n], dtype=np.uint8).reshape(h, w, 4).astype(np.float32) / 255


def grab(pid, t):
    """(RGBA float array 0..1 of the drawn square, root [x, y], label of the source) at film time t."""
    s, src, k = locate(pid, t)
    _WANT.setdefault(src, set()).add(k)
    decode(src)
    img = _FRAMES[(src, k)]
    side = json.load(open(os.path.join(ROOT, 'assets', 'merc', src + '-merc.json')))
    if s.get('mirror'):
        img = img[:, ::-1]
    return img, side['root'][k], f'{src} f{k}'


def over(img, size):
    """The straight-alpha frame over the obsidian, scaled to size x size."""
    a = img[..., 3:4]
    rgb = img[..., :3] * 255 * a + BG * (1 - a)
    return Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).resize((size, size), Image.LANCZOS)


def place(canvas, img, root, fx, S, dx=0.0):
    """Stand a frame on the floor at (fx, 840) at shown size S (merc/PASSES.md), cancelling the root's x."""
    rgba = Image.fromarray((img * 255).clip(0, 255).astype(np.uint8), 'RGBA').resize((S, S), Image.LANCZOS)
    left = fx - 0.5 * S + dx - (root[0] * PXU * S if root else 0)
    top = 840 - SOLE * S
    canvas.alpha_composite(rgba, (round(left), round(top)))


def main():
    font = lambda px: ImageFont.truetype(FONT, px)
    f_h, f_l, f_s = font(26), font(16), font(13)
    for v in (f_h, f_l, f_s):
        try:
            v.set_variation_by_axes([600])
        except Exception:
            pass
    sb, so = shot('m-blue'), shot('m-orange')
    hops = [c['t'] + sb['filmStart'] for c in sb['cues'] if c['state'] == 'hop']
    # Tavi's leap in, then her end-card landing: a `celebrate` cycle, or in the final passes a `hop` (LEAD-ANSWERS 136
    # item 6; the hop's top is 0.12 + 0.41 / 2 in, the celebrate's 0.15 + 0.43 / 2)
    _ends = [c for c in so['cues'] if c['state'] in ('celebrate', 'hop')]
    leap_o, tavi_hop = (c['t'] + so['filmStart'] for c in (_ends[0], _ends[-1]))
    hop_top = 0.325 if _ends[-1]['state'] == 'hop' else 0.365
    leap_b = next(c['t'] + sb['filmStart'] for c in sb['cues'] if c['state'] == 'celebrate')
    # the last frame rendered: the end card's chunk runs past the film's last frame
    last = lambda pid: shot(pid)['filmStart'] + max(c['to'] for c in shot(pid)['chunks']) / shot(pid)['fps']
    end_o, end_b = last('m-orange'), last('m-blue')
    mid = lambda cid, k=0.5: C[cid]['start'] + k * C[cid]['dur']
    rows = [
        ('The leaps (Tavi before the recall, Merc in q0), and Tavi\'s turn to the voice (4a)', [
            ('m-orange', leap_o + 0.365, 'Tavi leaps in: the top', 'b4a - 1.38 + 0.37'),
            ('m-orange', leap_o + 0.95, 'Tavi settled', 'b4a - 0.42'),
            ('m-orange', cue('b4a', 'start', 0.23), 'The turn: leaning in', 'b4a + 0.23'),
            ('m-orange', cue('b4a', 'start', 0.40), 'The turn: one eye shut', 'b4a + 0.40'),
            ('m-orange', cue('b4a', 'start', 1.5), 'Idle, turned to the stairs', 'b4a + 1.5'),
            ('m-orange', cue('q0', 'start', 0.9), 'Tavi idle through q0', 'q0 + 0.9'),
            ('m-blue', leap_b + 0.365, 'Merc leaps in: the top', 'b5 - 1.38 + 0.37'),
            ('m-blue', leap_b + 0.95, 'Merc settled', 'b5 - 0.42'),
            ('m-blue', cue('b5', 'start', 0.5), 'Merc talks b5', 'b5 + 0.5'),
            ('m-orange', cue('b5', 'start', 0.5), 'Tavi listens (b5), no arcs', 'b5 + 0.5'),
        ]),
        ('S1, the corner pair at 300: talking, listening, the hold, the slide-out', [
            ('m01-blue', cue('b1', 'start', 1.0), 'Merc talks (b1)', 'b1 + 1.0'),
            ('m01-orange', cue('b1', 'start', 1.0), 'Tavi listens (b1), no arcs', 'b1 + 1.0'),
            # on a word: o1 + 2.0 fell in the line's own pause after "changes,", mouth shut
            ('m01-orange', word('o1', 'different', 0.15), 'Tavi talks (o1)', 'o1 "different" + 0.15'),
            ('m01-blue', word('o1', 'different', 0.15), 'Merc listens (o1), no arcs', 'o1 "different" + 0.15'),
            ('m01-blue', mid('predict'), 'predict: Merc idle, no arcs', 'predict + 1.0'),
            ('m01-orange', mid('predict'), 'predict: Tavi idle, no arcs', 'predict + 1.0'),
            ('m01-blue', mid('lift'), 'lift: Merc idle', 'lift + 0.7'),
            ('m01-orange', cue('line-fs', 'start', 2.2), 'Tavi idle through line-fs', 'line-fs + 2.2'),
            ('m01-blue', cue('hook', 'start', 0.3), 'Merc in the slide-out', 'hook + 0.3'),
            ('m01-orange', cue('hook', 'start', 0.3), 'Tavi in the slide-out', 'hook + 0.3'),
        ]),
        ('Sung by Merc, arcs on: the cold open and chapters 1 to 3', [
            ('m01-blue', cue('line-c', 'start', 2.2), 'line-c', 'line-c + 2.2'),
            ('m01-blue', cue('line-fs', 'start', 2.2), 'line-fs', 'line-fs + 2.2'),
            ('m-blue', cue('shape', 'start', 2.2), 'shape', 'shape + 2.2'),
            ('m-blue', cue('lines-c', 'start', 2.2), 'lines-c: line 1', 'lines-c + 2.2'),
            ('m-blue', cue('lines-c', 'start', 6.2), 'lines-c: line 2', 'lines-c + 6.2'),
            ('m-blue', cue('fifth', 'start', 1.1), 'fifth: the G', 'fifth + 1.1'),
            ('m-blue', cue('tone', 'start', 0.3), 'tone: the A', 'tone + 0.3'),
            ('m-blue', cue('semitone', 'start', 1.1), 'semitone: the E', 'semitone + 1.1'),
            ('m-blue', cue('line-e', 'start', 2.2), 'line-e', 'line-e + 2.2'),
            ('m-blue', cue('line-a', 'start', 2.2), 'line-a', 'line-a + 2.2'),
        ]),
        ('Sung by Merc, arcs on: chapters 4 and 5 and the recap; Tavi idle beside him', [
            ('m-blue', cue('compare', 'start', 2.2), 'compare: the tune', 'compare + 2.2'),
            ('m-blue', cue('compare', 'start', 6.8), 'compare: the swap', 'compare + 6.8'),
            ('m-orange', cue('compare', 'start', 6.8), 'Tavi idle through compare', 'compare + 6.8'),
            ('m-blue', cue('swapped', 'start', 2.2), 'swapped', 'swapped + 2.2'),
            ('m-blue', cue('fifth-2', 'start', 0.3), 'fifth-2: the C', 'fifth-2 + 0.3'),
            ('m-blue', cue('auld', 'start', 2.2), 'auld', 'auld + 2.2'),
            ('m-blue', cue('fourth-fifth', 'start', 1.1), 'fourth-fifth: the F', 'fourth-fifth + 1.1'),
            ('m-blue', cue('fourth-fifth', 'start', 3.2), 'fourth-fifth: the G', 'fourth-fifth + 3.2'),
            ('m-blue', cue('fourth-q', 'start', 1.1), 'fourth-q: the F', 'fourth-q + 1.1'),
            ('m-blue', cue('swapped-q', 'start', 2.2), 'swapped-q', 'swapped-q + 2.2'),
        ]),
        ('The octave, each on their own A, and the turn, sung together (arcs on both)', [
            ('m-blue', cue('octave', 'start', 0.4), 'octave: Merc sings A3', 'octave + 0.4'),
            ('m-orange', cue('octave', 'start', 0.4), 'Tavi idle, no arcs', 'octave + 0.4'),
            ('m-orange', cue('octave', 'start', 1.35), 'octave: Tavi sings A4', 'octave + 1.35'),
            ('m-blue', cue('octave', 'start', 1.35), 'Merc idle, no arcs', 'octave + 1.35'),
            ('m-blue', cue('sing-d', 'start', 2.0), 'sing-d: Merc', 'sing-d + 2.0'),
            ('m-orange', cue('sing-d', 'start', 2.0), 'sing-d: Tavi', 'sing-d + 2.0'),
            ('m-blue', cue('count-d', 'start', 0.4), 'count-d: Merc', 'count-d + 0.4'),
            ('m-orange', cue('count-d', 'start', 0.4), 'count-d: Tavi', 'count-d + 0.4'),
            ('m-blue', cue('sing-f', 'start', 2.0), 'sing-f: Merc', 'sing-f + 2.0'),
            ('m-orange', cue('sing-f', 'start', 2.0), 'sing-f: Tavi', 'sing-f + 2.0'),
        ]),
        ('count-f, sung together; then the judging holds and the viewer\'s turns: both idle, no arcs, never listen', [
            ('m-blue', cue('count-f', 'start', 0.4), 'count-f: Merc', 'count-f + 0.4'),
            ('m-orange', cue('count-f', 'start', 0.4), 'count-f: Tavi', 'count-f + 0.4'),
            ('m-blue', mid('turn-d'), 'turn-d: Merc idle', 'turn-d + 2.4'),
            ('m-orange', mid('turn-d'), 'turn-d: Tavi idle', 'turn-d + 2.4'),
            ('m-blue', mid('q-jumps'), 'q-jumps: Merc idle', 'q-jumps + 0.75'),
            ('m-orange', mid('q-jumps'), 'q-jumps: Tavi idle', 'q-jumps + 0.75'),
            ('m-blue', mid('rest'), 'rest: Merc idle', 'rest + 2.0'),
            ('m-orange', mid('rest'), 'rest: Tavi idle', 'rest + 2.0'),
            ('m-blue', mid('q3'), 'q3: Merc idle', 'q3 + 0.9'),
            ('m-orange', mid('q3'), 'q3: Tavi idle', 'q3 + 0.9'),
        ]),
        ('The hops in the break, the end card, the last frame past the end', [
            ('m-blue', hops[0] - 0.2, 'Merc before the hops', 'break + 0.40'),
            ('m-blue', hops[0] + 0.325, 'Hop 1: the top, no stop marks', 'hop 1 + 0.33'),
            ('m-blue', hops[1] + 0.325, 'Hop 2: the top', 'hop 2 + 0.33'),
            ('m-blue', hops[1] + 0.7, 'Merc landed', 'hop 2 + 0.70'),
            ('m-orange', hops[0] + 0.325, 'Tavi idle through the hops', 'hop 1 + 0.33'),
            ('m-blue', word('b48', 'Practise', 0.2), 'Merc says "Practise it."', 'b48 "Practise" + 0.2'),
            ('m-orange', tavi_hop + hop_top, 'Tavi hops left: the top', f'end + 0.05 + {hop_top:.2f}'),
            ('m-blue', tavi_hop + hop_top, 'Merc idle as he grows', f'end + 0.05 + {hop_top:.2f}'),
            ('m-blue', end_b, 'Merc, the last frame', 'past the end'),
            ('m-orange', end_o, 'Tavi, the last frame', 'past the end'),
        ]),
        ('A long listen: Tavi through b27 (10.9 s): 3 s of `listen`, then idle with her eyes held on Merc', [
            ('m-blue', cue('b27', 'start', 1.5), 'Merc talks b27', 'b27 + 1.5'),
            ('m-orange', cue('b27', 'start', 1.5), 'Tavi listens: the wink', 'b27 + 1.5'),
            ('m-orange', cue('b27', 'start', 2.9), 'Still listening', 'b27 + 2.9'),
            ('m-orange', cue('b27', 'start', 3.6), 'Idle, eyes open on Merc', 'b27 + 3.6'),
            ('m-orange', cue('b27', 'start', 5.65), 'Idle: the away glance held', 'b27 + 5.65'),
            ('m-orange', cue('b27', 'start', 8.4), 'Idle: the glance toward him', 'b27 + 8.4'),
            ('m-orange', cue('b28', 'start', 1.0), 'Next line: the wink again', 'b28 + 1.0'),
            ('m-blue', cue('o7', 'start', 1.5), 'Merc listens (o7), no arcs', 'o7 + 1.5'),
            ('m-orange', cue('o7', 'start', 1.5), 'Tavi talks o7', 'o7 + 1.5'),
            ('m-blue', cue('o7', 'start', 4.0), 'Merc idle, eyes on Tavi', 'o7 + 4.0'),
        ]),
    ]
    for _, cells in rows:                       # one decode a chunk serves every still below
        for pid, t, _, _ in cells:
            want(pid, t)
    CELL, LAB, PAD = 200, 64, 22
    cols = max(len(r[1]) for r in rows)
    W = PAD + cols * (CELL + PAD)
    n_place = 5
    tw0 = (W - PAD * (n_place + 1)) // n_place
    place_h = round(tw0 * 1080 / 1920) + 30
    zoom_h = 330
    H = PAD + sum(36 + CELL + LAB + PAD for _ in rows) + 36 + place_h + 36 + zoom_h + PAD + 30
    sheet = Image.new('RGB', (W, H), (22, 27, 34))
    d = ImageDraw.Draw(sheet)
    y = PAD
    for title, cells in rows:
        d.text((PAD, y + 4), title, font=f_h, fill=INK)
        y += 36
        for i, (pid, t, lab, anchor) in enumerate(cells):
            img, root, src = grab(pid, t)
            x = PAD + i * (CELL + PAD)
            sheet.paste(over(img, CELL), (x, y))
            d.text((x, y + CELL + 4), lab, font=f_l, fill=INK)
            d.text((x, y + CELL + 24), f'{t:.2f} ({anchor})', font=f_s, fill=INK2)
            d.text((x, y + CELL + 41), src, font=f_s, fill=INK2)
        y += CELL + LAB + PAD
    # placement: whole frames at 1920 x 1080, scaled to fit, the floor line at y 840
    d.text((PAD, y + 4), 'Placement by PASSES.md: feet at y 840 (the line), Tavi mirrored, the hop\'s root cancelled', font=f_h, fill=INK)
    y += 36
    # the carry's share at the hop's top: 0.205 s into its 0.41 s in the air, power1.in
    scenes = [
        ('S1, corners at 300: (110, 840), (1800, 840)', [('m01-blue', 110, 300, 0), ('m01-orange', 1800, 300, 0)], word('o1', 'different', 0.15)),
        ('S7, small at 240: (100, 840), (1820, 840), singing', [('m-blue', 100, 240, 0), ('m-orange', 1820, 240, 0)], cue('line-e', 'start', 2.2)),
        ('S11, corners at 300, both singing', [('m-blue', 110, 300, 0), ('m-orange', 1800, 300, 0)], cue('sing-d', 'start', 2.0)),
        ('Hop 1 at its top, carried a quarter of the way', [('m-blue', 110 + 590 * 0.25, 300, 0), ('m-orange', 1800, 300, 0)], hops[0] + 0.325),
        ('S14 at 400: (1290, 840), (1610, 840)', [('m-blue', 1290, 400, 0), ('m-orange', 1610, 400, 0)], end_o - 1.0),
    ]
    for _, hosts, t in scenes:
        for pid, _, _, _ in hosts:
            want(pid, t)
    tw = (W - PAD * (len(scenes) + 1)) // len(scenes)
    th = round(tw * 1080 / 1920)
    full = []
    for i, (lab, hosts, t) in enumerate(scenes):
        frame = Image.new('RGBA', (1920, 1080), (13, 17, 23, 255))
        fd = ImageDraw.Draw(frame)
        fd.line([(0, 840), (1920, 840)], fill=(88, 166, 255, 255), width=2)
        for pid, fx, S, dx in hosts:
            img, root, _ = grab(pid, t)
            place(frame, img, root, fx, S, dx)
        full.append(frame)
        x = PAD + i * (tw + PAD)
        sheet.paste(frame.convert('RGB').resize((tw, th), Image.LANCZOS), (x, y))
        d.text((x, y + th + 4), f'{lab} · {t:.2f}', font=f_s, fill=INK2)
    y += place_h
    # the feet on the line at full size: 1:1 crops of the placed frames round each feet point
    d.text((PAD, y + 4), 'The feet on y 840 at 1:1 (the blue line is y 840)', font=f_h, fill=INK)
    y += 36
    crops = [(0, 110, 'S1 Merc, 300'), (0, 1800, 'S1 Tavi, 300, mirrored'), (1, 100, 'Small Merc, 240'),
             (1, 1820, 'Small Tavi, 240, mirrored'), (4, 1290, 'S14 Merc, 400'), (4, 1610, 'S14 Tavi, 400, mirrored')]
    cw = (W - PAD * (len(crops) + 1)) // len(crops)
    for i, (k, fx, lab) in enumerate(crops):
        x = PAD + i * (cw + PAD)
        x0 = min(1920 - cw, max(0, fx - cw // 2))     # inside the frame, so a corner host is not padded
        box = (x0, 840 - 220, x0 + cw, 840 + 70)
        sheet.paste(full[k].convert('RGB').crop(box), (x, y))
        d.text((x, y + 294), lab, font=f_s, fill=INK2)
    y += zoom_h
    d.text((PAD, y), f'Stills decoded from assets/merc/*.webm ({shot("m-blue")["fps"]} fps passes on the {'final' if shot("m-blue").get("profile") == "final" else 'scratch'} clock), over #0d1117; generated by tools/merc-sheet.py',
           font=f_s, fill=INK2)
    os.makedirs(os.path.join(ROOT, 'merc', 'review'), exist_ok=True)
    out = os.path.join(ROOT, 'merc', 'review', 'contact-sheet.png')
    sheet.crop((0, 0, W, y + 24)).save(out)
    print(out, sheet.size)


def hops_sheet():
    """merc/review/hops.png: the two hops through `break`, frame by frame, each a whole frame with
    Merc placed as a scene places him (PASSES.md): the box at the scene's x (110, then carried to 700
    and to 1290 through each hop's 0.41 s in the air, power1.in), the renderer's root x cancelled from
    the chunk's sidecar, the feet on y 840; Tavi in her corner."""
    font = ImageFont.truetype(FONT, 15)
    s = shot('m-blue')
    hops = [c['t'] + s['filmStart'] for c in s['cues'] if c['state'] == 'hop']
    beat = C['break']['start']
    def x_at(t):
        x = 110.0
        for h, (a, b) in zip(hops, ((110, 700), (700, 1290))):
            u = min(1.0, max(0.0, (t - (h + 0.12)) / 0.41))
            if t >= h + 0.12:
                x = a + (b - a) * u * u
        return x
    offs = [0.0, 0.3, 0.6, 0.72, 0.93, 1.13, 1.25, 1.37, 1.57, 1.78, 1.91, 2.2, 2.6]
    for off in offs:                            # one decode a chunk
        want('m-blue', beat + off)
        want('m-orange', beat + off)
    tw, th = 480, 270
    cols = 4
    rows = math.ceil(len(offs) / cols)
    sheet = Image.new('RGB', (cols * (tw + 14) + 14, rows * (th + 40) + 60), (22, 27, 34))
    d = ImageDraw.Draw(sheet)
    d.text((14, 12), f'Merc\'s hops in `break` ({beat:.2f} to {C["break"]["end"]:.2f}): placed as a scene places him, root cancelled; the line is y 840',
           font=ImageFont.truetype(FONT, 20), fill=INK)
    for i, off in enumerate(offs):
        t = beat + off
        frame = Image.new('RGBA', (1920, 1080), (13, 17, 23, 255))
        fd = ImageDraw.Draw(frame)
        fd.line([(0, 840), (1920, 840)], fill=(88, 166, 255, 255), width=2)
        for x in (110, 700, 1290):
            fd.line([(x, 850), (x, 870)], fill=(139, 148, 158, 255), width=2)
        img, root, src = grab('m-blue', t)
        place(frame, img, root, x_at(t), 300)
        img2, root2, _ = grab('m-orange', t)
        place(frame, img2, root2, 1800, 300)
        cx, cy = 14 + (i % cols) * (tw + 14), 50 + (i // cols) * (th + 40)
        sheet.paste(frame.convert('RGB').resize((tw, th), Image.LANCZOS), (cx, cy))
        state = [c['state'] for c in s['cues'] if c['t'] + s['filmStart'] <= t + 1e-9][-1]
        d.text((cx, cy + th + 4), f'break + {off:.2f} ({t:.2f}): {state}, box x {x_at(t):.0f}, root x {root[0]:+.3f} · {src}', font=font, fill=INK2)
    os.makedirs(os.path.join(ROOT, 'merc', 'review'), exist_ok=True)
    out = os.path.join(ROOT, 'merc', 'review', 'hops.png')
    sheet.save(out)
    print(out, sheet.size)


if __name__ == '__main__':
    hops_sheet() if '--hops' in sys.argv else main()
