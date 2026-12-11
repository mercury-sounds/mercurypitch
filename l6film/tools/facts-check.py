#!/usr/bin/env python3
"""The film's sounds and counts, worked out from the tune and checked against script.json.

  python3 -I tools/facts-check.py           check everything; print one line per check; exit 1 on a failure
  python3 -I tools/facts-check.py --md      also print FACTS.md's tables (frequencies, the sounds, the starts)

New for Lesson 6 (tools/CHANGES.md). Reads script.json, and, read-only, the lesson page's own code in
the repository checkout (MERCURYPITCH_REPO, default the main checkout this film's Merc bundle was
built from): the tune (src/features/lessons/kit/twinkle.ts), "Auld Lang Syne" and the swap rule
(lesson-06/melody.ts), the example timings (lesson-06/examples.ts, kit/pair.ts), the sing-along
(lesson-06/sing-guide.ts), the voice's timbre (kit/sound.ts) and the voice presets
(src/stores/settings-store.ts). Writes nothing. With no checkout it says so and checks the film's own
data only.

What it holds is FACTS.md 82's table as data (SOUNDS): every sound's notes, each a voice, a MIDI
number, an onset and a length in seconds. What it checks:

  - the tune here is the page's, note for note, and so are the page's timings and presets;
  - every sound in script.json is in SOUNDS at the length the script gives it, and each of the
    viewer's turns is as long as the line sung before it;
  - the counts the script says aloud: the gaps 0, +7, 0, +2, 0, -2 from every start; no note of the
    F sharp line shared with the C line, every one a black key; the swapped line's five kept notes,
    its kept ups and downs and its two changed gaps; one leap, six steps and six repeats in two
    lines; five letters C to G and four C to F; the fifth a tone wider than the fourth; twelve
    semitones and a doubled frequency for the octave;
  - each start's spelling, one letter per degree (Lesson 4's rule, as kit/major-scale.ts spells);
  - each version of the sing-along inside the app's voice presets (Lesson 6 FACTS 56).
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = os.environ.get('MERCURYPITCH_REPO', '/home/user/mercurypitch/.claude/worktrees/fix')

# ------------------------------------------------------------------ the tune (Lesson 6 FACTS 20, 25)

MAJOR = [0, 2, 4, 5, 7, 9, 11, 12]          # semitones above do (kit/major-scale.ts MAJOR_DEGREES)
# degree (0 do .. 5 la), crotchets, syllable as the score prints it (kit/twinkle.ts LINE_1, LINE_2)
LINE_1 = [(0, 1, 'Twin-'), (0, 1, 'kle,'), (4, 1, 'twin-'), (4, 1, 'kle,'), (5, 1, 'lit-'), (5, 1, 'tle'), (4, 2, 'star,')]
LINE_2 = [(3, 1, 'How'), (3, 1, 'I'), (2, 1, 'won-'), (2, 1, 'der'), (1, 1, 'what'), (1, 1, 'you'), (0, 2, 'are!')]
# "Should auld ac-quain-tance be for-got": MIDI, crotchets (lesson-06/melody.ts AULD)
AULD = [(60, 1), (65, 1.5), (65, 0.5), (65, 1), (69, 1), (67, 1.5), (65, 0.5), (67, 1)]
BEAT = 0.5          # a crotchet in the demonstrations (lesson-06/examples.ts BEAT_SEC)
SING_BEAT = 0.6     # a crotchet in the sing-along (SING_BEAT_SEC)
PAIR = (0.6, 0.15, 0.8)   # an interval's two notes and the quiet between them (kit/pair.ts PAIR)
C4, FS4, E4, A3 = 60, 66, 64, 57
SING_DO = {'lower': 50, 'higher': 62}   # the first version's do, D3 and D4 (lesson-06/sing-guide.ts FIRST_DO)
SECOND_UP = 3
PRESETS = {'soprano': (60, 84), 'mezzo-soprano': (57, 81), 'alto': (53, 77),      # src/stores/settings-store.ts
           'tenor': (48, 72), 'baritone': (43, 67), 'bass': (40, 64)}             # VOCAL_RANGES, low and high MIDI
MERC_PARTIALS = [1, 0.62, 0.38, 0.24, 0.14, 0.08, 0.045, 0.025]                   # kit/sound.ts
MERC_VIBRATO = {'rate': 5.5, 'extent': 14, 'growIn': 0.35}

LETTERS = 'CDEFGAB'
NATURAL = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
TONIC_LETTER = ['C', 'D', 'D', 'E', 'E', 'F', 'F', 'G', 'A', 'A', 'B', 'B']      # kit/major-scale.ts
NAMES = ['minor second', 'major second', 'minor third', 'major third', 'perfect fourth', 'tritone',
         'perfect fifth', 'minor sixth', 'major sixth', 'minor seventh', 'major seventh', 'octave']


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def spell(tonic, degree):
    """A scale degree's name in the major key of `tonic`, one letter per degree (Lesson 4's rule)."""
    letter = LETTERS[(LETTERS.index(TONIC_LETTER[tonic % 12]) + degree) % 7]
    midi = tonic + MAJOR[degree]
    d = (midi - NATURAL[letter] + 6) % 12 - 6
    if abs(d) > 1:
        raise SystemExit(f'facts-check: {letter} needs a double sign in the key on MIDI {tonic}')
    return letter + {0: '', 1: '♯', -1: '♭'}[d], midi // 12 - 1


def name(tonic, degree):
    n, o = spell(tonic, degree)
    return f'{n}{o}'


def midis(line, start):
    return [start + MAJOR[d] for d, _, _ in line]


def timed(notes, beat, voice, at=0.0):
    out = []
    for m, b in notes:
        out.append((voice, m, round(at, 3), round(b * beat, 3)))
        at += b * beat
    return out


def line(start, lines=(LINE_1,), beat=BEAT, voice='merc', at=0.0):
    return timed([(start + MAJOR[d], b) for ln in lines for d, b, _ in ln], beat, voice, at)


def pair(a, b, voices=('merc', 'merc'), first=PAIR[0], gap=PAIR[1], second=PAIR[2]):
    return [(voices[0], a, 0.0, first), (voices[1], b, round(first + gap, 3), second)]


def gaps(ms):
    return [b - a for a, b in zip(ms, ms[1:])]


def swap_sizes(ms):
    """The two rises keep their places and swap their sizes (lesson-06/melody.ts swapSizes)."""
    g = gaps(ms)
    rises = [i for i, x in enumerate(g) if x > 0]
    assert len(rises) == 2
    a, b = rises
    g[a], g[b] = g[b], g[a]
    out = [ms[0]]
    for x in g:
        out.append(out[-1] + x)
    return out


SWAPPED = swap_sizes(midis(LINE_1, C4))


def both(start):
    """Merc's line and Tavi's an octave above it, at the sing-along's pace."""
    return line(start, beat=SING_BEAT, voice='merc') + line(start + 12, beat=SING_BEAT, voice='tavi')


