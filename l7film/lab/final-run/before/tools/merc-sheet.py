"""The hosts' passes' contact sheet (Lesson 7): stills of the moments the brief names, decoded from the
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
_bspec = importlib.util.spec_from_file_location('board_clock', os.path.join(HERE, 'board-clock.py'))
_bc = importlib.util.module_from_spec(_bspec)
_bspec.loader.exec_module(_bc)
board = lambda t: _bc.where(t)[0]   # a storyboard time on the voiced clock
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


def place(canvas, img, root, fx, S, dx=0.0, lift=0.0):
    """Stand a frame on the floor at (fx, 840) at shown size S (merc/PASSES.md), cancelling the root's x; `lift`
    raises it (a hop's arc, L.HOSTS.hopLift)."""
    rgba = Image.fromarray((img * 255).clip(0, 255).astype(np.uint8), 'RGBA').resize((S, S), Image.LANCZOS)
    left = fx - 0.5 * S + dx - (root[0] * PXU * S if root else 0)
    top = 840 - SOLE * S - lift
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
    leap_o, tavi_hop = [c['t'] + so['filmStart'] for c in so['cues'] if c['state'] == 'celebrate']
    leap_b = next(c['t'] + sb['filmStart'] for c in sb['cues'] if c['state'] == 'celebrate')
    # the last frame rendered: the end card's chunk runs past the film's last frame
    last = lambda pid: shot(pid)['filmStart'] + max(c['to'] for c in shot(pid)['chunks']) / shot(pid)['fps']
    end_o, end_b = last('m-orange'), last('m-blue')
    mid = lambda cid, k=0.5: C[cid]['start'] + k * C[cid]['dur']
    slide = cue('o2', 'end', 0.10)
    look2 = board(323.61)                       # the second ring's fill: Tavi's second look to the care card

    def ridden(pid, cid, name, other, facing):
        o = 'm-orange' if pid == 'm-blue' else 'm-blue'
        who = 'Tavi' if o == 'm-orange' else 'Merc'
        # the breath in: 0.055 s after its first frame (the sound's start - 0.3), where the first critic found a
        # talker's arcs still on (80.20, 135.70, 375.90, 384.70); fix round 01 takes them out by that first frame
        return [(pid, cue(cid, 'start', -0.245), f'{name}: the breath in, no arcs', f'{cid} - 0.245'),
                (pid, cue(cid, 'start', 1.4), f'{name}: the rise', f'{cid} + 1.4'),
                (pid, cue(cid, 'start', 3.0), f'{name}: the turn', f'{cid} + 3.0'),
                (pid, cue(cid, 'start', 4.6), f'{name}: the fall', f'{cid} + 4.6'),
                (o, cue(cid, 'start', 3.0), f'{who} idle{facing}, no arcs', f'{cid} + 3.0')]

    rows = [
        ('S1, right of the column at 300: frame 0 (Merc turned to Tavi), Tavi\'s turn to Merc (0.15 to 0.55), the lines, the slide-out', [
            ('m01-blue', 0.0, 'Frame 0: Merc, turned to Tavi', 'frame 0'),
            ('m01-orange', 0.0, 'Frame 0: Tavi, to the column', 'frame 0'),
            ('m01-orange', board(0.35), 'Tavi\'s turn: halfway', 'the board\'s 0.35'),
            ('m01-orange', board(0.57), 'Tavi turned to Merc', 'the board\'s 0.57'),
            ('m01-orange', cue('o1', 'start', 1.15), 'Tavi talks (o1), to Merc', 'o1 + 1.15'),
            ('m01-blue', cue('o1', 'start', 1.15), 'Merc listens (o1), no arcs', 'o1 + 1.15'),
            ('m01-blue', cue('b1', 'start', 1.0), 'Merc talks (b1), to the column', 'b1 + 1.0'),
            ('m01-orange', cue('b1', 'start', 1.0), 'Tavi listens (b1), no arcs', 'b1 + 1.0'),
            ('m01-blue', slide + 0.3, 'Merc in the slide-out', 'o2 end + 0.40'),
            ('m01-orange', slide + 0.3, 'Tavi slides out, turned right', 'o2 end + 0.40'),
        ]),
        ('The leaps as the title leaves (both from `title` + 2.745), then the corner pair at 300; in the air the pass has no floor light, the kit draws it', [
            ('m-blue', leap_b + 0.365, 'Merc leaps in: the top', 'leap + 0.37'),
            ('m-blue', leap_b + 0.8, 'Merc settled', 'leap + 0.80'),
            ('m-orange', leap_o + 0.365, 'Tavi leaps in: the top', 'leap + 0.37'),
            ('m-orange', leap_o + 0.8, 'Tavi settled', 'leap + 0.80'),
            ('m-blue', cue('b5', 'start', 0.6), 'Merc talks b5', 'b5 + 0.6'),
            ('m-orange', cue('b5', 'start', 0.6), 'Tavi listens (b5), no arcs', 'b5 + 0.6'),
            ('m-orange', cue('b5', 'start', 5.0), 'Tavi idle, eyes held on Merc', 'b5 + 5.0'),
            ('m-orange', cue('o3', 'start', 0.5), 'Tavi talks o3', 'o3 + 0.5'),
            ('m-blue', cue('o3', 'start', 0.5), 'Merc listens (o3), no arcs', 'o3 + 0.5'),
            ('m-blue', mid('q0'), 'q0: Merc idle, no arcs', 'q0 + 0.9'),
        ]),
        ('The tune (S1): a breath in, then sung with the arcs on. The siren on "oo" (S5): ridden, the mouth open', [
            ('m01-blue', cue('twinkle-col', 'start', -0.1), 'The tune: the breath in, no arcs', 'twinkle-col - 0.1'),
            ('m01-blue', cue('twinkle-col', 'start', 0.25), 'The tune: its first note', 'twinkle-col + 0.25'),
            ('m01-blue', cue('twinkle-col', 'start', 2.25), 'The tune: its fifth note', 'twinkle-col + 2.25'),
            ('m01-blue', cue('twinkle-col', 'start', 3.5), 'The tune: its last note', 'twinkle-col + 3.5'),
            ('m01-orange', cue('twinkle-col', 'start', 2.25), 'Tavi idle, to the column, no arcs', 'twinkle-col + 2.25'),
            *ridden('m-blue', 'siren', 'siren', 'm-orange', ''),
        ]),
        ('The lip trill (S6, `buzz`: the lips flutter) and the "ng" (the hum\'s closed smile), rendered at 300, shown at 240', [
            *ridden('m-blue', 'siren-trill', 'trill', 'm-orange', ''),
            *ridden('m-blue', 'siren-ng', '"ng"', 'm-orange', ''),
        ]),
        ('The two models, in turn (S11): each breathes in and rides; the other idles, turned to the guide', [
            *ridden('m-blue', 'model-merc', 'Merc\'s model', 'm-orange', ', to the guide'),
            *ridden('m-orange', 'model-tavi', 'Tavi\'s model', 'm-blue', ', to the guide'),
        ]),
        ('No singer (`climb`, `band-notes`) and the pauses: both idle, no arcs. The viewer\'s turn: both still, never listen', [
            ('m-blue', mid('climb'), 'climb: Merc idle', 'climb + 3.5'),
            ('m-orange', mid('climb'), 'climb: Tavi idle', 'climb + 3.5'),
            ('m-blue', mid('band-notes'), 'band-notes: Merc idle', 'band-notes + 1.5'),
            ('m-orange', mid('band-notes'), 'band-notes: Tavi idle', 'band-notes + 1.5'),
            ('m01-blue', mid('predict'), 'predict: Merc idle', 'predict + 1.0'),
            ('m01-orange', mid('predict'), 'predict: Tavi idle', 'predict + 1.0'),
            ('m-blue', cue('turn', 'start', 1.5), 'turn: Merc still, to the guide', 'turn + 1.5'),
            ('m-orange', cue('turn', 'start', 1.5), 'turn: Tavi still, to the guide', 'turn + 1.5'),
            ('m-blue', cue('turn', 'start', 6.5), 'turn: Merc, later', 'turn + 6.5'),
            ('m-orange', cue('turn', 'start', 6.5), 'turn: Tavi, later', 'turn + 6.5'),
        ]),
        ('Sing it: Merc to the viewer through b31, Tavi\'s look on the guide and to the care card; b38 and `breathe`, both to the viewer', [
            ('m-blue', cue('b31', 'start', 2.0), 'Merc talks b31, to the viewer', 'b31 + 2.0'),
            ('m-orange', look2 - 0.15, 'Tavi: her look rests on the guide', 'the second fill - 0.15'),
            ('m-orange', look2 + 0.45, 'Tavi looks to the care card', 'the second fill + 0.45'),
            ('m-orange', look2 + 1.2, 'and back to the guide', 'the second fill + 1.2'),
            ('m-blue', cue('b38', 'start', 1.5), 'b38: Merc, to the viewer', 'b38 + 1.5'),
            ('m-orange', cue('b38', 'start', 1.5), 'b38: Tavi, to the viewer', 'b38 + 1.5'),
            ('m-blue', cue('breathe', 'start', 0.0), 'breathe: Merc, its first frame', 'breathe + 0.0'),
            ('m-blue', cue('breathe', 'start', 0.7), 'breathe: Merc, risen', 'breathe + 0.7'),
            ('m-orange', cue('breathe', 'start', 0.0), 'breathe: Tavi, its first frame', 'breathe + 0.0'),
            ('m-orange', cue('breathe', 'end', -0.07), 'breathe: Tavi, risen', 'breathe + 1.03'),
        ]),
        ('The hops before b53, the end card, the last frame past the end; in a hop\'s air the floor light is the kit\'s', [
            ('m-blue', hops[0] - 0.1, 'Merc before the hops', 'hop 1 - 0.10'),
            ('m-blue', hops[0] + 0.325, 'Hop 1: the top, no dotted arc', 'hop 1 + 0.33'),
            ('m-blue', hops[1] + 0.325, 'Hop 2: the top', 'hop 2 + 0.33'),
            ('m-blue', hops[1] + 0.63, 'Merc landed', 'hop 2 + 0.63'),
            ('m-orange', hops[0] + 0.325, 'Tavi idle through the hops', 'hop 1 + 0.33'),
            ('m-blue', cue('b53', 'start', 0.35), 'Merc talks b53', 'b53 + 0.35'),
            ('m-orange', tavi_hop + 0.365, 'Tavi hops left: the top', 'end + 0.05 + 0.37'),
            ('m-blue', tavi_hop + 0.365, 'Merc idle as he grows', 'end + 0.05 + 0.37'),
            ('m-blue', end_b, 'Merc, the last frame', 'past the end'),
            ('m-orange', end_o, 'Tavi, the last frame', 'past the end'),
        ]),
        ('A long listen: Tavi through b19 (15 s): 3 s of `listen`, then idle with her eyes held on Merc', [
            ('m-blue', cue('b19', 'start', 1.5), 'Merc talks b19', 'b19 + 1.5'),
            ('m-orange', cue('b19', 'start', 1.5), 'Tavi listens: the wink', 'b19 + 1.5'),
            ('m-orange', cue('b19', 'start', 2.9), 'Still listening', 'b19 + 2.9'),
            ('m-orange', cue('b19', 'start', 3.6), 'Idle, eyes open on Merc', 'b19 + 3.6'),
            ('m-orange', cue('b19', 'start', 5.65), 'Idle: the away glance held', 'b19 + 5.65'),
            ('m-orange', cue('b19', 'start', 8.4), 'Idle: the glance toward him', 'b19 + 8.4'),
            ('m-orange', cue('b20', 'start', 1.0), 'A later line: the wink again', 'b20 + 1.0'),
            ('m-blue', cue('o10', 'start', 1.5), 'Merc listens (o10), no arcs', 'o10 + 1.5'),
            ('m-orange', cue('o10', 'start', 1.5), 'Tavi talks o10', 'o10 + 1.5'),
            ('m-blue', cue('o10', 'start', 4.0), 'Merc idle, eyes on Tavi', 'o10 + 4.0'),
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
    d.text((PAD, y + 4), 'Placement by PASSES.md: feet at y 840 (the line), Tavi mirrored, the hop\'s root cancelled and its arc added', font=f_h, fill=INK)
    y += 36
    # the hop's top (assets/lib/hosts.js): 0.205 s into its 0.41 s in the air, carried at a constant speed that
    # ends at touchdown (fix round 02, LEAD-ANSWERS 129: 590 px over the 0.41 s, no slide along the floor), and
    # lifted by the scene's arc, L.HOSTS.hopLift(300) = 120 - 0.2016 x 0.4353 x 300 px at its apex
    air = 0.41
    hop_x = 110 + 590 * (air / 2) / air
    hop_lift = 120 - 0.2016 * PXU * 300
    scenes = [
        ('S1 at 300, right of the column: (1290, 840), (1800, 840), frame 0', [('m01-blue', 1290, 300, 0), ('m01-orange', 1800, 300, 0)], 0.0),
        ('S5, corners at 300: (110, 840), (1800, 840), the siren', [('m-blue', 110, 300, 0), ('m-orange', 1800, 300, 0)], cue('siren', 'start', 1.4)),
        ('S6, small at 240: (100, 840), (1820, 840), the "ng"', [('m-blue', 100, 240, 0), ('m-orange', 1820, 240, 0)], cue('siren-ng', 'start', 1.4)),
        (f'Hop 1 at its top: x {hop_x:.0f}, the arc {hop_lift:.1f} px', [('m-blue', hop_x, 300, 0, hop_lift), ('m-orange', 1800, 300, 0)], hops[0] + 0.325),
        ('S14 at 400: (1290, 840), (1610, 840)', [('m-blue', 1290, 400, 0), ('m-orange', 1610, 400, 0)], end_o - 1.0),
    ]
    for _, hosts, t in scenes:
        for pid, *_ in hosts:
            want(pid, t)
    tw = (W - PAD * (len(scenes) + 1)) // len(scenes)
    th = round(tw * 1080 / 1920)
    full = []
    for i, (lab, hosts, t) in enumerate(scenes):
        frame = Image.new('RGBA', (1920, 1080), (13, 17, 23, 255))
        fd = ImageDraw.Draw(frame)
        fd.line([(0, 840), (1920, 840)], fill=(88, 166, 255, 255), width=2)
        for pid, fx, S, dx, *lift in hosts:
            img, root, _ = grab(pid, t)
            place(frame, img, root, fx, S, dx, *lift)
        full.append(frame)
        x = PAD + i * (tw + PAD)
        sheet.paste(frame.convert('RGB').resize((tw, th), Image.LANCZOS), (x, y))
        d.text((x, y + th + 4), f'{lab} · {t:.2f}', font=f_s, fill=INK2)
    y += place_h
    # the feet on the line at full size: 1:1 crops of the placed frames round each feet point
    d.text((PAD, y + 4), 'The feet on y 840 at 1:1 (the blue line is y 840)', font=f_h, fill=INK)
    y += 36
    crops = [(0, 1290, 'S1 Merc, 300'), (0, 1800, 'S1 Tavi, 300, mirrored'), (2, 100, 'Small Merc, 240'),
             (2, 1820, 'Small Tavi, 240, mirrored'), (4, 1290, 'S14 Merc, 400'), (4, 1610, 'S14 Tavi, 400, mirrored')]
    cw = (W - PAD * (len(crops) + 1)) // len(crops)
    for i, (k, fx, lab) in enumerate(crops):
        x = PAD + i * (cw + PAD)
        x0 = min(1920 - cw, max(0, fx - cw // 2))     # inside the frame, so a corner host is not padded
        box = (x0, 840 - 220, x0 + cw, 840 + 70)
        sheet.paste(full[k].convert('RGB').crop(box), (x, y))
        d.text((x, y + 294), lab, font=f_s, fill=INK2)
    y += zoom_h
    d.text((PAD, y), f'Stills decoded from assets/merc/*.webm ({shot("m-blue")["fps"]} fps passes on the scratch clock), over #0d1117; generated by tools/merc-sheet.py',
           font=f_s, fill=INK2)
    os.makedirs(os.path.join(ROOT, 'merc', 'review'), exist_ok=True)
    out = os.path.join(ROOT, 'merc', 'review', 'contact-sheet.png')
    sheet.crop((0, 0, W, y + 24)).save(out)
    print(out, sheet.size)


def hops_sheet():
    """merc/review/hops.png: the two hops through `break`, frame by frame, each a whole frame with
    Merc placed as a scene places him (PASSES.md): the box at the scene's x (110, then carried to 700
    and to 1290 through each hop's 0.41 s in the air, a constant speed that ends at touchdown), the renderer's root x cancelled from
    the chunk's sidecar, the feet on y 840; Tavi in her corner."""
    font = ImageFont.truetype(FONT, 15)
    s = shot('m-blue')
    hops = [c['t'] + s['filmStart'] for c in s['cues'] if c['state'] == 'hop']
    beat = hops[0] - 0.60                       # this film: hop 1 is b49's end + 0.185, before `break`
    def x_at(t):
        x = 110.0
        for h, (a, b) in zip(hops, ((110, 700), (700, 1290))):
            u = min(1.0, max(0.0, (t - (h + 0.12)) / 0.41))
            if t >= h + 0.12:
                x = a + (b - a) * u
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
    d.text((14, 12), f'Merc\'s hops before b53 ({hops[0]:.2f} and {hops[1]:.2f}): placed as a scene places him, root cancelled; the line is y 840',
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
        d.text((cx, cy + th + 4), f'hop 1 {off - 0.60:+.2f} ({t:.2f}): {state}, box x {x_at(t):.0f}, root x {root[0]:+.3f} · {src}', font=font, fill=INK2)
    os.makedirs(os.path.join(ROOT, 'merc', 'review'), exist_ok=True)
    out = os.path.join(ROOT, 'merc', 'review', 'hops.png')
    sheet.save(out)
    print(out, sheet.size)


if __name__ == '__main__':
    hops_sheet() if '--hops' in sys.argv else main()
