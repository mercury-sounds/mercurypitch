#!/usr/bin/env python3
"""lab/kit-src/frame0.mjs's second half: the two frames compared, and lab/kit-frame0/COMPARE.md written."""
import json, os, sys
import numpy as np
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
d = json.load(open(os.path.join(src, 'dom.json'))); a, b = d['l6'], d['l7']
A = np.asarray(Image.open(os.path.join(src, 'l6.png')).convert('RGB')).astype(int); B = np.asarray(Image.open(os.path.join(src, 'l7.png')).convert('RGB')).astype(int)
rows = []
def row(name, got, want, tol=1.0):
    dd = max(abs(g - w) for g, w in zip(got, want))
    rows.append(f'| {name} | {", ".join(f"{v:.1f}" for v in want)} | {", ".join(f"{v:.1f}" for v in got)} | {dd:.2f} | {"yes" if dd <= tol else "**no**"} |')
    return dd <= tol
ok = True
ok &= row('the 25 lines\' y (the largest difference of any line)', [max(abs(x - y) for x, y in zip(b['lineYs'], a['lineYs']))], [0.0])
ok &= row('the lines\' x, left and right', b['lineX'], a['lineX'])
for i in range(3):
    ok &= row(f'bead {i + 1}: centre x, centre y, radius', b['beads'][i], a['beads'][i])
ok &= row('the bracket\'s box (x0, y0, x1, y1)', b['bracket'], a['bracket'])
ok &= row('"2 octaves": its start x, its baseline, its length', b['label'][:3], a['label'][:3])
crops = {'the column (x 290 to 670, y 240 to 790)': (290, 240, 670, 790), 'the bracket (x 668 to 692, y 244 to 784)': (668, 244, 692, 784), 'the label (x 700 to 880, y 494 to 532)': (700, 494, 880, 532)}
prow = []
for name, (x0, y0, x1, y1) in crops.items():
    df = np.abs(A[y0:y1, x0:x1] - B[y0:y1, x0:x1]).max(axis=2)
    prow.append(f'| {name} | {(x1 - x0) * (y1 - y0)} | {int((df > 0).sum())} | {int((df > 4).sum())} | {int((df >= 16).sum())} | {int(df.max())} |')
os.makedirs(out, exist_ok=True)
for nm, im in (('l6-last-tease-frame', A), ('l7-frame-0', B)):
    Image.fromarray(im[200:820, 260:920].astype('uint8')).save(os.path.join(out, nm + '.jpg'), quality=90)
