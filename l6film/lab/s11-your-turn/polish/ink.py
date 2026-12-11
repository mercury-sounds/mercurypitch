# Group D polish (LEAD-ANSWERS 133.2): the replaced region's ink on every 60 fps frame of the three block swaps, read
# from a scene clip's pixels, against its settled value (after the incoming block has landed).
#   python3 -I lab/s11-your-turn/polish/ink.py <clip-60.mp4> <out-prefix>      (from the film's root)
# Decodes through the scratchpad's heavy helper (ffmpeg, gray, cropped to each region, piped; even crops, as yuv420p needs). Writes
# <out-prefix>.json and .md, and a strip of crops per swap (<out-prefix>-swapN.png).
# ink    the sum over the region of each pixel's luma above the region's own median (the ground) + 6
# count  the pixels of luma 100 or more (text, anti-aliasing aside)
# p999   the region's 99.9th percentile luma (the critic's "peak")
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

S = os.environ.get('S', '/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad')
T0 = 384.225
FPS = 60
clip, pre = sys.argv[1], sys.argv[2]
# film times: window, settled window, region (x0, x1, y0, y1)
SWAPS = [
    ('swap 1 (401.81)', (401.45, 402.30), (402.25, 402.40), (240, 850, 420, 834)),
    ('swap 2 (416.30)', (415.95, 416.72), (416.66, 416.76), (240, 850, 120, 834)),   # 134: the wipe lands its last line by 416.62
    ('swap 3 (434.31)', (433.95, 434.80), (434.72, 434.82), (240, 850, 420, 834)),
]


def frames(n0, n1, box):
    x0, x1, y0, y1 = box
    w, h = x1 - x0, y1 - y0
    cmd = [f'{S}/bin/heavy', 'ffmpeg', '-hide_banner', '-loglevel', 'error', '-i', clip, '-vf',
           f"select='between(n\\,{n0}\\,{n1})',crop={w}:{h}:{x0}:{y0},format=gray", '-vsync', '0', '-f', 'rawvideo', '-']
    raw = subprocess.run(cmd, check=True, capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.uint8)
    return a.reshape(-1, h, w)


def measure(f):
    f = f.astype(np.float64)
    med = np.median(f)
    return {'ink': float(np.clip(f - med - 6, 0, None).sum()), 'count': int((f >= 100).sum()), 'p999': float(np.percentile(f, 99.9))}


out = []
md = [f'# Block swaps: the replaced region\'s ink per 60 fps frame ({clip})', '',
      'Written by `lab/s11-your-turn/polish/ink.py`. Each frame of the 60 fps scene clip (film time = 384.225 + n/60), '
      'its region cropped (screen px), against the region\'s settled value (the mean over the settled window, after the '
      'incoming block has landed). ink: the luma above the region\'s median + 6, summed; count: pixels of luma 100 or '
      'more; p999: the 99.9th percentile luma.', '']
for k, (name, (wa, wb), (sa, sb), box) in enumerate(SWAPS, 1):
    na, nb = int(np.ceil((wa - T0) * FPS)), int(np.floor((wb - T0) * FPS))
    sa_n, sb_n = int(np.ceil((sa - T0) * FPS)), int(np.floor((sb - T0) * FPS))
    fr = frames(min(na, sa_n), max(nb, sb_n), box)
    base = min(na, sa_n)
    rows = []
    for i in range(fr.shape[0]):
        n = base + i
        rows.append({'n': n, 't': round(T0 + n / FPS, 4), **measure(fr[i])})
    settled = [r for r in rows if sa_n <= r['n'] <= sb_n]
    si = float(np.mean([r['ink'] for r in settled]))
    sc = float(np.mean([r['count'] for r in settled]))
    win = [r for r in rows if na <= r['n'] <= nb]
    for r in win:
        r['ink_rel'] = round(r['ink'] / si, 3)
        r['count_rel'] = round(r['count'] / sc, 3)
    lo = min(win, key=lambda r: r['ink_rel'])
    loc = min(win, key=lambda r: r['count_rel'])
    out.append({'swap': name, 'region': box, 'settled_ink': si, 'settled_count': sc, 'min_ink_rel': lo['ink_rel'], 'min_ink_at': lo['t'],
                'min_count_rel': loc['count_rel'], 'min_count_at': loc['t'], 'min_p999': min(r['p999'] for r in win), 'frames': win})
    md += [f'## {name}: region x {box[0]}-{box[1]}, y {box[2]}-{box[3]}; {len(win)} frames {win[0]["t"]} to {win[-1]["t"]}', '',
           f'**Least ink {lo["ink_rel"] * 100:.1f} % of settled at {lo["t"]}; least count {loc["count_rel"] * 100:.1f} % at {loc["t"]}; '
           f'least p999 luma {min(r["p999"] for r in win):.0f}.**', '', '| Film t | ink % | count % | p999 |', '| - | - | - | - |']
    md += [f'| {r["t"]:.4f} | {r["ink_rel"] * 100:.1f} | {r["count_rel"] * 100:.1f} | {r["p999"]:.0f} |' for r in win]
    md.append('')
    # a strip of the window's frames (every 2nd, half size), each stamped with its film time
    pick = [i for i, r in enumerate(rows) if na <= r['n'] <= nb][::2]
    w, h = (box[1] - box[0]) // 2, (box[3] - box[2]) // 2
    cols = 8
    sheet = Image.new('L', (cols * (w + 4), ((len(pick) + cols - 1) // cols) * (h + 22)), 0)
    dr = ImageDraw.Draw(sheet)
    for j, i in enumerate(pick):
        im = Image.fromarray(fr[i]).resize((w, h))
        x, y = (j % cols) * (w + 4), (j // cols) * (h + 22)
        sheet.paste(im, (x, y + 20))
        dr.text((x + 4, y + 4), f'{rows[i]["t"]:.3f}  {rows[i].get("ink_rel", 0) * 100:.0f}%', fill=255)
    sheet.save(f'{pre}-swap{k}.png')
json.dump(out, open(pre + '.json', 'w'), indent=1)
open(pre + '.md', 'w').write('\n'.join(md) + '\n')
for o in out:
    print(o['swap'], 'least ink', o['min_ink_rel'], 'at', o['min_ink_at'], '| least count', o['min_count_rel'], 'at', o['min_count_at'], '| least p999', o['min_p999'])
