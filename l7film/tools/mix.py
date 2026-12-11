"""Build Lesson 7's soundtrack from cues.json: the narration; every sung example as FACTS 101 gives its voice
(the app's "ooh", its "ng" and its lip trill, and the soft tone that is no voice) on the notes and paths of
FACTS 102; the quiet open fifth on E only where FACTS 103 lets it sound; room tone under the whole film; one
soft whoosh per act change; and Lesson 1's chimes.

  python tools/mix.py               (a Python with numpy and soundfile; ffmpeg on the path)
  python tools/mix.py --let climb   the same, letting through a sound whose picture differs from SOUNDS: the
                                    sound still follows SOUNDS, the difference is printed and kept in the report

Writes assets/audio/full.wav (everything), assets/audio/music-only.wav (the bed, the room tone and the stings:
what the effects are measured against), assets/audio/stems/*.flac (voice, examples, fx, bed, stings, floor:
lossless) and assets/audio/mix-report.json (every level and time it chose, and each voice's synthesis). The
stems carry the limiter's gain and the final gain, so they add up to full.wav (to the 24-bit step), and bed +
stings + floor is music-only.wav. Reads cues.json, assets/voice/<line>.wav, tools/facts-check.py (SOUNDS and
the page's constants, in code) and, through tools/sound-kit.mjs (run here first), what the scenes draw for
each sound: assets/audio/kit-sound.json.

Every time is a cue's, so a re-voice re-times the sound with the picture: no second is typed here but a
sound's own shape (an attack, a release, a margin round a line, the whoosh's lead). The notes, paths, onsets
and lengths are SOUNDS's, never typed; each sound's length must equal its cue's, and its notes or path must
equal what its scene draws (kit-sound.json), or the run stops and names the difference with the scene's and
the kit's files and lines.

Everything is generated here: the voices are the page's (kit/sound.ts, kit/timbre.ts, read by facts-check.py:
the partials, the lowpasses at Q 0.5, the vibrato, the trill's wobble and its breath from the page's own seed),
the pad is Lesson 2's on E, the chimes Lesson 1's, the voice lines the local scratch takes until the owner's final
takes are imported. No downloaded music or sound.

Lesson 7 (tools/CHANGES.md, the sound step): rewritten from Lesson 6's. Gone: its steady-note "ooh", its duet
and count-ins (LEAD-ANSWERS 145's -3 dB), the pad on C and its lists. New: a voice on a path (the vibrato
swinging round it), the "ng" and lip-trill timbres and the soft tone, SOUNDS in its Lesson 7 shape, paths
checked against the scenes as functions of time, the pad on E with FACTS 103's lists, and `--let`.
"""
import importlib.util, json, os, subprocess, sys
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SR = 48000
CACHE = os.path.join(ROOT, 'assets/audio/cache')