md = f'''# Frame 0 against Lesson 6's last tease frame

Written by `lab/kit-src/frame0.mjs` (KIT-HYGIENE 13; HANDOFFS § Carried from Lesson 6; LEAD-ANSWERS 41). Lesson 6 has
no final render yet (its S12 to S14 wait on the owner's voices), so the comparison is against its scene as it stands
today, rendered fresh from its own project with its own kit: `s13-next` at scene time {a['t']:.3f} s (film
{a['film']:.3f} s on its present clock: its `SHRINK0` less one frame, the last frame where its hook stands whole and
its column is at rest). This film's side is `lab/kit-src/column.html` at 0.05 s: `L.column` at C0 in frame 0's look.
The hosts' videos are hidden in both, and so is the dust (it runs on film time, which the two films do not share).
If Lesson 6's final S13 moves a pixel, run this again: frame 0 follows it.

## The drawing, read from both DOMs (screen px; 1 px is the pass)

| What | Lesson 6 | Lesson 7 | Off by | Within 1 px |
| - | - | - | - | - |
''' + '\n'.join(rows) + f'''

This film draws {b['shown']} of the 25 lines at frame 0 (the eleven between the twelve row bands are out, as in
Lesson 6's look). The label reads "{b['label'][3]}" in both ("{a['label'][3]}").

## The pictures, pixel by pixel

| Region | Pixels | That differ | By more than 4 | By 16 or more | Largest |
| - | - | - | - | - | - |
''' + '\n'.join(prow) + '''

The crops are `lab/kit-frame0/l6-last-tease-frame.jpg` and `l7-frame-0.jpg` (x 260 to 920, y 200 to 820). What is
left to differ is the room behind the drawing: this film's kit puts the room's soft layers each in a compositing
layer of its own (seek order), so a glow or a bokeh disc blends a level or two differently from Lesson 6's; the
bracket's corners (Lesson 6 strokes one path with round joins; this kit strokes the line and its ticks apart); and
**the label's glyph edges**: "2 octaves" stands on the same start, baseline and length in both, but here it is a
world label that the push to F-col enlarges, so it is drawn in the type layer, rastered at 1.3 times and scaled down
at F0 (HANDOFFS § Shared formulas, Moving type), where Lesson 6 set it straight into the frame. Its antialiased
edges differ; its place does not.

Three things differ from Lesson 6's frame on purpose and are not compared (HANDOFFS): the hook is not in type, the
kicker stands top left, and the hosts idle (from 0.15 s Tavi turns to Merc).
'''
# fix round 01 (LEAD-ANSWERS 101, 108): the hosts, against Lesson 6's own frame (its draft 03 at 524.60)
hp = [os.path.join(src, f) for f in ('l6h.png', 'l7h.png')]
if all(os.path.exists(f) for f in hp):
    A6, A7 = (np.asarray(Image.open(f).convert('RGB')).astype(int) for f in hp)
    def host(I, x0, x1, y0=540, y1=860):
        """The body (any channel 120 or more) in a host's region: its box, its centre x, and its eyes: the dark pixels
        (every channel under 45) inside the body's box, in its middle band (35 to 80 % of its height), with body on
        both sides of them in their row. Returns (box, centre x, eyes' centre x, eyes less centre, eye pixels)."""
        mx = I[y0:y1, x0:x1].max(axis=2)
        ys, xs = np.nonzero(mx >= 120)
        bb = (x0 + int(xs.min()), y0 + int(ys.min()), x0 + int(xs.max()), y0 + int(ys.max()))
        cx = (bb[0] + bb[2]) / 2
        sub = mx[bb[1] - y0:bb[3] - y0, bb[0] - x0:bb[2] - x0]
        h = sub.shape[0]
        band = sub[int(0.35 * h):int(0.8 * h)]
        keep = [xx for yy, xx in zip(*np.nonzero(band < 45)) if (band[yy, :xx] >= 120).any() and (band[yy, xx + 1:] >= 120).any()]
        ex = bb[0] + float(np.mean(keep)) if keep else float('nan')
        return bb, cx, ex, ex - cx, len(keep)
    R = {'Merc': (1120, 1460), 'Tavi': (1640, 1920)}
    hrow, drow = [], []
    for who, (x0, x1) in R.items():
        m6, m7 = host(A6, x0, x1), host(A7, x0, x1)
        side = lambda v: 'right' if v > 0 else 'left'
        hrow.append(f'| {who} | {m6[0]} | {m7[0]} | {max(abs(a - b) for a, b in zip(m6[0], m7[0]))} | {m6[3]:+.1f} ({side(m6[3])}) | {m7[3]:+.1f} ({side(m7[3])}) | {abs(m6[3] - m7[3]):.1f} |')
        y0, y1 = 540, 860
        df = np.abs(A6[y0:y1, x0:x1] - A7[y0:y1, x0:x1]).max(axis=2)
        drow.append(f'| {who} (x {x0} to {x1}, y {y0} to {y1}) | {df.size} | {float(df.mean()):.1f} | {int((df > 16).sum())} | {int((df > 48).sum())} | {int(df.max())} |')
    df = np.abs(A6[600:860, 700:1100] - A7[600:860, 700:1100]).max(axis=2)
    drow.append(f'| the empty room between them, for scale (x 700 to 1100, y 600 to 860) | {df.size} | {float(df.mean()):.1f} | {int((df > 16).sum())} | {int((df > 48).sum())} | {int(df.max())} |')
    for nm, im in (('l6-hosts', A6), ('l7-hosts', A7)):
        Image.fromarray(im[540:900, 1100:1920].astype('uint8')).save(os.path.join(out, nm + '.jpg'), quality=90)
    md += '''
## The hosts (fix round 01: LEAD-ANSWERS 101, 108)

Lesson 6's side is its own frame with its hosts: `renders/film-draft-03.mp4` at 524.60, the frame the board names
as frame 0 (STORYBOARD 1a; `review/storyboard-00/l6-draft03-tease-524.60.jpg`). Lesson 6 has no final render yet;
when it has, run this again. This film's side is the column lab at 0.05 s with both m01 passes at their first frame,
placed by `L.mercGate` at S1's places (`L.HOSTS.mercRight`: (1290, 840) and (1800, 840) at 300, Tavi mirrored), in
the room's top layer, in Chromium. Each host is read from the picture: its body is every pixel with a channel at 120
or more in its region, and its eyes are the dark pixels inside the body (every channel under 45, in the body's
middle band, with body either side): where the eyes sit against the body's centre says which way the host faces.

| Host | Body box, Lesson 6 (x0, y0, x1, y1) | Body box, Lesson 7 | Off by (px) | Eyes from the body's centre, Lesson 6 (px) | Lesson 7 | Off by (px) |
| - | - | - | - | - | - | - |
''' + '\n'.join(hrow) + '''

| Region | Pixels | Mean difference (levels) | By more than 16 | By more than 48 | Largest |
| - | - | - | - | - | - |
''' + '\n'.join(drow) + '''

Lesson 6's frame is a frame of an H.264 draft (4:2:0), this film's a screenshot, so their pixels differ by the coding
everywhere (the empty room's row); the boxes and the eyes are the measure. The crops are `lab/kit-frame0/l6-hosts.jpg`
and `l7-hosts.jpg` (x 1100 to 1920, y 540 to 900).
'''
    print('\n'.join(hrow)); print('\n'.join(drow))
open(os.path.join(out, 'COMPARE.md'), 'w').write(md)
print('\n'.join(rows)); print('\n'.join(prow))
for f in ('l6.png', 'l7.png', 'dom.json', 'l6h.png', 'l7h.png'):
    if os.path.exists(os.path.join(src, f)):
        os.remove(os.path.join(src, f))
sys.exit(0 if ok else 1)