def count_in(do):
    """Do in both octaves for 0.8 s; the sound's 1.0 s ends in 0.2 s of quiet (Lesson 6 FACTS 70)."""
    return [('merc', do, 0.0, 0.8), ('tavi', do + 12, 0.0, 0.8)]


SOUNDS = {
    'line-c': line(C4),
    'line-fs': line(FS4),
    'lines-c': line(C4, (LINE_1, LINE_2)),
    'fifth': pair(60, 67),
    'tone': pair(69, 67),
    'semitone': pair(65, 64),
    'line-e': line(E4),
    'line-a': line(A3),
    'compare': line(C4) + timed(list(zip(SWAPPED, [b for _, b, _ in LINE_1])), BEAT, 'merc', 4.6),
    'swapped': timed(list(zip(SWAPPED, [b for _, b, _ in LINE_1])), BEAT, 'merc'),
    'auld': timed(AULD, BEAT, 'merc'),
    'fourth': pair(60, 65),
    # the fourth, 0.6 s of quiet, then the fifth, from the same C (draft 2: the two leaps side by side)
    'fourth-fifth': pair(60, 65) + [(v, m, round(at + 2.15, 3), d) for v, m, at, d in pair(60, 67)],
    'octave': pair(57, 69, ('merc', 'tavi'), 0.8, 0.15, 0.8),
    'sing-d': both(SING_DO['lower']),
    'count-d': count_in(SING_DO['lower']),
    'sing-f': both(SING_DO['lower'] + SECOND_UP),
    'count-f': count_in(SING_DO['lower'] + SECOND_UP),
}
# a sound whose cue runs past its last note: the quiet after a count-in's note
TAIL = {'count-d': 0.2, 'count-f': 0.2}
TURNS = {'turn-d': 'sing-d', 'turn-f': 'sing-f'}


def length(sound):
    return round(max(at + dur for _, _, at, dur in SOUNDS[sound]) + TAIL.get(sound, 0.0), 3)


# ------------------------------------------------------------------ the checks

FAILED = []


def check(ok, what):
    print(('ok    ' if ok else 'FAIL  ') + what)
    if not ok:
        FAILED.append(what)


def read(path):
    p = os.path.join(REPO, path)
    return open(p).read() if os.path.exists(p) else None


