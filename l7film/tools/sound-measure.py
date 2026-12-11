"""Measure Lesson 7's sound against tools/facts-check.py's SOUNDS, what the scenes draw (assets/audio/kit-sound.json),
FACTS 103's bed and silences, and the series' level. Read-only: it reads cues.json, kit-sound.json, mix-report.json,
the mixes and the stems, and writes only into --out.

  python tools/sound-measure.py --out review/sound-01 [--measure-py <skill>/scripts/measure.py]

Writes <out>/SOUND.md (every table), <out>/sound.json (the same numbers) and <out>/tracks/<cue>.csv (each sound's
pitch track: one row every 10 ms of each voice or note, the drawn pitch, the measured, the error). With --measure-py
it also writes <out>/music-fx.flac (the music-only mix plus the effects stem: the mix the effects are judged in),
runs the skill's `measure.py audio` on it against music-only.wav into <out>/audio/, and deletes the FLAC again.

How it measures a pitch. A voice's pitch is the instantaneous frequency of its fundamental along its drawn path (a
held note is a path that stays put): the examples stem, cut to the voice's own span (a note's span for a tune or the
six notes, the whole glide for a siren or the climb: no other voice sounds there), is turned down to 0 Hz by the
path's own phase (the drawn pitch with no vibrato, integrated), low-passed (full weight to 30 Hz, a raised-cosine
taper to nothing at 55 Hz, under the lowest second partial's 110 Hz offset), and the slope of its phase read,
averaged over 5 ms round each 10 ms mark, from 30 ms after the start to 30 ms before the end. That is the measured
offset from the path; the drawn offset is FACTS 101's vibrato (5.5 Hz, 14 cents, grown in from 0 over 0.35 s from
the voice's start) for the "ooh", "ng" and trill, and nothing for the soft tone. The error is measured less drawn.
A note's onset is where its fundamental's amplitude, fitted with a line between 20 and 80 per cent of its held level,
starts from zero; a path's timing is its lag, the shift (0.1 ms steps, within 25 ms) that best fits the measured
pitch to the drawn path on its moving parts; the climb's every move is timed where the measured pitch crosses the
half-way between two notes, against SOUNDS's slide's middle. The vibrato is fitted on every voice or note of 0.6 s
or more: c(t) = D min(1, t / G) sin(2 pi r t + phi) + c0, r and G by grid (0.01 Hz, 0.01 s), D, phi and c0 by least
squares. Nothing here shares code with the mixer's synthesis: the drawn values come from FACTS 101's numbers and
SOUNDS, the measured ones from the written files.

Lesson 7 (tools/CHANGES.md, the sound step): rewritten from Lesson 6's, which measured steady notes only.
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
VIB = {'rate': 5.5, 'cents': 14.0, 'grow': 0.35}       # FACTS 101: what the "ooh"'s wave should measure
NAMES = ['C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'A♯', 'B']
LONG = 0.6                     # a note this long or longer carries enough of its wave to fit
TURNS = ('turn',)              # the viewer's turn (BRIEF § Audio: no line over it)
EDGE = 0.03                    # seconds left out of a pitch track at each end of a voice (its attack and release)


def facts():
    spec = importlib.util.spec_from_file_location('facts_check', os.path.join(HERE, 'facts-check.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def nm(m):
    m = float(m)
    return NAMES[int(round(m)) % 12] + str(int(round(m)) // 12 - 1) if abs(m - round(m)) < 1e-9 else f'{m:g}'


def hz(m):
    return 440.0 * 2 ** ((np.asarray(m, dtype=np.float64) - 69) / 12)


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




def path_at(path, t):
    p = np.asarray(path, dtype=np.float64)
    return np.interp(t, p[:, 0], p[:, 1])


def vib_drawn(t):
    return VIB['cents'] * np.minimum(1.0, t / VIB['grow']) * np.sin(2 * np.pi * VIB['rate'] * t)


def demod(x, path):
    """The fundamental along `path` ([seconds, MIDI] from the segment's start): (offset cents at each sample,
    amplitude at each sample). See the module's docstring."""
    n = len(x)
    t = np.arange(n) / SR
    f0 = hz(path_at(path, t))
    z = x * np.exp(-1j * 2 * np.pi * (np.cumsum(f0) - f0) / SR)
    Z = np.fft.fft(z)
    f = np.abs(np.fft.fftfreq(n, 1 / SR))
    Z *= 0.5 * (1 + np.cos(np.pi * np.clip((f - 30) / 25, 0, 1)))
    zl = np.fft.ifft(Z)
    df = np.gradient(np.unwrap(np.angle(zl))) * SR / (2 * np.pi)
    with np.errstate(divide='ignore', invalid='ignore'):
        cents = 1200 * np.log2(np.maximum(f0 + df, 1e-9) / f0)
    return cents, 2 * np.abs(zl)


