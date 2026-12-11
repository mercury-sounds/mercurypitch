"""Every join of the pieces against a single-frame snapshot of the film's root (Lesson 5 DECISIONS 269; copied for Lesson 6's final run, then for Lesson 7's: 19 pieces of 1,800 frames on this film too, 33,654 frames).

  python3 -I lab/final-run/joincheck.py review/film-01/joins

Reads <dir>/snap/frame-<i>-at-<t>.png (hyperframes snapshot, --at in the order of the joins, frames
s - 1 then s for each piece's first frame s) and <dir>/film-f<frame>.png (the joined picture's frames), and prints a
markdown table. A snapshot does not draw a video inside a scene (BUILD-GUIDE, trap 5), so the hosts
and their reflections (the band from y 520 down) differ by design; above y 520 a frame must match to
the encoder's noise. Changed = a pixel whose largest channel differs by more than 24 levels.
"""
import glob
import os
import sys

import numpy as np
from PIL import Image

D = sys.argv[1]
CHUNK, N, Y = 1800, 19, 520
# Lesson 7: the joins are the pieces' first frames from their records (renders/pieces/piece-NNN.json, run from the
# film's root), since one boundary moved off the 1,800-frame grid (render-pieces.sh, span)
import json
starts = sorted(json.load(open(p))['frames'][0] for p in glob.glob('renders/pieces/piece-[0-9][0-9][0-9].json'))[1:]
assert len(starts) == N - 1, starts
frames = [f for s in starts for f in (s - 1, s)]
snaps = {int(os.path.basename(p).split('-')[1]): p for p in glob.glob(os.path.join(D, 'snap', 'frame-*-at-*.png'))}
print('| join | film frame | time (s) | above y 520: changed px, largest diff | whole frame: changed px | changed box |')
print('| --- | --- | --- | --- | --- | --- |')
worst = 0
for i, f in enumerate(frames):
    if i not in snaps:
        print(f'| {i // 2 + 1} | {f} | {f / 60:.3f} | no snapshot | | |')
        worst = max(worst, 10 ** 9)
        continue
    a = np.asarray(Image.open(snaps[i]).convert('RGB'), dtype=np.int16)
    b = np.asarray(Image.open(os.path.join(D, f'film-f{f}.png')).convert('RGB'), dtype=np.int16)
    d = np.abs(a - b).max(axis=2)
    ch = d > 24
    top = ch[:Y]
    worst = max(worst, int(top.sum()))
    ys, xs = np.nonzero(ch)
    box = f'x {xs.min()} to {xs.max()}, y {ys.min()} to {ys.max()}' if len(xs) else '-'
    print(f'| {i // 2 + 1} | {f} | {f / 60:.3f} | {int(top.sum())}, {int(d[:Y].max())} | {int(ch.sum())} | {box} |')
print(f'\nAbove y {Y}, the most changed pixels in any join frame: {worst}.')