def against_the_page():
    tw = read('src/features/lessons/kit/twinkle.ts')
    if tw is None:
        print(f'note  no checkout at {REPO}: the page\'s code was not read')
        return
    def page_line(k):
        body = re.search(r'const LINE_%d[^=]*= \[(.*?)\n\]' % k, tw, re.S).group(1)
        return [(int(d), int(b or 1), printed) for d, printed, b in
                re.findall(r"n\((\d), '[^']*', '([^']*)'(?:, (\d))?\)", body)]
    check(page_line(1) == LINE_1 and page_line(2) == LINE_2, 'the tune is kit/twinkle.ts\'s first two lines, note for note')
    mel = read('src/features/lessons/lesson-06/melody.ts')
    auld = [(int(m), float(b)) for m, b in re.findall(r'\{ midi: (\d+), beats: ([\d.]+) \}', mel)]
    check(auld == [(m, float(b)) for m, b in AULD], '"Auld Lang Syne" is lesson-06/melody.ts\'s AULD')
    check('export const FS4 = 66' in mel and 'export const C4 = 60' in mel, 'the cold open\'s starts are C4 and F sharp 4 (melody.ts)')
    ex = read('src/features/lessons/lesson-06/examples.ts')
    check('export const BEAT_SEC = 0.5' in ex and 'export const SING_BEAT_SEC = 0.6' in ex, 'a crotchet is 0.5 s in the demonstrations and 0.6 s in the sing-along (examples.ts)')
    check("at: e.at + 4.6" in ex, 'the quiz plays one line 0.6 s after the other ends, as `compare` does (examples.ts QUIZ_LINES)')
    check("{ midi: 57, at: 0, dur: 0.8 }" in ex and "{ midi: 69, at: 0.95, dur: 0.8 }" in ex, 'the octave is A3 then A4, 0.8 s each, 0.15 s apart (examples.ts ANCHORS)')
    pr = read('src/features/lessons/kit/pair.ts')
    check('first: 0.6, second: 0.8, gap: 0.15' in pr, 'a pair is 0.6 s, 0.15 s of quiet, 0.8 s (kit/pair.ts)')
    sg = read('src/features/lessons/lesson-06/sing-guide.ts')
    check('lower: 50' in sg and 'higher: 62' in sg and 'SECOND_UP = 3' in sg, 'the sing-along starts on D3 or D4, then three semitones higher (sing-guide.ts)')
    snd = read('src/features/lessons/kit/sound.ts')
    check('1, 0.62, 0.38, 0.24, 0.14, 0.08, 0.045, 0.025' in snd, 'Merc\'s "ooh" has the partials of FACTS 81 (kit/sound.ts MERC_PARTIALS)')
    check('{ rate: 5.5, extent: 14, growIn: 0.35 }' in snd and 'merc ? 2600 : 3400' in snd, 'its vibrato is 5.5 Hz, 14 cents, grown in over 0.35 s, through a 2,600 Hz lowpass (kit/sound.ts)')
    st = read('src/stores/settings-store.ts')
    found = {}
    for label, lo, hi in re.findall(r"label: '([^']+)',\s*lowMidi: (\d+),\s*highMidi: (\d+)", st):
        found[label.lower()] = (int(lo), int(hi))
    check(found == PRESETS, 'the six voice presets are settings-store.ts\'s VOCAL_RANGES')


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
    bad = [k for k, s in TURNS.items() if k not in ev or abs(ev[k]['dur'] - length(s)) > 1e-6]
    check(not bad, 'each of the viewer\'s turns is as long as the line sung before it (4.8 s)')
    return script


