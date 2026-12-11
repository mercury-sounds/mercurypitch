"""Group E's polish (LEAD-ANSWERS 136): the items on rendered frames. Writes sheets and frames.json in this folder.

  $S/bin/heavy python3 -I lab/s12-recap/polish/frames.py <root clip> [<S12 clip before>]     (from the film's root)

The lab clips (lab/s12-recap/clip-60.mp4, lab/s13-next/clip-60.mp4) are the scene from its own 0 at 60 fps, so frame k
is film time start + k / 60. The root clip is $S/l6-E-polish-work/rootcut's render: S11 to S14, frame k at film time
384.225 + k / 60. Each part prints one line and adds its numbers to frames.json:
  12h     every frame from 487.0 to 487.6: the Interval Trainer card's crop (sheet 12h-frames.png), and per frame the
          panel's ink (its fill, luma over the ground, inside the panel away from the type) and the type's
  12e     the rings: stills 470.27 to 472.1 (sheet 12e-rings.png); per frame from 470.27 to 471.4 the chrome left of
          x 305 above Merc (y 560 to 640: ring 1 at 1.4x would stand there) and the right edge (x 1615 to 1760)
  12c     the move from 460.855: every 4th frame to 461.7 (sheet 12c-move.png)
  leaves  Q1 (S12) and the hook (S13), per frame: the rise by matching (luma gradient, shifted 0 to 40 px) and the ink
          left (its contrast against the first frame's), from the leave's start
  beads   every frame from 514.3 to 516.2 on the root clip (sheet beads-frames.png: x 280 to 1140, y 230 to 800): the
          beads' bright pixels and the column's lit rows, per frame (never empty)
  cuts    the three cuts on the root clip: the last frame before and the first after (cut-*.png: before | after |
          difference x 4), the luma change over the frame and in the carried box, and the best shift
  before  with the S12 clip before the polish: its first frame against the new lab clip's and the root's (the matched
          cut must not change)
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1920, 1080
OUT = {}
S12, S13 = 442.655, 515.135
ROOT0 = 384.225


def frames(clip, k0, n):
    # an accurate input seek to half a frame before frame k0 (pts k / 60): the first frame decoded is k0
    raw = subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-ss', f'{max(0, (k0 - 0.5) / 60):.5f}', '-i', clip,
                          '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8)
    k = len(a) // (W * H * 3)
    return a[: k * W * H * 3].reshape(k, H, W, 3)


def luma(f):
    f = f.astype(np.float32)
    return 0.2126 * f[..., 0] + 0.7152 * f[..., 1] + 0.0722 * f[..., 2]


def sheet(imgs, labels, cols, path, scale):
    th = [Image.fromarray(i).resize((int(i.shape[1] * scale), int(i.shape[0] * scale)), Image.LANCZOS) for i in imgs]
    w, h = th[0].size
    rows = (len(th) + cols - 1) // cols
    from PIL import ImageDraw
    out = Image.new('RGB', (cols * w, rows * (h + 14)), (0, 0, 0))
    d = ImageDraw.Draw(out)
    for i, (t, lb) in enumerate(zip(th, labels)):
        x, y = (i % cols) * w, (i // cols) * (h + 14)
        out.paste(t, (x, y + 14))
        d.text((x + 3, y + 1), lb, fill=(230, 230, 230))
    out.save(path)


def kof(t, start):
    return int(np.ceil((t - start) * 60 - 1e-6))


def part_12h(clip):
    k0, k1 = kof(487.0, S12), int(np.floor((487.6 - S12) * 60 + 1e-6))
    F = frames(clip, k0, k1 - k0 + 1)
    L = luma(F)
    ground = L[0]
    panel = (slice(93, 100), slice(200, 1000))          # the panel's 2 px top edge (y 95 to 97), over no type
    typ = (slice(100, 270), slice(165, 1000))           # "Practise it." and the title
    rows, crops, labels = [], [], []
    for i in range(len(F)):
        t = S12 + (k0 + i) / 60
        p = float(np.clip(L[i][panel] - ground[panel], 0, None).max())
        ty = float(np.clip(L[i][typ] - ground[typ], 0, None).mean())
        rows.append((round(t, 3), round(p, 2), round(ty, 2)))
        crops.append(F[i][60:780, 100:1040])
        labels.append(f'{t:.3f}')
    sheet(crops, labels, 6, os.path.join(HERE, '12h-frames.png'), 0.25)
    first_p = next((r[0] for r in rows if r[1] > 0.3), None)
    first_t = next((r[0] for r in rows if r[2] > 0.3), None)
    OUT['12h'] = {'frames (t, panel edge: largest luma over the ground; type: mean luma over the ground)': rows, 'first panel': first_p, 'first type': first_t}
    print(f'12h: {len(rows)} frames 487.0 to 487.6; the panel first shows at {first_p}, the type at {first_t}')


def part_12e(clip):
    ts = [470.27, 470.322, 470.472, 470.622, 470.772, 470.822, 470.872, 470.972, 471.322, 471.822, 472.072]
    imgs = []
    for t in ts:
        imgs.append(frames(clip, kof(t, S12), 1)[0][60:780, 120:1800])
    sheet(imgs, [f'{t:.3f}' for t in ts], 4, os.path.join(HERE, '12e-rings.png'), 0.3)
    k0, k1 = kof(470.27, S12), kof(471.4, S12)
    F = frames(clip, k0, k1 - k0 + 1)
    L = luma(F)
    rows = []
    for i in range(len(F)):
        left = int((L[i][560:640, 150:305] > 150).sum())     # ring 1 at 1.4x would stand at x 190 to 250, y 673 to 735 and
        right = int((L[i][300:450, 1615:1760] > 150).sum())  # ring 7 at x 1695 to 1757, y 344 to 406
        rows.append((round(S12 + (k0 + i) / 60, 3), left, right))
    OUT['12e'] = {'stills': ts, 'frames (t, bright px x 150-305 y 560-640, bright px x 1615-1760 y 300-450)': rows}
    print(f'12e: rings sheet {len(ts)} stills; outside the box: left max {max(r[1] for r in rows)} px, right max {max(r[2] for r in rows)} px')


def part_12c(clip):
    k0, k1 = kof(460.84, S12), kof(461.72, S12)
    F = frames(clip, k0, k1 - k0 + 1)
    pick = list(range(0, len(F), 4))
    sheet([F[i][60:860, 360:1360] for i in pick], [f'{S12 + (k0 + i) / 60:.3f}' for i in pick], 4, os.path.join(HERE, '12c-move.png'), 0.3)
    OUT['12c'] = {'sheet frames': [round(S12 + (k0 + i) / 60, 3) for i in pick]}
    print(f'12c: move sheet {len(pick)} frames')


def track_leave(clip, start, t0, box, name):
    x0, y0, x1, y1 = box
    k0 = kof(t0 - 0.02, start)
    F = frames(clip, k0, 24)
    pad = 44
    L = luma(F[:, y0 - pad:y1, x0:x1])
    bg = L[-1]
    G = np.abs(np.diff(L - bg, axis=1))
    ref = G[0, pad:, :]
    c0 = ref.std()
    out, best = [], 0
    for i in range(len(F)):
        g = G[i]
        share = float(g[pad:].std() / c0) if c0 else 0
        sc = []
        for dy in range(0, 41):
            win = g[pad - dy: pad - dy + ref.shape[0], :]
            a, b = win - win.mean(), ref - ref.mean()
            sc.append(float((a * b).sum() / (np.sqrt((a * a).sum() * (b * b).sum()) + 1e-9)))
        dy = int(np.argmax(sc))
        ok = max(sc) > 0.3 and share >= 0.05
        out.append((round(start + (k0 + i) / 60, 3), dy if ok else None, round(max(sc), 2), round(share, 2)))
        if ok:
            best = max(best, dy)
    OUT['leave ' + name] = {'t0': t0, 'box': box, 'frames (t, rise px by matching, match score, ink left vs first frame)': out, 'tracked rise': best}
    print(f'leave {name}: tracked to {best} px; ' + ' '.join(f'{t:.3f}:{d}/{s}' for t, d, _, s in out if d is not None))


def part_beads(root):
    k0, k1 = kof(514.3, ROOT0), int(np.floor((516.2 - ROOT0) * 60 + 1e-6))
    F = frames(root, k0, k1 - k0 + 1)
    L = luma(F)
    lines = [778 - 22 * j for j in range(13)]                    # the first octave's row lines (and its top edge)
    mids = [778 - 22 * j - 11 for j in range(12)]                # the middles of its rows
    rows, crops, labels = [], [], []
    for i in range(len(F)):
        t = ROOT0 + (k0 + i) / 60
        bright = int((L[i][230:800, 280:1140] > 170).sum())
        # the column read: its row lines' luma over its rows' middles, x 330 to 450 (left of the beads' centre line)
        col = float(np.mean([L[i][y - 1:y + 1, 330:450].mean() for y in lines]) - np.mean([L[i][y - 1:y + 1, 330:450].mean() for y in mids]))
        rows.append((round(t, 3), bright, round(col, 2)))
        crops.append(F[i][230:800, 280:1140])
        labels.append(f'{t:.3f}')
    sheet(crops, labels, 10, os.path.join(HERE, 'beads-frames.png'), 0.2)
    OUT['beads'] = {'frames (t, bright px of the beads, the column: its row lines over its rows\' middles, luma)': rows}
    print(f'beads: {len(rows)} frames 514.3 to 516.2; bright px min {min(r[1] for r in rows)}; column rows at 514.8 {next(r[2] for r in rows if r[0] >= 514.8):.2f}, at 515.3 {next(r[2] for r in rows if r[0] >= 515.3):.2f}')


CUTS = [('s11-s12', 442.655, (1032, 150, 1800, 524), 'S11 to S12, the matched cut: the guide\'s rows on L.RECAP.FROM'),
        ('s12-s13', 515.135, (640, 470, 860, 730), 'S12 to S13: the beads in flight on L.COLUMN.carry'),
        ('s13-s14', 525.34, (440, 220, 830, 760), 'S13 to S14: the column in flight on L.COLUMN.shrink')]


def best_shift(A, B, box, r=3):
    x0, y0, x1, y1 = box
    a = A[y0:y1, x0:x1]
    best = None
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            e = float(np.abs(a - B[y0 + dy:y1 + dy, x0 + dx:x1 + dx]).mean())
            if best is None or e < best[0] - 1e-9:
                best = (e, dx, dy)
    return best


def part_cuts(root):
    res = {}
    for name, ct, box, what in CUTS:
        k = int(np.ceil((ct - ROOT0) * 60 - 1e-6))          # the first root frame at or after the cut
        F = frames(root, k - 1, 2)
        a, b = F[0], F[1]
        La, Lb = luma(a), luma(b)
        d = np.abs(La - Lb)
        mask = np.ones(d.shape, bool); mask[:, :200] = False; mask[:, 1710:] = False
        x0, y0, x1, y1 = box
        sh = best_shift(La, Lb, box)
        diff = np.clip(d * 4, 0, 255).astype(np.uint8)
        Image.fromarray(np.concatenate([a, b, np.stack([diff] * 3, -1)], 1)).resize((1920 * 3 // 2, 1080 // 2)).save(os.path.join(HERE, f'cut-{name}.png'))
        res[name] = {'what': what, 'frames': [round(ROOT0 + (k - 1) / 60, 4), round(ROOT0 + k / 60, 4)], 'frame mean (hosts out)': round(float(d[mask].mean()), 2),
                     'frame largest (hosts out)': int(d[mask].max()), 'box mean': round(float(d[y0:y1, x0:x1].mean()), 2), 'box largest': int(d[y0:y1, x0:x1].max()),
                     'best shift (err, dx, dy)': [round(sh[0], 2), sh[1], sh[2]]}
        print(f'cut {name}: frames {res[name]["frames"]}; frame mean {res[name]["frame mean (hosts out)"]}, box mean {res[name]["box mean"]} largest {res[name]["box largest"]}; shift {sh[1]},{sh[2]} err {sh[0]:.2f}')
    OUT['cuts'] = res


def part_before(before, root):
    old = frames(before, 0, 1)[0]
    new = frames('lab/s12-recap/clip-60.mp4', 0, 1)[0]
    pairs = [('lab clip, new vs before', new)]
    if os.path.exists(root):
        k = int(np.ceil((S12 - ROOT0) * 60 - 1e-6))
        pairs.append(('root frame 442.658 vs the lab clip before (0.003 s apart)', frames(root, k, 1)[0]))
    res = {}
    for nm, b in pairs:
        d = np.abs(luma(old) - luma(b))
        res[nm] = {'mean': round(float(d.mean()), 3), 'largest': int(d.max()), 'rows box mean': round(float(d[150:524, 1032:1800].mean()), 3), 'rows box largest': int(d[150:524, 1032:1800].max())}
        print(f'S12 first frame, {nm}: mean {res[nm]["mean"]}, largest {res[nm]["largest"]}; rows box mean {res[nm]["rows box mean"]}, largest {res[nm]["rows box largest"]}')
    OUT['S12 first frame'] = res


if __name__ == '__main__' and os.environ.get('PART') == 'beads':
    OUT = json.load(open(os.path.join(HERE, 'frames.json')))
    part_beads(sys.argv[1])
    json.dump(OUT, open(os.path.join(HERE, 'frames.json'), 'w'), indent=1)
elif __name__ == '__main__':
    root = sys.argv[1]
    before = sys.argv[2] if len(sys.argv) > 2 else None
    c12, c13 = 'lab/s12-recap/clip-60.mp4', 'lab/s13-next/clip-60.mp4'
    part_12h(c12)
    part_12e(c12)
    part_12c(c12)
    track_leave(c12, S12, 455.585, (720, 70, 1200, 135), 'Q1 "What stayed the same?"')
    track_leave(c13, S13, 525.04, (770, 280, 1480, 340), 'the hook line 1')
    if os.path.exists(root):
        part_beads(root)
        part_cuts(root)
    if before:
        part_before(before, root)
    json.dump(OUT, open(os.path.join(HERE, 'frames.json'), 'w'), indent=1)
