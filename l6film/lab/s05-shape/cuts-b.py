#!/usr/bin/env python3
"""Group B's cuts on rendered pixels: the last 60 fps frame of one scene's lab clip beside the first of the next.

  python3 -I lab/s05-shape/cuts-b.py        (from the film's root; needs ffmpeg, ffprobe, numpy, PIL)

Writes lab/s05-shape/cut-<a>-<b>.png (before | after | difference x4) and CUTS-PIXELS.md: the mean and largest
luma change over the whole frame and inside the carried drawing's box (the hosts and the floor left out). The two
frames are 1/60 s apart, so the dust, the hosts' passes and the encoder's noise step one frame between them; the
carried marks themselves are compared to the pixel by the probe at each scene's own time (CUTS.md, PROBE.md).
"""
import os
import subprocess
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.dirname(HERE)
luma = lambda a: 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def frame(clip, which):
    """The first or the last frame of a clip, as an array."""
    out = os.path.join(HERE, '_cut.png')
    if which == 'first':
        cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', clip, '-frames:v', '1', out]
    else:
        n = int(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', clip]).split()[0])
        cmd = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', clip, '-vf', f"select='eq(n\\,{n - 1})'", '-fps_mode', 'passthrough', '-frames:v', '1', out]
    subprocess.check_call(cmd)
    a = np.asarray(Image.open(out).convert('RGB')).astype(float)
    os.remove(out)
    return a


# cut, the scene before and after, what is carried, the carried drawing's box (x0, y0, x1, y1: between the hosts, above the floor)
CUTS = [
    ('s4-s5', 's04-recall', 's05-shape', 'S4 to S5 (act1, group A to B): the rows at P0, the staircase, its letters, the heading, the four chips', (300, 130, 1540, 780)),
    ('s5-s6', 's05-shape', 's06-far', 'S5 to S6 (act2): the chart at P1, its marks and legends, "how far?" and the leap\'s measure', (250, 130, 1680, 800)),
    ('s6-s7', 's06-far', 's07-slide', 'S6 to S7 (act3): the two bands, thirteen numbers, the three words, the specimen, its ladder, the tally', (200, 80, 1720, 830)),
    ('s7-s8', 's07-slide', 's08-swap', 'S7 to S8 (act4, group B to C): the tall chart at P7, its three strips, the switch, "transpose", "the names move"', (260, 130, 1750, 830)),
]
rows = ['# Group B\'s cuts, on rendered pixels', '',
        'Written by `lab/s05-shape/cuts-b.py`: the last 60 fps frame of a scene\'s lab clip against the first of the next (1/60 s apart: the dust, the hosts and the encoder step one frame). The probe compares the carried marks themselves (`CUTS.md`: 0.000 px on both cuts inside the group).', '',
        '| Cut | Clips | Whole frame: mean, largest change (0 to 255) | In the carried drawing\'s box: mean, largest | Pixels in the box changed by 24 or more |', '| - | - | - | - | - |']
for name, a, b, what, box in CUTS:
    ca = next((os.path.join(LAB, a, f) for f in ('clip-60fps.mp4', 'clip-60.mp4') if os.path.exists(os.path.join(LAB, a, f))), None)
    cb = next((os.path.join(LAB, b, f) for f in ('clip-60fps.mp4', 'clip-60.mp4') if os.path.exists(os.path.join(LAB, b, f))), None)
    if not ca or not cb:
        rows.append(f'| {what} | - | not rendered ({a if not ca else b} has no 60 fps clip yet) | - | - |')
        continue
    A, B = frame(ca, 'last'), frame(cb, 'first')
    d = np.abs(luma(A) - luma(B))
    x0, y0, x1, y1 = box
    inb = d[y0:y1, x0:x1]
    rows.append(f'| {what} | `{os.path.relpath(ca, LAB)}` (last), `{os.path.relpath(cb, LAB)}` (first) | {d.mean():.2f}, {d.max():.0f} | {inb.mean():.2f}, {inb.max():.0f} | {(inb >= 24).mean() * 100:.3f} % |')
    sheet = Image.new('RGB', (1920, 360))
    for i, im in enumerate((A, B, np.clip(np.abs(A - B) * 4, 0, 255))):
        sheet.paste(Image.fromarray(im.astype(np.uint8)).resize((640, 360), Image.LANCZOS), (640 * i, 0))
    sheet.save(os.path.join(HERE, f'cut-{name}.png'))
open(os.path.join(HERE, 'CUTS-PIXELS.md'), 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