def facts():
    """tools/facts-check.py, as a module: SOUNDS (FACTS 102's table as data), length(), the page's constants."""
    spec = importlib.util.spec_from_file_location('facts_check', os.path.join(HERE, 'facts-check.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def hz(midi):
    return 440.0 * 2 ** ((np.asarray(midi, dtype=np.float64) - 69) / 12)


def load(path):
    """Any audio file, as mono float32 at SR, through ffmpeg (cached)."""
    os.makedirs(CACHE, exist_ok=True)
    out = os.path.join(CACHE, os.path.basename(path) + '.wav')
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(path):
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', path, '-ac', '1', '-ar', str(SR), out], check=True)
    x, _ = sf.read(out, dtype='float32')
    return x


def env_adsr(n, a=0.02, r=0.12, sustain=1.0):
    t = np.arange(n) / SR
    dur = n / SR
    e = np.minimum(1.0, t / max(a, 1e-4)) * sustain
    rel = np.clip((dur - t) / max(r, 1e-4), 0, 1)
    return (e * rel).astype(np.float32)


def place(buf, x, t, gain=1.0):
    i = int(round(t * SR))
    if i >= len(buf):
        return
    j = min(len(buf), i + len(x))
    buf[i:j] += gain * x[: j - i]




# ---------------------------------------------------------------- the voices (FACTS 101)
# Every number of the timbres is the page's, read from facts-check.py (which checks it against kit/sound.ts and
# kit/timbre.ts): MERC_PARTIALS, OOH_LOWPASS, MERC_VIBRATO, NG_LOWPASS_HZ, TRILL_HZ, TRILL_DEPTH, AIR_HZ, AIR_Q,
# AIR_LEVEL, SOFT_PARTIALS, SOFT_LOWPASS, MERC_GAIN, NOTE_GAIN. Only the envelope is the films' own:
ATTACK = {'merc': 0.09, 'soft': 0.035}   # the page's attacks (kit/sound.ts build: merc 0.09, soft 0.035), linear here
RELEASE = 0.18                           # the films' "ooh" (Lesson 4 film FACTS 67): the release closes on the sound's
                                         # last sample, so no tail runs past its cue (the page's 0.34 rings after it)
AIR_SEED = 0x7a11                        # kit/timbre.ts airBuffer: one second of white noise from mulberry32(0x7a11)


def mulberry32(seed, n):
    """kit/dom.ts mulberry32, sample for sample: n uniforms in [0, 1)."""
    a, out = seed & 0xffffffff, np.empty(n)
    imul = lambda x, y: (x * y) & 0xffffffff
    for i in range(n):
        a = (a + 0x6D2B79F5) & 0xffffffff
        t = imul(a ^ (a >> 15), a | 1)
        t ^= (t + imul(t ^ (t >> 7), t | 61)) & 0xffffffff
        out[i] = ((t ^ (t >> 14)) & 0xffffffff) / 4294967296
    return out


def rbj(kind, f, f0, q):
    """An RBJ cookbook biquad's complex response at the frequencies f, as the Web Audio BiquadFilterNode makes it."""
    w0 = 2 * np.pi * f0 / SR
    al, cw = np.sin(w0) / (2 * q), np.cos(w0)
    if kind == 'lowpass':
        b = ((1 - cw) / 2, 1 - cw, (1 - cw) / 2)
    else:                                   # 'bandpass': constant 0 dB peak gain
        b = (al, 0.0, -al)
    a = (1 + al, -2 * cw, 1 - al)
    z = np.exp(-1j * 2 * np.pi * np.asarray(f, dtype=np.float64) / SR)
    return (b[0] + b[1] * z + b[2] * z * z) / (a[0] + a[1] * z + a[2] * z * z)


_AIR = {}


def breath(n, F):
    """The trill's breath: the page's one-second loop of white noise (mulberry32 from AIR_SEED, -1 to 1) through
    its bandpass (AIR_HZ, AIR_Q). The loop is filtered circularly, which is the looped source's steady state; it
    starts from the buffer's first sample at the voice's start (breath.start(at))."""
    if 'loop' not in _AIR:
        x = mulberry32(AIR_SEED, SR) * 2 - 1
        X = np.fft.rfft(x)
        _AIR['loop'] = np.fft.irfft(X * rbj('bandpass', np.fft.rfftfreq(SR, 1 / SR), F.AIR_HZ, F.AIR_Q), SR)
    return np.resize(_AIR['loop'], n)


def sing(F, timbre, midi, amp, vibrato=True):
    """One voice, its own: `midi` is its pitch at every sample (a path is linear in semitones between its points,
    so exponential in hertz: kit/sound.ts contourVoice). The page's oscillator plays a normalised periodic wave
    (its partials, peak 1), the vibrato on its detune grown in from 0 at the voice's start (phase 0 there, as the
    page's LFO), through a lowpass at Q 0.5. A Q 0.5 lowpass's magnitude is 1 / (1 + (f / fc)^2) (its two poles
    meet), so each partial takes that gain at its own instantaneous frequency, and the lowpass follows the glide.
    "ng" is the same at NG_LOWPASS_HZ; the trill wobbles the filtered tone and its breath together. Then the
    envelope: a linear attack, a release that closes on the last sample."""
    n = len(midi)
    t = np.arange(n) / SR
    kind = 'soft' if timbre == 'soft' else 'merc'
    parts = F.SOFT_PARTIALS if kind == 'soft' else F.MERC_PARTIALS
    fc = F.SOFT_LOWPASS if kind == 'soft' else (F.NG_LOWPASS_HZ if timbre == 'ng' else F.OOH_LOWPASS)
    cents = np.zeros(n)
    if vibrato and kind == 'merc':
        v = F.MERC_VIBRATO
        cents = v['extent'] * np.minimum(1.0, t / v['growIn']) * np.sin(2 * np.pi * v['rate'] * t)
    f = hz(midi) * 2 ** (cents / 1200)
    phase = 2 * np.pi * (np.cumsum(f) - f) / SR
    theta = np.linspace(0, 2 * np.pi, 8192, endpoint=False)
    peak = np.abs(sum(a * np.sin(k * theta) for k, a in enumerate(parts, start=1))).max()   # the periodic wave's normalisation
    x = np.zeros(n)
    for k, a in enumerate(parts, start=1):
        fk = k * f
        x += np.where(fk < SR / 2, a / (1 + (fk / fc) ** 2), 0.0) * np.sin(k * phase)
    x /= peak
    if timbre == 'trill':
        wob = (1 - F.TRILL_DEPTH / 2) + (F.TRILL_DEPTH / 2) * np.sin(2 * np.pi * F.TRILL_HZ * t)
        x = (x + F.AIR_LEVEL * breath(n, F)) * wob
    e = np.minimum(1.0, t / ATTACK[kind]) * np.clip((n / SR - t) / RELEASE, 0, 1)
    return (amp * x * e).astype(np.float32)


def curve(path, n):
    """A path's pitch at each of n samples: straight in semitones between its [seconds, MIDI] points."""
    p = np.asarray(path, dtype=np.float64)
    return np.interp(np.arange(n) / SR, p[:, 0], p[:, 1])


def sound_for(F, name):
    """A sound as SOUNDS holds it, rendered: each voice of each sound on its own (a note its own voice, a path one
    voice), at the page's level (MERC_GAIN or NOTE_GAIN times the voice's level against the "ooh"). Returns the
    sound's samples, its length, and what each voice is."""
    total = int(round(F.length(name) * SR))
    out, made = np.zeros(total, dtype=np.float32), []
    for v in F.SOUNDS[name]:
        amp = F.MERC_GAIN * v['level']
        if v['path']:
            n = int(round(v['path'][-1][0] * SR))
            out[:n] += sing(F, v['timbre'], curve(v['path'], n), amp)
            made.append({'host': v['host'], 'timbre': v['timbre'], 'level': round(v['level'], 4), 'path': v['path']})
        else:
            for m, at, d in v['notes']:
                i, n = int(round(at * SR)), int(round(d * SR))
                out[i:i + n] += sing(F, v['timbre'], np.full(n, float(m)), amp)
            made.append({'host': v['host'], 'timbre': v['timbre'], 'level': round(v['level'], 4), 'notes': v['notes']})
    return out, made


# ---------------------------------------------------------------- the sound against its picture (FACTS 102)
def picture_midi(K, F, cue, voice):
    """What a scene draws, in MIDI: the column's line n on the page's columnOf (n 0 is COLUMN's low end), the
    guide's line j with Merc's hill on the first note of the sound sung on it at `model-merc` (the guide names no
    note: its intervals are what is checked), the bands' own MIDI."""
    unit = voice['unit']
    if unit == 'column':
        return lambda r: F.COLUMN[0] + r
    if unit == 'guide':
        anchor = K['sounds']['model-merc']
        base = F.SOUNDS[anchor['sound']][0]['path'][0][1] - anchor['voices'][0]['path'][0][1]
        return lambda r: base + r
    return lambda r: r


def as_fn(path):
    p = np.asarray(path, dtype=np.float64)
    return lambda t: np.interp(t, p[:, 0], p[:, 1])


def check_sound(cue, c, F, K):
    """The sound's notes or path: SOUNDS's, as long as the cue, and the very ones its scene draws. Returns a list
    of differences, each naming the scene's and the kit's lines; empty when they agree."""
    name = c['sound']
    if name not in F.SOUNDS:
        raise SystemExit(f'mix.py: {cue} plays `{name}`, which tools/facts-check.py SOUNDS does not hold')
    if abs(F.length(name) - c['dur']) > 1e-6:
        raise SystemExit(f'mix.py: {cue} ({name}) is {F.length(name):.3f} s by SOUNDS and {c["dur"]:.3f} s on the cue sheet')
    if cue not in K['sounds']:
        raise SystemExit(f'mix.py: tools/sound-kit.mjs read no picture for {cue}')
    pic = K['sounds'][cue]
    want = F.SOUNDS[name]
    bad = []
    if len(pic['voices']) != len(want):
        return [f'{len(pic["voices"])} voices drawn, {len(want)} in SOUNDS']
    for k, (w, g) in enumerate(zip(want, pic['voices'])):
        where = ', '.join(g['where'])
        mid = picture_midi(K, F, cue, g)
        if w['host'] != g['voice']:
            bad.append(f'voice {k + 1}: SOUNDS sings it as {w["host"]}, the picture as {g["voice"]} ({where})')
        if w['notes']:
            if 'notes' not in g:
                bad.append(f'voice {k + 1}: SOUNDS has notes, the picture a path ({where})')
                continue
            got = [(mid(n['row']), n['on'], n['off']) for n in g['notes']]
            if len(got) != len(w['notes']):
                bad.append(f'voice {k + 1}: {len(got)} notes drawn, {len(w["notes"])} in SOUNDS ({where})')
            for i, ((m, at, d), (gm, gon, goff)) in enumerate(zip(w['notes'], got)):
                if abs(m - gm) > 1e-6 or abs(at - gon) > 1e-6 or abs(at + d - goff) > 1e-6:
                    bad.append(f'note {i + 1}: SOUNDS MIDI {m} at {at} to {round(at + d, 6)}; the picture MIDI {gm:g} at {gon} to {goff} ({where})')
        else:
            if 'path' not in g:
                bad.append(f'voice {k + 1}: SOUNDS has a path, the picture notes ({where})')
                continue
            gp = [[t, mid(r)] for t, r in g['path']]
            end_w, end_g = w['path'][-1][0], gp[-1][0]
            if abs(end_w - end_g) > 1e-6:
                bad.append(f'voice {k + 1}: SOUNDS\'s path ends at {end_w} s, the picture\'s at {end_g} s ({where})')
            ts = np.arange(0, max(end_w, end_g) + 1e-9, 0.001)
            d = as_fn(gp)(ts) - as_fn(w['path'])(ts)
            off = np.abs(d) > 1e-3
            if off.any():
                # the spans where they differ, each with the two pitches at its middle
                idx = np.flatnonzero(off)
                cuts = np.flatnonzero(np.diff(idx) > 1)
                spans = [(idx[a], idx[b]) for a, b in zip(np.r_[0, cuts + 1], np.r_[cuts, len(idx) - 1])]
                desc = []
                for a, b in spans[:4]:
                    mtime = ts[(a + b) // 2]
                    desc.append(f'{ts[a]:.3f} to {ts[b]:.3f} s (at {mtime:.3f}: SOUNDS MIDI {as_fn(w["path"])(mtime):.2f}, the picture {as_fn(gp)(mtime):.2f})')
                # and the first point where the two paths part
                first = next((i for i, (a, b) in enumerate(zip(w['path'], gp)) if abs(a[0] - b[0]) > 1e-6 or abs(a[1] - b[1]) > 1e-6), None)
                fp = '' if first is None else (f'; the first point that differs is point {first + 1}: SOUNDS MIDI {w["path"][first][1]:g} at '
                                               f'{w["path"][first][0]} s, the picture MIDI {gp[first][1]:g} at {gp[first][0]} s')
                bad.append(f'voice {k + 1}: the path differs over {len(spans)} span(s), {off.sum() / 1000:.3f} s in all, at most '
                           f'{np.abs(d).max():.2f} semitones: ' + '; '.join(desc) + (' ...' if len(spans) > 4 else '') + fp + f' ({where})')
    return bad


# ---------------------------------------------------------------- effects, stings, bed, room tone
def noise_whoosh(dur=0.7, amp=0.12, seed=3, lo=300.0, hi=2400.0):
    """A soft, rumble-free whoosh: band-limited noise with a swelling envelope."""
    n = int(dur * SR)
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(n)
    X = np.fft.rfft(x)
    fr = np.fft.rfftfreq(n, 1 / SR)
    band = np.exp(-0.5 * (np.log(np.maximum(fr, 1) / np.sqrt(lo * hi)) / 0.55) ** 2)
    band[fr < 120] = 0
    x = np.fft.irfft(X * band, n)
    x /= np.abs(x).max() + 1e-9
    t = np.arange(n) / dur / SR
    e = np.sin(np.pi * np.clip(t, 0, 1)) ** 2.2 * (0.6 + 0.4 * t)
    return (amp * x * e).astype(np.float32)


def chime(freqs, dur, amp=0.32, stagger=0.06):
    """Lesson 1's chime: each note a sine with a soft octave and twelfth, struck and dying away."""
    n = int(dur * SR)
    out = np.zeros(n, dtype=np.float32)
    for i, f in enumerate(freqs):
        d0 = int(i * stagger * SR)
        t = np.arange(n - d0) / SR
        x = (np.sin(2 * np.pi * f * t) + 0.18 * np.sin(2 * np.pi * 2.001 * f * t) + 0.06 * np.sin(2 * np.pi * 3.0 * f * t)) / 1.24
        e = np.exp(-t * 1.6) * np.minimum(1, t / 0.008)
        out[d0:] += (amp / len(freqs) ** 0.6) * x * e
    return out * env_adsr(n, 0.002, 0.6)


def pad(t, freqs, amp=0.07):
    """A quiet open-fifth pad (FACTS 103): slow detuned sines, breathing. Lesson 2's pad; Lesson 4's was
    on D, Lesson 5's on A, Lesson 6's on C, this film's on E. `t` is an array of seconds: the pad's own time, whose zero is where its three
    detuned sines of each note meet (its swell's top; they part and meet again every 1.5 s or so)."""
    n = len(t)
    x = np.zeros(n)
    for i, f in enumerate(freqs):
        for d in (-0.6, 0.0, 0.7):
            x += np.sin(2 * np.pi * (f + d) * t + i)
    x /= len(freqs) * 3
    lfo = 0.75 + 0.25 * np.sin(2 * np.pi * t / 9.0)
    return (amp * x * lfo).astype(np.float32)


def room_tone(n, seed=29, lo=150.0, hi=3000.0):
    """A quiet room tone under the whole film: steady pink noise between lo and hi (no rumble, no
    hiss) at a fixed seed. It is not music: no pitch, nothing to hear against a listening example. It
    keeps the mix from dropping to digital zero between lines and in the pauses that keep only it."""
    rng = np.random.default_rng(seed)
    X = np.fft.rfft(rng.standard_normal(n))
    fr = np.maximum(np.fft.rfftfreq(n, 1 / SR), 1.0)
    shape = fr ** -0.5 / (1 + (lo / fr) ** 4) / (1 + (fr / hi) ** 4)
    x = np.fft.irfft(X * shape, n)
    x /= np.sqrt(np.mean(x ** 2)) + 1e-12
    return x.astype(np.float32)




# The bed (FACTS 103): the open fifth on E, the film's home note (E3, B3 7 semitones over it, E4 5 over that),
# only in the eight act transitions and under the eleven pauses where nothing is judged by ear and nobody sings.
# Silent under every line and sound, and in the five pauses that keep only the room tone.
PAD_FROM = lambda F: (F.DO, F.DO + 7, F.DO + 12)      # E3 B3 E4: DO is E3, where Merc sings (twinkleDo)
ACT_MARKS = ('act1', 'act2', 'act3', 'act4', 'act5', 'sing', 'recap', 'next')
BED_PAUSES = ('predict', 'hook', 'q0', 'q-trill', 'predict2', 'predict3', 'q1', 'q2', 'q3', 'break', 'card')
SILENT = ('breathe', 'turn', 'feel', 'rest', 'notice')
TURNS = ('turn',)             # the viewer's turn: no line may overlap it (BRIEF § Audio)
LINE_MARGIN, SOUND_MARGIN = (0.35, 0.25), (0.6, 0.5)   # seconds of no pad after and before a line; a sound
SILENT_MARGIN = (0.2, 0.2)    # after and before a room-tone pause: the swell's half (0.175 s) and 25 ms to spare
BED_FADE = 0.35               # the pad's swell: a raised cosine across each edge
WHOOSH = 0.7                  # seconds; it peaks 0.39 s in, 0.09 s after the cut
WHOOSH_LEAD = 0.45            # it leads the mark, as the cut does by 0.15 (gen-root.py)
RING_FLOOR = -60.0            # dB under a chime's peak: where its ring has ended
# Lesson 6's LEAD-ANSWERS 145 (item 4), kept as the series' level: the whooshes 6 dB under the fx stem's target, with a
# -6 dB high shelf at 2 kHz (an RBJ biquad, slope 1: -3 dB at 2 kHz, the full -6 dB from about 5 kHz), after the balance.
# LEAD-ANSWERS 185, item 8 (critic F-01: their 2-8 kHz lift measured 5.4 to 6.6 dB, the guide 4): the shelf is -9 dB
# from 1.5 kHz (-4.5 dB at 1.5 kHz, the full -9 dB from about 4 kHz), so the lift measures 4 dB or less
# (lab/final-run/whoosh-shelf.py tried it on the stems first). The whooshes' level, FX_DB, is unchanged.
FX_DB, FX_SHELF_DB, FX_SHELF_HZ = -6.0, -9.0, 1500.0


def bed_windows(C):
    """Where the pad sounds: each gap between two lines, sounds, stings or room-tone pauses that holds an act mark
    or a dressed pause, less the margins. The pad runs up to a sting's start (the chime's first note) and never
    under a line, a sound or a room-tone pause."""
    solid = sorted((c['start'], c['end'], k, 'silent' if k in SILENT else c['type']) for k, c in C.items()
                   if c['type'] in ('line', 'sound', 'sting') or k in SILENT)
    margin = {'line': LINE_MARGIN, 'sound': SOUND_MARGIN, 'silent': SILENT_MARGIN, 'sting': (0.0, 0.0)}
    wins = []
    for (_, b0, k0, t0), (a1, _, k1, t1) in zip(solid, solid[1:]):
        inside = [k for k in ACT_MARKS + BED_PAUSES if k in C and b0 - 1e-6 <= C[k]['start'] and C[k]['end'] <= a1 + 1e-6]
        if not inside:
            continue
        a, b = b0 + margin[t0][0], a1 - margin[t1][1]
        if b - a < BED_FADE:
            raise SystemExit(f'mix.py: no room for the pad in {" ".join(inside)} ({b0:.2f} to {a1:.2f}, after {k0}, before {k1})')
        wins.append({'from': round(a, 3), 'to': round(b, 3), 'holds': inside, 'after': k0, 'before': k1})
    missing = [k for k in ACT_MARKS + BED_PAUSES if not any(k in w['holds'] for w in wins)]
    if missing:
        raise SystemExit('mix.py: the pad has no window for ' + ' '.join(missing))
    return wins


def shelf_response(f, gain_db=FX_SHELF_DB, f0=FX_SHELF_HZ):
    """The RBJ cookbook high shelf (slope 1) as a complex response at the frequencies f (Hz)."""
    A = 10 ** (gain_db / 40)
    w0 = 2 * np.pi * f0 / SR
    cw, al = np.cos(w0), np.sin(w0) / 2 * np.sqrt(2)
    b = (A * ((A + 1) + (A - 1) * cw + 2 * np.sqrt(A) * al), -2 * A * ((A - 1) + (A + 1) * cw), A * ((A + 1) + (A - 1) * cw - 2 * np.sqrt(A) * al))
    a = ((A + 1) - (A - 1) * cw + 2 * np.sqrt(A) * al, 2 * ((A - 1) - (A + 1) * cw), (A + 1) - (A - 1) * cw - 2 * np.sqrt(A) * al)
    z = np.exp(-1j * 2 * np.pi * np.asarray(f, dtype=np.float64) / SR)
    return (b[0] + b[1] * z + b[2] * z * z) / (a[0] + a[1] * z + a[2] * z * z)


def fx_trim(x, spans, pad=0.3):
    """FX_DB and the shelf on the fx stem: each whoosh filtered on its own (the stem is silent between them), causal,
    with `pad` s of tail, far more than the biquad's ring."""
    y = x.copy()
    g = 10 ** (FX_DB / 20)
    for a, b in spans:
        i0, i1 = max(0, int((a - 0.05) * SR)), min(len(x), int((b + pad) * SR))
        n = 1 << int(np.ceil(np.log2(i1 - i0 + int(pad * SR))))
        X = np.fft.rfft(x[i0:i1].astype(np.float64), n)
        y[i0:i1] = (g * np.fft.irfft(X * shelf_response(np.fft.rfftfreq(n, 1 / SR)), n)[: i1 - i0]).astype(np.float32)
    return y


def lufs(x, peak=False):
    """Integrated loudness (EBU R128, gated) by ffmpeg. A stem is read as one channel, as Lessons 4
    and 5's targets were; with `peak` the signal is read as the file carries it, the same on both
    channels (3.0 LU over the one-channel reading), with the loudness range and true peak."""
    tmp = os.path.join(CACHE, '_measure.wav')
    sf.write(tmp, x, SR, subtype='FLOAT')
    af = 'pan=stereo|c0=c0|c1=c0,ebur128=peak=true' if peak else 'ebur128'      # both channels the signal itself
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', tmp, '-af', af, '-f', 'null', '-'], capture_output=True, text=True)
    os.remove(tmp)
    lines = r.stderr.splitlines()
    val = lambda key: next(float(l.split()[1]) for l in reversed(lines) if l.strip().startswith(key))
    return (val('I:'), val('LRA:'), val('Peak:')) if peak else val('I:')


def dbfs(v):
    return round(float(20 * np.log10(max(float(v), 1e-12))), 2)


VOICE_CEIL, VOICE_RELEASE = -2.0, 0.05   # the voice's limiter: the bus's ceiling, a speech-length release


def limiter(x, ceiling_db, release):
    """A soft peak limiter's gain: 5 ms look-ahead, instant attack on 64-sample blocks, an exponential
    release of `release` seconds, so x * gain never passes ceiling_db."""
    ceil = 10 ** (ceiling_db / 20)
    look = int(0.005 * SR)
    env = np.abs(x)
    ahead = env.copy()
    for k in range(8, look, 8):
        np.maximum(ahead[:-k], env[k:], out=ahead[:-k])
    gain = np.minimum(1.0, ceil / np.maximum(ahead, 1e-9))
    del env, ahead
    rel = np.exp(-1 / (release * SR))
    g = np.empty_like(gain)
    cur = 1.0
    for i in range(0, len(gain), 64):
        tgt = gain[i:i + 64].min()
        cur = tgt if tgt < cur else cur * rel ** 64 + tgt * (1 - rel ** 64)
        g[i:i + 64] = cur
    return g


def limiter_report(g, ceiling_db, release):
    return {'ceiling_dbfs': ceiling_db, 'release_s': release, 'most_db': dbfs(g.min()), 'seconds_under': round(float((g < 0.999).sum()) / SR, 3),
            'seconds_over_1db': round(float((g < 10 ** (-1 / 20)).sum()) / SR, 3),
            'seconds_over_3db': round(float((g < 10 ** (-3 / 20)).sum()) / SR, 3), 'at': round(float(np.argmin(g)) / SR, 3)}




def overlaps(C):
    """No line over a sound or the viewer's turn (BRIEF § Audio): every line whose span meets one, on the cue sheet;
    and the nearest line each side of each."""
    lines = [(k, c) for k, c in C.items() if c['type'] == 'line']
    held = [(k, c) for k, c in C.items() if c['type'] == 'sound' or k in TURNS]
    out = []
    for k, c in held:
        for lk, lc in lines:
            if lc['start'] < c['end'] - 1e-6 and lc['end'] > c['start'] + 1e-6:
                out.append({'line': lk, 'line_span': [lc['start'], lc['end']], 'sound': k, 'sound_span': [c['start'], c['end']],
                            'overlap': round(min(lc['end'], c['end']) - max(lc['start'], c['start']), 3)})
    near = {}
    for k, c in held:
        before = max(((lc['end'], lk) for lk, lc in lines if lc['end'] <= c['start'] + 1e-6), default=None)
        after = min(((lc['start'], lk) for lk, lc in lines if lc['start'] >= c['end'] - 1e-6), default=None)
        near[k] = {'after_line': None if before is None else [before[1], round(c['start'] - before[0], 3)],
                   'before_line': None if after is None else [after[1], round(after[0] - c['end'], 3)]}
    return out, near


def main():
    let = set()
    if '--let' in sys.argv:
        let = set(sys.argv[sys.argv.index('--let') + 1].split(','))
    subprocess.run(['node', os.path.join(HERE, 'sound-kit.mjs')], check=True)   # the picture's notes and paths, fresh
    K = json.load(open(os.path.join(ROOT, 'assets/audio/kit-sound.json')))
    F = facts()
    cues = json.load(open(os.path.join(ROOT, 'cues.json')))
    total = cues['total']
    C = cues['cues']
    os.makedirs(CACHE, exist_ok=True)
    marks = sorted(k for k, c in C.items() if c['type'] == 'mark' and k != 'open')
    if marks != sorted(ACT_MARKS):
        raise SystemExit(f'mix.py: the act marks are {marks}, not {sorted(ACT_MARKS)}')
    pauses = {k for k, c in C.items() if c['type'] == 'pause'}
    if pauses != set(BED_PAUSES) | set(SILENT):
        raise SystemExit('mix.py: the pauses are not FACTS 103\'s: ' + ', '.join(
            [f'{k} is in neither list' for k in sorted(pauses - set(BED_PAUSES) - set(SILENT))] +
            [f'{k} is not on the cue sheet' for k in sorted(set(BED_PAUSES) | set(SILENT) - pauses)]))
    if K['trill']['rate'] != F.TRILL_HZ:
        raise SystemExit(f'mix.py: the trill\'s dashes run at {K["trill"]["rate"]} a second ({K["trill"]["where"]}), its buzz at {F.TRILL_HZ}')
    n = int(np.ceil(total * SR))
    stems = {k: np.zeros(n, dtype=np.float32) for k in ('voice', 'examples', 'fx', 'bed', 'stings', 'floor')}
    report = {'total': total, 'sounds': {}, 'differences': {}, 'whooshes': {}, 'stings': {}}
    lines = sorted((c['start'], k) for k, c in C.items() if c['type'] == 'line')
    rings = {}
    made = {}

    # every sound first: a difference between a sound and its picture stops the run before anything is written
    for k, c in sorted(C.items(), key=lambda kv: kv[1]['start']):
        if c['type'] == 'sound':
            bad = check_sound(k, c, F, K)
            if bad and k not in let:
                raise SystemExit(f'mix.py: {k} ({c["sound"]}): sound and picture differ: ' + '; '.join(bad) +
                                 f'\n  (the sound follows SOUNDS; fix the picture, or run with --let {k} to mix it and keep the difference in the report)')
            if bad:
                print(f'  LET THROUGH, {k} ({c["sound"]}): sound and picture differ: ' + '; '.join(bad))
                report['differences'][k] = bad
    for k in sorted(let - set(report['differences'])):
        print(f'  --let {k}: no difference to let through')

    for k, c in sorted(C.items(), key=lambda kv: kv[1]['start']):
        if c['type'] == 'line':
            place(stems['voice'], load(os.path.join(ROOT, 'assets/voice', k + '.wav')), c['start'], 0.9)
        elif c['type'] == 'sound':
            if c['sound'] not in made:
                made[c['sound']] = sound_for(F, c['sound'])
            x, voices = made[c['sound']]
            place(stems['examples'], x, c['start'])
            report['sounds'][k] = {'sound': c['sound'], 'start': c['start'], 'end': c['end'], 'voices': voices,
                                   'picture': 'differs: see differences' if k in report['differences'] else 'same notes, paths and onsets',
                                   'scene': K['sounds'][k]['scene']}
        elif c['type'] == 'sting':
            # Lesson 1's chimes, an A major chord (the series' sound, never moved to the pad's E); the title's five on
            # the times s02 hops its notes in (L.TITLE.CHIME)
            if k == 'title':
                at, gap = K['title']['chime'][0], K['title']['chime'][1] - K['title']['chime'][0]
                x, notes = chime([220.0, 329.63, 440.0, 554.37, 659.25], 3.0, amp=0.42, stagger=gap), 'A3 E4 A4 C#5 E5'
            else:
                at, gap = 0.1, 0.12
                x, notes = chime([220.0, 329.63, 440.0, 554.37, 880.0], c['dur'], amp=0.38, stagger=gap), 'A3 E4 A4 C#5 A5'
            place(stems['stings'], x, c['start'] + at)
            a = np.abs(x)
            ring = np.nonzero(a > a.max() * 10 ** (RING_FLOOR / 20))[0][-1] / SR
            rings[k] = c['start'] + at + ring
            report['stings'][k] = {'first': round(c['start'] + at, 3), 'stagger': round(gap, 3), 'notes': notes, 'ring_end': round(rings[k], 3)}
        elif c['type'] == 'mark' and k in ACT_MARKS:
            # one soft whoosh an act: it leads the mark, as the cut does, and is over before the next line
            nxt = min((s for s, _ in lines if s > c['start']), default=total)
            at = max(0.0, min(c['start'] - WHOOSH_LEAD, nxt - WHOOSH))
            w = noise_whoosh(WHOOSH, seed=sum(map(ord, k)) % 97)
            w *= 0.03 / np.sqrt(np.mean(w.astype(np.float64) ** 2))   # the eight at one level, whatever their seeds
            place(stems['fx'], w, at)
            report['whooshes'][k] = {'from': round(at, 3), 'to': round(at + WHOOSH, 3), 'mark': c['start'], 'next_line': round(nxt, 3)}

    # The bed: quiet, only in its windows (FACTS 103), swelling in and out over BED_FADE so it never clicks; silent to
    # the sample under every line, sound and room-tone pause. Each window holds the same pad on its own time, zero at
    # the window's middle, where the pad's swell tops.
    wins = bed_windows(C)
    # A chime that is still ringing when the pad's next swell would begin: that swell waits for the ring
    for k, end in rings.items():
        nxt = [w for w in wins if w['from'] - BED_FADE / 2 > C[k]['start']]
        if nxt:
            w = nxt[0]
            report['stings'][k]['next_swell'] = round(w['from'] - BED_FADE / 2, 3)
            report['stings'][k]['overlap'] = round(max(0.0, end - (w['from'] - BED_FADE / 2)), 3)
            if end > w['from'] - BED_FADE / 2:
                w['moved_from'] = w['from']
                w['from'] = round(end + BED_FADE / 2, 3)
                if w['to'] - w['from'] < BED_FADE:
                    raise SystemExit(f'mix.py: the {k} chime rings to {end:.2f} s, past the room the pad has in {" ".join(w["holds"])}')
        else:
            report['stings'][k]['next_swell'] = None
            report['stings'][k]['overlap'] = 0.0
    edge = lambda u: np.clip(u, 0, 1) - np.sin(2 * np.pi * np.clip(u, 0, 1)) / (2 * np.pi)   # a Hann kernel's running sum
    pad_notes = PAD_FROM(F)
    for w in wins:
        i0, i1 = max(0, int((w['from'] - BED_FADE) * SR)), min(n, int((w['to'] + BED_FADE) * SR))
        t = np.arange(i0, i1) / SR
        gate = edge((t - w['from']) / BED_FADE + 0.5) - edge((t - w['to']) / BED_FADE + 0.5)
        stems['bed'][i0:i1] = pad(t - (w['from'] + w['to']) / 2, freqs=tuple(float(hz(m)) for m in pad_notes)) * gate
        w['sounds'] = [round(w['from'] - BED_FADE / 2, 3), round(w['to'] + BED_FADE / 2, 3)]
        w['full'] = [round(w['from'] + BED_FADE / 2, 3), round(w['to'] - BED_FADE / 2, 3)]
    report['bed'] = wins
    report['pad'] = {'notes': [F.name(m) for m in pad_notes], 'midi': list(pad_notes), 'hz': [round(float(hz(m)), 2) for m in pad_notes],
                     'acts': ACT_MARKS, 'pauses': BED_PAUSES, 'silent': SILENT}
    # Under it all, the room tone: in from the first 50 ms, out over the last 0.5 s
    tt = np.arange(n) / SR
    stems['floor'] = room_tone(n) * (np.minimum(1, tt / 0.05) * np.minimum(1, (n / SR - tt) / 0.5)).astype(np.float32)
    del tt

    # Balance by loudness, with the voice as the reference: Lesson 6's targets, unchanged, so the series plays as one
    # (the examples a little under the speech, stings and whooshes well under, the bed 16 LU under the voice, the room
    # tone 37 LU under it). Measured per stem (EBU R128, gated), then scaled. Examples at -19.0 (Lesson 6's, not Lesson
    # 5's -21.0): this lesson is heard too.
    TARGET = {'voice': -18.0, 'examples': -19.0, 'stings': -26.0, 'fx': -30.0, 'bed': -34.0, 'floor': -55.0}
    report['balance'] = {}
    for name, x in stems.items():
        if not np.any(x):
            continue
        I = lufs(x)
        g = 10 ** ((TARGET[name] - I) / 20)
        stems[name] = (x * g).astype(np.float32)
        report['balance'][name] = {'measured': I, 'target': TARGET[name], 'gain_db': round(20 * np.log10(g), 2)}
        print(f'  {name:9s} {I:6.1f} LUFS -> {TARGET[name]:6.1f}  ({20 * np.log10(g):+.1f} dB)')
    # the whooshes under the series' level, and their top end shelved (Lesson 6's LEAD-ANSWERS 145, item 4)
    stems['fx'] = fx_trim(stems['fx'], [(w['from'], w['to']) for w in report['whooshes'].values()])
    fr = (500, 1000, 2000, 4000, 8000)
    report['fx_trim'] = {'gain_db': FX_DB, 'shelf': {'gain_db': FX_SHELF_DB, 'hz': FX_SHELF_HZ, 'slope': 1},
                         'response_db': {str(f): round(float(FX_DB + 20 * np.log10(abs(shelf_response(f)))), 2) for f in fr},
                         'lufs_after': lufs(stems['fx'])}
    print(f"  fx trim {FX_DB:+.1f} dB, shelf {FX_SHELF_DB:+.1f} dB at {FX_SHELF_HZ:.0f} Hz: {report['fx_trim']['response_db']} -> {report['fx_trim']['lufs_after']:.1f} LUFS")

    # The voice's own peaks first (Lesson 6): the scratch takes peak high for their loudness, so on the bus a limiter
    # would duck the room tone and the examples' tails with them. On the voice alone it touches nothing else; with the
    # owner's takes it acts only as their peaks need.
    gv = limiter(stems['voice'], VOICE_CEIL, VOICE_RELEASE)
    report['voice_limiter'] = limiter_report(gv, VOICE_CEIL, VOICE_RELEASE)
    stems['voice'] = (stems['voice'] * gv).astype(np.float32)
    del gv
    full = sum(stems.values())
    # then the bus: a soft peak limiter (instant attack, 120 ms release, 5 ms look-ahead)
    g = limiter(full, -2.0, 0.12)
    report['limiter'] = limiter_report(g, -2.0, 0.12)
    full = (full * g).astype(np.float32)

    # One loudness gain for everything, measured on the full mix: Lesson 6's final level (-16.0 LUFS), so the series
    # plays at one level, or as near as a true peak of -1.2 dBTP allows.
    I, LRA, TP = lufs(full, peak=True)
    target = -16.0
    g_db = min(target - I, -1.2 - TP)
    out = 10 ** (g_db / 20)
    odir = os.path.join(ROOT, 'assets/audio')
    os.makedirs(os.path.join(odir, 'stems'), exist_ok=True)
    stereo = lambda x: np.stack([x, x], 1)
    report['stems'] = {}
    for name in stems:
        stems[name] = (stems[name] * g * out).astype(np.float32)
        path = os.path.join(odir, 'stems', name + '.flac')
        if np.any(stems[name]):
            sf.write(path, stereo(stems[name]), SR, format='FLAC', subtype='PCM_24')
            report['stems'][name] = {'file': f'assets/audio/stems/{name}.flac', 'bytes': os.path.getsize(path),
                                     'peak_dbfs': dbfs(np.abs(stems[name]).max())}
        elif os.path.exists(path):
            os.remove(path)
    sf.write(os.path.join(odir, 'full.wav'), stereo(full * out), SR, subtype='PCM_24')
    sf.write(os.path.join(odir, 'music-only.wav'), stereo(stems['bed'] + stems['stings'] + stems['floor']), SR, subtype='PCM_24')
    report['master'] = {'before': {'integrated': I, 'range': LRA, 'true_peak': TP}, 'target': target, 'gain_db': round(g_db, 2),
                        'expected': {'integrated': round(I + g_db, 1), 'true_peak': round(TP + g_db, 1)}}
    ov, near = overlaps(C)
    report['overlaps'] = ov
    report['gaps'] = near
    report['kit'] = {'file': 'assets/audio/kit-sound.json', 'sources': K['sources']}
    with open(os.path.join(odir, 'mix-report.json'), 'w') as f:
        json.dump(report, f, indent=1)
        f.write('\n')
    for o in ov:
        print(f"  line over a sound: {o['line']} ({o['line_span'][0]}-{o['line_span'][1]}) over {o['sound']} ({o['sound_span'][0]}-{o['sound_span'][1]}), {o['overlap']} s")
    for k, s in report['stings'].items():
        print(f"  {k} chime rings to {s['ring_end']} s; the pad's next swell {s['next_swell']}; overlap {s['overlap']} s")
    print(f'mix: {total:.2f}s, {len(report["sounds"])} sounds ({len(report["differences"])} let through with a difference), {len(wins)} pad windows; '
          f'integrated {I:.1f} LUFS, range {LRA:.1f} LU, true peak {TP:.1f} dBTP before; gain {g_db:+.2f} dB -> {I + g_db:.1f} LUFS, '
          f'{TP + g_db:.1f} dBTP (target {target} LUFS, -1.2 dBTP or lower)')


if __name__ == '__main__':
    main()
