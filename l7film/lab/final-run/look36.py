"""The final run's look at the hosts' items 3 to 6 (Lesson 7, Part A): rows of pass frames at given film times, as a
scene shows them (over the room's obsidian, Tavi mirrored), each with its film time and the chunk it comes from; a
frame on or after a row's cut is marked with a bar. Writes only the PNGs named below, in lab/final-run/look/.

  python3 -I lab/final-run/look36.py [item3 item4 item5 item6]      (default: all four)

A frame at film time t in a chunk is index round((t - filmStart) * fps - from); a row picks, at each time, the
chunk the scene shows then (the one whose scene holds t).
"""
import json
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

M = 'assets/merc'
OUT = 'lab/final-run/look'
SCALE = 0.8
GROUND = np.array([16, 20, 24], np.float32)
_cache = {}


def side(cid):
    return json.load(open(f'{M}/{cid}-merc.json'))


def frames(cid, k0, k1):
    """RGBA frames k0..k1 of a chunk's WebM (straight alpha), decoded with libvpx-vp9."""
    s = side(cid)
    W, H = s['drawn']
    fps = s['fps']
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-ss', f'{k0 / fps:.6f}', '-i', f'{M}/{cid}-merc.webm',
                          '-frames:v', str(k1 - k0 + 1), '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'], capture_output=True, check=True).stdout
    n = len(raw) // (W * H * 4)
    return np.frombuffer(raw, np.uint8).reshape(n, H, W, 4).astype(np.float32)


def tile(cid, t, mirror):
    s = side(cid)
    k = round((t - s['filmStart']) * s['fps'] - s['from'])
    if (cid, k) not in _cache:
        _cache[(cid, k)] = frames(cid, k, k)[0]
    f = _cache[(cid, k)]
    rgb = f[..., :3] + (1 - f[..., 3:4] / 255) * GROUND
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))
    if mirror:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    W, H = s['drawn']
    return im.resize((int(W * SCALE), int(H * SCALE))), s['filmStart'] + (s['from'] + k) / s['fps']


WANT = sys.argv[1:] or ['item3', 'item4', 'item5', 'item6']


def sheet(name, rows):
    """rows: (label, [(t, chunk id)], mirror, cut or None)"""
    if name.split('-')[0] not in WANT:
        return
    tiles = []
    for label, pts, mirror, cut in rows:
        tiles.append((label, [(tile(c, t, mirror), c, cut is not None and t >= cut) for t, c in pts]))
    tw = max(im.width for _, r in tiles for (im, _), _, _ in r)
    th = max(im.height for _, r in tiles for (im, _), _, _ in r)
    cols = max(len(r) for _, r in tiles)
    rh = 18 + th + 30
    out = Image.new('RGB', (cols * tw, len(tiles) * rh), (16, 20, 24))
    d = ImageDraw.Draw(out)
    for i, (label, r) in enumerate(tiles):
        y = i * rh
        d.text((4, y + 3), label, fill=(240, 220, 120))
        for j, ((im, ft), c, after) in enumerate(r):
            out.paste(im, (j * tw, y + 18))
            if after:
                d.rectangle([j * tw, y + 18, j * tw + tw - 1, y + 21], fill=(220, 60, 60))
            d.text((j * tw + 4, y + 18 + th + 2), f'{ft:.3f}', fill=(220, 220, 220))
            d.text((j * tw + 4, y + 18 + th + 15), c.replace('-merc', ''), fill=(140, 140, 140))
    out.save(f'{OUT}/{name}')
    print(f'{OUT}/{name}', out.size)


def span(a, b, step):
    n = int(round((b - a) / step))
    return [round(a + i * step, 4) for i in range(n + 1)]


def pick(ts, before, after, cut):
    return [(t, before if t < cut else after) for t in ts]


F = 1 / 60
# item 3: the S2 to S3 cut (52.31): Merc's landing, his talk and the drops; Tavi
c23 = 52.31
sheet('item3-s02-s03.png', [
    ('item 3  Merc, S2 to S3 (cut 52.31: red bar from the cut)', pick(span(51.98, 52.46, 3 * F), 'm-blue-s02', 'm-blue-s03', c23), False, c23),
    ('item 3  Tavi, S2 to S3', pick(span(51.98, 52.46, 3 * F), 'm-orange-s02', 'm-orange-s03', c23), True, c23),
    ('item 3  Merc, the last frames before the cut, one a frame', pick(span(52.21, 52.36, F), 'm-blue-s02', 'm-blue-s03', c23), False, c23),
])
# item 4: the S3 to S4 cut (62.545): Tavi's blink off the cut
c34 = 62.545
sheet('item4-s03-s04.png', [
    ('item 4  Tavi, S3 to S4 (cut 62.545)', pick(span(62.045, 63.045, 4 * F), 'm-orange-s03', 'm-orange-s04', c34), True, c34),
    ('item 4  Merc, S3 to S4', pick(span(62.045, 63.045, 4 * F), 'm-blue-s03', 'm-blue-s04', c34), False, c34),
])
# item 5: S1, Tavi's turn at the start (0.15 to 0.55) and her turn right at the hosts' exit
sheet('item5-s01.png', [
    ('item 5  Tavi, S1 from frame 0 (eyes up-left on the top bead), the turn 0.15 to 0.55', [(t, 'm01-orange') for t in span(0, 0.75, 3 * F)], True, None),
    ('item 5  Merc, S1 from frame 0', [(t, 'm01-blue') for t in span(0, 0.75, 3 * F)], False, None),
    ('item 5  Tavi, her turn right at the hosts\' exit (bias 47.40 to 47.72)', [(t, 'm01-orange') for t in span(47.30, 47.90, 3 * F)], True, None),
])
# item 6: S10, Tavi out of listen before her first look (330.17), both eyes open; the six looks turn her head
sheet('item6-s10-first.png', [
    ('item 6  Tavi, the end of listen (329.924) and the first look (330.17)', [(t, 'm-orange-s10') for t in span(329.80, 330.55, 3 * F)], True, None),
])
looks = [330.17, 332.685, 336.9, 340.895, 342.455, 346.225]
sheet('item6-s10-looks.png', [
    ('item 6  Tavi, each look: before it, and 0.3 s in', [(t, 'm-orange-s10') for a in looks for t in (round(a - 0.1, 3), round(a + 0.3, 3))], True, None),
])
