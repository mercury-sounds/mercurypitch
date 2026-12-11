#!/usr/bin/env python3
"""The film's sounds, counts and carried lines, held as data and checked against script.json and the
lesson page's own code.

  python3 -I tools/facts-check.py           check everything; print one line per check; exit 1 on a failure
  python3 -I tools/facts-check.py --md      also print FACTS.md's tables (frequencies, the sounds)

Rewritten for Lesson 7 (tools/CHANGES.md; draft 2's changes are listed there): Lesson 6's held a tune's notes; this film's sounds are
mostly glides, so a sound here is a list of voices, each a path of [seconds, MIDI note] points with
its timbre and level. Reads script.json and, read-only, the lesson page's code as it stands on main:
`git show <commit>:<path>` in the repository (MERCURYPITCH_REPO, default /home/user/mercurypitch;
MERCURYPITCH_COMMIT, default d6394254e, the commit the series documents were read at). It never
reads a working tree, so an older checkout cannot mislead it. Writes nothing. With no repository
it says so and checks the film's own data only.

What it holds is FACTS.md 102's table as data (SOUNDS): for each sound its voices, each with a host
(or none), a timbre, a level against the film's "ooh", and its path. A path is linear in semitones
between its points, so a glide is even in semitones (exponential in hertz), as the page's is
(kit/sound.ts contourVoice). What it checks:
  - the tune, the siren, the column, the push curve, the bands, the two singers, the three timbres
    and the voice presets here are the page's (lesson-07/range-data.ts, kit/timbre.ts, kit/sound.ts,
    lesson-07/range-toy.ts, lesson-07/hold-repeat.ts, src/stores/settings-store.ts);
  - every sound in script.json is in SOUNDS at the length the script gives it, and the viewer's turn
    is the siren's own 6.0 s and 2.0 s more (LEAD-ANSWERS 5);
  - the counts the script says aloud or the picture shows: nine semitones of twenty-four, less than
    half; the tune and the siren inside the lit middle, the siren turning two semitones under its
    top; the push curve lowest a third of the way up, at F3; each sung sound inside its voice's
    presets; the two singers' one range;
  - the lines carried from the page are the page's: Lesson 7's hook (in type; Tavi asks it in her own
    words), Lesson 8's hook and tease (kit/season.ts, kit/lesson-copy.ts), Lesson 3's quick-check
    question 1 (lesson-03), the cold open's two lines, the promise with the director's two changes,
    the comfort check's six conditions, the stop line, the feel lines, the doctor lines and the rest
    card (learn/07.html, lesson-07/siren-lines.ts);
  - the director's rules for draft 2 (LEAD-ANSWERS 13 to 24): no number from either study, one
    name for the push, no "rows", "ng" always as "the "ng" sound" or beside "sing", at most three
    Tavi lines opening on "So", and Tavi's guess after two predicts;
  - the last script pass (LEAD-ANSWERS 26 to 39): the term defined at its first use, the reason
    in b11 and in b21, the whole tune, "a song like "Twinkle"", the predict that does not hold its
    answer, the six bands' middle notes as a sound, every predict and recap hold at 2.0 s, the
    chapter leads at 2.2 s, what to notice said before the glide, the feeling branches' order,
    Tavi's question for one branch, and the picture notes' barred words.
"""
import html
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = os.environ.get('MERCURYPITCH_REPO', '/home/user/mercurypitch')
COMMIT = os.environ.get('MERCURYPITCH_COMMIT', 'd6394254e')

# ------------------------------------------------------------------ the page's numbers (Lesson 7 FACTS 81 to 87)

MERC, TAVI = 0, 12                       # the lower voice's notes, and the higher's an octave up (range-data.ts lift)
COLUMN = (45, 69)                        # A2 to A4: two octaves (columnOf)
LIT = (51, 63)                           # its middle half, D sharp 3 to D sharp 4
WINDOW = (40, 72)                        # the lower voice's chart, E2 to C5 (WINDOWS.lower)
DO = 52                                  # E3: where Merc sings "Twinkle" (twinkleDo) and starts his siren
SIREN = (52, 61)                         # E3 up to C sharp 4 (sirenEnds)
SIREN_UP, SIREN_TURN, SIREN_DOWN = 2.8, 0.4, 2.8
TWINKLE_STEPS = [0, 0, 7, 7, 9, 9, 7, 5, 5, 4, 4, 2, 2, 0]      # two lines, semitones above do
TWINKLE_LENGTHS = [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 1]
LINE_1 = 7                               # the film sings the first line: its first seven notes
PUSH = lambda s: ((s - 8) / 16) ** 2     # the illustrative push curve, s semitones above the column's bottom (pushOf)
PUSH_GAIN, MERC_GAIN = 0.1, 0.2          # the push note's level and the "ooh"'s (range-toy.ts, kit/sound.ts)
HOLD_EVERY = 0.15                        # the page: a held Higher moves a semitone every 150 ms (hold-repeat.ts)
PUSH_SLIDE = 0.02                        # each move slides to the next semitone in 0.02 s (range-toy.ts setFreq)
PUSH_LINGER = 0.6                        # the page: the note sounds on for 600 ms after its last move (PUSH_LINGER_MS)
CLIMB_STEP = 0.25                        # the film's own (LEAD-ANSWERS 17): a semitone every 0.25 s, so the bowl reads,
CLIMB_DWELL = 0.5                        # 0.5 s more on the curve's lowest point,
CLIMB_TOP = 0.5                          # and the top note sounding 0.5 s
NG_LOWPASS_HZ, TRILL_HZ, TRILL_DEPTH = 900, 22, 0.7              # kit/timbre.ts
AIR_HZ, AIR_Q, AIR_LEVEL = 1800, 0.7, 0.12
MERC_PARTIALS = [1, 0.62, 0.38, 0.24, 0.14, 0.08, 0.045, 0.025]  # kit/sound.ts
MERC_VIBRATO = {'rate': 5.5, 'extent': 14, 'growIn': 0.35}
OOH_LOWPASS = 2600
SOFT_PARTIALS = [1, 0.3, 0.11, 0.05, 0.024, 0.012]               # kit/sound.ts: the soft tone, with no vibrato,
SOFT_LOWPASS, NOTE_GAIN = 3400, 0.13                             # through a 3,400 Hz lowpass, at 0.13
BAND_SEC = 1                             # the page: a band's button plays its middle note for 1 s (range-toy.ts)
BAND_NOTE = 0.5                          # the film's own (LEAD-ANSWERS 33): the six in a row, half a second each
BANDS = {'bass': (40, 64), 'baritone': (43, 67), 'tenor': (48, 72),                 # range-data.ts BANDS, the
         'alto': (53, 77), 'mezzo-soprano': (57, 81), 'soprano': (60, 84)}          # app's presets and bands