def the_counts():
    want = [0, 7, 0, 2, 0, -2]
    check(all(gaps(midis(LINE_1, s)) == want for s in range(45, 84)), 'the first line\'s gaps are 0, +7, 0, +2, 0, -2 from every start')
    c, fs = midis(LINE_1, C4), midis(LINE_1, FS4)
    check(not {m % 12 for m in c} & {m % 12 for m in fs}, 'the F sharp line shares no note with the C line')
    check(all(m % 12 in (1, 3, 6, 8, 10) for m in fs), 'every note of the F sharp line is a black key')
    check(SWAPPED == [60, 60, 62, 62, 69, 69, 67], 'the swapped line is C4 C4 D4 D4 A4 A4 G4')
    same = [i + 1 for i, (a, b) in enumerate(zip(c, SWAPPED)) if a == b]
    check(same == [1, 2, 5, 6, 7], 'it keeps five of the seven notes: the 1st, 2nd, 5th, 6th and 7th')
    sign = lambda x: (x > 0) - (x < 0)
    check([sign(x) for x in gaps(SWAPPED)] == [sign(x) for x in want], 'it keeps every up and down')
    changed = [(a, b) for a, b in zip(want, gaps(SWAPPED)) if a != b]
    check(changed == [(7, 2), (2, 7)], 'two of its gaps changed: the first rise is 2 and the second 7')
    g = gaps(midis(LINE_1, C4) + midis(LINE_2, C4))
    kinds = [('same' if x == 0 else 'step' if abs(x) <= 2 else 'leap') for x in g]
    check(g == [0, 7, 0, 2, 0, -2, -2, 0, -1, 0, -2, 0, -2], 'the two lines\' thirteen gaps are 0, +7, 0, +2, 0, -2, -2, 0, -1, 0, -2, 0, -2')
    check((kinds.count('leap'), kinds.count('step'), kinds.count('same')) == (1, 6, 6), 'two lines hold one leap, six steps and six repeats')
    letters = lambda a, b: (LETTERS.index(b) - LETTERS.index(a)) % 7 + 1
    check(letters('C', 'G') == 5 and letters('C', 'F') == 4, 'C up to G counts five letters and C up to F four')
    check(AULD[1][0] - AULD[0][0] == 5 and NAMES[5 - 1] == 'perfect fourth' and NAMES[7 - 1] == 'perfect fifth', '"Should auld" rises 5 semitones, a perfect fourth; "twin-kle, twin-kle" 7, a perfect fifth')
    check(abs(hz(69) / hz(57) - 2) < 1e-12 and 69 - 57 == 12, 'A3 to A4 is twelve semitones and twice the frequency')
    ff = SOUNDS['fourth-fifth']
    check([m for _, m, _, _ in ff] == [60, 65, 60, 67] and (67 - 60) - (65 - 60) == 2 and abs(ff[2][2] - (PAIR[0] + PAIR[1] + PAIR[2] + 0.6)) < 1e-9,
          '`fourth-fifth` is C4 F4, 0.6 s of quiet, C4 G4: the fifth a tone wider than the fourth')
    check(E4 - C4 == 4 and A3 - E4 == -7, 'chapter 3 slides up four semitones to E4, then down seven to A3')
    first = lambda start: ' '.join(spell(start, d)[0] for d, _, _ in LINE_1)
    want_names = {C4: 'C C G G A A G', FS4: 'F♯ F♯ C♯ C♯ D♯ D♯ C♯', E4: 'E E B B C♯ C♯ B', A3: 'A A E E F♯ F♯ E',
                  50: 'D D A A B B A', 53: 'F F C C D D C'}
    check(all(first(s) == w for s, w in want_names.items()), 'each start is spelled one letter per degree: ' + '; '.join(want_names.values()))
    check([spell(62, d)[0] for d in (0, 1, 2)] == ['D', 'E', 'F♯'], 'in D major do is D, re is E and mi is F sharp')
    for voice, do in SING_DO.items():
        for do2 in (do, do + SECOND_UP):
            lo, hi = do2, do2 + 9
            inside = [k for k, (a, b) in PRESETS.items() if a <= lo and hi <= b]
            want_in = {'bass', 'baritone', 'tenor'} if voice == 'lower' else {'alto', 'mezzo-soprano', 'soprano'}
            check(want_in <= set(inside), f'the line from {name(do2, 0)} ({name(do2, 0)} to {name(do2, 5)}) lies inside the {", ".join(sorted(want_in))} presets')


def tables():
    used = sorted({m for notes in SOUNDS.values() for _, m, _, _ in notes})
    print('\n| Note | MIDI | Hz |\n| --- | --- | --- |')
    flat = {1: 'D♭', 3: 'E♭', 6: 'F♯', 8: 'A♭', 10: 'B♭'}
    sharp = {1: 'C♯', 3: 'D♯', 6: 'F♯', 8: 'G♯', 10: 'A♯'}
    nat = {0: 'C', 2: 'D', 4: 'E', 5: 'F', 7: 'G', 9: 'A', 11: 'B'}
    def plain(m):
        pc = m % 12
        return (nat.get(pc) or sharp[pc]) + str(m // 12 - 1)
    for m in used:
        print(f'| {plain(m)} | {m} | {hz(m):.2f} |')
    print('\n| Sound | Notes (voice: note, onset, length) | Length |\n| --- | --- | --- |')
    for k, notes in SOUNDS.items():
        row = ', '.join(f'{v}: {plain(m)} {at:g} + {dur:g}' for v, m, at, dur in notes)
        print(f'| `{k}` | {row} | {length(k):g} s |')


def main():
    against_the_page()
    the_script()
    the_counts()
    if '--md' in sys.argv:
        tables()
    print(f'facts-check: {len(FAILED)} failed' if FAILED else 'facts-check: all checks passed')
    sys.exit(1 if FAILED else 0)


if __name__ == '__main__':
    main()
