#!/usr/bin/env python3
"""The camera clip, move by move: lab/kit-room/MOVES.md from measure.py's run on lab/kit-room/clip.mp4.

  python3 -I lab/kit-src/moves.py

Reads lab/kit-room/measure-clip/motion.csv and frames.csv (lab/kit-src/measure.sh writes them) and the windows of
lab/kit-src/room.html's moves (below, lab seconds), and writes the table of each window's mean, least and largest
luma change, the cuts frame by frame, and the notes the probe proves (lab/kit-probe/RESULTS.md).
"""
import csv
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
M = os.path.join(ROOT, 'lab/kit-room/measure-clip')
WINDOWS = [
    (0.05, 0.4, 'rest at F0 (dust only)'),
    (0.5, 2.6, 'push to F-lift (2.2 s, power2.inOut)'),
    (2.65, 2.95, 'rest at F-lift'),
    (3.85, 7.8, 'pull F-start to F0 (SHORT 4 s of 7.8)'),
    (7.85, 8.15, 'rest at F0'),
    (8.25, 16.2, 'push to F-two (8 s, L.steady(8); a slow push: far 0, near 2.5)'),
    (16.25, 16.55, 'rest at F-two'),
    (16.65, 17.8, 'pull to F0 (1.2 s)'),
    (18.25, 26.8, 'push to F-swap (8.6 s, L.steady(8.6); a slow push: far 0, near 2.5)'),
    (26.9, 27.6, 'pull to F0 (0.8 s)'),
    (27.7, 27.95, 'rest at F0'),
    (28.05, 29.2, 'push to F-turn (1.2 s)'),
    (29.25, 29.55, 'rest at F-turn'),
    (30.05, 36.2, 'push to F-end (3 %, 6.2 s, sine.inOut; a slow push: far 0, near 2.5)'),
    (36.25, 36.75, 'rest at F-end'),
]


def rows(name):
    with open(os.path.join(M, name)) as f:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]


def main():
    mo, fr = rows('motion.csv'), rows('frames.csv')
    out = ['# The camera clip, move by move', '',
           'Written by `lab/kit-src/moves.py`. `lab/kit-room/clip.mp4` (36.8 s, 60 fps; `lab/kit-src/room.html`), measured by '
           'the skill\'s `measure.py render` (`measure-clip/`: motion.csv, frames.csv, sheets; `lab/kit-src/measure.sh`). Mean, '
           'least and largest luma change against the sample 0.1 s before (0 to 255; measure.py compares at 320 px wide). At '
           'rest only the dust moves. One move is shortened for the lab, marked SHORT. The pass into the first bead is '
           '`lab/kit-open/` (L.approach); here F-bead and F-start are reached by cuts, as in the film. A slow push (3 s or '
           'more, 10 % of scale or less) takes real parallax, far 0 and near 2.5, with no change of light (L.SLOW_K, '
           'LEAD-ANSWERS 88): its parallax and its light, measured as the critics measured them, are in `PARALLAX.md`.', '',
           '| Window (lab s) | Move | Mean | Least | Largest |', '| - | - | - | - | - |']
    for a, b, name in WINDOWS:
        sel = [r for r in mo if a - 1e-6 <= r['t'] <= b + 1e-6]
        if not sel:
            continue
        mean = sum(r['mean_change'] for r in sel) / len(sel)
        out.append(f'| {a:g} to {b:g} | {name} | {mean:.3f} | {min(r["mean_change"] for r in sel):.3f} | '
                   f'{max(r["largest_change"] for r in sel):.0f} |')
    cuts = []
    for t0 in (3.0, 3.4, 29.6):
        near = [r for r in fr if t0 - 0.01 <= r['t'] <= t0 + 0.12]
        if near:
            big = max(near, key=lambda r: r['mean_change'])
            after = [r for r in fr if big['t'] < r['t'] <= big['t'] + 0.1]
            cuts.append((t0, big['t'], big['mean_change'], max((r['mean_change'] for r in after), default=0)))
    out += ['', 'The cuts (frames.csv, frame by frame): ' + '; '.join(
        f'at {t0:g}, one frame ({t:.3f}: {m:.2f}), the next 0.1 s at most {n:.2f} a frame' for t0, t, m, n in cuts) +
        '. At the matched cut (29.6, F-turn to F0, `L.roomCut` over 0.3 s) this lab carries no object across it, so its '
        'world jumps to F0 on the cut frame while the room crossfades; in the film the recap\'s rows hold their pixels on '
        'the cut frame (L.RECAP.FROM is F-turn\'s guide rows), so nothing jumps.', '',
        'The layers part on every move (the probe, `lab/kit-probe/RESULTS.md`, room: mid-move far < mid < near, all above 1; '
        'on a slow push the far layer still, at scale 1, and the near layers 2.5 times the chart), and a slow push changes no '
        'light (room: the staves and the bokeh at 0.250 and 0.200 mid-push, as at rest). The two 6 % pushes on `L.steady` never stand still: every 0.5 s window moves the frame\'s corners 3.4 px '
        'or more. The floor (y 840), the frame-fixed label and the two host boxes at the corners hold the same boxes at every '
        'probe time (screen space). The type layer\'s label (rastered at 1.5x, L.typeLayer) lands on its mid-layer twin\'s '
        'left edge within 0.75 px at every framing, and its CSS scale is never above 1 up to F-start.']
    open(os.path.join(ROOT, 'lab/kit-room/MOVES.md'), 'w').write('\n'.join(out) + '\n')
    print('\n'.join(out[8:8 + len(WINDOWS) + 3]))


if __name__ == '__main__':
    main()
