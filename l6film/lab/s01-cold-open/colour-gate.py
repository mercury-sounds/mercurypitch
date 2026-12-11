#!/usr/bin/env python3
"""The colour gate on 1j's rendered still (STORYBOARD § Build checks, Gold; HANDOFFS § Provisional values): the
six gold pairs as each colour vision sees them (Machado, Oliveira and Fernandes 2009, severity 1, on linear sRGB,
the kit's lab/kit-src/colour.py), on the film's own pixels. Writes lab/s01-cold-open/colour-gate-1j.png (normal,
protanopia, deuteranopia, tritanopia, each the still at half size) and COLOUR-GATE.md: CIELAB distance between
the gold of a paired stretch and the chrome of a bead, of an arrow and of the ghost's ring, sampled on the still.

  python3 -I lab/s01-cold-open/colour-gate.py [still.png]
"""
import os
import sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
still = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'clip-still-38.90.png')
M = {'normal': np.eye(3),
     'protanopia': [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]],
     'deuteranopia': [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]],
     'tritanopia': [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]]}
img = np.asarray(Image.open(still).convert('RGB')).astype(float) / 255
lin = np.where(img <= 0.04045, img / 12.92, ((img + 0.055) / 1.055) ** 2.4)
enc = lambda l: np.where(l <= 0.0031308, 12.92 * l, 1.055 * np.clip(l, 0, 1) ** (1 / 2.4) - 0.055)


def lab(l):
    X = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]) @ np.clip(l, 0, 1)
    f = lambda t: np.where(t > 0.008856, np.cbrt(t), 7.787 * t + 16 / 116)
    fx, fy, fz = f(X / np.array([0.9505, 1, 1.089]))
    return np.array([116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)])


# where to sample, screen px at F-lift (HANDOFFS § Framings): the moved line's first stretch between its beads at
# (320, 574) and (512, 574); the ghost's first stretch at y 790; a bead's flat chrome left of its highlight; arrow 3's
# shaft above its "≠"; the ground of a plain row
P = {'gold, moved line': (416, 574), 'gold, ghost': (416, 790), 'chrome bead': (326, 584), 'chrome arrow': (704, 380), 'ground (a row)': (416, 650)}
patch = lambda a, xy, r=1: a[xy[1] - r:xy[1] + r + 1, xy[0] - r:xy[0] + r + 1].reshape(-1, 3).mean(axis=0)
tiles, rows = [], ['# The colour gate on 1j, on the rendered still', '',
                   f'Written by `lab/s01-cold-open/colour-gate.py` from `{os.path.basename(still)}` (the answer complete, F-lift). Each vision is simulated on the '
                   'still itself (`colour-gate-1j.png`: normal, protanopia, deuteranopia, tritanopia). CIELAB ΔE between the gold of a paired stretch and the '
                   'chrome marks round it, sampled on the pixels (a ΔE over 10 reads as a different colour at a glance); no bead is lit blue in 1j (nothing sounds), '
                   'so the blue on screen is Merc himself. The gold stretch is also 5 units wide with a glow, the chrome line it replaced 4, the ghost\'s 2.', '',
                   '| Vision | gold (moved line) : chrome bead | gold (ghost) : chrome bead | gold : chrome arrow | gold : ground |', '| - | - | - | - | - |']
for k, m in M.items():
    sim = np.clip(lin @ np.array(m).T, 0, 1)
    s = {n: patch(sim, xy) for n, xy in P.items()}
    de = lambda a, b: float(np.linalg.norm(lab(s[a]) - lab(s[b])))
    rows.append(f"| {k} | {de('gold, moved line', 'chrome bead'):.1f} | {de('gold, ghost', 'chrome bead'):.1f} | {de('gold, moved line', 'chrome arrow'):.1f} | {de('gold, moved line', 'ground (a row)'):.1f} |")
    tiles.append(Image.fromarray((enc(sim) * 255 + 0.5).astype(np.uint8)).resize((960, 540), Image.LANCZOS))
sheet = Image.new('RGB', (1920, 1080))
for i, t in enumerate(tiles):
    sheet.paste(t, ((i % 2) * 960, (i // 2) * 540))
sheet.save(os.path.join(HERE, 'colour-gate-1j.png'))
rows += ['', 'Sampled colours in normal vision (sRGB): ' + '; '.join(f"{n} #{''.join(f'{int(round(v * 255)):02x}' for v in enc(patch(lin, xy)))}" for n, xy in P.items()) + '.']
open(os.path.join(HERE, 'COLOUR-GATE.md'), 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
