"""Measure the film's sound against tools/facts-check.py's SOUNDS, the notes the scenes light
(assets/audio/kit-sound.json), FACTS 83's bed and silences, and the series' level. Read-only: it reads
cues.json, kit-sound.json, mix-report.json, the mixes and the stems, and writes only into --out.

  python tools/sound-measure.py --out review/sound-01 [--measure-py <skill>/scripts/measure.py]

Writes <out>/SOUND.md (every table), <out>/sound.json (the same numbers) and <out>/tracks/<cue>.csv
(each sound's pitch track: one row every 10 ms per note, the drawn cents, the measured, the error).
With --measure-py it also writes <out>/music-fx.flac (the music-only mix plus the effects stem: the
mix the effects are judged in), runs the skill's `measure.py audio` on it against music-only.wav
into <out>/audio/, and deletes the FLAC again.

How it measures. A sung note's pitch is the instantaneous frequency of its fundamental: the examples
stem, cut to the note's own span (no other note of its voice sounds there), is band-passed round the
note (full weight within 3 semitones, a raised-cosine taper to nothing at 4, in the frequency domain),
made analytic, and the phase's slope read, averaged over 5 ms round each 10 ms mark, from 30 ms after
the onset to 30 ms before the end. The drawn pitch is the note with the "ooh"'s vibrato as FACTS 81
gives it (5.5 Hz, 14 cents, grown in from 0 over 0.35 s from the note's start); the error is the
measured less the drawn, and its mean is the note's centre. The onset is where the fundamental's
amplitude, fitted with a line between 20 and 80 per cent of its held level, starts from zero. The
vibrato is fitted on every note of 0.6 s or more: c(t) = D min(1, t / G) sin(2 pi r t + phi) + c0, r
and G by grid (0.01 Hz, 0.01 s), D, phi and c0 by least squares. Nothing here shares code with the
mixer's synthesis: the drawn values come from FACTS 81's numbers and SOUNDS, the measured ones from
the written files.

Lesson 6 (tools/CHANGES.md, the sound step): rewritten. Lesson 5's measured its contours, gauge,
starts, ticks and landings, which this film does not have.
"""
import argparse, csv, importlib.util, json, os, subprocess
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SR = 48000
HOP = 0.010
A = os.path.join(ROOT, 'assets/audio')
CUES = json.load(open(os.path.join(ROOT, 'cues.json')))
C, TOTAL = CUES['cues'], CUES['total']
K = json.load(open(os.path.join(A, 'kit-sound.json')))
REPORT = json.load(open(os.path.join(A, 'mix-report.json')))
STEM = {n: os.path.join(A, 'stems', n + '.flac') for n in ('voice', 'examples', 'fx', 'bed', 'stings', 'floor')}
FULL, MUSIC = os.path.join(A, 'full.wav'), os.path.join(A, 'music-only.wav')
VIB = {'rate': 5.5, 'cents': 14.0, 'grow': 0.35}       # FACTS 81: what the "ooh"'s wave should measure
NAMES = ['C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'A♯', 'B']
LONG = 0.6                     # a note this long or longer carries enough of its wave to fit


def facts():
    spec = importlib.util.spec_from_file_location('facts_check', os.path.join(HERE, 'facts-check.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def nm(m):
    return NAMES[m % 12] + str(m // 12 - 1)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def seg(path, a, b):
    """Seconds a to b of a file, its first channel, as float64 (silence outside the file)."""
    i0, i1 = int(round(a * SR)), int(round(b * SR))
    info = sf.info(path)
    assert info.samplerate == SR, path
    lo, hi = max(0, i0), min(info.frames, i1)
    x, _ = sf.read(path, start=lo, stop=hi, dtype='float64', always_2d=True) if hi > lo else (np.zeros((0, 1)), SR)
    return np.pad(x[:, 0], (lo - i0, max(0, i1 - max(hi, lo))))


def db(v, floor=-200.0):
    return float(20 * np.log10(v)) if v > 10 ** (floor / 20) else floor


def fundamental(x, base):
    """The analytic signal of x round `base`: full weight within 3 semitones, a raised-cosine
    taper to nothing at 4, so a neighbouring note's partial near the edge cannot ring into it."""
    n = len(x)
    X = np.fft.fft(x)
    f = np.fft.fftfreq(n, 1 / SR)
    with np.errstate(divide='ignore', invalid='ignore'):
        semis = np.abs(12 * np.log2(np.where(f > 0, f, 1e-9) / base))
    w = np.where(f > 0, 0.5 * (1 + np.cos(np.pi * np.clip(semis - 3, 0, 1))), 0.0)
    return np.fft.ifft(2 * X * w)


def drawn(t):
    return VIB['cents'] * np.minimum(1.0, t / VIB['grow']) * np.sin(2 * np.pi * VIB['rate'] * t)


def note_track(t0, dur, midi):
    """Rows (t from the onset, drawn cents, measured cents, error) every 10 ms of one note."""
    x = seg(STEM['examples'], t0, t0 + dur)
    z = fundamental(x, hz(midi))
    f = np.gradient(np.unwrap(np.angle(z))) * SR / (2 * np.pi)
    with np.errstate(divide='ignore', invalid='ignore'):
        cents = 1200 * np.log2(np.maximum(f, 1e-9) / hz(midi))
    half = int(0.0025 * SR)
    rows = []
    for k in range(3, int(np.floor((dur - 0.03) / HOP + 1e-9)) + 1):
        t = k * HOP
        i = int(round(t * SR))
        m = float(np.mean(cents[max(0, i - half):i + half + 1]))
        d = float(drawn(t))
        rows.append((round(t, 3), d, m, m - d))
    return rows


def onset(t0, dur, midi):
    """The note's measured onset on the film clock: its fundamental's rise, fitted with a line
    between 20 and 80 per cent of its held level, extrapolated to zero."""
    pre = 0.25
    x = seg(STEM['examples'], t0 - pre, t0 + dur)
    amp = np.abs(fundamental(x, hz(midi)))
    t = np.arange(len(x)) / SR - pre
    held = float(np.median(amp[(t > 0.1) & (t < max(0.12, dur - 0.2))]))
    # the quietest point within 60 ms of the expected onset, then the rise after it
    near = np.nonzero(np.abs(t) <= 0.06)[0]
    i0 = near[np.argmin(amp[near])]
    rise = np.arange(i0, len(amp))
    hi = rise[np.argmax(amp[rise] >= 0.8 * held)]
    sel = np.arange(i0, hi + 1)
    sel = sel[(amp[sel] >= 0.2 * held) & (amp[sel] <= 0.8 * held)]
    a, b = np.polyfit(t[sel], amp[sel], 1)
    return t0 + (-b / a)


def vibrato(rows):
    """Fit D min(1, t/G) sin(2 pi r t + phi) + c0 to a note's measured cents: (r, D, G, residual)."""
    t = np.array([r[0] for r in rows])
    c = np.array([r[2] for r in rows])
    best = None
    for r in np.arange(5.0, 6.0001, 0.01):
        s, co = np.sin(2 * np.pi * r * t), np.cos(2 * np.pi * r * t)
        for G in np.arange(0.15, 0.6001, 0.01):
            g = np.minimum(1.0, t / G)
            M = np.stack([g * s, g * co, np.ones_like(t)], 1)
            coef, res, *_ = np.linalg.lstsq(M, c, rcond=None)
            e = float(np.sum((M @ coef - c) ** 2))
            if best is None or e < best[0]:
                best = (e, r, G, float(np.hypot(coef[0], coef[1])))
    e, r, G, D = best
    return r, D, G, float(np.sqrt(e / len(t)))


def pitch_tables(F, out):
    """Every note of every sound: its pitch against the drawn, its onset against SOUNDS's."""
    notes, vib, per_sound = [], [], []
    os.makedirs(os.path.join(out, 'tracks'), exist_ok=True)
    for cue, c in sorted(((k, c) for k, c in C.items() if c['type'] == 'sound'), key=lambda kv: kv[1]['start']):
        rows_out = []
        sound_notes = []
        for i, (v, m, at, d) in enumerate(F.SOUNDS[c['sound']]):
            t0 = c['start'] + at
            rows = note_track(t0, d, m)
            err = np.array([r[3] for r in rows])
            on = onset(t0, d, m)
            rec = {'cue': cue, 'i': i + 1, 'voice': v, 'note': nm(m), 'midi': m, 'hz': round(hz(m), 2), 'onset': round(t0, 3),
                   'measured_onset': round(on, 4), 'onset_ms': round((on - t0) * 1000, 2), 'max': float(np.abs(err).max()),
                   'rms': float(np.sqrt(np.mean(err ** 2))), 'centre': float(np.mean(err)), 'len': d}
            if d >= LONG - 1e-9:
                r, D, G, res = vibrato(rows)
                rec.update({'rate': r, 'depth': D, 'grow': G, 'fit_rms': res})
                vib.append(rec)
            notes.append(rec)
            sound_notes.append(rec)
            rows_out += [(i + 1, v, nm(m)) + r for r in rows]
        with open(os.path.join(out, 'tracks', cue + '.csv'), 'w', newline='') as fh:
            w = csv.writer(fh)
            w.writerow(['note', 'voice', 'name', 't_s', 'drawn_cents', 'measured_cents', 'error_cents'])
            for r in rows_out:
                w.writerow(list(r[:3]) + [f'{r[3]:.2f}'] + [f'{x:.3f}' for x in r[4:]])
        per_sound.append({'cue': cue, 'sound': c['sound'], 'start': c['start'], 'n': len(sound_notes),
                          'max': max(n['max'] for n in sound_notes), 'rms': float(np.sqrt(np.mean([n['rms'] ** 2 for n in sound_notes]))),
                          'centre': max(sound_notes, key=lambda n: abs(n['centre']))['centre'],
                          'onset_ms': max(sound_notes, key=lambda n: abs(n['onset_ms']))['onset_ms']})
    return notes, vib, per_sound


def ebur(path, mono=False):
    """ffmpeg's EBU R128 summary: integrated, range, true peak (one channel read when mono)."""
    af = 'pan=mono|c0=c0,ebur128=peak=true' if mono else 'ebur128=peak=true'
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', af, '-f', 'null', '-'], capture_output=True, text=True)
    lines = r.stderr.splitlines()
    val = lambda key: next(float(l.split()[1]) for l in reversed(lines) if l.strip().startswith(key))
    return val('I:'), val('LRA:'), val('Peak:')


def peak_rms(x):
    if not len(x):
        return -200.0, -200.0
    return db(float(np.abs(x).max())), db(float(np.sqrt(np.mean(x ** 2))))


def spans(kind):
    return [(k, c['start'], c['end']) for k, c in C.items() if c['type'] == kind]


def bed_tables():
    """The pad's windows against FACTS 83, the pad under the lines and sounds, and the twelve silences."""
    pad = REPORT['pad']
    wins = REPORT['bed']
    rows = []
    for w in wins:
        a, b = w['sounds']
        full = seg(STEM['bed'], *w['full']) if w['full'][1] > w['full'][0] else np.zeros(0)
        pk, rms = peak_rms(full)
        hits = [k for k, s, e in spans('line') + spans('sound') + [(k, C[k]['start'], C[k]['end']) for k in pad['silent']]
                if s < b and e > a]
        rows.append({'holds': w['holds'], 'sounds': w['sounds'], 'full': w['full'], 'after': w['after'], 'before': w['before'],
                     'peak': pk, 'rms': rms, 'meets': hits})
    want = list(pad['acts']) + list(pad['pauses'])
    missing = [k for k in want if not any(k in w['holds'] for w in wins)]
    extra = [k for w in wins for k in w['holds'] if k not in want]
    # the bed stem everywhere outside its windows' swells: it must be digital silence
    x, _ = sf.read(STEM['bed'], dtype='float64', always_2d=True)
    x = x[:, 0]
    mask = np.ones(len(x), bool)
    for w in wins:
        mask[int(w['sounds'][0] * SR):int(np.ceil(w['sounds'][1] * SR)) + 1] = False
    outside = db(float(np.abs(x[mask]).max())) if mask.any() else -200.0
    under = {}
    for kind in ('line', 'sound'):
        under[kind] = max(db(float(np.abs(x[int(s * SR):int(e * SR)]).max())) if e > s else -200.0 for _, s, e in spans(kind))
    del x
    # the twelve pauses that keep only the room tone: every other stem there, and the floor
    silences = []
    for k in pad['silent']:
        s, e = C[k]['start'], C[k]['end']
        other = sum(seg(STEM[n], s, e) for n in ('voice', 'examples', 'fx', 'bed', 'stings'))
        floor = seg(STEM['floor'], s, e)
        fullx = seg(FULL, s, e)
        silences.append({'pause': k, 'from': s, 'to': e, 'others_peak': peak_rms(other)[0], 'floor_rms': peak_rms(floor)[1],
                         'full_rms': peak_rms(fullx)[1], 'full_minus_floor_peak': peak_rms(fullx - floor)[0]})
    return {'windows': rows, 'missing': missing, 'extra': extra, 'outside_peak': outside, 'under': under, 'silences': silences}


def overlap_table():
    """No line over a sound or a turn: on the cue sheet (mix-report) and in the voice stem."""
    rows = []
    for k, s, e in spans('sound') + [(k, C[k]['start'], C[k]['end']) for k in ('turn-d', 'turn-f')]:
        v = seg(STEM['voice'], s, e)
        rows.append({'cue': k, 'from': s, 'to': e, 'voice_peak': peak_rms(v)[0], **REPORT['gaps'].get(k, {})})
    return {'cue_sheet': REPORT['overlaps'], 'measured': rows}


def chime_table():
    out = []
    for k, st in REPORT['stings'].items():
        s0 = st['first']
        x = seg(STEM['stings'], s0, min(TOTAL, s0 + 8))
        env = np.abs(x)
        pk = env.max()
        ring = s0 + np.nonzero(env > pk * 10 ** (-60 / 20))[0][-1] / SR
        nxt = st.get('next_swell')
        bed_after = None
        if nxt is not None:
            # past the swell that ends on the chime's first note (the pad's gate is exact zero outside its windows)
            b = np.abs(seg(STEM['bed'], s0, nxt + 1.0))
            z = np.argmax(b == 0)
            nz = z + np.nonzero(b[z:] > 10 ** (-90 / 20))[0]
            bed_after = round(s0 + nz[0] / SR, 3) if len(nz) else None
        out.append({'sting': k, 'first': s0, 'notes': st['notes'], 'ring_end': round(ring, 3), 'next_swell': nxt, 'bed_starts': bed_after,
                    'overlap': round(max(0.0, ring - bed_after), 3) if bed_after else 0.0})
    return out


def band(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


def loudest(x, win=0.05):
    """The loudest `win` seconds' RMS of x, dBFS, on a 10 ms hop."""
    n, h = int(win * SR), int(0.01 * SR)
    if len(x) < n:
        return db(float(np.sqrt(np.mean(x ** 2))))
    c = np.concatenate([[0.0], np.cumsum(x ** 2)])
    e = (c[n::h][: (len(x) - n) // h + 1] - c[:-n:h][: (len(x) - n) // h + 1]) / n
    return db(float(np.sqrt(e.max())))


def whoosh_table():
    """The whooshes against the narration, as Lesson 5 judged them: measure.py's in-band numbers read
    against the music, and this film's music has nothing in a whoosh's band but the room tone."""
    lines = [(k, c['start'], c['end']) for k, c in C.items() if c['type'] == 'line']
    full_l, hi_l = [], []
    for k, s, e in lines:
        v = seg(STEM['voice'], s, e)
        full_l.append(loudest(v))
        hi_l.append(loudest(band(v, 2000, 8000)))
    nf, nh = float(np.median(full_l)), float(np.median(hi_l))
    rows = []
    for k, w in REPORT['whooshes'].items():
        x = seg(STEM['fx'], w['from'], w['to'])
        X = np.abs(np.fft.rfft(x)) ** 2
        f = np.fft.rfftfreq(len(x), 1 / SR)
        env = np.abs(x)
        sm = np.convolve(env, np.ones(int(0.01 * SR)) / int(0.01 * SR), 'same')
        i10, i90 = np.argmax(sm >= 0.1 * sm.max()), np.argmax(sm >= 0.9 * sm.max())
        lf, hf = loudest(x), loudest(band(x, 2000, 8000))
        rows.append({'mark': k, 'from': w['from'], 'to': w['to'], 'peak_at': round(w['from'] + np.argmax(sm) / SR, 3),
                     'cut': round(C[k]['start'] - 0.15, 3), 'next_line': w['next_line'], 'sample_peak': db(float(env.max())),
                     'loudest': lf, 'under_narration': round(nf - lf, 1), 'under_narration_2_8k': round(nh - hf, 1),
                     'below_150': round(100 * float(X[f < 150].sum() / X.sum()), 2), 'above_6k': round(100 * float(X[f > 6000].sum() / X.sum()), 2),
                     'rise_ms': round((i90 - i10) / SR * 1000)})
    return {'narration_loudest': round(nf, 1), 'narration_loudest_2_8k': round(nh, 1), 'rows': rows}


def levels():
    rows = []
    for n, p in STEM.items():
        if not os.path.exists(p):
            continue
        I1, _, _ = ebur(p, mono=True)
        I2, LRA, TP = ebur(p)
        x, _ = sf.read(p, dtype='float32', always_2d=True)
        rows.append({'stem': n, 'one_channel': I1, 'file': I2, 'true_peak': TP, 'sample_peak': db(float(np.abs(x[:, 0]).max())),
                     'target': REPORT['balance'].get(n, {}).get('target'), 'bytes': os.path.getsize(p)})
        del x
    mixes = {}
    for label, p in (('full', FULL), ('music-only', MUSIC)):
        I, LRA, TP = ebur(p)
        x, _ = sf.read(p, dtype='float32', always_2d=True)
        mixes[label] = {'integrated': I, 'range': LRA, 'true_peak': TP, 'sample_peak': db(float(np.abs(x).max())),
                        'clipped': int((np.abs(x) >= 1.0 - 2 ** -23).sum()), 'bytes': os.path.getsize(p)}
        del x
    # the stems add up to full.wav
    resid = 0.0
    step = 30 * SR
    n = sf.info(FULL).frames
    for i0 in range(0, n, step):
        f = seg(FULL, i0 / SR, min(n, i0 + step) / SR)
        s = sum(seg(p, i0 / SR, min(n, i0 + step) / SR) for p in STEM.values() if os.path.exists(p))
        resid = max(resid, float(np.abs(f - s).max()))
    return rows, mixes, db(resid)


def run_measure_py(measure_py, out):
    """The skill's audio measure: the effects in the mix they sit in (music-only + fx) against the music."""
    x, _ = sf.read(MUSIC, dtype='float32', always_2d=True)
    fx, _ = sf.read(STEM['fx'], dtype='float32', always_2d=True)
    tmp = os.path.join(out, 'music-fx.flac')
    sf.write(tmp, x + fx, SR, format='FLAC', subtype='PCM_24')
    del x, fx
    try:
        subprocess.run(['python3', measure_py, 'audio', tmp, '--music-only', MUSIC, '--out', os.path.join(out, 'audio')], check=True)
    finally:
        os.remove(tmp)


def f1(v, d=1):
    return '-inf' if v is None or v <= -199 else f'{v:.{d}f}'


def write_md(out, data):
    L = ['# Sound 01: the sung examples, the bed, the effects and the mix', '',
         f'Measured by `tools/sound-measure.py` from `assets/audio/` ({REPORT["total"]} s). Every number below is read from the',
         'written files; nobody has listened yet.', '']
    ps = data['per_sound']
    L += ['## 1. Pitch and onsets against `SOUNDS`', '',
          'Per sound: the worst note. "Max" and "RMS" are the cents error against the drawn pitch (the note with FACTS 81\'s',
          'vibrato), "centre" the worst note\'s mean error, "onset" the worst note\'s measured onset less `SOUNDS`\'s (ms). The',
          'notes the scenes light are the same notes at the same onsets in every sound (`mix.py` stops otherwise).', '',
          '| Cue | Sound | Starts | Notes | Max (cents) | RMS (cents) | Centre (cents) | Onset (ms) |',
          '| --- | ----- | ------ | ----- | ----------- | ----------- | -------------- | ---------- |']
    for r in ps:
        L.append(f"| `{r['cue']}` | `{r['sound']}` | {r['start']:.3f} | {r['n']} | {r['max']:.2f} | {r['rms']:.2f} | {r['centre']:+.3f} | {r['onset_ms']:+.2f} |")
    nn = data['notes']
    L += ['', f"All {len(nn)} notes: max error {max(n['max'] for n in nn):.2f} cents, RMS over all "
          f"{np.sqrt(np.mean([n['rms'] ** 2 for n in nn])):.2f} cents, worst centre {max(abs(n['centre']) for n in nn):.3f} cents, "
          f"onsets {min(n['onset_ms'] for n in nn):+.2f} to {max(n['onset_ms'] for n in nn):+.2f} ms. Every note, with its own numbers:", '',
          '| Cue | # | Voice | Note | Hz | Onset (s) | Measured (s) | Onset (ms) | Max | RMS | Centre |',
          '| --- | - | ----- | ---- | -- | --------- | ------------ | ---------- | --- | --- | ------ |']
    for n in nn:
        L.append(f"| `{n['cue']}` | {n['i']} | {n['voice']} | {n['note']} | {n['hz']} | {n['onset']:.3f} | {n['measured_onset']:.4f} | "
                 f"{n['onset_ms']:+.2f} | {n['max']:.2f} | {n['rms']:.2f} | {n['centre']:+.3f} |")
    vb = data['vibrato']
    arr = lambda k: np.array([v[k] for v in vb])
    L += ['', '## 2. The vibrato', '',
          f'Fitted on the {len(vb)} notes of {LONG} s or more (FACTS 81: 5.5 Hz, 14 cents, grown in over 0.35 s).', '',
          '| | Rate (Hz) | Depth (cents) | Grown in over (s) | Fit residual (cents RMS) |',
          '| - | --------- | ------------- | ----------------- | ------------------------ |',
          f"| FACTS 81 | {VIB['rate']} | {VIB['cents']} | {VIB['grow']} | |",
          f"| median | {np.median(arr('rate')):.2f} | {np.median(arr('depth')):.2f} | {np.median(arr('grow')):.2f} | {np.median(arr('fit_rms')):.3f} |",
          f"| range | {arr('rate').min():.2f} to {arr('rate').max():.2f} | {arr('depth').min():.2f} to {arr('depth').max():.2f} | "
          f"{arr('grow').min():.2f} to {arr('grow').max():.2f} | {arr('fit_rms').min():.3f} to {arr('fit_rms').max():.3f} |", '',
          '| Cue | # | Note | Length (s) | Rate | Depth | Grown in | Residual |', '| --- | - | ---- | ---------- | ---- | ----- | -------- | -------- |']
    for v in vb:
        L.append(f"| `{v['cue']}` | {v['i']} | {v['voice']} {v['note']} | {v['len']:g} | {v['rate']:.2f} | {v['depth']:.2f} | {v['grow']:.2f} | {v['fit_rms']:.3f} |")
    b = data['bed']
    L += ['', '## 3. The pad\'s windows against FACTS 83, and the twelve silences', '',
          f"The open fifth on C ({', '.join(REPORT['pad']['notes'])}: {', '.join(str(h) for h in REPORT['pad']['hz'])} Hz). "
          f"FACTS 83's thirteen places with no window: {', '.join(b['missing']) or 'none'}; windows on anything else: "
          f"{', '.join(b['extra']) or 'none'}. The pad's stem outside every window's swell peaks at {f1(b['outside_peak'])} dBFS; "
          f"under the lines at {f1(b['under']['line'])} and under the sounds at {f1(b['under']['sound'])}.", '',
          '| Holds | Sounds (from, to) | Full (from, to) | After | Before | Peak (dBFS) | RMS (dBFS) | Meets a line, sound or silence |',
          '| ----- | ----------------- | --------------- | ----- | ------ | ----------- | ---------- | ------------------------------ |']
    for w in b['windows']:
        L.append(f"| {', '.join(w['holds'])} | {w['sounds'][0]:.3f}, {w['sounds'][1]:.3f} | {w['full'][0]:.3f}, {w['full'][1]:.3f} | "
                 f"`{w['after']}` | `{w['before']}` | {f1(w['peak'])} | {f1(w['rms'])} | {', '.join(w['meets']) or 'none'} |")
    L += ['', 'The twelve pauses that keep only the room tone: the peak of every other stem summed, the room tone\'s level, and',
          'full.wav there (and full.wav less the room tone, which differs from the other stems only by 24-bit rounding).', '',
          '| Pause | From | To | Other stems, peak (dBFS) | Room tone, RMS (dBFS) | full.wav, RMS (dBFS) | full less room tone, peak (dBFS) |',
          '| ----- | ---- | -- | ------------------------ | --------------------- | -------------------- | -------------------------------- |']
    for s in b['silences']:
        L.append(f"| `{s['pause']}` | {s['from']:.3f} | {s['to']:.3f} | {f1(s['others_peak'])} | {f1(s['floor_rms'])} | {f1(s['full_rms'])} | {f1(s['full_minus_floor_peak'])} |")
    L += ['', '## 4. The chimes against the pad', '', '| Sting | First note | Notes | Rings to (-60 dB) | Pad\'s next swell | Pad sounds from | Overlap (s) |',
          '| ----- | ---------- | ----- | ----------------- | ---------------- | --------------- | ----------- |']
    for c in data['chimes']:
        L.append(f"| `{c['sting']}` | {c['first']:.3f} | {c['notes']} | {c['ring_end']:.3f} | {c['next_swell'] if c['next_swell'] is not None else 'none'} | "
                 f"{c['bed_starts'] if c['bed_starts'] is not None else 'none'} | {c['overlap']:.3f} |")
    o = data['overlaps']
    L += ['', '## 5. No line over a sound or a turn', '',
          f"On the cue sheet: {len(o['cue_sheet'])} lines overlap a sound or a turn"
          + (': ' + '; '.join(f"`{x['line']}` over `{x['sound']}` by {x['overlap']} s" for x in o['cue_sheet']) if o['cue_sheet'] else '') + '.',
          'In the voice stem, its peak inside each sound and turn, and the quiet between the sound and the lines either side:', '',
          '| Cue | From | To | Voice peak inside (dBFS) | After its line (s) | Before the next (s) |', '| --- | ---- | -- | ------------------------ | ------------------ | ------------------- |']
    for r in o['measured']:
        L.append(f"| `{r['cue']}` | {r['from']:.3f} | {r['to']:.3f} | {f1(r['voice_peak'])} | {r.get('after_line')} | {r.get('before_line')} |")
    lv, mx = data['levels'], data['mixes']
    L += ['', '## 6. The stems\' levels', '',
          f"Integrated loudness as one channel (how `mix.py` balances them) and as the stereo file; peaks of the file. The stems add up to",
          f"full.wav to {f1(data['residual'])} dBFS (24-bit rounding).", '',
          '| Stem | Target (LUFS, one channel) | One channel (LUFS) | File (LUFS) | True peak (dBTP) | Sample peak (dBFS) | Size (MB) |',
          '| ---- | -------------------------- | ------------------ | ----------- | ---------------- | ------------------ | --------- |']
    for r in lv:
        L.append(f"| {r['stem']} | {r['target']} | {r['one_channel']:.1f} | {r['file']:.1f} | {r['true_peak']:.1f} | {r['sample_peak']:.1f} | {r['bytes'] / 1e6:.1f} |")
    lim, vl = REPORT['limiter'], REPORT.get('voice_limiter')
    L += ['', '## 7. The full mix', '',
          '| Mix | Integrated (LUFS) | Range (LU) | True peak (dBTP) | Sample peak (dBFS) | Clipped samples | Size (MB) |',
          '| --- | ----------------- | ---------- | ---------------- | ------------------ | --------------- | --------- |',
          '| Lesson 5 final | -16.0 | 5.0 | -2.5 | | | |']
    for k, m in mx.items():
        L.append(f"| {k} | {m['integrated']:.1f} | {m['range']:.1f} | {m['true_peak']:.1f} | {m['sample_peak']:.1f} | {m['clipped']} | {m['bytes'] / 1e6:.1f} |")
    if vl:
        L += ['', f"The voice's own limiter (ceiling {vl['ceiling_dbfs']} dBFS, release {vl['release_s']} s): most {vl['most_db']} dB at "
              f"{vl['at']} s, {vl['seconds_under']} s under it, {vl['seconds_over_1db']} s over 1 dB, {vl['seconds_over_3db']} s over 3 dB."]
    L += [f"The bus limiter (ceiling {lim['ceiling_dbfs']} dBFS): most {lim['most_db']} dB at {lim['at']} s, {lim['seconds_under']} s under it, "
          f"{lim['seconds_over_1db']} s over 1 dB. The master gain: {REPORT['master']['gain_db']:+.2f} dB."]
    wh = data['whooshes']
    L += ['', '## 8. The whooshes', '',
          f"`measure.py audio` (in `audio/`: music-only.wav with the fx stem, against music-only.wav) reads each whoosh against the",
          f"music in its own band, and this film's music there is the room tone alone (the pad is three sines under 270 Hz), so it",
          f"reads them 25 to 26 dB over it and flags every one \"over silence in its band: judge by ear\". As Lesson 5 judged its",
          f"whooshes, then, against the narration: a line's loudest 50 ms reads {wh['narration_loudest']} dBFS RMS (median), "
          f"{wh['narration_loudest_2_8k']} in 2 to 8 kHz.", '',
          '| Whoosh | From, to | Peak at | Cut | Next line | Sample peak (dBFS) | Loudest 50 ms (dBFS) | Under the narration (dB) | In 2-8 kHz, under (dB) | Under 150 Hz | Over 6 kHz | Rise 10-90 % |',
          '| ------ | -------- | ------- | --- | --------- | ------------------ | -------------------- | ------------------------ | ---------------------- | ------------ | ---------- | ------------ |']
    for r in wh['rows']:
        L.append(f"| `{r['mark']}` | {r['from']:.3f} to {r['to']:.3f} | {r['peak_at']:.3f} | {r['cut']:.3f} | {r['next_line']:.3f} | {r['sample_peak']:.1f} | "
                 f"{r['loudest']:.1f} | {r['under_narration']} | {r['under_narration_2_8k']} | {r['below_150']} % | {r['above_6k']} % | {r['rise_ms']} ms |")
    open(os.path.join(out, 'SOUND.md'), 'w').write('\n'.join(L) + '\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=os.path.join(ROOT, 'review/sound-01'))
    ap.add_argument('--measure-py')
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    F = facts()
    notes, vib, per_sound = pitch_tables(F, args.out)
    bed = bed_tables()
    chimes = chime_table()
    ov = overlap_table()
    lv, mixes, resid = levels()
    wh = whoosh_table()
    if args.measure_py:
        run_measure_py(args.measure_py, args.out)
    data = {'notes': notes, 'vibrato': vib, 'per_sound': per_sound, 'bed': bed, 'chimes': chimes, 'overlaps': ov, 'levels': lv,
            'mixes': mixes, 'residual': resid, 'whooshes': wh}
    json.dump(data, open(os.path.join(args.out, 'sound.json'), 'w'), indent=1, default=float)
    write_md(args.out, data)
    nn = notes
    print(f"sound-measure: {len(nn)} notes, max {max(n['max'] for n in nn):.2f} cents, onsets {min(n['onset_ms'] for n in nn):+.2f} to "
          f"{max(n['onset_ms'] for n in nn):+.2f} ms; vibrato {np.median([v['rate'] for v in vib]):.2f} Hz, {np.median([v['depth'] for v in vib]):.2f} cents, "
          f"{np.median([v['grow'] for v in vib]):.2f} s; full {mixes['full']['integrated']} LUFS, {mixes['full']['range']} LU, {mixes['full']['true_peak']} dBTP; "
          f"pad missing {bed['missing'] or 'none'}; {len(ov['cue_sheet'])} lines over a sound")


if __name__ == '__main__':
    main()
