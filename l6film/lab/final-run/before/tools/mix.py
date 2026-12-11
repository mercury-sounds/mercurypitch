"""Build the soundtrack from cues.json: the narration, every sung example in the one "ooh" at its
exact pitches (FACTS 81 and 82), the quiet open fifth on C only where FACTS 83 lets it sound, room
tone under the whole film, one soft whoosh per act change, and Lesson 1's chimes.

  python tools/mix.py            (a Python with numpy and soundfile)

Writes assets/audio/full.wav (everything), assets/audio/music-only.wav (the bed, the room tone and
the stings: what the effects are measured against), assets/audio/stems/*.flac (voice, examples, fx,
bed, stings, floor: lossless, so the long silences cost almost nothing) and
assets/audio/mix-report.json (every level and time it chose). The stems carry the limiter's gain and
the final gain, so they add up to full.wav (to the 24-bit step), and bed + stings + floor is
music-only.wav. Reads cues.json, assets/voice/<line>.wav, tools/facts-check.py's SOUNDS (in code)
and, through tools/sound-kit.mjs (run here first), the notes the scenes light for each sound:
assets/audio/kit-sound.json.

Every time is a cue's, so a re-voice re-times the sound with the picture: no second is typed here
but a sound's own shape (an attack, a release, a margin round a line, the whoosh's lead). The notes,
their onsets and lengths are SOUNDS's, never typed; each sound's length must equal its cue's, and
its notes and onsets must equal the ones its scene lights (kit-sound.json), or the run stops and
names the difference with the scene's file and line (FACTS 82: sound and picture from the same
numbers).

Everything is generated here: the "ooh" is the app's demo voice (kit/sound.ts: MERC_PARTIALS, its
2,600 Hz lowpass, MERC_VIBRATO), the pad is Lesson 2's on C, the chimes Lesson 1's, the voice lines
local Kokoro until the owner's ElevenLabs takes are imported. No downloaded music or sound.

Lesson 6 (tools/CHANGES.md, the sound step): rewritten from Lesson 5's. Gone: its contours, starts,
gauge, tease, ticks, Merc's two landings in `break` (this film's STORYBOARD gives no beat a sound of
its own) and the Echo samples. New: SOUNDS from facts-check.py, the check against the scenes, the
bed's silent pauses, the chimes' ring against the pad's next swell, and FLAC stems.
"""
import importlib.util, json, os, subprocess
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SR = 48000
CACHE = os.path.join(ROOT, 'assets/audio/cache')