def track(t0, dur, path, vib):
    """Rows (t from the voice's start, drawn MIDI, drawn offset cents, measured offset cents, error) every 10 ms,
    and the amplitude envelope."""
    x = seg(STEM['examples'], t0, t0 + dur)
    cents, amp = demod(x, path)
    half = int(0.0025 * SR)
    rows = []
    for k in range(int(np.ceil(EDGE / HOP - 1e-9)), int(np.floor((dur - EDGE) / HOP + 1e-9)) + 1):
        t = k * HOP
        i = int(round(t * SR))
        m = float(np.mean(cents[max(0, i - half):i + half + 1]))
        d = float(vib_drawn(t)) if vib else 0.0
        rows.append((round(t, 3), float(path_at(path, t)), d, m, m - d))
    return rows, amp


def onset(t0, dur, path):
    """A voice's measured onset on the film clock: its fundamental's rise, fitted with a line between 20 and 80 per
    cent of its held level, extrapolated to zero."""
    pre = 0.25
    x = seg(STEM['examples'], t0 - pre, t0 + dur)
    p = np.asarray(path, dtype=np.float64).copy()
    p[:, 0] += pre
    p = np.vstack([[0.0, p[0, 1]], p])
    _, amp = demod(x, p)
    t = np.arange(len(x)) / SR - pre
    held = float(np.median(amp[(t > 0.1) & (t < max(0.12, dur - 0.2))]))
    near = np.nonzero(np.abs(t) <= 0.06)[0]
    i0 = near[np.argmin(amp[near])]
    rise = np.arange(i0, len(amp))
    hi = rise[np.argmax(amp[rise] >= 0.8 * held)]
    sel = np.arange(i0, hi + 1)
    sel = sel[(amp[sel] >= 0.2 * held) & (amp[sel] <= 0.8 * held)]
    a, b = np.polyfit(t[sel], amp[sel], 1)
    return t0 + (-b / a)


def lag(rows, path):
    """The shift of the drawn path (seconds; + is the sound late) that best fits the measured pitch, on the samples
    where the path moves (0.1 ms steps within 25 ms); None for a path that never moves."""
    t = np.array([r[0] for r in rows])
    meas = np.array([r[1] + (r[3] - r[2]) / 100 for r in rows])     # the measured pitch less the drawn vibrato, MIDI
    slope = np.abs(np.gradient(path_at(path, t), t)) > 1e-6
    if slope.sum() < 5:
        return None
    best = min(np.arange(-0.025, 0.02501, 0.0001), key=lambda d: float(np.sum((path_at(path, t[slope] - d) - meas[slope]) ** 2)))
    return float(best)


def crossings(rows, path):
    """For each move of a stepping path (two points on one note, then a short slide to the next), the time the
    measured pitch crosses half-way, against the slide's own middle: [(from, to, drawn, measured)]."""
    t = np.array([r[0] for r in rows])
    meas = np.array([r[1] + (r[3] - r[2]) / 100 for r in rows])
    out = []
    for (a, m0), (b, m1) in zip(path, path[1:]):
        if m0 == m1 or b - a > 0.1:
            continue
        mid, half = (a + b) / 2, (m0 + m1) / 2
        sel = (t > a - 0.06) & (t < b + 0.06)
        tt, mm = t[sel], meas[sel] - half
        k = np.nonzero(np.sign(mm[:-1]) != np.sign(mm[1:]))[0]
        if not len(k):
            out.append((m0, m1, mid, None))
            continue
        i = k[np.argmin(np.abs(tt[k] - mid))]
        tc = tt[i] - mm[i] * (tt[i + 1] - tt[i]) / (mm[i + 1] - mm[i])
        out.append((m0, m1, mid, float(tc)))
    return out


def vibrato(rows):
    """Fit D min(1, t/G) sin(2 pi r t + phi) + c0 to a voice's measured offset: (r, D, G, residual)."""
    t = np.array([r[0] for r in rows])
    c = np.array([r[3] for r in rows])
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


