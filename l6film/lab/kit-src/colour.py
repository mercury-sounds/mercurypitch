#!/usr/bin/env python3
"""The colour gate for the gold of a lit segment (HANDOFFS § Provisional values): gold against chrome and against
the lit blue, for normal vision and each colour-vision deficiency (Machado, Oliveira and Fernandes 2009, severity 1,
on linear sRGB), as CIELAB distance; and each against the ground as WCAG contrast. Writes lab/kit-tune/COLOUR.md.

  python3 -I lab/kit-src/colour.py
"""
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
C = {'gold': '#ffd84d', 'chrome': '#c3ccd6', 'blue': '#58a6ff', 'orange': '#ff7448', 'ground': '#0d1117'}
M = {'normal': np.eye(3),
     'protanopia': [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]],
     'deuteranopia': [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]],
     'tritanopia': [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]]}


def lin(c):
    v = np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)]) / 255
    return np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)


def lab(l):
    X = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]) @ np.clip(l, 0, 1)
    f = lambda t: np.where(t > 0.008856, np.cbrt(t), 7.787 * t + 16 / 116)
    fx, fy, fz = f(X / np.array([0.9505, 1, 1.089]))
    return np.array([116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)])


lum = lambda l: 0.2126 * l[0] + 0.7152 * l[1] + 0.0722 * l[2]
out = ['# The gold of a lit segment, for every eye', '', 'Written by `lab/kit-src/colour.py`. CIELAB ΔE between the colours as each vision sees them '
       '(a ΔE over 10 reads as a different colour at a glance); WCAG contrast of each on the ground. The gold segment is also 5 units wide '
       'with a 10-unit glow at 30 %, the chrome 4 units: the gate does not rest on hue alone (`lab/kit-tune/still-1.50.png`, `still-5.50.png`).', '',
       '| Vision | gold : chrome ΔE | gold : blue ΔE | gold : orange ΔE | gold on ground | chrome on ground |', '| - | - | - | - | - | - |']
for k, m in M.items():
    s = {n: np.array(m) @ lin(c) for n, c in C.items()}
    de = lambda a, b: np.linalg.norm(lab(s[a]) - lab(s[b]))
    cr = lambda a, b: (max(lum(s[a]), lum(s[b])) + 0.05) / (min(lum(s[a]), lum(s[b])) + 0.05)
    out.append(f"| {k} | {de('gold', 'chrome'):.1f} | {de('gold', 'blue'):.1f} | {de('gold', 'orange'):.1f} | {cr('gold', 'ground'):.1f}:1 | {cr('chrome', 'ground'):.1f}:1 |")
open(os.path.join(HERE, '..', 'kit-tune', 'COLOUR.md'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
