#!/usr/bin/env python3
"""WCAG contrast of text in a box: text colour = 98th-percentile-luminance pixels, ground = median of the box's
darkest 50 %. usage: contrast.py clip t x y w h [label] ..."""
import subprocess, sys
import numpy as np


def lin(c):
    c = c / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def lum(rgb):
    r, g, b = lin(rgb[..., 0]), lin(rgb[..., 1]), lin(rgb[..., 2])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


args = sys.argv[1:]
clip = args[0]
for i in range(1, len(args), 6):
    t, x, y, w, h, label = args[i:i + 6]
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', t, '-i', clip, '-frames:v', '1', '-vf', f'crop={w}:{h}:{x}:{y}',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    px = np.frombuffer(raw, np.uint8).reshape(int(h), int(w), 3).astype(float)
    L = lum(px).ravel()
    fg = np.percentile(L, 99)
    bg = np.median(np.sort(L)[: len(L) // 2])
    print(f'{label:40s} t {t}: text L {fg:.3f}, ground L {bg:.4f}, contrast {(fg + 0.05) / (bg + 0.05):.1f}:1')
