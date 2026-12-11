"""LEAD-ANSWERS 185, item 8: try high shelves on the whoosh stem before mix.py is changed.

  <l5 venv python> lab/final-run/whoosh-shelf.py [gain_db:hz ...]

Reads assets/audio/stems/*.flac (the stems as full.wav carries them) and mix-report.json's whoosh spans. For each
whoosh, the 2-8 kHz lift as measure.py audio takes it (fourth-order Butterworth high-pass 2 kHz and low-pass 8 kHz,
25 ms chunks, 50 ms windows, the music floored at -50 dBFS), the mix being everything but the voice and the music
everything but the voice, the whooshes and the chimes (as critic F-01 compared them). A candidate shelf replaces
mix.py's (-6 dB at 2 kHz) on each whoosh: the stem is filtered by the ratio of the two responses. Prints the lift
and the in-band peak (the whoosh's own band, 600 to 1350 Hz) for the current shelf and each candidate.
"""
import json, os, sys
import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SR = 48000


def shelf(f, gain_db, f0):
    A = 10 ** (gain_db / 40)
    w0 = 2 * np.pi * f0 / SR
    cw, al = np.cos(w0), np.sin(w0) / 2 * np.sqrt(2)
    b = (A * ((A + 1) + (A - 1) * cw + 2 * np.sqrt(A) * al), -2 * A * ((A - 1) + (A + 1) * cw), A * ((A + 1) + (A - 1) * cw - 2 * np.sqrt(A) * al))
    a = ((A + 1) - (A - 1) * cw + 2 * np.sqrt(A) * al, 2 * ((A - 1) - (A + 1) * cw), (A + 1) - (A - 1) * cw - 2 * np.sqrt(A) * al)
    z = np.exp(-1j * 2 * np.pi * np.asarray(f, dtype=np.float64) / SR)
    return (b[0] + b[1] * z + b[2] * z * z) / (a[0] + a[1] * z + a[2] * z * z)


def bandpow(x, lo, hi):
    """Power per 25 ms chunk after fourth-order Butterworth skirts (magnitude only, in the FFT domain)."""
    n = len(x)
    X = np.fft.rfft(x.astype(np.float64))
    f = np.maximum(np.fft.rfftfreq(n, 1 / SR), 1e-3)
    m2 = (1 / (1 + (lo / f) ** 8)) * (1 / (1 + (f / hi) ** 8))
    y = np.fft.irfft(X * np.sqrt(m2), n)
    c = int(SR * 0.025)
    k = n // c
    return (y[: k * c].reshape(k, c) ** 2).mean(1)


def db(p):
    return 10 * np.log10(max(p, 1e-12))


stem = lambda name: sf.read(os.path.join(ROOT, 'assets/audio/stems', name + '.flac'), dtype='float32')[0][:, 0]
fx = stem('fx')
rest = stem('examples') + stem('bed') + stem('floor')
stings = stem('stings')
W = json.load(open(os.path.join(ROOT, 'assets/audio/mix-report.json')))['whooshes']
cands = [(-6.0, 2000.0)] + [tuple(float(v) for v in a.split(':')) for a in sys.argv[1:]]
print('shelf'.ljust(16) + ''.join(f'{k:>12s}' for k in W) + '   (2-8 kHz lift dB / in-band peak dB over music)')
for g, f0 in cands:
    row = []
    for k, w in W.items():
        i0, i1 = int((w['from'] - 0.35) * SR), int((w['to'] + 0.65) * SR)
        seg = fx[i0:i1].astype(np.float64)
        if (g, f0) != (-6.0, 2000.0):
            n = 1 << int(np.ceil(np.log2(len(seg) * 2)))
            fr = np.fft.rfftfreq(n, 1 / SR)
            seg = np.fft.irfft(np.fft.rfft(seg, n) * shelf(fr, g, f0) / shelf(fr, -6.0, 2000.0), n)[: len(seg)]
        mix = seg + rest[i0:i1] + stings[i0:i1]
        mus = rest[i0:i1]
        lo_s, hi_s = int(0.30 / 0.025), int((0.30 + 0.80) / 0.025)       # the whoosh's own span, 0.05 s round it
        out = []
        for lo, hi in ((2000.0, 8000.0), (600.0, 1350.0)):
            pm, pu = bandpow(mix, lo, hi)[lo_s:hi_s], bandpow(mus, lo, hi)[lo_s:hi_s]
            wm, wu = (pm[:-1] + pm[1:]) / 2, (pu[:-1] + pu[1:]) / 2
            out.append(db(wm.max()) - max(db(wu.max()), -50.0))
        row.append(f'{out[0]:+5.1f}/{out[1]:+5.1f}')
    print(f'{g:+.1f} dB {f0:.0f} Hz'.ljust(16) + ''.join(f'{r:>12s}' for r in row))
