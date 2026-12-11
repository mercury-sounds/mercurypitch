#!/usr/bin/env python3
"""Landing time of labels: first frame where the box's mean luminance has made 10 % (start) and 90 % (settled) of its
rise, against the keyed word's start in cues.json."""
import json, subprocess, sys
import numpy as np
P = sys.argv[1]
cues = json.load(open(f'{P}/cues.json'))['cues']


def word(cue, w, n=0):
    hits = [x for x in cues[cue]['words'] if x[0].strip('",.?:;“”').lower().startswith(w.lower())]
    return hits[n][1]


L = [  # scene, start, label, box (x,y,w,h), cue, word, nth
    ('s05-siren', 73.17, 'no steps', (660, 322, 140, 44), 'o4', 'no', 0),
    ('s05-siren', 73.17, 'turns round here', (1200, 258, 270, 40), 'o4', 'inside', 0),
    ('s05-siren', 73.17, 'comfort line', (516, 712, 725, 34), 'b11', 'On', 0),
    ('s05-siren', 73.17, 'care line 2', (472, 772, 966, 30), 'b11', 'a', 0),
    ('s05-siren', 73.17, 'never the whole range', (620, 165, 362, 40), 'b11', 'whole', 0),
    ('s05-siren', 73.17, 'gentle', (1070, 352, 100, 34), 'b11', 'gentle', 0),
    ('s05-siren', 73.17, 'about speaking volume', (990, 398, 260, 32), 'b11', 'about', 0),
    ('s05-siren', 73.17, 'only as high as is easy', (975, 442, 290, 32), 'b11', 'only', 0),
    ('s06-sounds', 105.865, 'key', (240, 722, 810, 46), 'o5', 'lip', 0),
    ('s06-sounds', 105.865, 'brrr', (1480, 615, 70, 34), 'b12', 'loose', 0),
    ('s06-sounds', 105.865, 'pill 1', (660, 562, 288, 36), 'b12a', 'Will', 0),
    ('s06-sounds', 105.865, 'pill 2', (660, 634, 245, 36), 'b12a', 'change', 0),
    ('s06-sounds', 105.865, 'as in sing', (1204, 316, 220, 44), 'b13', 'sing', 0),
    ('s06-sounds', 105.865, 'soft palate', (1204, 436, 230, 44), 'b13', 'soft', 0),
    ('s06-sounds', 105.865, 'one line three sounds', (240, 662, 352, 38), 'o6', 'choice', 0),
    ('s06-sounds', 105.865, 'partly closed', (1072, 626, 256, 44), 'b14', 'close', 0),
    ('s06-sounds', 105.865, 'do they help singers', (1010, 400, 600, 64), 'o7', 'Do', 0),
    ('s06-sounds', 105.865, 'studies line', (1010, 504, 526, 34), 'b15', 'Studies', 0),
    ('s07-range', 167.195, 'range: lowest note to highest', (990, 350, 140, 40), 'b16', 'range', 0),
    ('s07-range', 167.195, '2 octaves', (990, 412, 140, 36), 'b16', 'Two', 0),
    ('s07-range', 167.195, 'chip range', (990, 398, 108, 52), 'b17', 'range', 0),
    ('s07-range', 167.195, 'chip illustration', (990, 568, 174, 52), 'b17', 'move', 0),
    ('s07-range', 167.195, 'study label', (990, 300, 450, 38), 'b17', 'recordings', 0),
    ('s07-range', 167.195, 'varied', (990, 492, 448, 36), 'b17', 'varied', 0),
]
cache = {}
for scene, start, label, (x, y, w, h), cue, wd, n in L:
    t = word(cue, wd, n)
    a, b = t - start - 1.0, t - start + 1.2
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{max(a, 0):.3f}', '-i', f'{P}/lab/{scene}/clip.mp4', '-t', f'{b - a:.3f}',
                          '-vf', f'crop={w}:{h}:{x}:{y},format=gray', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(float)
    m = fr.mean(axis=(1, 2))
    lo, hi = m[:5].mean(), m[-5:].mean()
    rise = hi - lo
    def first(fr_):
        idx = np.nonzero((m - lo) >= fr_ * rise)[0] if rise > 0 else []
        return max(a, 0) + idx[0] / 30 + start if len(idx) else float('nan')
    t10, t90 = first(0.1), first(0.9)
    print(f'{label:32s} word {wd!r} {t:7.2f}  starts {t10:7.2f} ({t10 - t:+.2f})  settled {t90:7.2f}  rise {rise:5.1f}')