SINGERS = {'a': ((57, 84), (64, 76), 'probably a soprano'), 'b': ((57, 84), (60, 72), 'probably a mezzo-soprano')}

SHARP = ['C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'A♯', 'B']


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def name(m):
    """A note in the app's sharp spelling, as the page names it (kit/notes.ts sharpOf)."""
    return f'{SHARP[m % 12]}{m // 12 - 1}'


# ------------------------------------------------------------------ the film's sounds (FACTS 102)

def siren_path(up=0):
    lo, hi = SIREN[0] + up, SIREN[1] + up
    return [[0.0, lo], [SIREN_UP, hi], [SIREN_UP + SIREN_TURN, hi], [SIREN_UP + SIREN_TURN + SIREN_DOWN, lo]]


def tune_notes(n=LINE_1, up=0):
    """[(MIDI, onset, length)] for the tune's first n notes from do."""
    out, at = [], 0.0
    for s, d in list(zip(TWINKLE_STEPS, TWINKLE_LENGTHS))[:n]:
        out.append((DO + up + s, round(at, 3), d))
        at += d
    return out


def climb_path():
    """The push note: each note of the column for 0.25 s, bottom to top, each move a 0.02 s slide; the
    curve's lowest point (8 semitones up, F3) for 0.5 s more; the top note for 0.5 s."""
    low = min(range(COLUMN[1] - COLUMN[0] + 1), key=PUSH)
    p, at = [[0.0, COLUMN[0]]], CLIMB_STEP
    for m in range(COLUMN[0] + 1, COLUMN[1] + 1):
        p += [[round(at, 3), m - 1], [round(at + PUSH_SLIDE, 3), m]]
        at += CLIMB_STEP + (CLIMB_DWELL if m - COLUMN[0] == low else 0.0)
    p.append([round(at - CLIMB_STEP + CLIMB_TOP, 3), COLUMN[1]])
    return p


def band_middle(lo, hi):
    """A band's middle note, which its button plays (range-data.ts bandMiddle)."""
    return round((lo + hi) / 2)


def band_notes():
    """[(MIDI, onset, length)]: each band's middle note, low to high, one after another."""
    return [(band_middle(lo, hi), round(i * BAND_NOTE, 3), BAND_NOTE) for i, (lo, hi) in enumerate(BANDS.values())]


def voice(host, timbre, path=None, notes=None, level=1.0):
    return {'host': host, 'timbre': timbre, 'path': path, 'notes': notes, 'level': level}


SOUNDS = {
    # the tune's first line from E3, each note its own voice (so a repeated note is heard as two)
    'twinkle': [voice('merc', 'ooh', notes=tune_notes())],
    # Merc's siren on one path, in the page's three sounds
    'siren-oo': [voice('merc', 'ooh', path=siren_path())],
    'siren-trill': [voice('merc', 'trill', path=siren_path())],
    'siren-ng': [voice('merc', 'ng', path=siren_path())],
    # the page's push note climbing the column: no host sings it, and it is at half the "ooh"'s level
    'climb': [voice(None, 'ooh', path=climb_path(), level=PUSH_GAIN / MERC_GAIN)],
    # Tavi tries the siren on "ng", an octave up, after Merc's model (`siren-ng` again): in turn, never together
    'siren-ng-tavi': [voice('tavi', 'ng', path=siren_path(TAVI))],
    # the six bands' middle notes, low to high, in the page's soft tone at its own level: no host sings them
    'band-notes': [voice(None, 'soft', notes=band_notes(), level=NOTE_GAIN / MERC_GAIN)],
}
TURNS = {'turn': ('siren-ng', 2.0)}      # the viewer's pause: the siren's own length and 2.0 s more (LEAD-ANSWERS 5)


def length(sound):
    ends = []
    for v in SOUNDS[sound]:
        ends.append(v['path'][-1][0] if v['path'] else max(at + d for _, at, d in v['notes']))
    return round(max(ends), 3)


def span(sound):
    """(lowest, highest) MIDI of each host's part: {'merc': (52, 61), ...}."""
    out = {}
    for v in SOUNDS[sound]:
        ms = [m for _, m in v['path']] if v['path'] else [m for m, _, _ in v['notes']]
        lo, hi = out.get(v['host'], (999, -999))
        out[v['host']] = (min(lo, *ms), max(hi, *ms))
    return out


# ------------------------------------------------------------------ the checks

FAILED = []


def check(ok, what):
    print(('ok    ' if ok else 'FAIL  ') + what)
    if not ok:
        FAILED.append(what)


def read(path):
    """A file of the repository as it stands at COMMIT, or None."""
    try:
        r = subprocess.run(['git', '-C', REPO, 'show', f'{COMMIT}:{path}'], capture_output=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else None


def nums(src, const):
    """The numbers of `export const NAME ... = [ ... ]` in a TypeScript source."""
    m = re.search(r'export const %s\b[^=]*=\s*\[(.*?)\]' % const, src, re.S)
    return [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', m.group(1))] if m else None


def const(src, name_):
    m = re.search(r'(?:export )?const %s\s*=\s*(-?\d+(?:\.\d+)?)' % name_, src)
    return float(m.group(1)) if m else None


def flat(text):
    """Page text as a reader sees it: no tags, entities resolved, one space between words, plain quotes."""
    text = re.sub(r'<[^>]+>', ' ', text)
    text = html.unescape(text)
    for a, b in (('“', '"'), ('”', '"'), ('‘', "'"), ('’', "'")):
        text = text.replace(a, b)
    return re.sub(r'\s+', ' ', text).strip()


def against_the_page():
    rd = read('src/features/lessons/lesson-07/range-data.ts')
    if rd is None:
        print(f'note  no repository at {REPO} holding {COMMIT}: the page\'s code was not read')
        return False
    check(nums(rd, 'TWINKLE_STEPS') == TWINKLE_STEPS and nums(rd, 'TWINKLE_LENGTHS') == TWINKLE_LENGTHS,
          'the tune is range-data.ts\'s first two lines, note for note, 0.5 s a crotchet and 1.0 s a minim')
    check('export const twinkleDo = (v: ChartVoice): number => 52 + lift(v)' in rd and "v === 'higher' ? 12 : 0" in rd,
          'Merc sings it from E3 (MIDI 52), and the higher voice sits an octave up')
    check((const(rd, 'SIREN_UP'), const(rd, 'SIREN_TURN'), const(rd, 'SIREN_DOWN')) == (SIREN_UP, SIREN_TURN, SIREN_DOWN),
          'the siren is 2.8 s up, a 0.4 s turn and 2.8 s down (range-data.ts)')
    check('low: 52 + lift(v)' in rd and 'high: 61 + lift(v)' in rd, 'it runs from E3 up to C sharp 4 (sirenEnds)')
    check('lo: 45 + up' in rd and 'hi: 69 + up' in rd and 'lit: { lo: 51 + up, hi: 63 + up }' in rd,
          'the column is A2 to A4 with D sharp 3 to D sharp 4 lit (columnOf)')
    check('lower: { lo: 40, hi: 72 }' in rd, 'the lower voice\'s chart runs from E2 to C5 (WINDOWS)')
    check('export const pushOf = (s: number): number => ((s - 8) / 16) ** 2' in rd, 'the push curve is ((s - 8) / 16) squared (pushOf)')
    found = {i: (int(lo), int(hi)) for i, lo, hi in re.findall(r"\{ id: '([^']+)', name: '[^']+', lo: (\d+), hi: (\d+) \}", rd)}
    check(found == BANDS, 'the six bands are range-data.ts\'s BANDS')
    sg = re.findall(r"lo: 57,\s*hi: 84,\s*lit: \{ lo: (\d+), hi: (\d+) \},\s*probably: '([^']+)'", rd)
    check([(int(a), int(b), c) for a, b, c in sg] == [(lo, hi, w) for _, (lo, hi), w in SINGERS.values()],
          'the two singers share A3 to C6, comfortable from E4 to E5 and from C4 to C5 (SINGERS)')
    tb = read('src/features/lessons/kit/timbre.ts')
    check((const(tb, 'NG_LOWPASS_HZ'), const(tb, 'TRILL_HZ'), const(tb, 'TRILL_DEPTH')) == (NG_LOWPASS_HZ, TRILL_HZ, TRILL_DEPTH),
          '"ng" is a 900 Hz lowpass, and a lip trill a 22 Hz wobble of 70 % depth (kit/timbre.ts)')
    check((const(tb, 'AIR_HZ'), const(tb, 'AIR_Q'), const(tb, 'AIR_LEVEL')) == (AIR_HZ, AIR_Q, AIR_LEVEL),
          'the breath under a trill is a band at 1,800 Hz, Q 0.7, at 0.12 of the tone (kit/timbre.ts)')
    snd = read('src/features/lessons/kit/sound.ts')
    check('1, 0.62, 0.38, 0.24, 0.14, 0.08, 0.045, 0.025' in snd, 'Merc\'s "ooh" has the partials of FACTS 101 (kit/sound.ts MERC_PARTIALS)')
    check('periodicWave(ctx, [1, 0.3, 0.11, 0.05, 0.024, 0.012])' in snd and const(snd, 'NOTE_GAIN') == NOTE_GAIN and 'merc ? 2600 : 3400' in snd,
          'the soft tone has the partials of FACTS 101, a 3,400 Hz lowpass and plays at 0.13 (kit/sound.ts)')
    check('{ rate: 5.5, extent: 14, growIn: 0.35 }' in snd and 'merc ? 2600 : 3400' in snd and 'lp.Q.value = 0.5' in snd,
          'its vibrato is 5.5 Hz, 14 cents, grown in over 0.35 s, through a 2,600 Hz lowpass at Q 0.5 (kit/sound.ts)')
    check('osc.frequency.exponentialRampToValueAtTime(p.hz, t + p.t)' in snd, 'a sung line glides exponentially in hertz, so evenly in semitones (contourVoice)')
    check(const(snd, 'MERC_GAIN') == MERC_GAIN, 'the "ooh" plays at 0.2 (MERC_GAIN)')
    rt = read('src/features/lessons/lesson-07/range-toy.ts')
    check(const(rt, 'PUSH_GAIN') == PUSH_GAIN and const(rt, 'PUSH_LINGER_MS') == PUSH_LINGER * 1000 and 'pushVoice.setFreq(f, 0.02)' in rt,
          'the push note plays at 0.1, slides to each semitone in 0.02 s and sounds on for 600 ms (range-toy.ts)')
    check('export const bandMiddle = (b: NoteSpan): number => Math.round((b.lo + b.hi) / 2)' in rd and const(rt, 'BAND_SEC') == BAND_SEC
          and "const r = playNote(bandMiddle(b), BAND_SEC, {" in rt and "kind: 'soft'," in rt,
          'a band\'s button plays its middle note for 1 s in the soft tone (range-data.ts bandMiddle, range-toy.ts playBand): the film plays the six in a row, 0.5 s each')
    check("timbre: TIMBRES[state === 'sounds' ? sound : 'ng']" in rt, 'the page\'s Step 1 siren plays on "ng" (range-toy.ts): the film\'s is on "oo" (FACTS 106)')
    hr = read('src/features/lessons/lesson-07/hold-repeat.ts')
    check(const(hr, 'HOLD_EVERY_MS') == HOLD_EVERY * 1000, 'a held Higher moves a semitone every 150 ms (hold-repeat.ts)')
    st = read('src/stores/settings-store.ts')
    presets = {label.lower(): (int(lo), int(hi)) for label, lo, hi in re.findall(r"label: '([^']+)',\s*lowMidi: (\d+),\s*highMidi: (\d+)", st)}
    check(presets == BANDS, 'the six voice presets are settings-store.ts\'s VOCAL_RANGES, and the bands are the same notes')
    return True


def the_script():
    script = json.load(open(os.path.join(ROOT, 'script.json')))
    ev = {e['id']: e for e in script['events']}
    sounds = [e for e in script['events'] if e['type'] == 'sound']
    unknown = [e['id'] for e in sounds if e['sound'] not in SOUNDS]
    check(not unknown, 'every sound of script.json is in SOUNDS' + (': not ' + ' '.join(unknown) if unknown else f' ({len(sounds)} cues, {len({e["sound"] for e in sounds})} sounds)'))
    off = [f"{e['id']} {e['dur']} against {length(e['sound'])}" for e in sounds if e['sound'] in SOUNDS and abs(e['dur'] - length(e['sound'])) > 1e-6]
    check(not off, 'every sound is as long as script.json says' + (': ' + '; '.join(off) if off else ''))
    unused = sorted(set(SOUNDS) - {e['sound'] for e in sounds})
    check(not unused, 'every sound in SOUNDS is in the script' + (': not ' + ' '.join(unused) if unused else ''))
    bad = [k for k, (s, more) in TURNS.items() if k not in ev or abs(ev[k]['dur'] - length(s) - more) > 1e-6]
    check(not bad, 'the viewer\'s turn is the siren\'s 6.0 s and 2.0 s more: 8.0 s')
    order = [e['id'] for e in script['events']]
    said_before = lambda a, b: a in order and b in order and order.index(a) < order.index(b)
    check(said_before('model-merc', 'model-tavi') and said_before('model-tavi', 'turn') and ev['model-merc']['sound'] == 'siren-ng'
          and ev['model-tavi']['sound'] == 'siren-ng-tavi', 'the model goes in turn: Merc\'s siren on "ng", then Tavi\'s an octave up, then the viewer')
    tv = [e for e in script['events'] if e['type'] == 'line' and e['who'] == 'orange']
    so = [e['id'] for e in tv if e['text'].startswith('So ')]
    check(len(so) <= 3, f'at most three Tavi lines open on "So" ({len(so)}: {" ".join(so)})')
    after = [script['events'][i + 1]['id'] for i, e in enumerate(script['events'][:-1])
             if e['type'] == 'pause' and e['id'].startswith('predict') and script['events'][i + 1].get('who') == 'orange']
    check(len(after) >= 2, f'Tavi commits a guess straight after two predicts or more ({" ".join(after)})')
    holds = {k: ev[k]['dur'] for k in ('predict', 'q-trill', 'predict2', 'predict3', 'q1', 'q2', 'q3') if k in ev}
    check(len(holds) == 7 and all(abs(d - 2.0) < 1e-9 for d in holds.values()), 'every predict hold and every recap hold is 2.0 s (LEAD-ANSWERS 34, 37)')
    gap = lambda i: ev[i].get('gap', script.get('gap', 0.3))
    leads = {m: round(gap(m) + gap(order[order.index(m) + 1]), 3) for m in ('act1', 'act2', 'act3', 'act4', 'act5', 'sing')}
    check(all(abs(v - 2.2) < 1e-9 for v in leads.values()), f'each chapter lead is 2.2 s, from the last line to the chapter\'s first (LEAD-ANSWERS 35): {sorted(set(leads.values()))}')
    check(said_before('b24', 'band-notes') and said_before('band-notes', 'b25') and order[order.index('b24') + 1] == 'band-notes',
          'the six middle notes sound straight after the six names (LEAD-ANSWERS 33)')
    check(order[order.index('feel') + 1:order.index('recap')] == ['b42', 'b42a', 'rest', 'o13d', 'b41', 'b40', 'b40a', 'notice', 'b40b'],
          'the feeling branches run Uncomfortable (with the doctor lines), Effortful (Tavi asks it), then Easy or workable with the noticing line, which ends the turn (LEAD-ANSWERS 27, 34)')
    check(ev['notice']['type'] == 'pause' and abs(ev['notice']['dur'] - 1.5) < 1e-9 and said_before('b38', 'turn'),
          'what to notice is said before the glide, and the noticing question has a 1.5 s hold before its answer (LEAD-ANSWERS 27)')
    check(order[order.index('o6') + 1:order.index('o7')] == ['b13a', 'o6a', 'b14'], 'Merc says "Yes.", Tavi asks "Then why those two?", and Merc answers (LEAD-ANSWERS 37)')
    tavi = [e['id'] for e in script['events'] if e['type'] == 'line' and e['who'] == 'orange' and not e['text'].rstrip().endswith('?')]
    check(not tavi, 'every Tavi line ends as a question' + (': not ' + ' '.join(tavi) if tavi else ''))
    coach = [e['id'] for e in script['events'] if '[coach]' in e.get('facts', '')]
    print(f'note  {len(coach)} events carry [coach]: {" ".join(coach)}')
    return script


def the_counts():
    line = [m for m, _, _ in tune_notes()]
    whole = [DO + s for s in TWINKLE_STEPS]
    check(max(line) - min(line) == 9 and max(whole) - min(whole) == 9, 'the tune spans 9 semitones, do up to la, in its first line and in its first two')
    check(COLUMN[1] - COLUMN[0] == 24 and 9 / 24 < 0.5, 'the column is 24 semitones, and 9 of 24 is less than half (0.375)')
    quarter = (COLUMN[1] - COLUMN[0]) * 0.25
    check((round(COLUMN[0] + quarter), round(COLUMN[1] - quarter)) == LIT, 'the lit band is the column\'s middle half, D♯3 to D♯4 (the app\'s middleHalf rule)')
    check(LIT[0] <= min(line) and max(line) <= LIT[1], 'from E3 the tune sits wholly inside the lit middle')
    check(LIT[0] <= SIREN[0] and SIREN[1] == LIT[1] - 2, 'the siren turns round inside the lit middle, 2 semitones under its top')
    check(SIREN[1] - SIREN[0] == 9 and (min(line), max(line)) == SIREN, 'the siren spans the tune\'s own 9 semitones, E3 to C♯4')
    check(length('siren-oo') == 6.0 and length('siren-ng-tavi') == 6.0 and length('twinkle') == 4.0, 'each siren is 6.0 s and the tune\'s first line 4.0 s')
    low = min(range(25), key=PUSH)
    check(low == 8 and name(COLUMN[0] + low) == 'F3' and PUSH(0) == 0.25 and PUSH(24) == 1.0,
          'the push curve is lowest 8 semitones up, at F3, a third of the way up; a quarter of its top value at the bottom')
    check(all(PUSH(s + 1) - PUSH(s) > PUSH(s) - PUSH(s - 1) for s in range(9, 24)), 'above its lowest point the curve rises faster with every semitone: most towards the top')
    cp = climb_path()
    on = {m: t for t, m in cp[::-1]}       # each note's first moment
    check(cp[0][1] == COLUMN[0] and cp[-1][1] == COLUMN[1] and length('climb') == 7.0 and len(cp) == 2 + 2 * 24,
          'the climb goes from A2 to A4 in 24 moves and is 7.0 s (0.25 s a note, 0.5 s more on the lowest point, 0.5 s on A4)')
    check(abs(on[COLUMN[0] + 9] - on[COLUMN[0] + 8] - (CLIMB_STEP + CLIMB_DWELL)) < 1e-9 and abs(on[COLUMN[0] + 5] - on[COLUMN[0] + 4] - CLIMB_STEP) < 1e-9,
          'the note stays 0.75 s on F3, the curve\'s lowest point, and 0.25 s on every other')
    for sound in SOUNDS:
        for host, (lo, hi) in span(sound).items():
            if host is None:
                continue
            want = {'bass', 'baritone', 'tenor'} if host == 'merc' else {'alto', 'mezzo-soprano', 'soprano'}
            inside = {k for k, (a, b) in BANDS.items() if a <= lo and hi <= b}
            check(want <= inside, f'`{sound}`: {"Merc" if host == "merc" else "Tavi"} sings {name(lo)} to {name(hi)}, inside the {", ".join(sorted(want))} presets')
    check(span('climb')[None] == COLUMN, '`climb` covers the whole column, A2 to A4: it belongs to no host')
    (ra, la, _), (rb, lb, _) = SINGERS['a'], SINGERS['b']
    check(ra == rb == (BANDS['mezzo-soprano'][0], BANDS['soprano'][1]) and la != lb, 'the two singers share one range, A3 to C6, with two comfortable bands')
    check(len(BANDS) == 6 and all(hi - lo == 24 for lo, hi in BANDS.values()), 'six voice types, each band two octaves')
    mid = [name(m) for m, _, _ in band_notes()]
    check(mid == ['E3', 'G3', 'C4', 'F4', 'A4', 'C5'] and mid == [name(m) for m in sorted(m for m, _, _ in band_notes())] and length('band-notes') == 3.0,
          f'`band-notes`: the six bands\' middle notes, low to high, {" ".join(mid)}, 0.5 s each, 3.0 s (L7 FACTS 86)')
    check(span('band-notes') == {None: (52, 72)} and SOUNDS['band-notes'][0]['timbre'] == 'soft' and abs(SOUNDS['band-notes'][0]['level'] - 0.65) < 1e-9,
          '`band-notes` is the page\'s soft tone at its own level, 0.65 of the "ooh": no host sings it')


def the_lines(script):
    """The lines the film carries word for word, against the page."""
    ev = {e['id']: e['text'] for e in script['events'] if e['type'] == 'line'}
    said = ' '.join(ev.values())
    page = read('learn/07.html')
    if page is None:
        return
    page = flat(page)
    season = read('src/features/lessons/kit/season.ts')
    copy = read('src/features/lessons/kit/lesson-copy.ts')
    q3 = read('src/features/lessons/lesson-03/quiz-questions.ts')
    lines = read('src/features/lessons/lesson-07/siren-lines.ts')
    hook7 = 'Why is your comfortable middle worth more than your highest note?'
    hook8 = 'Why does the same song feel different when you clap on 2 and 4 instead of 1 and 3?'
    tease8 = 'Same song, same speed. Only the claps move.'
    check(f"hook: '{hook7}'" in season and ev['b4'].endswith('Put it where singing feels easiest: your comfortable middle.') and ev['o2'] == 'Why is that worth more than my highest note?',
          'the hook is Lesson 7\'s (kit/season.ts), in type; Merc defines "comfortable middle" at its first use, as where singing feels easiest (LEAD-ANSWERS 26), and Tavi asks why "that" is worth more than "my highest note"')
    first = next(k for k in [e['id'] for e in script['events'] if e['type'] == 'line'] if 'comfortable middle' in ev[k])
    check(first == 'b4', 'no line says "comfortable middle" before b4 defines it')
    check(f"hook: '{hook8}'" in season and hook8 in said, 'the tease ends on Lesson 8\'s hook, word for word (kit/season.ts)')
    check(f"8: {{ tease: '{tease8}' }}" in copy and tease8 in said, 'the tease line is Lesson 8\'s (kit/lesson-copy.ts)')
    check("question: 'When you sing a higher note, what are your vocal folds doing?'" in q3
          and 'when you sing a higher note, what are your vocal folds doing?' in said, 'the recall is Lesson 3\'s quick-check question 1, word for word')
    check('Stretched longer and tighter, they vibrate faster.' in q3 and ev['b7'] == 'Stretched longer and tighter, they vibrate faster.',
          'its answer is Lesson 3\'s feedback, word for word')
    promise = 'By the end you\'ll warm up with gentle sirens, lip trills and "ng", find your comfortable middle, and know what a voice type can and can\'t tell you.'
    mine = promise.replace('By the end you\'ll', 'By the end, you\'ll').replace('gentle sirens, lip trills and "ng",', 'a gentle siren,').replace('find your', 'start to find your')
    check(promise in page and ev['b5'] == mine, 'the promise is the page\'s, with "a gentle siren" for its three warm-ups and "start to find" (LEAD-ANSWERS 14, 35)')
    carried = {
        'the cold open\'s Tavi line': 'If I could reach more notes, would I be a better singer?',
        'the predict\'s "such as tenor or alto"': 'such as tenor or alto',
        'Step 4\'s reason': 'a note there may need the least push',
        'the comfort line': 'Sore, hoarse or unwell today? Just listen along.',
        'Step 1\'s instruction': 'keep it gentle, at about speaking volume, and go only as high as is easy.',
        'Step 2\'s lip trill': 'A lip trill sends the siren through loose, buzzing lips.',
        'Your turn': 'Start on an easy low note, glide up only as far as is easy, and come back down, at about speaking volume.',
        'the cue': 'voice slides, not the exact notes.',
        'the register line': "that's a change of register, a switch between your voice's gears, which every voice has",
        'the stop line': 'Stop immediately if anything feels uncomfortable.',
        'the doctor lines': "If hoarseness or discomfort lasts more than a couple of weeks, see a doctor (a GP or an ear, nose and throat specialist). If it's very painful, or breathing or swallowing is hard, get help straight away.",
        'the label line': 'A voice type is a label, not a box: the spans overlap',
        'the rest card': 'The Vocal Range Test will be here when your voice feels comfortable',
        'the practise card\'s five notes': 'five notes from the middle of your range',
    }
    for what, text in carried.items():
        check(text in page and text in said, f'{what} is the page\'s, word for word (learn/07.html)')
    check(ev['b31'] in page and ev['b31'].count(' if ') == 5 and ev['b31'].count('.') == 1,
          'the comfort check is the page\'s one sentence, word for word, with "if" on every clause (b31; LEAD-ANSWERS 31)')
    check("Let's see how many a song asks for." in page and ev['b1'] == 'Let\'s see how many notes "Twinkle" asks for.' and not re.search(r'\ba song asks\b', said),
          'the cold open\'s Merc line names the tune, and no line says what "a song" asks for (LEAD-ANSWERS 37)')
    check('The whole tune spans 9 semitones' in page and ev['b3'] == 'Less than half: the whole tune stays inside nine semitones of twenty-four.',
          'the reveal says the whole tune fits, as the page\'s does (b3; LEAD-ANSWERS 29)')
    check(ev['b11'].startswith('On purpose: a siren never asks for your whole range. When it\'s your turn,'),
          'b11 gives the reason first: a siren never asks for your whole range (L7 FACTS 46; LEAD-ANSWERS 26)')
    check(ev['b19'].endswith('at the very bottom, or higher up?') and ev['b20'].startswith('Higher up: near a comfortable pitch.') and ev['o10a'] == 'At the bottom?',
          'chapter 4\'s predict does not hold its answer: "at the very bottom, or higher up?", then "Higher up: near a comfortable pitch." (LEAD-ANSWERS 32)')
    check(ev['b29'].startswith('Next, a warm-up:') and ev['b38'] == 'Now you. Notice where it feels easiest. Breathe in.' and 'Your turn' not in said,
          'the turn is announced once, as "Now you", with what to notice (b29, b38; LEAD-ANSWERS 27)')
    check(ev['b40a'] == 'Where did the glide feel easiest?' and ev['b40b'] == 'That\'s near your comfortable middle.',
          'the noticing line is a question and, after its hold, an answer (b40a, b40b)')
    check(ev['o13d'].endswith('effortful?') and ev['b41'] == 'Keep it gentle: rest before you sing again.',
          'Tavi asks the "Effortful" branch, and Merc\'s answer is the page\'s line (LEAD-ANSWERS 34)')
    check(ev['b44'] == 'What does a siren look like on the chart?' and 'pitch line' not in said,
          'the recap asks about "the chart": no line says "pitch line" (LEAD-ANSWERS 37)')
    check('asks for a slice of your voice, sung with ease' in page and 'a song like "Twinkle" asks for a slice of your voice, sung with ease, in your comfortable middle.' in ev['b22']
          and 'This song asks for a slice of your voice, and you choose where the slice sits.' in ev['b4'] and 'a song like "Twinkle" uses only a slice of a voice' in ev['b47'],
          'the slice is voiced three times, and never of songs in general: "this song", then "a song like "Twinkle"" twice (LEAD-ANSWERS 18, 30)')
    check('"A good singer has the widest range" is a common mix-up' in ev['b22'] and "today's measurement, not a score" in ev['b51'],
          'b22 still names the mix-up aloud, and b51 keeps "today\'s measurement, not a score" (LEAD-ANSWERS 35)')
    check(sum(1 for t in ev.values() if 'slice' in t) == 3, 'the slice idea is voiced in three lines and no more')
    for key, text in (('plain', "That's it: one gentle siren, done."), ('gentle', 'Keep it gentle: rest before you sing again.'),
                      ('enough', "That's enough singing for today: rest your voice.")):
        check(text in lines.replace('\n   ', '') and text in said, f'the feel line `{key}` is the page\'s (lesson-07/siren-lines.ts)')
    check(ev.get('b21') == 'That\'s why your comfortable middle is worth more: a note there may need the least push. Singers call it your tessitoora.'
          and order_ok(script, 'b20', 'b21') and order_ok(script, 'b21', 'o11'),
          'b21 answers the hook in a sentence, with Step 4\'s reason, and names the comfortable middle tessitura, straight after the study (LEAD-ANSWERS 28)')
    check('Thanks for saying so' not in said, '"Thanks for saying so." is not said: in a film nobody has said anything (LEAD-ANSWERS 15)')
    check(order_ok(script, 'b53', 'b50') and ev['b50'].startswith('Felt easy or workable? Practise it.'), 'the rest card comes before "Practise it", which opens "Felt easy or workable?"')
    check("addr: 'mercurypitch.com/vocal-range-test'" in season and 'mercurypitch dot com slash vocal range test' in said,
          'the practise address is the season\'s, spelled for the voice')
    never = ['wrong', 'failed', 'tone deaf', 'as high as you can', 'widen your range', 'extend your range', 'protect', 'damage', 'strain', 'injur', 'heal']
    hits = [w for w in never if re.search(r'\b' + re.escape(w), said, re.I)]
    check(not hits, 'no line says a word the brief bars' + (': ' + ', '.join(hits) if hits else ''))
    study = ['eight', 'ten pitches', 'three times', 'two days', 'a month', 'twenty adults', 'six']
    hits = [w for w in study if re.search(r'\b' + re.escape(w) + r'\b', said, re.I)]
    check(not hits, 'no line gives a number from either study' + (': ' + ', '.join(hits) if hits else ''))
    check('pressure' not in said.lower() and said.lower().count('push') >= 2, 'the push has one name: "push", never "pressure" (LEAD-ANSWERS 24)')
    check(not re.search(r'\brows?\b', said), 'no line says "rows": the column is twenty-four semitones')
    bare = [k for k, t in ev.items() if re.search(r'"ng"', t, re.I) and not re.search(r'the "ng" sound|"Ng" is the sound at the end of "sing"', t)]
    check(not bare, '"ng" is always "the "ng" sound", or defined beside "sing"' + (': not ' + ' '.join(bare) if bare else ''))


def the_pictures():
    """The picture notes (SCRIPT-DRAFT.md, written by tools/script-draft.py): the words the last calls bar."""
    path = os.path.join(ROOT, 'SCRIPT-DRAFT.md')
    if not os.path.exists(path):
        print('note  no SCRIPT-DRAFT.md: the picture notes were not read')
        return
    notes = {m.group(1): m.group(2) for m in re.finditer(r'^## (s\d\d-[\w-]+):.*?\n\n_Picture:_ (.*?)$', open(path).read(), re.S | re.M)}
    text = ' '.join(notes.values())
    check(len(notes) == 14, f'SCRIPT-DRAFT.md has a picture note for each of the fourteen scenes ({len(notes)})')
    check('bowl' not in text.lower(), 'no picture note calls the gauge\'s trace a "bowl" (LEAD-ANSWERS 34)')
    check('counter finishes' not in text and 'no counter' in notes.get('s11-your-turn', ''), 'the viewer\'s turn has no counter (LEAD-ANSWERS 27)')
    check(not re.search(r'[A-G]♯?\d[–-][A-G]♯?\d', notes.get('s09-types', '')), 'no voice-type bar carries a note name (LEAD-ANSWERS 34, 36)')
    check(text.count('a fair guess') == 2 and 'a fair guess' in notes.get('s01-cold-open', '') and 'a fair guess' in notes.get('s08-middle', ''),
          'the "a fair guess" line appears only where Tavi guesses: the cold open and chapter 4 (LEAD-ANSWERS 34)')
    check('outlined bracket' in notes.get('s09-types', '') and 'lit band' not in notes.get('s09-types', ''),
          'the two singers\' comfortable spans are outlined brackets, not lit bands (LEAD-ANSWERS 26)')
    check('from the gauge bar\'s "less" end' in notes.get('s08-middle', '') and 'comfortable middle: where singing feels easiest' in notes.get('s01-cold-open', ''),
          'the term\'s chip is defined in the cold open and hangs from the gauge\'s "less" end in chapter 4, never on the band (LEAD-ANSWERS 26)')
    card = notes.get('s12-recap', '')
    check('a broad voice-type guide: a label, not a box' in card and card.count('Sore, hoarse or unwell today? Just listen along.') == 1,
          'the practise card carries the voice-type guide line and the comfort line (LEAD-ANSWERS 31, 39)')


def order_ok(script, a, b):
    ids = [e['id'] for e in script['events']]
    return a in ids and b in ids and ids.index(a) < ids.index(b)


def tables():
    used = sorted({m for s in SOUNDS.values() for v in s for m in ([m for _, m in v['path']] if v['path'] else [m for m, _, _ in v['notes']])
                   if s is not SOUNDS['climb']} | set(COLUMN) | set(LIT) | {COLUMN[0] + 8})
    print('\n| Note | MIDI | Hz |\n| --- | --- | --- |')
    for m in used:
        print(f'| {name(m)} | {m} | {hz(m):.2f} |')
    print('\n| Sound | Voices | Length |\n| --- | --- | --- |')
    who = {'merc': 'Merc', 'tavi': 'Tavi', None: 'no host'}
    for k, s in SOUNDS.items():
        rows = []
        for v in s:
            if v['notes']:
                rows.append(f"{who[v['host']]}, {v['timbre']}, level {v['level']:g}: " + ' '.join(f'{name(m)}@{at:g}+{d:g}' for m, at, d in v['notes']))
            elif len(v['path']) > 6:
                rows.append(f"{who[v['host']]}, {v['timbre']}, level {v['level']:g}: {name(v['path'][0][1])} at 0, then a semitone every {CLIMB_STEP} s "
                            f"(each a {PUSH_SLIDE} s slide; {CLIMB_DWELL} s more on the lowest point), {name(v['path'][-1][1])} from {v['path'][-2][0]:g} s")
            else:
                rows.append(f"{who[v['host']]}, {v['timbre']}: " + ' -> '.join(f'{name(m)}@{t:g}' for t, m in v['path']))
        print(f'| `{k}` | {"; ".join(rows)} | {length(k):g} s |')


def main():
    seen = against_the_page()
    script = the_script()
    the_counts()
    if seen:
        the_lines(script)
    the_pictures()
    if '--md' in sys.argv:
        tables()
    print(f'facts-check: {len(FAILED)} failed' if FAILED else 'facts-check: all checks passed')
    sys.exit(1 if FAILED else 0)


if __name__ == '__main__':
    main()