def facts():
    """tools/facts-check.py, as a module: SOUNDS (FACTS 82's table as data), length(), hz()."""
    spec = importlib.util.spec_from_file_location('facts_check', os.path.join(HERE, 'facts-check.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def hz(name):
    names = {'C': -9, 'D': -7, 'E': -5, 'F': -4, 'G': -2, 'A': 0, 'B': 2}
    n = names[name[0]]
    rest = name[1:]
    if rest.startswith('#'):
        n += 1
        rest = rest[1:]
    return 440.0 * 2 ** ((n + 12 * (int(rest) - 4)) / 12)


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


# ---------------------------------------------------------------- the "ooh" (FACTS 81)
OOH_PARTIALS = (1, 0.62, 0.38, 0.24, 0.14, 0.08, 0.045, 0.025)   # kit/sound.ts MERC_PARTIALS
OOH_LOWPASS = 2600.0          # its lowpass (a biquad at Q 0.5: 1 / (1 + (f / 2600)^2) on each partial)
VIB_RATE, VIB_CENTS, VIB_GROW = 5.5, 14.0, 0.35                   # MERC_VIBRATO, from 0 at the note's start
ATTACK, RELEASE = 0.09, 0.18  # the films' "ooh" (Lesson 4 film FACTS 67): its release inside its own length
MERC, TAVI = 0.32, 0.28       # the "ooh" levels: Lesson 2's slides, Tavi a little under


def ooh(midi, dur, amp):
    """One sung note, its own voice: the partials through the lowpass on the note's frequency, the
    vibrato grown in from its start (phase 0 there, as the page's LFO), a linear attack and a release
    that closes on its last sample, so a repeated note is heard as two and no tail runs on."""
    base = 440.0 * 2 ** ((midi - 69) / 12)
    n = int(round(dur * SR))
    t = np.arange(n) / SR
    cents = VIB_CENTS * np.minimum(1.0, t / VIB_GROW) * np.sin(2 * np.pi * VIB_RATE * t)
    fi = base * 2 ** (cents / 1200)
    phase = 2 * np.pi * (np.cumsum(fi) - fi) / SR
    parts = [(k, p / (1 + (base * k / OOH_LOWPASS) ** 2)) for k, p in enumerate(OOH_PARTIALS, start=1) if base * k < SR / 2]
    theta = np.linspace(0, 2 * np.pi, 4096, endpoint=False)
    peak = np.abs(sum(a * np.sin(k * theta) for k, a in parts)).max()   # one cycle's peak: every note at the same level
    x = sum(a * np.sin(k * phase) for k, a in parts) / peak
    e = np.minimum(1.0, t / ATTACK) * np.clip((dur - t) / RELEASE, 0, 1)
    return (amp * x * e).astype(np.float32)


def check_sound(cue, c, F, K):
    """The sound's notes: SOUNDS's, as long as the cue, and the very notes its scene lights."""
    name = c['sound']
    if name not in F.SOUNDS:
        raise SystemExit(f'mix.py: {cue} plays `{name}`, which tools/facts-check.py SOUNDS does not hold')
    if abs(F.length(name) - c['dur']) > 1e-6:
        raise SystemExit(f'mix.py: {cue} ({name}) is {F.length(name):.3f} s by SOUNDS and {c["dur"]:.3f} s on the cue sheet')
    want = sorted((round(at, 6), v, m, round(at + d, 6)) for v, m, at, d in F.SOUNDS[name])
    if cue not in K['sounds']:
        raise SystemExit(f'mix.py: tools/sound-kit.mjs read no picture for {cue}')
    pic = K['sounds'][cue]
    got = sorted((n['on'], n['voice'], n['midi'], n['off'], n['part']) for n in pic['notes'])
    bad = []
    if len(got) != len(want):
        bad.append(f'{len(got)} notes drawn, {len(want)} in SOUNDS')
    for i, (w, g) in enumerate(zip(want, got)):
        if abs(w[0] - g[0]) > 1e-6 or w[1] != g[1] or w[2] != g[2] or abs(w[3] - g[3]) > 1e-6:
            where = pic['parts'][g[4]]['where']
            bad.append(f'note {i + 1}: SOUNDS {w[1]} MIDI {w[2]} at {w[0]} to {w[3]}; the picture {g[1]} MIDI {g[2]} at {g[0]} to {g[3]} '
                       f'(onsets: {", ".join(where["on"])}; notes: {", ".join(where["rows"])})')
    if bad:
        raise SystemExit(f'mix.py: {cue} ({name}): sound and picture differ: ' + '; '.join(bad))
    return F.SOUNDS[name]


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
    """A quiet open-fifth pad (FACTS 83): slow detuned sines, breathing. Lesson 2's pad; Lesson 4's was
    on D, Lesson 5's on A. `t` is an array of seconds: the pad's own time, whose zero is where its three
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


# The bed (FACTS 83): the open fifth on C, C3 G3 C4, only in the eight act transitions and under the
# five pauses where nothing is judged by ear. Silent under every line and sound, and in the twelve
# pauses that keep only the room tone (the nine holds where the viewer judges, `lift`, and both turns).
PAD_NOTES = ('C3', 'G3', 'C4')
ACT_MARKS = ('act1', 'act2', 'act3', 'act4', 'act5', 'sing', 'recap', 'next')
BED_PAUSES = ('hook', 'q0', 'q1', 'break', 'card')
SILENT = ('predict', 'q-jumps', 'q-slide', 'predict2', 'q-auld', 'rest', 'feel', 'q2', 'q3', 'lift', 'turn-d', 'turn-f')
LINE_MARGIN, SOUND_MARGIN = (0.35, 0.25), (0.6, 0.5)   # seconds of no pad after and before a line; a sound
SILENT_MARGIN = (0.2, 0.2)    # after and before a room-tone pause: the swell's half (0.175 s) and 25 ms to spare
BED_FADE = 0.35               # the pad's swell: a raised cosine across each edge
WHOOSH = 0.7                  # seconds; it peaks 0.39 s in, 0.09 s after the cut
WHOOSH_LEAD = 0.45            # it leads the mark, as the cut does by 0.15 (gen-root.py)
RING_FLOOR = -60.0            # dB under a chime's peak: where its ring has ended
# LEAD-ANSWERS 145 (item 1): the duet and its count-ins 3 dB under the solos, set as they are placed, before the stem's
# balance, so the guide never jumps over the speech straight after "Sing at about speaking volume"
DUET, DUET_DB = ('sing-d', 'count-d', 'sing-f', 'count-f'), -3.0
# LEAD-ANSWERS 145 (item 4): the whooshes 6 dB under the series' level (the fx stem's target), with a -6 dB high shelf
# at 2 kHz (an RBJ biquad, slope 1: -3 dB at 2 kHz, the full -6 dB from about 5 kHz), set after the balance
FX_DB, FX_SHELF_DB, FX_SHELF_HZ = -6.0, -6.0, 2000.0


def bed_windows(C):
    """Where the pad sounds: each gap between two lines, sounds, stings or room-tone pauses that holds
    an act mark or a dressed pause, less the margins. The pad runs up to a sting's start (the chime's
    first note) and never under a line, a sound or a room-tone pause."""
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
    """No line over a sound or a turn (BRIEF § Audio): every line whose span meets one, on the cue sheet."""
    lines = [(k, c) for k, c in C.items() if c['type'] == 'line']
    held = [(k, c) for k, c in C.items() if c['type'] == 'sound' or k in ('turn-d', 'turn-f')]
    out = []
    for k, c in held:
        for lk, lc in lines:
            if lc['start'] < c['end'] - 1e-6 and lc['end'] > c['start'] + 1e-6:
                out.append({'line': lk, 'line_span': [lc['start'], lc['end']], 'sound': k, 'sound_span': [c['start'], c['end']],
                            'overlap': round(min(lc['end'], c['end']) - max(lc['start'], c['start']), 3)})
    # the nearest line each side of every sound: a tune plays only once its line has landed
    near = {}
    for k, c in held:
        before = max((lc['end'] for _, lc in lines if lc['end'] <= c['start'] + 1e-6), default=None)
        after = min((lc['start'] for _, lc in lines if lc['start'] >= c['end'] - 1e-6), default=None)
        near[k] = {'after_line': None if before is None else round(c['start'] - before, 3),
                   'before_line': None if after is None else round(after - c['end'], 3)}
    return out, near


def main():
    subprocess.run(['node', os.path.join(HERE, 'sound-kit.mjs')], check=True)   # the picture's notes, fresh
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
        raise SystemExit('mix.py: the pauses are not FACTS 83\'s: ' + ', '.join(
            [f'{k} is in neither list' for k in sorted(pauses - set(BED_PAUSES) - set(SILENT))] +
            [f'{k} is not on the cue sheet' for k in sorted(set(BED_PAUSES) | set(SILENT) - pauses)]))
    n = int(np.ceil(total * SR))
    stems = {k: np.zeros(n, dtype=np.float32) for k in ('voice', 'examples', 'fx', 'bed', 'stings', 'floor')}
    report = {'total': total, 'sounds': {}, 'whooshes': {}, 'stings': {}}
    lines = sorted((c['start'], k) for k, c in C.items() if c['type'] == 'line')
    rings = {}

    for k, c in sorted(C.items(), key=lambda kv: kv[1]['start']):
        if c['type'] == 'line':
            place(stems['voice'], load(os.path.join(ROOT, 'assets/voice', k + '.wav')), c['start'], 0.9)
        elif c['type'] == 'sound':
            notes = check_sound(k, c, F, K)
            for v, m, at, d in notes:
                place(stems['examples'], ooh(m, d, MERC if v == 'merc' else TAVI), c['start'] + at, 10 ** (DUET_DB / 20) if k in DUET else 1.0)
            report['sounds'][k] = {'sound': c['sound'], 'start': c['start'], 'end': c['end'], 'notes': len(notes), 'picture': 'same notes and onsets',
                                   'gain_db': DUET_DB if k in DUET else 0.0}
        elif c['type'] == 'sting':
            # Lesson 1's chimes, an A major chord (the series' sound, never moved to the pad's C); the
            # title's five on the times s02 hops its notes in (L.TITLE.CHIME)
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

    # The bed: quiet, only in its windows (FACTS 83), swelling in and out over BED_FADE so it never
    # clicks; silent to the sample under every line, sound and room-tone pause. Each window holds the
    # same pad on its own time, zero at the window's middle, where the pad's swell tops.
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
    for w in wins:
        i0, i1 = max(0, int((w['from'] - BED_FADE) * SR)), min(n, int((w['to'] + BED_FADE) * SR))
        t = np.arange(i0, i1) / SR
        gate = edge((t - w['from']) / BED_FADE + 0.5) - edge((t - w['to']) / BED_FADE + 0.5)
        stems['bed'][i0:i1] = pad(t - (w['from'] + w['to']) / 2, freqs=tuple(hz(p) for p in PAD_NOTES)) * gate
        w['sounds'] = [round(w['from'] - BED_FADE / 2, 3), round(w['to'] + BED_FADE / 2, 3)]
        w['full'] = [round(w['from'] + BED_FADE / 2, 3), round(w['to'] - BED_FADE / 2, 3)]
    report['bed'] = wins
    report['pad'] = {'notes': PAD_NOTES, 'hz': [round(hz(p), 2) for p in PAD_NOTES], 'acts': ACT_MARKS, 'pauses': BED_PAUSES, 'silent': SILENT}
    # Under it all, the room tone: in from the first 50 ms, out over the last 0.5 s
    tt = np.arange(n) / SR
    stems['floor'] = room_tone(n) * (np.minimum(1, tt / 0.05) * np.minimum(1, (n / SR - tt) / 0.5)).astype(np.float32)
    del tt

    # Balance by loudness, with the voice as the reference (Lessons 4 and 5's targets, unchanged): the
    # examples a little under the speech, stings and whooshes well under, the bed far under (16 LU
    # below the voice: present in the gaps, never competing), the room tone 37 LU under the voice.
    # Measured per stem (EBU R128, gated), then scaled.
    # examples at -19.0, not Lesson 5's -21.0: this lesson is heard (LEAD-ANSWERS 141, item 7)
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
    # the whooshes under the series' level, and their top end shelved (LEAD-ANSWERS 145, item 4)
    stems['fx'] = fx_trim(stems['fx'], [(w['from'], w['to']) for w in report['whooshes'].values()])
    fr = (500, 1000, 2000, 4000, 8000)
    report['fx_trim'] = {'gain_db': FX_DB, 'shelf': {'gain_db': FX_SHELF_DB, 'hz': FX_SHELF_HZ, 'slope': 1},
                         'response_db': {str(f): round(float(FX_DB + 20 * np.log10(abs(shelf_response(f)))), 2) for f in fr},
                         'lufs_after': lufs(stems['fx'])}
    print(f"  fx trim {FX_DB:+.1f} dB, shelf {FX_SHELF_DB:+.1f} dB at {FX_SHELF_HZ:.0f} Hz: {report['fx_trim']['response_db']} -> {report['fx_trim']['lufs_after']:.1f} LUFS")

    # The voice's own peaks first (Lesson 6): this film's scratch takes peak 4 dB higher than Lesson 5's
    # for the same loudness (a median crest of 19.4 dB against 15.6), so on the bus the limiter took up
    # to 6.8 dB on the voice's peaks and ducked the room tone and the examples' tails with them. On the
    # voice alone it touches nothing else; with the owner's takes it acts only as their peaks need.
    gv = limiter(stems['voice'], VOICE_CEIL, VOICE_RELEASE)
    report['voice_limiter'] = limiter_report(gv, VOICE_CEIL, VOICE_RELEASE)
    stems['voice'] = (stems['voice'] * gv).astype(np.float32)
    del gv
    full = sum(stems.values())
    # then the bus: a soft peak limiter (2 ms attack, 120 ms release, 5 ms look-ahead) so the loudness
    # target is not held hostage by a few example transients
    g = limiter(full, -2.0, 0.12)
    report['limiter'] = limiter_report(g, -2.0, 0.12)
    full = (full * g).astype(np.float32)

    # One loudness gain for everything, measured on the full mix: Lesson 5's final level (-16.0 LUFS),
    # so the series plays at one level, or as near as a true peak of -1.2 dBTP allows.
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
    print(f'mix: {total:.2f}s, {len(report["sounds"])} sounds as their scenes light them, {len(wins)} pad windows; integrated {I:.1f} LUFS, '
          f'range {LRA:.1f} LU, true peak {TP:.1f} dBTP before; gain {g_db:+.2f} dB -> {I + g_db:.1f} LUFS, {TP + g_db:.1f} dBTP '
          f'(target {target} LUFS, -1.2 dBTP or lower)')


if __name__ == '__main__':
    main()
