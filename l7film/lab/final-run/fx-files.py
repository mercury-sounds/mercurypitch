"""LEAD-ANSWERS 185, item 8: the two files critic F-01 measured the whooshes with, made again from the stems.

  <l5 venv python> lab/final-run/fx-files.py <stems dir> <out dir>

Writes <out dir>/nonvoice.flac (examples + fx + bed + stings + floor) and <out dir>/nofx.flac (examples + bed + floor),
stereo, 24 bit, as the stems carry them (they add up to full.wav), so measure.py audio finds the whooshes and the two
chimes as its effects, as in the critic's `audio-fx-vs-bed.md`.
"""
import os, sys
import numpy as np
import soundfile as sf

d, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
st = {}
for k in ('examples', 'fx', 'bed', 'stings', 'floor'):
    x, sr = sf.read(os.path.join(d, k + '.flac'), dtype='float32')
    st[k] = x
for name, keys in (('nonvoice', ('examples', 'fx', 'bed', 'stings', 'floor')), ('nofx', ('examples', 'bed', 'floor'))):
    y = sum(st[k].astype(np.float64) for k in keys)
    sf.write(os.path.join(out, name + '.flac'), y.astype(np.float32), sr, format='FLAC', subtype='PCM_24')
    print(os.path.join(out, name + '.flac'), y.shape, f'peak {20 * np.log10(np.abs(y).max() + 1e-12):.2f} dBFS')