def parts_of(path):
    """A path's named parts for the table: a siren's rise, top and fall; the climb's notes; one part otherwise."""
    p = path
    if len(p) == 4 and p[0][1] == p[3][1] and p[1][1] == p[2][1] and p[1][1] != p[0][1]:
        return [('rise', p[0][0], p[1][0]), ('top', p[1][0], p[2][0]), ('fall', p[2][0], p[3][0])]
    if len(p) > 4:
        out = []
        for (a, m0), (b, m1) in zip(p, p[1:]):
            if m0 == m1 and b > a:
                out.append((nm(m0), a, b))
        return out
    return [('whole', p[0][0], p[-1][0])]


def pitch_tables(F, out):
    """Every voice of every sound: its pitch against the drawn, its timing against SOUNDS's."""
    rows_all, vib, per_sound, moves = [], [], [], []
    os.makedirs(os.path.join(out, 'tracks'), exist_ok=True)
    for cue, c in sorted(((k, c) for k, c in C.items() if c['type'] == 'sound'), key=lambda kv: kv[1]['start']):
        csv_rows, recs = [], []
        for vi, v in enumerate(F.SOUNDS[c['sound']]):
            has_vib = v['timbre'] != 'soft'
            if v['notes']:
                units = [(f'{i + 1} {nm(m)}', at, d, [[0.0, m], [d, m]]) for i, (m, at, d) in enumerate(v['notes'])]
            else:
                units = [('voice', 0.0, v['path'][-1][0], v['path'])]
            for label, at, d, path in units:
                t0 = c['start'] + at
                rows, _ = track(t0, d, path, has_vib)
                err = np.array([r[4] for r in rows])
                on = onset(t0, d, path)
                rec = {'cue': cue, 'sound': c['sound'], 'voice': v['host'] or 'no host', 'timbre': v['timbre'], 'unit': label,
                       'from': nm(path[0][1]), 'onset': round(t0, 3), 'measured_onset': round(on, 4), 'onset_ms': round((on - t0) * 1000, 2),
                       'len': d, 'max': float(np.abs(err).max()), 'rms': float(np.sqrt(np.mean(err ** 2))), 'centre': float(np.mean(err)),
                       'parts': []}
                if not v['notes']:
                    lg = lag(rows, path)
                    rec['lag_ms'] = None if lg is None else round(lg * 1000, 2)
                    tt = np.array([r[0] for r in rows])
                    for name, a, b in parts_of(path):
                        sel = (tt >= a) & (tt <= b)
                        if sel.sum():
                            rec['parts'].append({'part': name, 'from': a, 'to': b, 'max': float(np.abs(err[sel]).max()),
                                                 'rms': float(np.sqrt(np.mean(err[sel] ** 2)))})
                    if len(path) > 4:
                        cr = crossings(rows, path)
                        rec['moves'] = [{'from': nm(a), 'to': nm(b), 'drawn': round(mid, 4), 'measured': None if tc is None else round(tc, 4),
                                         'ms': None if tc is None else round((tc - mid) * 1000, 2)} for a, b, mid, tc in cr]
                        moves += [dict(m, cue=cue) for m in rec['moves']]
                if has_vib and d >= LONG - 1e-9:
                    r, D, G, res = vibrato(rows)
                    rec.update({'rate': r, 'depth': D, 'grow': G, 'fit_rms': res})
                    vib.append(rec)
                elif not has_vib:
                    rec['wave_cents'] = float(np.abs(np.array([r[3] for r in rows])).max())   # a tone with no vibrato: its largest wobble
                recs.append(rec)
                csv_rows += [(vi + 1, label) + r for r in rows]
        with open(os.path.join(out, 'tracks', cue + '.csv'), 'w', newline='') as fh:
            w = csv.writer(fh)
            w.writerow(['voice', 'unit', 't_s', 'drawn_midi', 'drawn_offset_cents', 'measured_offset_cents', 'error_cents'])
            for r in csv_rows:
                w.writerow(list(r[:2]) + [f'{r[2]:.2f}', f'{r[3]:.4f}'] + [f'{x:.3f}' for x in r[4:]])
        rows_all += recs
        per_sound.append({'cue': cue, 'sound': c['sound'], 'start': c['start'], 'n': len(recs),
                          'max': max(r['max'] for r in recs), 'rms': float(np.sqrt(np.mean([r['rms'] ** 2 for r in recs]))),
                          'centre': max(recs, key=lambda r: abs(r['centre']))['centre'],
                          'onset_ms': max(recs, key=lambda r: abs(r['onset_ms']))['onset_ms'],
                          'lag_ms': next((r.get('lag_ms') for r in recs if r.get('lag_ms') is not None), None),
                          'picture': REPORT['sounds'][cue]['picture']})
    return rows_all, vib, per_sound, moves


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
    """The pad's windows against FACTS 103, the pad under the lines and sounds, and the five silences."""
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
    # the five pauses that keep only the room tone: every other stem there, and the floor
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
    """No line over a sound or the viewer's turn: on the cue sheet (mix-report) and in the voice stem."""
    rows = []
    for k, s, e in spans('sound') + [(k, C[k]['start'], C[k]['end']) for k in TURNS]:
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
    L = ['# Sound 01: the sung examples, the bed, the effects and the mix (Lesson 7)', '',
         f'Measured by `tools/sound-measure.py` from `assets/audio/` ({REPORT["total"]} s). Every number below is read from the',
         'written files; nobody has listened yet.', '']
    ps = data['per_sound']
    L += ['## 1. Pitch and timing against `SOUNDS`', '',
          'Per sound, its worst voice or note. "Max" and "RMS" are the cents error of the measured pitch against the drawn one',
          '(the note or path with FACTS 101\'s vibrato round it; the soft tone with none), "centre" the worst mean error, "onset" the',
          'worst measured onset less `SOUNDS`\'s (ms), "lag" a path\'s best-fit shift against `SOUNDS`\'s path (ms, + late).', '',
          '| Cue | Sound | Starts | Voices or notes | Max (cents) | RMS (cents) | Centre (cents) | Onset (ms) | Lag (ms) | Picture |',
          '| --- | ----- | ------ | --------------- | ----------- | ----------- | -------------- | ---------- | -------- | ------- |']
    for r in ps:
        lg = '' if r['lag_ms'] is None else '%+.2f' % r['lag_ms']
        L.append(f"| `{r['cue']}` | `{r['sound']}` | {r['start']:.3f} | {r['n']} | {r['max']:.2f} | {r['rms']:.2f} | {r['centre']:+.3f} | "
                 f"{r['onset_ms']:+.2f} | {lg} | {r['picture']} |")
    nn = data['notes']
    L += ['', f"All {len(nn)} voices and notes: max error {max(n['max'] for n in nn):.2f} cents, RMS over all "
          f"{np.sqrt(np.mean([n['rms'] ** 2 for n in nn])):.2f} cents, worst centre {max(abs(n['centre']) for n in nn):.3f} cents, "
          f"onsets {min(n['onset_ms'] for n in nn):+.2f} to {max(n['onset_ms'] for n in nn):+.2f} ms. Each one:", '',
          '| Cue | Voice | Timbre | Note or voice | From | Onset (s) | Measured (s) | Onset (ms) | Length (s) | Max | RMS | Centre | Lag (ms) |',
          '| --- | ----- | ------ | ------------- | ---- | --------- | ------------ | ---------- | ---------- | --- | --- | ------ | -------- |']
    for n in nn:
        lg = n.get('lag_ms')
        L.append(f"| `{n['cue']}` | {n['voice']} | {n['timbre']} | {n['unit']} | {n['from']} | {n['onset']:.3f} | {n['measured_onset']:.4f} | "
                 f"{n['onset_ms']:+.2f} | {n['len']:g} | {n['max']:.2f} | {n['rms']:.2f} | {n['centre']:+.3f} | {'' if lg is None else '%+.2f' % lg} |")
    paths = [n for n in nn if n['parts']]
    if paths:
        L += ['', 'Each glide by its parts (a siren\'s rise, top and fall; the climb\'s every held note), cents against the drawn:', '',
              '| Cue | Part | From (s) | To (s) | Max | RMS |', '| --- | ---- | -------- | ------ | --- | --- |']
        for n in paths:
            for p in n['parts']:
                L.append(f"| `{n['cue']}` | {p['part']} | {p['from']:g} | {p['to']:g} | {p['max']:.2f} | {p['rms']:.2f} |")
    mv = data['moves']
    if mv:
        got = [m['ms'] for m in mv if m['ms'] is not None]
        L += ['', f"The climb's {len(mv)} moves, each timed where the measured pitch crosses half-way between its two notes, against",
              f"the middle of `SOUNDS`'s 0.02 s slide: {min(got):+.2f} to {max(got):+.2f} ms ({len(mv) - len(got)} not found).", '',
              '| Move | Drawn middle (s) | Measured (s) | Off (ms) |', '| ---- | ---------------- | ------------ | -------- |']
        for m in mv:
            got_t = '' if m['measured'] is None else '%.4f' % m['measured']
            got_ms = '' if m['ms'] is None else '%+.2f' % m['ms']
            L.append(f"| {m['from']} to {m['to']} | {m['drawn']:.3f} | {got_t} | {got_ms} |")
    vb = data['vibrato']
    arr = lambda k: np.array([v[k] for v in vb])
    soft = [n for n in nn if 'wave_cents' in n]
    L += ['', '## 2. The vibrato', '',
          f'Fitted on every "ooh", "ng" or trill voice or note of {LONG} s or more (FACTS 101: 5.5 Hz, 14 cents, grown in over 0.35 s,',
          'round the note or the path). The soft tone has none: its largest measured wobble is '
          + (f"{max(n['wave_cents'] for n in soft):.2f} cents over its {len(soft)} notes." if soft else 'not measured.'), '',
          '| | Rate (Hz) | Depth (cents) | Grown in over (s) | Fit residual (cents RMS) |',
          '| - | --------- | ------------- | ----------------- | ------------------------ |',
          f"| FACTS 101 | {VIB['rate']} | {VIB['cents']} | {VIB['grow']} | |",
          f"| median | {np.median(arr('rate')):.2f} | {np.median(arr('depth')):.2f} | {np.median(arr('grow')):.2f} | {np.median(arr('fit_rms')):.3f} |",
          f"| range | {arr('rate').min():.2f} to {arr('rate').max():.2f} | {arr('depth').min():.2f} to {arr('depth').max():.2f} | "
          f"{arr('grow').min():.2f} to {arr('grow').max():.2f} | {arr('fit_rms').min():.3f} to {arr('fit_rms').max():.3f} |", '',
          '| Cue | Voice | Timbre | Note or voice | Length (s) | Rate | Depth | Grown in | Residual |',
          '| --- | ----- | ------ | ------------- | ---------- | ---- | ----- | -------- | -------- |']
    for v in vb:
        L.append(f"| `{v['cue']}` | {v['voice']} | {v['timbre']} | {v['unit']} | {v['len']:g} | {v['rate']:.2f} | {v['depth']:.2f} | {v['grow']:.2f} | {v['fit_rms']:.3f} |")
    b = data['bed']
    L += ['', '## 3. The pad\'s windows against FACTS 103, and the five silences', '',
          f"The open fifth on E ({', '.join(REPORT['pad']['notes'])}: {', '.join(str(h) for h in REPORT['pad']['hz'])} Hz). "
          f"FACTS 103's nineteen places (eight act transitions, eleven pauses) with no window: {', '.join(b['missing']) or 'none'}; "
          f"windows on anything else: {', '.join(b['extra']) or 'none'}. The pad's stem outside every window's swell peaks at "
          f"{f1(b['outside_peak'])} dBFS; under the lines at {f1(b['under']['line'])} and under the sounds at {f1(b['under']['sound'])}.", '',
          '| Holds | Sounds (from, to) | Full (from, to) | After | Before | Peak (dBFS) | RMS (dBFS) | Meets a line, sound or silence |',
          '| ----- | ----------------- | --------------- | ----- | ------ | ----------- | ---------- | ------------------------------ |']
    for w in b['windows']:
        L.append(f"| {', '.join(w['holds'])} | {w['sounds'][0]:.3f}, {w['sounds'][1]:.3f} | {w['full'][0]:.3f}, {w['full'][1]:.3f} | "
                 f"`{w['after']}` | `{w['before']}` | {f1(w['peak'])} | {f1(w['rms'])} | {', '.join(w['meets']) or 'none'} |")
    L += ['', 'The five pauses that keep only the room tone: the peak of every other stem summed, the room tone\'s level, and',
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
    L += ['', '## 5. No line over a sound or the viewer\'s turn', '',
          f"On the cue sheet: {len(o['cue_sheet'])} lines overlap a sound or the turn"
          + (': ' + '; '.join(f"`{x['line']}` over `{x['sound']}` by {x['overlap']} s" for x in o['cue_sheet']) if o['cue_sheet'] else '') + '.',
          'In the voice stem, its peak inside each sound and the turn, and the line and the quiet either side:', '',
          '| Cue | From | To | Voice peak inside (dBFS) | After the line (line, s) | Before the line (line, s) |',
          '| --- | ---- | -- | ------------------------ | ------------------------ | ------------------------- |']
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
          '| Lesson 6 final film (the brief) | -16.0 | | -2.7 | | | |']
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
          f"music in its own band; this film's music there is the room tone and, where a whoosh meets a pad window, the pad's three",
          f"sines (E3, B3, E4, all under 330 Hz). Against the narration, as Lessons 5 and 6 judged them: a line's loudest 50 ms reads",
          f"{wh['narration_loudest']} dBFS RMS (median), {wh['narration_loudest_2_8k']} in 2 to 8 kHz.", '',
          '| Whoosh | From, to | Peak at | Cut | Next line | Sample peak (dBFS) | Loudest 50 ms (dBFS) | Under the narration (dB) | In 2-8 kHz, under (dB) | Under 150 Hz | Over 6 kHz | Rise 10-90 % |',
          '| ------ | -------- | ------- | --- | --------- | ------------------ | -------------------- | ------------------------ | ---------------------- | ------------ | ---------- | ------------ |']
    for r in wh['rows']:
        L.append(f"| `{r['mark']}` | {r['from']:.3f} to {r['to']:.3f} | {r['peak_at']:.3f} | {r['cut']:.3f} | {r['next_line']:.3f} | {r['sample_peak']:.1f} | "
                 f"{r['loudest']:.1f} | {r['under_narration']} | {r['under_narration_2_8k']} | {r['below_150']} % | {r['above_6k']} % | {r['rise_ms']} ms |")
    if REPORT.get('differences'):
        L += ['', '## 9. Sounds whose picture differs (mixed with `--let`; the sound follows `SOUNDS`)', '']
        for k, bad in REPORT['differences'].items():
            L += [f'- `{k}`: ' + '; '.join(bad)]
    else:
        kit = REPORT.get('kit', {})
        src = kit.get('sources', kit) if isinstance(kit, dict) else {}
        L += ['', '## 9. Sound against picture, from the same numbers', '',
              f"None differs: mix.py ran without `--let`, and every sound's notes and paths as the scenes and the kit draw them "
              f"(`assets/audio/kit-sound.json`, read in node) equal `SOUNDS`. Files read, with their sha256 in `mix-report.json`: {len(src)}"
              + (f"; `assets/lib/gauge.js` {src['assets/lib/gauge.js'][:12]}." if 'assets/lib/gauge.js' in src else '.')]
    open(os.path.join(out, 'SOUND.md'), 'w').write('\n'.join(L) + '\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=os.path.join(ROOT, 'review/sound-01'))
    ap.add_argument('--measure-py')
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    F = facts()
    notes, vib, per_sound, moves = pitch_tables(F, args.out)
    bed = bed_tables()
    chimes = chime_table()
    ov = overlap_table()
    lv, mixes, resid = levels()
    wh = whoosh_table()
    if args.measure_py:
        run_measure_py(args.measure_py, args.out)
    data = {'notes': notes, 'vibrato': vib, 'per_sound': per_sound, 'moves': moves, 'bed': bed, 'chimes': chimes, 'overlaps': ov,
            'levels': lv, 'mixes': mixes, 'residual': resid, 'whooshes': wh}
    json.dump(data, open(os.path.join(args.out, 'sound.json'), 'w'), indent=1, default=float)
    write_md(args.out, data)
    nn = notes
    print(f"sound-measure: {len(nn)} voices and notes, max {max(n['max'] for n in nn):.2f} cents, onsets {min(n['onset_ms'] for n in nn):+.2f} to "
          f"{max(n['onset_ms'] for n in nn):+.2f} ms; vibrato {np.median([v['rate'] for v in vib]):.2f} Hz, {np.median([v['depth'] for v in vib]):.2f} cents, "
          f"{np.median([v['grow'] for v in vib]):.2f} s; full {mixes['full']['integrated']} LUFS, {mixes['full']['range']} LU, {mixes['full']['true_peak']} dBTP; "
          f"pad missing {bed['missing'] or 'none'}; {len(ov['cue_sheet'])} lines over a sound")


if __name__ == '__main__':
    main()
