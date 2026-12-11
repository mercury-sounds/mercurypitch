#!/usr/bin/env python3
"""The storyboard's geometry, checked: every still the board describes, as boxes and strokes.

  python3 -I tools/board-geom.py            every check; exit 1 if anything fails
  python3 -I tools/board-geom.py --tight    also list every clearance from 12 to 16 px
  python3 -I tools/board-geom.py --fill     the frame-fill table only (markdown)
  python3 -I tools/board-geom.py --dump 7g  one still's boxes, in screen px (a name's start)

It holds STORYBOARD.md's and HANDOFFS.md's numbers as data and checks, for each still:
type against the floor (12 px), the frame's margins (x 120 to 1800), the hosts' keep-outs and
arcs, every stroke and every other type (12 px); a capsule's or a panel's own inner margin
(12 px); type while it travels; echo rings against type; and the frame-fill table. Every counted
pulse has a still of its own at its peak (the label 1.2 about its left baseline, a bead 1.2
about its centre, a pill, a chip or a mark 1.08 about its centre). The chart's faint rows are
ground, not strokes, and are not in it. Type boxes are measured from the film's font files
(tools/board_lib.py). A number changed in HANDOFFS.md is changed here first, and this script is
run again.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # python3 -I leaves the script's folder off the path
sys.dont_write_bytecode = True                                     # leave no __pycache__ in tools/
from board_lib import *

M, FLIGHTS, RINGS, FILL, NOTES = [], [], [], [], []
add = lambda name, items, hosts=None: (M.append(Moment(name, items, hosts)), M[-1])[1]
def flat(*groups):
    out = []
    for g in groups:
        out += flat(*g) if isinstance(g, (list, tuple)) else [g]
    return out
xf = lambda f, items: [i.xf(f) for i in flat(items)]
ease = {'sine': lambda u: 0.5 * (1 - math.cos(math.pi * u)), 'p2': lambda u: 2 * u * u if u < 0.5 else 1 - 2 * (1 - u) ** 2}
cap = lambda size, fam='outfit', wt=None: metrics(fam, size, wt)[0]
mid = lambda base, size, fam='outfit': base - cap(size, fam) / 2            # a line's middle: half a capital over its baseline
MINUS = '−'                                                                 # U+2212, as the film writes a fall


def ring_after(t, gap=16, r=24, name='ring timer'):
    """A ring timer stands after its line: 16 px from the line's measured end to its circle (r 24 from the kit pass,
    LEAD-ANSWERS 131 and 136; it was 18), on the line's
    middle; its 3 px stroke is measured to its outer edge (LEAD-ANSWERS 79)."""
    return C(end_of(t) + gap + r, mid(t.base, t.size, t.fam), r, name, w=3)


def pulse(m, title, k, names, how='label'):
    """A still at a counted pulse's peak: the named items scaled k. how: 'label' (about its left baseline),
    'bead' (about its centre), 'capsule' or 'mark' (about the object's own centre)."""
    items = []
    centres = {i.own: i.centre() for i in m.items if isinstance(i, R) and i.own in names} if how == 'capsule' else {}
    hit = set()
    for i in m.items:
        if how == 'capsule' and i.own in centres:
            items.append(i.about(centres[i.own], k)); hit.add(i.own)
        elif i.name in names and how == 'label' and i.kind == 'type':
            items.append(i.pulsed(k)); hit.add(i.name)
        elif i.name in names and how == 'bead' and isinstance(i, C):
            items.append(i.pulsed(k)); hit.add(i.name)
        elif i.name in names and how == 'mark':
            items.append(i.about(i.centre(), k)); hit.add(i.name)
        else:
            items.append(i)
    missing = set(names) - hit
    assert not missing, f'{title}: nothing to pulse named {sorted(missing)}'
    return add('pulse ' + title, items, m.hosts)


class Mark(T):
    """A contour mark: a drawn glyph (a level dash, an arrow up, an arrow down) and its word, one object
    centred on a gap. The glyph is 0.62 em wide, 0.22 em before the word, from 0.06 em under the baseline to 0.56 em over it."""

    def __init__(self, word, cx, base, size=36, name=None):
        T.__init__(self, word, cx, base, size, 'outfit', 'c', False, name or 'mark ' + word)
        self.cx = cx

    def box(self):
        w, l, r, top, bot = measure(self.text, 'outfit', self.size)
        total = 0.84 * self.size + w
        x0 = self.cx - total / 2
        return (x0, self.base - max(top, 0.56 * self.size), x0 + total, self.base + max(bot, 0.06 * self.size))

    def xf(self, f):
        x, b = f(self.cx, self.base)
        return Mark(self.text, x, b, self.size * f.s, self.name)

    def centre(self):
        b = self.box()
        return ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)

    def about(self, c, k):
        return Mark(self.text, c[0] + k * (self.cx - c[0]), c[1] + k * (self.base - c[1]), self.size * k, self.name)


def marks_at(pl, base, size=36):
    return [Mark(w, pl(X(i) + 80, 0)[0], base, size, f'mark {i + 1} "{w}"') for i, w in enumerate(('same', 'up', 'same', 'up', 'same', 'down'))]


# ------------------------------------------------------------------ S1, the cold open
A = place(1, 0, 0)
FL = frame(1.2, -184, -104)
kick = lambda text: T(text, 120, 110, 30, 'mono', name='kicker')
copy_beads = beads(A, LINES['Fs'], 20, 'copy bead', w=3)                       # dashed, L.GUESS's 3 px
qmark = T('?', 1430, 375, 64, name='the copy\'s "?"')
arrows = [G((X(i), Y(k) - 24), (X(i), Y(k) - 154), 1.5, f'arrow {i + 1}', own=f'arrow {i + 1}') for i, k in enumerate(LINES['C'])]
plus6 = T('+6 semitones', 1424, 455, 36)
guess_t = T('a different tune?', 352, 345, 36, own='guess')
guess = [guess_t, G((352, 356), (end_of(guess_t), 356), 3, 'her underline', own='guess')]
slotA = T('no note the same', 352, 345, 36)
slotB = T('every gap the same', 352, 395, 36)
# the seven "not equal" signs: Inter 600 (Outfit has no such glyph), each on a plate on its arrow's middle
neq = [T('≠', X(i), Y(k) - 89 + measure('≠', 'inter', 30, 600)[3] / 2, 30, 'inter', 'c', plate=True, name=f'≠ {i + 1}', own=f'arrow {i + 1}', wt=600) for i, k in enumerate(LINES['C'])]
pill1 = capsule('Some of the notes', 680, 646, 32, h=56)
pill2 = capsule('The gaps between the notes', 680, 716, 32, h=56)
pills = flat(pill1, pill2, C(pill1[0].r[2] + 16 + 24, 646, 24, 'ring timer', w=3))
pills2 = flat(pill1, pill2)                 # after the lift: the spent ring fades 22.72 to 22.92 (LEAD-ANSWERS 106)
# L.pill's check, its ink (27 x 22 with its 4 px round stroke) `gap` px left of the outline's outer edge (2 px outside
# the box): 12 (LEAD-ANSWERS 93), or 8.5 to stand centred between two pills 48 px apart
check_of = lambda x0, cy, name, gap=12: R(x0 - 2 - gap - 27, cy - 11, x0 - 2 - gap, cy + 11, name)
pill_check = check_of(680, 716, 'pill 2\'s check')
hook = [T('Why can you start "Twinkle, Twinkle" on any note', 960, 130, 60, 'serif', 'c', name='hook line 1', own='text:hook'),      # Lesson 5's own two lines, one text
        T('and it is still the same tune?', 960, 200, 60, 'serif', 'c', name='hook line 2', own='text:hook')]

# frame 0 at F-tease, on Lesson 5's last tease frame's pixels (LEAD-ANSWERS 141); the camera settles to F0 over 0.60 to 3.60
FTEASE = frame(0.98622, 25.56, 1.14)
add('1a frame 0 (F-tease)', flat(kick('FIND YOUR PITCH · LESSON 06'), xf(FTEASE, flat(beads(A, LINES['C']), copy_beads, qmark))), 'corners')
m1c = add('1c 11.5, her guess (F0)', flat(line(A, 'C'), copy_beads, qmark, arrows, plus6, guess), 'corners')
pulse(m1c, '1c 11.30, the copy\'s "?" (F0)', 1.2, ['the copy\'s "?"'])
# the kicker "WHAT WILL STILL MATCH?" (LEAD-ANSWERS 118), frame-fixed, from "What" (14.75) to the lift (22.92): 1d's
# stills after 14.75 and 1e
m1e = add('1e predict (F-lift)', flat(xf(FL, flat(line(A, 'C'), copy_beads, qmark, arrows, plus6, guess)), pills, kick('WHAT WILL STILL MATCH?')), 'corners')
pulse(m1e, '1d 17.66, pill 1 as it lands (F-lift)', 1.08, ['Some of the notes'], 'capsule')
pulse(m1e, '1d 18.95, pill 2 as it lands (F-lift)', 1.08, ['The gaps between the notes'], 'capsule')
pulse(m1e, '1d 18.08, the seven beads (F-lift)', 1.2, [f'line C {i}' for i in range(1, 8)], 'bead')
moved, ghost = line(A, 'Fs', name='moved line'), line(A, 'C', name='ghost', w=2)
m1g = add('1g line-fs (F-lift)', flat(xf(FL, flat(moved, ghost, arrows, qmark, plus6)), pills2), 'corners')
# "+6 semitones" leaves 28.25 to 28.55, before the first "≠" (28.59): none ever stands beside it (LEAD-ANSWERS 105)
add('1h 29.8, not one note (F-lift)', flat(xf(FL, flat(moved, ghost, arrows, neq, qmark, slotA)), pills2), 'corners')
m1i = add('1i 31.0, hook line 1 with the "?" (F-lift)', flat(xf(FL, flat(moved, ghost, arrows, neq, qmark, slotA)), pills2, hook[0]), 'corners')
pulse(m1i, '1i 30.79, the copy\'s "?" as the hook lands (F-lift)', 1.2, ['the copy\'s "?"'])
m1i2 = add('1i 34.0, the hook\'s first line alone (F-lift)', flat(xf(FL, flat(moved, ghost, arrows, neq, slotA)), pills2, hook[0]), 'corners')
pulse(m1i2, '1i 33.51 and 33.79, the two first beads (F-lift)', 1.2, ['ghost 1', 'moved line 1'], 'bead')
m1j = add('1j 38.9, the answer complete (F-lift)', flat(xf(FL, flat(moved, ghost, arrows, neq, slotA, slotB)), pills2, pill_check, hook), 'corners')
for i, k in enumerate(LINES['C']):          # echo rings: each onset of line-c at F0, of line-fs at F-lift; the two first beads in 1i
    RINGS.append((f'1a line-c bead {i + 1}', M[0], A(X(i), Y(k)), 40, 2))
    RINGS.append((f'1g line-fs bead {i + 1}', m1g, FL(X(i), Y(k) - 180), 45.6 if i == 6 else 48, 2.4))   # bead 7's grows 1.9x (LEAD-ANSWERS 98)
RINGS += [('1i ghost bead 1', m1j, FL(420, 745), 48, 2.4), ('1i moved bead 1', m1j, FL(420, 565), 48, 2.4)]
FILL.append(('1f, the lift (F-lift)', 'the two lines on their rows', (224, 232, 1616, 808)))

# ------------------------------------------------------------------ S2, the title
add('2 the title', flat(T('LESSON 06', 960, 150, 30, 'mono', 'c'), T('Intervals', 960, 330, 170, 'serif', 'c'), T('the distance between notes', 960, 440, 84, 'serif', 'c'),
    T('Find Your Pitch', 960, 510, 48, align='c'), G((0, 584), (1920, 584), 2, 'staff top line'), C(1060, 640, 22, 'title bead')))

# ------------------------------------------------------------------ S3, the promise
P0 = place(1, 0, -135)
FSTART = (1.5, -300, -215)
# the three labels on one left edge, x 760, under the kicker "BY THE END" (LEAD-ANSWERS 108)
prom = [T('step or leap', 760, 540, 40), T('intervals by tunes you know', 760, 250, 40),
        T('one phrase · two starting notes', 760, 600, 40)]
w3c = flat(line(P0, 'C'), prom, C(420, 520, 20, 'second start'), G((420, 586), (420, 544), 1.5, 'start arrow'))     # the world's; the kicker is the frame's
m3c = add('3c 52.6, the promise whole (F0)', flat(kick('BY THE END'), w3c))
def pull(t, t0=44.60, t1=52.40):
    u = ease['sine'](min(1, max(0, (t - t0) / (t1 - t0))))
    return frame(*[a + (b - a) * u for a, b in zip(FSTART, (1, 0, 0))])
pulse(Moment('3c 51.96', flat(xf(pull(51.96), w3c), kick('BY THE END'))), '3c 51.96, the two starts (the pull at 99 %)', 1.2, ['line C 1', 'second start'], 'bead')
for t, lab in ((44.42, None), (45.71, prom[0]), (47.94, prom[1]), (50.86, prom[2])):
    f = pull(t)
    items = flat(xf(f, flat(line(P0, 'C'), [lab] if lab else [])), kick('BY THE END'))     # the kicker is the frame's, not the pull's
    for it in items:                         # in frame, 40 px or more from every edge
        b = it.box() if it.kind == 'type' else it.bbox()
        if b[0] < 40 or b[2] > 1880 or b[1] < 40:
            FLIGHTS.append(f'3 pull at {t}: {it.name} at x {b[0]:.0f} to {b[2]:.0f}, top {b[1]:.0f}: within 40 px of the frame')
    if lab:
        b = items[-2].box(); NOTES.append(f'  (3: "{lab.text}" lands at {t} on screen x {b[0]:.0f} to {b[2]:.0f}, y {b[1]:.0f} to {b[3]:.0f}, {lab.size * f.s:.0f} px)')

# ------------------------------------------------------------------ S4, the recall
STAIR = [(500 + 120 * n, 535 - 30 * h, nm) for n, (h, nm) in enumerate(zip((0, 2, 4, 5, 7, 9, 11, 12), 'do re mi fa so la ti do'.split()))]
stairs = flat([[R(x - 56, y, x + 56, 611, f'stair {n + 1}', own=f'stair {n + 1}', out=2), T(nm, x, 598, 48, align='c', name=f'name {n + 1} "{nm}"', own=f'stair {n + 1}')]
               for n, (x, y, nm) in enumerate(STAIR)])
home = [R(472, 469, 528, 521, 'home mark'), T('D', 448, 521, 48, align='r')]
q4 = T('In D major, which note is mi?', 920, 690, 44, align='c')
question4 = [q4, ring_after(q4)]
# the letters over the treads: baseline tread - 16 (LEAD-ANSWERS 79: 14 until the rims were measured to their outer edge)
m4b = add('4b q0 (F0)', flat(kick('FROM LESSON 4'), stairs, home, T('?', 740, 399, 48, align='c', name='"?" over stair 3'), question4), 'corners')
m4c = add('4c 65.3, answered (F0)', flat(kick('FROM LESSON 4'), stairs, home, T('E', 620, 459, 48, align='c'), T('F♯', 740, 399, 48, align='c'),
    T('mi = F♯', 920, 690, 64, 'serif', 'c'), T('the names move with home', 920, 752, 48, 'serif', 'c')), 'corners')
pulse(Moment('4c 61.14', [i for i in m4c.items if i.name not in ('E', 'the names move with home')], 'corners'), '4c 61.14, "D" (F0)', 1.2, ['D'])
CHIP4 = dict(size=44, h=66, pad=14)
w4 = [measure(w, 'outfit', 44)[0] + 28 for w in ('interval', 'step', 'leap', 'transpose')]
chips4, x = [], 920 - (sum(w4) + 3 * 24) / 2                                   # a centred row, 24 px apart
for w in ('interval', 'step', 'leap', 'transpose'):
    c = capsule(w, x, 726, name='chip ' + w, **CHIP4); chips4 += c; x = c[0].r[2] + 24
base4d = flat(stairs, home, T('E', 620, 459, 48, align='c'), T('F♯', 740, 399, 48, align='c'), T("FOUR WORDS YOU'LL MEET", 920, 676, 30, 'mono', 'c'))
add('4d 70.0, four words (F0)', flat(base4d, chips4), 'corners')
for n, w in enumerate(('interval', 'step', 'leap', 'transpose')):      # each chip scales 1.06 as it lands (LEAD-ANSWERS 99), the later ones not yet there
    pulse(Moment('4d', flat(base4d, chips4[:2 * n + 2]), 'corners'), f'4d chip "{w}" as it lands (F0)', 1.06, ['chip ' + w], 'capsule')
FILL.append(('4, the recall', 'the staircase with its question', (444, 175, 1396, 759)))

# ------------------------------------------------------------------ S5, chapter 1
P1 = place(1.2, -144, -186)
marks5 = marks_at(P1, 772)
ch1 = flat(line(P1, 'C', 24), marks5,
           G((300, 700), (300, 172), 2, 'the "higher" arrow'), G((300, 172), (304.79, 180.78), 2, 'its head, right arm'),
           G((300, 172), (295.21, 180.78), 2, 'its head, left arm'), T('higher', 319, 186, 30),
           G((344, 330), (344, 366), 2, 'one-row bracket'), T('one row = one semitone', 360, 360, 34))
k1 = kick('01 · THE SHAPE OF A TUNE')
add('5c 82.5, the legends (P1)', flat(k1, line(P1, 'C', 24), ch1[-6:]), 'corners')
pulse(Moment('5c 79.36', flat(k1, line(P1, 'C', 24)), 'corners'), '5c 79.36, the seven beads (P1)', 1.2, [f'line C {i}' for i in range(1, 8)], 'bead')
m5g = add('5g 104.0, the marks and "contour" (P1)', flat(ch1, T('contour', 360, 262, 64, 'serif')), 'corners')
pulse(m5g, '5g 100.48 to 102.16, the six marks (P1)', 1.08, [m.name for m in marks5], 'mark')
# "how far?" (LEAD-ANSWERS 116): 41 px from x 359, its ink's left edge on the labels' above (361 rendered), 24 px or more
# from the measure's 10 px ticks (x 547 to 557 at the row lines between, 474 to 654)
add('5h 109.5, chapter 1 whole (P1)', flat(ch1, T('contour: which way', 360, 262, 64, 'serif'), T('how far?', 359, 580, 41),
    G((552, 684), (552, 456), 2, 'the leap\'s measure'), G((552, 456), (720, 456), 1.5, 'measure hairline'),
    [G((547, y), (557, y), 2, f'measure tick {y}') for y in (474, 510, 546, 582, 618, 654)]), 'corners')
FILL.append(('5e to 5h, the marks and the trace (P1)', 'the chart and its strip', (264, 150, 1656, 780)))

# ------------------------------------------------------------------ S6, chapter 2: two bands at 0.75, the specimen
BA, BB = place(0.75, -25, -205), place(0.75, -25, 149)
SYL1, SYL2 = ['Twin-', 'kle,', 'twin-', 'kle,', 'lit-', 'tle', 'star'], ['How', 'I', 'won-', 'der', 'what', 'you', 'are']
band1, band2 = line(BA, 'C', 20, 'band 1'), line(BB, 'l2', 20, 'band 2')
# the 13th gap's link (LEAD-ANSWERS 77, 93): band 1's last bead toward How's pitch one column on, the line's weight
# (4 units, 3 px at 0.75), ending at the outer edge of a dashed ring r 19 units (14.25 px, 2.25 px stroke) round
# (1130, 241.25); drawn with the second line (123.97): in every still from 6e on
link1 = [G((1010, 196.25), (1115.60, 235.85), 3, 'band 1 link'), C(1130, 241.25, 14.25, 'band 1 link ring', w=2.25)]
syl = flat(strip(BA, SYL1, 414, 30, name='syllable', wt=500), strip(BB, SYL2, 768, 30, name='syllable 2', wt=500))
N1, N2 = ['0', '+7', '0', '+2', '0', MINUS + '2', MINUS + '2'], ['0', MINUS + '1', '0', MINUS + '2', '0', MINUS + '2']
num1 = lambda keep: strip(BA, [n if i in keep else None for i, n in enumerate(N1)], 466, 48, 'gaps', name='number 1.')
num2 = lambda keep: strip(BB, [n if i in keep else None for i, n in enumerate(N2)], 820, 48, 'gaps', name='number 2.')
SPY = lambda j: 606 - 48 * j                                      # the specimen's row centres (48 px rows, y 150 to 630)
def specimen(j1, j2, number=None, label=None, label_at=(1180, 678)):
    lo, hi = max(SPY(j1), SPY(j2)), min(SPY(j1), SPY(j2))
    out = [C(1440, SPY(j1), 24, 'specimen bead 1'), C(1570, SPY(j2), 24, 'specimen bead 2'),
           G((1352, lo), (1352, hi), 2, 'specimen measure'), G((1416, SPY(j1)), (1352, SPY(j1)), 1.5, 'hairline 1'),
           G((1546, SPY(j2)), (1352, SPY(j2)), 1.5, 'hairline 2')]
    if number:
        out.append(T(number, 1330, (lo + hi) / 2 + 22, 64, align='r', name='specimen number'))
    if label:
        out.append(T(label, label_at[0], label_at[1], 36, name='specimen label'))
    return out
ladder = lambda rows: [T(l, 1222, SPY(j) + cap(48) / 2, 48, align='c', name='ladder ' + l) for l, j in rows]
ci = capsule('interval', 1180, 112, 30, pad=14, name='chip interval')
chip_interval = flat(ci, T('the distance between two notes', ci[0].r[2] + 16, cap_base(112, 30), 30))
# the question large in the specimen's middle (LEAD-ANSWERS 111): two lines of serif italic 72 centred on x 1430,
# baselines 340 and 422, one text (its own leading); its ring timer centred under it at (1430, 479), r 24
jq = [T('How many', 1430, 340, 72, 'serif', 'c', own='text:question'), T('big jumps?', 1430, 422, 72, 'serif', 'c', own='text:question')]
jumps_q = jq + [C(1430, 479, 24, 'ring timer', w=3)]      # r 24 (the kit pass): 6 px lower, its edge as far from the line
chip_step = capsule('step', 426, 542, 30, pad=14, name='chip step')
chip_leap = capsule('leap', 500, 300, 30, pad=14, name='chip leap')          # in the leap's crook, right of its line
same = T('same', 350, 326, 30, align='c')
tally = T('1 leap · 6 steps · 6 repeats', 1180, 678, 36)
k2 = kick('02 · HOW FAR: INTERVALS')
add('6c 121.5, the interval (F0)', flat(k2, band1, specimen(0, 7), chip_interval), 'small')
m6e = add('6e the listen (F0)', flat(band1, link1, band2, syl, jumps_q), 'small')
F2 = frame(1.12, 665 * (1 - 1.12), 429.5 * (1 - 1.12))                   # 1.12 about the bands' centre (LEAD-ANSWERS 115)
m6e2 = add('6e the listen, pushed (F-two)', flat(xf(F2, flat(band1, link1, band2, syl)), jumps_q), 'small')
pulse(m6e2, '6f 137.62, the leap\'s two beads (F-two)', 1.2, ['band 1 2', 'band 1 3'], 'bead')
m6f = add('6f 144.0, the leap measured', flat(band1, link1, band2, syl, specimen(0, 7, '+7', 'C up to G: 7 semitones')), 'small')
# "a tone" and "a semitone" beside their pairs (LEAD-ANSWERS 77): x 1610, centred on the pair's middle
m6g = add('6g 150.0, the tone', flat(band1, link1, band2, syl, num1({1}), specimen(9, 7, MINUS + '2', 'a tone', (1610, 235))), 'small')
m6h = add('6h 155.5, the semitone', flat(band1, link1, band2, syl, num1({0, 1, 2, 3, 4, 5}), specimen(5, 4, MINUS + '1', 'a semitone', (1610, 403))), 'small')
add('6i 157.6, the step and its letters', flat(band1, link1, band2, syl, num1(set(range(7))), num2(set(range(6))), chip_step, specimen(5, 4), ladder([('F', 5), ('E', 4)])), 'small')
add('6i 164.0, chapter 2 whole', flat(band1, link1, band2, syl, num1(set(range(7))), num2(set(range(6))), chip_step, chip_leap, same, tally,
    specimen(0, 7), ladder([('C', 0), ('D', 2), ('E', 4), ('F', 5), ('G', 7)])), 'small')
gapx = lambda i: 0.75 * (X(i) + 80) - 25
# A number's move from the specimen to its gap (LEAD-ANSWERS 77, replacing call 59's two unseen-between moves): seen the
# whole way, its left baseline point dropping straight down from its place (its left end held) to its strip's baseline,
# then sliding left along that baseline into its gap. It shrinks from 64 to 48 px, linearly, over the first 160 px of
# its route (or over its drop, if longer): three straight legs here, the drop, the rest of the shrink along the
# strip, and the slide at 48 px (the kit's corner is rounded 60 px inside these legs).
for nm, m, text, b0, base, gap in (('"+7"', m6f, '+7', 460, 466, 1), ('"-2"', m6g, MINUS + '2', 244, 466, 5), ('"-1"', m6h, MINUS + '1', 412, 820, 1)):
    p0 = (1330 - measure(text, 'outfit', 64)[0], b0)
    c = (p0[0], base)
    q = (gapx(gap) - measure(text, 'outfit', 48)[0] / 2, base)
    drop = abs(base - b0)
    sc = 64 - 16 * min(1, drop / max(160, drop))
    c2 = (c[0] - max(0, 160 - drop), base)
    skip = ('specimen number', 'specimen label')
    legs = (('dropping', p0, c, 64, sc), ('shrinking along its strip', c, c2, sc, 48), ('along its strip', c2, q, 48, 48))
    for part, a, b, s0, s1 in legs:
        if a == b:
            continue
        FLIGHTS += flight(f'6 {nm} {part}', m, text, a, b, s0, s1, out_by=1, in_from=1, skip=skip)
    for part, a, b, s0, s1 in legs:
        if a == b:
            continue
        near = min((rr(T(text, a[0] + u / 50 * (b[0] - a[0]), a[1] + u / 50 * (b[1] - a[1]), s0 + u / 50 * (s1 - s0)).box(), it.box()) if it.kind == 'type'
                    else it.dist(T(text, a[0] + u / 50 * (b[0] - a[0]), a[1] + u / 50 * (b[1] - a[1]), s0 + u / 50 * (s1 - s0)).box()), it.name)
                   for u in range(51) for it in m.items if it.name not in skip)
        NOTES.append(f'  (6: {nm} {part}, seen: nearest {near[1]}, {near[0]:.1f} px)')
FILL.append(('6c to 6i, the count and the three gaps', 'the two bands with the specimen', (230, 140, 1680, 820)))

# ------------------------------------------------------------------ S7, chapter 3: seventeen rows
P7 = place(1, -60, -195)
LET = {'C': 'C C G G A A G', 'E': 'E E B B C♯ C♯ B', 'A': 'A A E E F♯ F♯ E'}
BL7, BN7, BG7 = 713, 767, 814                                      # the three strips' baselines: letters, do-re-mi names, gap numbers
letters = lambda k: strip(P7, LET[k].split(), BL7, 48, name='letter')
names7 = strip(P7, 'do do so so la la so'.split(), BN7, 48, name='name')
nums7 = strip(P7, N1[:6], BG7, 48, 'gaps', name='number')
k3 = kick('03 · SLIDE THE WHOLE TUNE')
whatif = [G((360, 526), (360, 440), 3, 'what-if up', own='whatif'), G((360, 574), (360, 620), 3, 'what-if down', own='whatif'),
          T('?', 394, 500, 48, name='what-if "?"')]
wq = T('Which changes?', 1456, 646, 36)                              # 646: 2 px higher than v2.1 (LEAD-ANSWERS 79)
predict7 = flat(wq, ring_after(wq), capsule('The letters', 1456, mid(BL7, 48), 30), capsule('The numbers', 1456, mid(BG7, 48), 30))
arrows7 = [G((P7(X(i), 0)[0], P7(0, Y(k))[1] - 24), (P7(X(i), 0)[0], P7(0, Y(k + 4))[1] + 26), 1.5, f'arrow {i + 1}') for i, k in enumerate(LINES['C'])]
transpose7 = flat(capsule('transpose', 1456, 250, 30, pad=14, name='chip transpose'), Para(['every note moved', 'by the same interval'], 1456, 318, 30, 40, name='the definition of transposing'))
# the names switch: one switch of two parts sharing an edge, each level with the strip it names
sw_w = max(measure(t, 'outfit', 30)[0] for t in ('Letters', 'Do-re-mi')) + 28
sw_y = (mid(BL7, 48), mid(BN7, 48))
# the names switch: one capsule of two parts, its outline stroked outside (1.5 px) and the shared edge one 1.5 px line
# centred on it, so each word's clearance to the other part is to that line's half (LEAD-ANSWERS 79)
switch7 = flat(R(1456, sw_y[0] - 27, 1456 + sw_w, sw_y[1] + 27, 'the names switch', own='switch', out=1.5),
               G((1456, (sw_y[0] + sw_y[1]) / 2), (1456 + sw_w, (sw_y[0] + sw_y[1]) / 2), 1.5, 'the switch\'s shared edge'),
               [T(t, 1456 + 14, cap_base(y, 30), 30, name='switch ' + t, own='switch') for t, y in zip(('Letters', 'Do-re-mi'), sw_y)])
ghost7 = line(P7, 'C', name='ghost', w=2)
add('7b 171.8, her what-if', flat(k3, line(P7, 'C'), letters('C'), nums7, whatif), 'small')
add('7d q-slide', flat(line(P7, 'C'), letters('C'), nums7, predict7), 'small')
# LEAD-ANSWERS 141 item 3: the camera follows the slides, about the strips' middle, world (860, 746): F-up 0.94 from the
# slide up four's landing (183.98) to the fall (198.64), F-down 1.06 at the fall's landing (200.09), back to F0 over
# line-a (201.01 to 205.01, L.steady(4): 1.0301 at 203.0). The predict (its pills, the question, the check) is the frame's
about7 = lambda s: frame(s, 860 * (1 - s), 746 * (1 - s))
F_UP7, F_DOWN7, F_BACK7 = about7(0.94), about7(1.06), about7(1.0301)
m7e = add('7e 185.0, up four (F-up)', flat(xf(F_UP7, flat(line(P7, 'E'), ghost7, letters('E'), nums7)), predict7), 'small')
pulse(m7e, '7e 185.42, the first letter "E"', 1.2, ['letter 1 "E"'])
add('7g 194.5, the arrows and "+4" (F-up)', flat(xf(F_UP7, flat(line(P7, 'E'), ghost7, arrows7, T('+4', 1356, 297, 48), letters('E'), nums7)), predict7[:1], predict7[2:],
    check_of(1456, mid(BL7, 48), 'the letters pill\'s check')), 'small')
m7i = add('7i 203.0, down seven (back to F0, 1.0301)', flat(xf(F_BACK7, flat(line(P7, 'A'), ghost7, letters('A'), nums7))), 'small')
m7h = add('7h 200.4, down seven landed (F-down)', flat(xf(F_DOWN7, flat(line(P7, 'A'), ghost7, letters('A'), nums7))), 'small')
pulse(m7h, '7h 200.28, the first letter "A" (F-down; LEAD-ANSWERS 145: the letters turn with the gold)', 1.2, ['letter 1 "A"'])
m7j = add('7j 210.5, transposing', flat(line(P7, 'A'), ghost7, letters('A'), nums7, transpose7), 'small')
pulse(m7j, '7j 207.25, the seven beads on A', 1.2, [f'line A {i}' for i in range(1, 8)], 'bead')
add('7l 223.5, the names', flat(line(P7, 'C'), letters('C'), names7, nums7, transpose7, switch7,
    Para(['the names move', 'with home (Lesson 4)'], 1456, 430, 30, 40, name='the names move with home (Lesson 4)')), 'small')
add('7l 218.3, the visit to E', flat(line(P7, 'E'), ghost7, letters('E'), names7, nums7, transpose7, switch7), 'small')
FILL.append(('7e to 7h, the slides', 'the tall chart and its strips', (280, 145, 1440, 815)))

# ------------------------------------------------------------------ S8, chapter 4
P8 = place(1, -60, -105)
BM8, BT8, BS8 = 702, 758, 808                                      # the three strips' baselines: marks, the tune's numbers, the swap's
marks8 = marks_at(P8, BM8)
nums8 = strip(P8, N1[:6], BT8, 48, 'gaps', name='number')
swapn = flat([[T(t, P8(X(i) + 80, 0)[0], BS8, 48, align='c', name='swap number ' + t, own='swap ' + t),
               G((P8(X(i) + 80, 0)[0] - 28, BS8 + 10), (P8(X(i) + 80, 0)[0] + 28, BS8 + 10), 3, 'swap underline ' + t, own='swap ' + t)] for i, t in ((1, '+2'), (3, '+7'))])
sw = [P8(X(i), Y(k)) for i, k in enumerate(LINES['sw'])]
copy8 = flat([C(*sw[i], 30, f'dashed ring {i + 1}', w=3) for i in (0, 1, 4, 5, 6)], [C(*sw[i], 20, f'dashed bead {i + 1}', w=3) for i in (2, 3)],
             [G(sw[i], sw[i + 1], 3, f'dashed seg {i + 1}') for i in range(6)], T('?', 1366, 452, 64, name='the copy\'s "?"'))
lab8 = [T('every up and down the same', 300, 240, 36), T('5 of 7 notes the same', 300, 295, 36), T('2 intervals changed', 300, 360, 44)]
# the predict's pills centred y 255 and the kind line at 319 (3 and 2 px higher than v2.1, LEAD-ANSWERS 79): the kind
# line clears the pills' outer edge over it and the dashed rings' outer edge under it by 12 px or more. The block from
# x 860, 60 px right of v2.1's (LEAD-ANSWERS 126), so "every up and down the same" and the Yes pill are not one row
# LEAD-ANSWERS 141: the camera holds F-gap from b22 while the answer stands, so the block stands 124 px higher and 100 px
# further right (x 960; the question's baseline 84, the pills centred y 131, the kind line 195): at F-gap the dashed rings
# round beads 5 and 6 stand 13 px or more under the kind line. The No pill is 39 px wider than its words (the tick inside
# it, before them: 27 px of ink and 12 px to the words), from the start, so nothing moves when it fills
PY8, PX8 = 131, 960
p8a = capsule('Yes: most notes are the same', PX8, PY8, 32, h=56)
_x8 = p8a[0].r[2] + 55
p8b = capsule('No: it changes', _x8, PY8, 32, h=56, pad=24 + 39, x1=_x8 + measure('No: it changes', 'outfit', 32)[0] + 48 + 39)
tick8 = R(_x8 + 24, PY8 - 11, _x8 + 51, PY8 + 11, 'the tick inside the No pill', own='No: it changes')
predict8 = flat(T('Is it still "Twinkle"?', PX8, PY8 - 47, 36), p8a, p8b, C(p8b[0].r[2] + 16 + 24, PY8, 24, 'ring timer', w=3))
kind8 = T('a fair guess: most notes did match', PX8 + 24, PY8 + 64, 30, wt=500)
k4 = kick('04 · IS IT THE UPS AND DOWNS?')
base8 = flat(line(P8, 'C'), marks8, nums8)
m8c = add('8c 239.5, the dashed copy', flat(k4, base8, copy8, swapn, lab8[:2]), 'small')
pulse(Moment('8c 233.57', flat(k4, base8, copy8, lab8[:1]), 'small'), '8c 233.57, the six marks', 1.06, [m.name for m in marks8], 'mark')   # as built (S8's MARK_PULSE; LEAD-ANSWERS 122)
add('8e predict2', flat(base8, copy8, swapn, lab8[:2], predict8), 'small')
FSW = frame(1.08, -68.8, -65.6)          # about world (860, 820): the strips' foot holds, the chart opens upward (LEAD-ANSWERS 115: 8 %)
add('8f compare, pushed (F-swap)', flat(xf(FSW, flat(base8, copy8, swapn, lab8[:2])), predict8), 'small')
FGAP = frame(1.27, 800 * (1 - 1.27), 790 * (1 - 1.27))     # about world (800, 790): 8h's push onto the gap row (LEAD-ANSWERS 124); 1.27, not 1.3, so its type stands inside the 54 px action-safe margin (126)
# 8g (LEAD-ANSWERS 141): on b22 the camera goes on in from F-swap to F-gap (255.46 to 257.26); the answer stands through
# it, the tick inside the filled No pill: half way, and landed
_fmid = frame(*[a + (b - a) * 0.5 for a, b in ((1.08, 1.27), (-68.8, 800 * (1 - 1.27)), (-65.6, 790 * (1 - 1.27)))])
add('8g 256.36, the push half way (F-swap to F-gap)', flat(xf(_fmid, flat(base8, copy8, swapn, lab8[:2])), predict8, kind8, tick8), 'small')
m8g = add('8g 263.9, the reveal (F-gap)', flat(xf(FGAP, flat(base8, copy8, swapn, lab8)), predict8, kind8, tick8), 'small')
m8h = add('8h 266.0, the swapped version alone (F-gap, held from 8g)', xf(FGAP, flat(base8, copy8, swapn, lab8)), 'small')
pulse(m8h, '8h 265.63 and 266.63, the swap\'s two numbers', 1.08, ['swap number +2', 'swap number +7'])
m8hp = add('8h 268.6, pushed onto the gap row (F-gap)', xf(FGAP, flat(base8, copy8, swapn, lab8)), 'small')
for it in m8hp.items:                                              # LEAD-ANSWERS 126: inside the 54 px action-safe margin, top and sides
    if it.kind == 'type' and (it.box()[1] < 54 or it.box()[0] < 54 or it.box()[2] > 1866):
        FLIGHTS.append(f'8h at F-gap: {it.name} at x {it.box()[0]:.0f} to {it.box()[2]:.0f}, top {it.box()[1]:.1f}: outside the 54 px action-safe margin')
pulse(m8hp, '8h at F-gap, the swap\'s two numbers', 1.08, ['swap number +2', 'swap number +7'])
# 8c: the two copies of the tune's +7 and +2 cross in the lane under its strip (LEAD-ANSWERS 124): down 50 px from
# baseline 758 to the swap's 808, then across, each to the other's gap. They cross each other by design and leave
# from on top of their own numbers, so only the floor and the hosts are checked along the route. LEAD-ANSWERS 126:
# the "+2" crosses 20 px under the "+7" (baseline 828: its ink 12 px over the floor) and rises 20 px as it lands
for x0, x1, t, dy in ((600, 920, '+7', 0), (920, 600, '+2', 20)):
    for k in range(41):
        u = k / 40
        x, b = (x0, 758 + (100 + 2 * dy) * u) if u <= 0.5 else (x0 + (x1 - x0) * (u - 0.5) * 2, 808 + dy)
        bx = T(t, x, b, 48, align='c').box()
        if bx[3] > FLOOR - 12:
            FLIGHTS.append(f'8c the copy of {t} at {u:.2f}: {FLOOR - bx[3]:.1f} px over the floor')
        for keep, arcs in host_boxes('small'):
            if rr(bx, keep) < 12:
                FLIGHTS.append(f'8c the copy of {t} at {u:.2f}: in a host\'s keep-out')
add('8i 270.5, the replay, large', flat(line(P8, 'Fs', name='moved line'), line(P8, 'C', name='ghost', w=2)), 'small')
# the mix-up card: five rows, 26 px between one row's block and the next
# LEAD-ANSWERS 124: the rows at equal gaps, the miniatures at 0.33, the keys a piano beside row 4; LEAD-ANSWERS 126:
# rows 4 and 5 and the keys 14 px higher, so every gap is 43 px once row 3's underline has gone
card8 = flat(R(1180, 138.5, 1562.8, 296.9, 'miniature 1'), T('Change every note, keep the intervals:', 300, 226, 36), T('still "Twinkle"', 300, 285, 48, 'serif'),
             R(1180, 322.95, 1562.8, 421.95, 'miniature 2'), T('Keep five notes, swap two intervals:', 300, 356, 36), T('not "Twinkle"', 300, 415, 48, 'serif'),
             T('not a list of notes', 300, 489, 40, name='her line'),
             T('COMMON MIX-UP', 300, 555, 30, 'mono'), T('a tune is a list of notes', 300, 598, 36, own='belief'),
             T('on a piano: a row of keys to press', 300, 651, 32), R(1180, 588, 1500, 658, 'the keys'),
             T('THE BETTER IDEA', 300, 723, 30, 'mono'), T('a tune is a pattern of intervals', 300, 790, 72, 'serif'))
her = [i for i in card8 if i.name == 'her line'][0]
bel = [i for i in card8 if i.own == 'belief'][0]
card8 += [R(end_of(her) + 16, 467, end_of(her) + 40, 489, 'her check'), G((300, 610), (end_of(bel), 610), 3, 'belief underline', own='belief')]
add('8k 292.0, the mix-up card', card8, 'small')
FILL.append(('8c to 8h, the swap', 'the chart and its three strips', (280, 175, 1440, 820)))
FILL.append(('8i to 8k, the mix-up card', 'five rows and two miniatures', (300, 150, 1640, 819)))

# ------------------------------------------------------------------ S9, chapter 5
PA, PB, PC = place(1.15, -133, -179), place(1.15, -133, -379), place(1, 40, -350)    # P5a 120 px lower (LEAD-ANSWERS 124)
PM = place(1.725, -353.49, -820.125)                               # 9m: 1.5 times P5b about the two pairs (LEAD-ANSWERS 124)
RULER, COLA, COLB, CNT = 308, 271, 182, 46                         # the ruler; the ladder's two columns (C E G 3 px left of v2.1's, LEAD-ANSWERS 90); a count stands 46 px left of its letter
def ruler(pl, top_k, letters, label, stem=False):
    yC, yT = pl(0, Y(0))[1], pl(0, Y(top_k))[1]
    w = pl.s / 1.15                                                # the ruler's strokes scale with the chart (P5m: 1.5 times)
    lo = pl(X(0 if top_k == 5 else 1), 0)[0] - 20 * pl.s           # the leap's lower note: the first bead (the fourth) or the second (the fifth)
    hi = pl(X(1 if top_k == 5 else 2), 0)[0] - 20 * pl.s           # the upper note's left edge
    out = [G((RULER, yC), (RULER, yT), 2 * w, 'ruler'), G((RULER, yC), (lo, yC), 1.5 * w, 'ruler hairline, low'),
           G((RULER, yT), (hi, yT), 1.5 * w, 'ruler hairline, high')]
    for k in range(top_k):                                         # its ticks: 10 px at each row line between (each row's top edge)
        yk = pl(0, Y(k) - 15)[1]
        out.append(G((RULER - 5 * w, yk), (RULER + 5 * w, yk), 2 * w, f'ruler tick {k + 1}'))
    for n, (l, k) in enumerate(letters):                           # two columns, so letters one row apart never crowd
        y = pl(0, Y(k))[1] + cap(48) / 2
        xl = COLA if n % 2 == 0 else COLB
        out += [T(l, xl, y, 48, align='c', name='ladder ' + l), T(str(n + 1), xl - CNT, y, 48, align='c', name=f'count {n + 1}')]
    if label:
        out.append(T(label, RULER - 26, yT - 33, 48, align='r', name=f'"{label}" on the ruler'))
    if stem:                                                       # the short stem from the ruler's foot to the board's top edge
        out.append(G((RULER, yC), (RULER, 535), 1.5, 'ruler stem'))
    return out
FIFTH, FOURTH = (('C', 0), ('D', 2), ('E', 4), ('F', 5), ('G', 7)), (('C', 0), ('D', 2), ('E', 4), ('F', 5))
k5 = kick('05 · NAMES FOR THE DISTANCES')
lab9 = [T('5 letters: a fifth', 980, 530, 40), T('7 semitones: perfect', 980, 590, 40)]
add('9c 305.0, the letters counted (P5a)', flat(k5, line(PA, 'C', 20), ruler(PA, 7, FIFTH, None)), 'small')
m9d = add('9d 311.0, the fifth named (P5a)', flat(line(PA, 'C', 20), ruler(PA, 7, FIFTH, 'P5 · 7'), lab9), 'small')
pulse(m9d, '9e 314.45, the leap\'s two beads (P5a)', 1.2, ['line C 2', 'line C 3'], 'bead')
# LEAD-ANSWERS 141: the push into the C-to-G bracket lands as b28 ends: F-bracket, 1.3 about world (122, 640), the
# ladder's outermost count held at x 122 (the margin, x 120)
FBR = frame(1.3, 122 * (1 - 1.3), 640 * (1 - 1.3))
add('9d 311.4, the fifth named, pushed (F-bracket)', xf(FBR, flat(line(PA, 'C', 20), ruler(PA, 7, FIFTH, 'P5 · 7'), lab9)), 'small')
up = place(1, 0, -200)                                             # the rise, P5a to P5b
ROWS9 = (631, 695, 759)
def board(rows, wait=None):
    out = [R(270, 535, 1650, 787, 'the board', own='board', out=2), T('hear a leap: which tune starts that way?', 300, 571, 30, name='board heading', own='board', wt=500)]
    for i, (r, b) in enumerate(zip(rows, ROWS9)):
        out.append(R(296, b - 40, 384, b + 12.8, f'row figure {i + 1}'))     # drawn 1.1 times about its top edge (LEAD-ANSWERS 124)
        out += [T(t, x, b, 48, name=f'row {i + 1} {t}', own='board') for t, x in zip(r, (410, 800, 980)) if t]
    if wait:                                                       # the waiting row: a "?", then her guess over its dashed underline
        b = ROWS9[len(rows)]
        w = T(wait, 410, b, 48, name='row 2 ' + wait, own='board')
        out += [R(296, b - 40, 384, b + 12.8, 'row figure, waiting'), w]
        if len(wait) > 1:
            out.append(G((410, b + 12), (end_of(w), b + 12), 3, 'her underline', own='board'))
    return out
R1, R2, R3 = ('Perfect fifth', 'P5 · 7', '"twin-kle, twin-kle"'), ('Perfect fourth', 'P4 · 5', '"Should auld"'), ('Octave', 'P8 · 12', 'Lesson 1\'s two As')
add('9g 321.0, the board opens (P5b)', flat(line(PB, 'C', 20), ruler(PB, 7, FIFTH, 'P5 · 7', stem=True), xf(up, lab9), board([R1])), 'small')
auld = lambda pl, n=8: flat([C(*pl(X(c), Y(k)), 20 * pl.s, f'second tune bead {i + 1}') for i, (c, k) in enumerate(AULD[:n])],
                             [G(pl(X(AULD[i][0]), Y(AULD[i][1])), pl(X(AULD[i + 1][0]), Y(AULD[i + 1][1])), 4 * pl.s, f'second tune seg {i + 1}') for i in range(n - 1)])
aq = T('wider or narrower than a fifth?', 900, 420, 40)
add('9j q-auld (P5b)', flat(auld(PB), aq, ring_after(aq), board([R1], '?')), 'small')
add('9k 334.5, her guess on the board (P5b)', flat(auld(PB), aq, board([R1], 'narrower?')), 'small')
add('9l 342.0, the fourth named (P5b)', flat(auld(PB), ruler(PB, 5, FOURTH, 'P4 · 5', stem=True), T('"Auld Lang Syne"', 900, 400, 48, 'serif'),
    T('4 letters · 5 semitones', 900, 452, 36), board([R1, R2])), 'small')
# 9m at P5m (LEAD-ANSWERS 124): the two pairs 1.5 times, the labels at their size pinned to their points; the bracket gone
yC, yF, yG = PM(0, Y(0))[1], PM(0, Y(5))[1], PM(0, Y(7))[1]
x5c, x5g, rM = PM(X(2), 0)[0], PM(X(3), 0)[0], 20 * PM.s
pair5 = flat(C(x5c, yC, rM, 'fifth C'), C(x5g, yG, rM, 'fifth G'), G((x5c, yC), (x5g, yG), 4 * PM.s, 'fifth seg'),
             G((x5c, yC - rM), (x5c, yG), 3, 'the fifth\'s measure'), G((x5c, yG), (x5g - rM, yG), 2.25, 'the fifth\'s hairline'),
             T('P5 · 7', x5g + rM + 17, yG + 17, 48, name='"P5 · 7" by the G'))
wider = [G((PM(X(1), 0)[0] + rM, yF), (x5c, yF), 1.5 * 1.5, 'level line'),
         T('the fifth: a tone wider', x5g + rM + 17 + 112.8 + 28, yG + 17, 36)]
add('9m 346.0, side by side (P5m)', flat(auld(PM, 2), ruler(PM, 5, (), 'P4 · 5', stem=True), pair5, wider, board([R1, R2])), 'small')
yA3, yA4 = PC(0, Y(-3))[1], PC(0, Y(9))[1]
oct9 = flat(C(940, yA3, 20, 'A3'), C(1100, yA4, 20, 'A4'),
            G((940, yA3 - 20), (940, yA4), 2, 'the octave\'s measure'), G((940, yA4), (1080, yA4), 1.5, 'octave hairline'),
            T('A3 · Merc', 896, yA3 + cap(36) / 2, 36, align='r'), T('A4 · Tavi', 1144, yA4 + cap(36) / 2, 36))
add('9n 352.0, the octave (P5c)', flat(oct9, board([R1, R2, R3])), 'corners')
FILL.append(('9c to 9e, the letters counted (P5a)', 'the band of rows with its ruler, ladder and labels', (120, 350, 1730, 695)))
FILL.append(('9m, side by side (P5m)', 'the two pairs, their measures and labels', (169, 68, 1741, 500)))
FILL.append(('9f to 9n, the names', 'the band of rows over the board', (120, 150, 1730, 787)))

# ------------------------------------------------------------------ S10 and S11: the guide, the care block, the turn
FT = frame(1.2, -168, -90)
FS = frame(1.5, -650, -170)                                        # F-sing (LEAD-ANSWERS 129.2): the turn's lines, pushed in
GY = lambda j: 500 - 24 * j                                        # the guide's row centres (world; thirteen rows, y 200 to 512)
NAME = 48                                                          # the guide's names and the two voices' lines, world px (58 px at F-turn)
def guide(j0, sweep=None, ghost_j0=None):
    out = []
    for nm, j, col in (('do', 0, 0), ('re', 2, 1), ('mi', 4, 0), ('fa', 5, 1), ('so', 7, 0), ('la', 9, 1)):      # two columns of names
        out.append(T(nm, 986 if col == 0 else 920, GY(j0 + j) + cap(NAME) / 2, NAME, align='r', name='name ' + nm))
    def bars(jj, name):
        return [R(1004 + 80 * b, GY(jj + j) - 8, 1004 + 80 * b + (152 if b == 6 else 72), GY(jj + j) + 8, f'{name} bar {b + 1}') for b, j in enumerate((0, 0, 7, 7, 9, 9, 7))]
    out += bars(j0, 'path')
    if ghost_j0 is not None:
        out += bars(ghost_j0, 'ghost path')
    if sweep is not None:
        x = 1000 + 133.33 * sweep
        n = min(7, int(sweep / 0.6) + 1)
        out += [G((x, 200), (x, 512), 3, 'sweep'), T(str(n), min(x, 1620), 186, 40, align='c', name='counter')]     # the counter stops 20 px short of the guide's end
    return out
RB = (559, 607)                                                    # the two voices' lines' baselines (world)
XS = end_of(T('do = D3 · Merc', 1030, RB[0], NAME)) + 16          # "an octave up" and "+3 semitones": 16 px after the longer line, fixed when the lines change
def readout(a, b, plus=False):
    m_, t_ = T(f'do = {a} · Merc', 1030, RB[0], NAME, name='readout Merc'), T(f'do = {b} · Tavi', 1030, RB[1], NAME, name='readout Tavi')
    xs = XS
    out = [C(1008, mid(RB[0], NAME), 6, 'blue dot'), m_, C(1008, mid(RB[1], NAME), 6, 'orange dot'), t_, T('an octave up', xs, RB[1], 30)]
    if plus:
        out.append(T('+3 semitones', xs, RB[0], 30))
    return out
nothing = T('Nothing listens', 1000, 645, 30)
yourturn = T('Your turn.', 260, 200, 96, 'serif')                 # 96 px (LEAD-ANSWERS 129.2): F-sing's top name clears it
DOC6 = ['If hoarseness or discomfort lasts more', 'than a couple of weeks, see a doctor', '(a GP or an ear, nose and throat', 'specialist). If it\'s very painful, or',
        'breathing or swallowing is hard, get', 'help straight away.']
DOC7 = ['If hoarseness or discomfort lasts', 'more than a couple of weeks,', 'see a doctor (a GP or an ear,', 'nose and throat specialist).',
        'If it\'s very painful, or breathing', 'or swallowing is hard,', 'get help straight away.']      # each underlined phrase whole on one line
care10 = flat(yourturn, R(260, 236, 296, 272, 'care icon'), Para(['Sore, hoarse or unwell today?', 'Just listen along.'], 310, 264, 36, 42, name='the comfort line', wt=700),
              Para(['hurts or uncomfortable ·', 'unusually hoarse or tired ·', 'usual notes suddenly gone · ill ·', 'talking or singing feels like hard work'], 260, 348, 30, 34, name='the conditions', wt=500),
              T('on the words · on do-re-mi · on "ooh"', 260, 491, 30), T('at about speaking volume', 260, 526, 30),
              Para(['Stop immediately if anything', 'feels uncomfortable.'], 260, 572, 36, 42, name='the stop line', wt=700),
              Para(DOC6, 260, 649, 30, 34, 'inter', name='the doctor lines, small'))
add('10f 378.0, the care block whole (F0)', flat(care10, guide(0), readout('D3', 'D4'), nothing), 'corners')
# 10d: the small doctor lines land in the block's next empty place, under the conditions (491), and step down as the
# ways, the level and the stop line land (to 526, 572 and 649): no hole for a line not yet said (LEAD-ANSWERS 129)
add('10d 366.0, the doctor lines in the next place (F0)', flat(care10[:4], Para(DOC6, 260, 491, 30, 34, 'inter', name='the doctor lines, small'), guide(0), readout('D3', 'D4'), nothing), 'corners')
add('10d 370.0, the doctor lines under the ways (F0)', flat(care10[:5], Para(DOC6, 260, 526, 30, 34, 'inter', name='the doctor lines, small'), guide(0), readout('D3', 'D4'), nothing), 'corners')
add('10e 373.5, the doctor lines under the level (F0)', flat(care10[:6], Para(DOC6, 260, 572, 30, 34, 'inter', name='the doctor lines, small'), guide(0), readout('D3', 'D4'), nothing), 'corners')
status = [T('Listen', 260, 270, 32), T('Get ready', 260, 313, 32), T('Sing with the line', 260, 356, 32)]
marker = C(238, 270 - 11, 6, 'status marker')                     # on the current line (LEAD-ANSWERS 129.8)
resting = T('Resting? Just listen', 260, 399, 32)
# the closed block's narrow strip (x 260 to 636, LEAD-ANSWERS 129.2): its second-version places, and 43 px higher in the first
# version, where "Resting? Just listen" has not yet taken its room (no hole: 129, small ones)
NSTOP = ['Stop immediately', 'if anything feels', 'uncomfortable.']
NDOC = ['If hoarseness or discomfort', 'lasts more than a couple of', 'weeks, see a doctor (a GP or', 'an ear, nose and throat',
        'specialist). If it\'s very painful,', 'or breathing or swallowing is', 'hard, get help straight away.']
stop11 = Para(NSTOP, 260, 462, 36, 42, name='the stop line', wt=700)
doc_small = Para(NDOC, 260, 604, 30, 34, 'inter', name='the doctor lines, small')
stop11a = Para(NSTOP, 260, 419, 36, 42, name='the stop line', wt=700)
doc_small_a = Para(NDOC, 260, 561, 30, 34, 'inter', name='the doctor lines, small')
# the full-size doctor lines at 516 to 816 (LEAD-ANSWERS 128 and 129.7), "either way" 32 px over them by 24 px; the
# capsules at about the chip's inner margin, 13.5 px, their lines 14 px after them (129.6)
doc_full = Para(DOC7, 260, 516, 40, 50, 'inter', name='the doctor lines, full size')
CP = 13.5
feel = flat(T('How did that feel?', 260, 200, 64, 'serif'), capsule('Easy', 260, 262, 30, pad=CP, out=2), capsule('Workable', 260 + measure('Easy', 'outfit', 30)[0] + 2 * CP + 16, 262, 30, pad=CP, out=2),
            capsule('Effortful', 260, 326, 30, pad=CP, out=2), T('rest before you sing again', 260 + measure('Effortful', 'outfit', 30)[0] + 2 * CP + 14, cap_base(326, 30), 30, wt=500),
            capsule('Uncomfortable', 260, 390, 30, pad=CP, out=2), T('enough singing for today', 260 + measure('Uncomfortable', 'outfit', 30)[0] + 2 * CP + 14, cap_base(390, 30), 30, wt=500),
            G((246, 300), (246, 416), 2, 'either-way bracket'), T('either way: just listen to the next one', 260, 455, 32))
add('10g 383.9, the block closed up (F-turn)', flat(yourturn, status, stop11a, doc_small_a, xf(FT, flat(guide(0), readout('D3', 'D4'), nothing))), 'corners')
add('11a sing-d, the push landed (F-sing)', flat(yourturn, status, marker, stop11a, doc_small_a, xf(FS, flat(guide(0), readout('D3', 'D4'), nothing))), 'corners')
add('11c turn-d, mid-sweep (F-sing)', flat(yourturn, status, marker, stop11a, doc_small_a, xf(FS, flat(guide(0, sweep=2.5), readout('D3', 'D4'), nothing))), 'corners')
add('11c turn-d, the sweep at its start and end (F-sing)', flat(yourturn, stop11a, doc_small_a, xf(FS, flat(guide(0, sweep=0.0), guide(0, sweep=4.8)[-2:], readout('D3', 'D4'), nothing))), 'corners')
# 11e: the reading mark is a soft band under the lines (chrome at 8 %, a fill: ground, not a mark; LEAD-ANSWERS 133)
add('11d to 11f, the doctor lines at full size in the feel block (F-turn)', flat(feel, doc_full, xf(FT, flat(guide(0), readout('D3', 'D4'), nothing))), 'corners')
# LEAD-ANSWERS 141 (item 5): through `rest` the doctor lines stand alone at the frame's centre, at their full size, the
# rest cleared to the room; their ink block (x 260 to 1080, y 487 to 824) moved by (419.9, -115.5); at the settle's
# peak they stand 1.02 about the block's centre (one line's place by 2 % is under a pixel's measure here)
add('11e rest, the doctor lines alone, centred (F-turn)', flat(Para(DOC7, 260 + 419.9, 516 - 115.5, 40, 50, 'inter', name='the doctor lines, alone')), 'corners')
add('11d 400.0, the answers with the stop line (F-turn)', flat(feel[:10], stop11, doc_small, xf(FT, flat(guide(0), readout('D3', 'D4'), nothing))), 'corners')
# 11g: "Your turn." glides down 20 px with the second push to F-sing, off the lifted path's "la" (LEAD-ANSWERS 133)
yourturn_g = T('Your turn.', 260, 220, 96, 'serif')
add('11g turn-f, mid-sweep (F-sing)', flat(yourturn_g, status, marker, resting, stop11, doc_small, xf(FS, flat(guide(3, sweep=2.5), readout('F3', 'F4', plus=True), nothing))), 'corners')
add('11g turn-f, the sweep at its start and end (F-sing)', flat(yourturn_g, status, resting, stop11, doc_small, xf(FS, flat(guide(3, sweep=0.0), guide(3, sweep=4.8)[-2:], readout('F3', 'F4', plus=True), nothing))), 'corners')
# LEAD-ANSWERS 129.6 and 129.7: "enough singing for today" 40 px or more from the guide's names at F-turn; "either way" 24 px
# or more over the full-size doctor lines
_enough = [i for i in feel if getattr(i, 'name', '') == 'enough singing for today'][0]
_d6 = min(rr(_enough.box(), n.xf(FT).box()) for n in guide(0)[:6] + guide(3)[:6])
_d7 = doc_full.box()[1] - [i for i in feel if getattr(i, 'name', '').startswith('either way')][0].box()[3]
NOTES.append(f'  (11d to 11j: "enough singing for today" {_d6:.1f} px from the nearest name at F-turn, 40 or more: '
             + ('ok' if _d6 >= 40 else 'FAIL') + f'; "either way" {_d7:.1f} px over the full-size doctor lines, 24 or more: ' + ('ok)' if _d7 >= 24 else 'FAIL)'))
if _d6 < 40 or _d7 < 24:
    FLIGHTS.append('11d: "enough singing for today" or "either way" too near (LEAD-ANSWERS 129.6, 129.7)')
# LEAD-ANSWERS 133: 11h, asked again with no "either way", the full-size doctor lines glide up 42 px (474 to 774), 12 px or
# more under the answers; 11g, "Your turn." (at 220) 40 px or more from the lifted path's "la" at F-sing, off its baseline
doc_full_up = Para(DOC7, 260, 474, 40, 50, 'inter', name='the doctor lines, full size')
add('11h 436.0, asked again, the doctor lines glided up (F-turn)', flat(feel[:11], doc_full_up, xf(FT, flat(guide(3), readout('F3', 'F4', plus=True)))), 'corners')
_la = guide(3)[5].xf(FS)
_d8 = rr(yourturn_g.box(), _la.box())
_b8 = yourturn_g.base - _la.base
_d9 = doc_full_up.box()[1] - max((i.box() if hasattr(i, 'box') else i.bbox())[3] for i in feel[:11])
NOTES.append(f'  (11g: "Your turn." {_d8:.1f} px from "la" at F-sing, 40 or more, on a baseline {_b8:.1f} px lower: '
             + ('ok' if _d8 >= 40 and _b8 >= 40 else 'FAIL') + f'; 11h: the glided doctor lines {_d9:.1f} px under the answers, 12 or more: ' + ('ok)' if _d9 >= 12 else 'FAIL)'))
if _d8 < 40 or _b8 < 40 or _d9 < 12:
    FLIGHTS.append('11g/11h: "Your turn." against "la", or the glided doctor lines, too near (LEAD-ANSWERS 133)')
# 11j: the two voices' lines stay to the turn's end (442.10), so "an octave up" stands over the label; the label at 647,
# 2 px lower than v2.1 (LEAD-ANSWERS 79)
add('11j 441.0, one tune, two starting notes (F-turn)', flat(feel[:11], doc_full_up, xf(FT, flat(guide(3, ghost_j0=0), readout('F3', 'F4', plus=True), T('one tune · two starting notes', 1000, 647, 30),
    capsule('transpose', 1180, 440, 30, pad=14, name='chip transpose')))), 'corners')
FILL.append(('10b to 10g, the task and the care (F0)', 'the care block beside the guide', (260, 121, 1640, 826)))
FILL.append(('11a to 11g, the turn (F-sing)', 'the guide and its lines, beside the block', (659, 66, 1810, 808)))

# ------------------------------------------------------------------ S12: the recap and the cards
PR = place(1.12, -70.8, -163.6)
def qline(text):
    t = T(text, 960, 116, 56, 'serif', 'c', name='the question')
    return [t, ring_after(t)]
kq = kick('QUICK CHECK')
gx = lambda g: PR(X(g) + 80, 0)[0]
c_, f_ = [PR(X(i), Y(k)) for i, k in enumerate(LINES['C'])], [PR(X(i), Y(k)) for i, k in enumerate(LINES['Fs'])]
gold = [T(n, gx(g), (c_[g][1] + c_[g + 1][1] + f_[g][1] + f_[g + 1][1]) / 4 + cap(48) / 2, 48, align='c', name=f'gold number {g + 1} "{n}"') for g, n in enumerate(N1[:6])]
add('12b 454.5, card 1', flat(kq, qline('What stayed the same?'), line(PR, 'C'), line(PR, 'Fs', name='copy line'), gold, T('the intervals', 960, 772, 64, 'serif', 'c')), 'corners')
c2, f2 = PR(X(2), Y(0)), PR(X(3), Y(5))
# 12c (LEAD-ANSWERS 131, item 3): the pair's two beads as hollow rings (2.5 px chrome, their outer edge on the bead's)
# from "first note" and "second", under the second question, until each fills on its onset
add('12c 459.5, two rings', flat(kq, qline('A step or a leap?'), C(*c2, 22.4 - 1.25, 'ring 1', w=2.5), C(*f2, 22.4 - 1.25, 'ring 2', w=2.5)), 'corners')
# 12d at 3.0x (LEAD-ANSWERS 145, item 3, replacing 141's 1.4x, itself after 131 item 5): the push goes in to the pair, its
# centre rising to (960, 484), so the pair fills 59 % of the frame's height; every stroke of card 2 mapped (a 10 px tick,
# 30 at 3.0x, at each of the four row lines inside the measure: 93's "no ticks" withdrawn); card 2's type at its 1.4x
# sizes (KT), attached to the pushed pair: her guess 19.6 x KT after the F bead's edge, "P4 · 5" and its line 13 x KT left
# of the measure's ticks (at 3.0x the type at ZK would run past the margins)
ZC, ZK, KT, ZT = ((c2[0] + f2[0]) / 2, (c2[1] + f2[1]) / 2), 3.0, 1.4, (960, 484)
zp = lambda p: (ZT[0] + ZK * (p[0] - ZC[0]), ZT[1] + ZK * (p[1] - ZC[1]))
c2z, f2z = zp(c2), zp(f2)
ticks12 = [G((c2z[0] - 5 * ZK, y), (c2z[0] + 5 * ZK, y), 2 * ZK, f'measure tick {k}') for k in range(1, 5) for y in [zp(PR(X(2), Y(k) - 15))[1]]]
leap_x = f2z[0] + 22.4 * ZK + (42 - 22.4) * KT
leap_q = T('a leap?', leap_x, f2z[1] + cap(40 * KT) / 2, 40 * KT, own='guess')
mid_y = zp((0, (c2[1] + f2[1]) / 2))[1]
p45_x = c2z[0] - 5 * ZK - 13 * KT
add('12d 469.0, card 2 at 3.0x', flat(kq, qline('A step or a leap?'), ticks12, C(*c2z, 22.4 * ZK, 'C'), C(*f2z, 22.4 * ZK, 'F'), G((c2z[0], c2z[1] - 22.4 * ZK), (c2z[0], f2z[1]), 2 * ZK, 'measure'),
    G((c2z[0], f2z[1]), (f2z[0] - 22.4 * ZK, f2z[1]), 1.5 * ZK, 'hairline'), leap_q,
    G((leap_x, leap_q.base + 12 * KT), (end_of(leap_q), leap_q.base + 12 * KT), 3 * KT, 'her underline', own='guess'),
    R(end_of(leap_q) + 16 * KT, leap_q.base - 22 * KT, end_of(leap_q) + 40 * KT, leap_q.base, 'her check'),
    T('P4 · 5', p45_x, mid_y - 10 * KT, 48 * KT, align='r'), T('like "Should auld"', p45_x, mid_y + 36 * KT, 30 * KT, align='r')), 'corners')
# 12c at 3.0x (LEAD-ANSWERS 145, item 3): from "second" (457.43), as the second ring lands, the chart pushes in to the
# pair (1.4 s, landed 458.83), under the second question, before the guess and the measure (the 12d still above holds
# them): first its two hollow rings, then the two beads
add('12c 459.0, the two rings at 3.0x under question 2', flat(kq, qline('A step or a leap?'), C(*c2z, (22.4 - 1.25) * ZK, 'ring 1', w=2.5 * ZK), C(*f2z, (22.4 - 1.25) * ZK, 'ring 2', w=2.5 * ZK)), 'corners')
add('12c 462.0, the pair at 3.0x under question 2', flat(kq, qline('A step or a leap?'), C(*c2z, 22.4 * ZK, 'C'), C(*f2z, 22.4 * ZK, 'F')), 'corners')
s_ = [PR(X(i), Y(k)) for i, k in enumerate(LINES['sw'])]
# 12e (LEAD-ANSWERS 136, item 1): seven hollow rings (2.5 px chrome, their outer edge on the bead's) land on "Is" where
# the swapped beads will stand; at 1x from 471.31 (before that they ride the chart back from 3.0x, cut at its box's
# sides, x 310 and 1609, so none stands in Merc's keep-out), each until its bead fills (471.80 to 474.80)
add('12e 471.5, seven rings under question 3', flat(kq, qline('Is this "Twinkle"?'), [C(*q, 22.4 - 1.25, f'swapped ring {i + 1}', w=2.5) for i, q in enumerate(s_)]), 'corners')
add('12f 484.9, card 3', flat(kq, qline('Is this "Twinkle"?')[:1], [C(*q, 22.4, f'swapped bead {i + 1}') for i, q in enumerate(s_)], [G(s_[i], s_[i + 1], 3, f'swapped seg {i + 1}') for i in range(6)],
    C(*c_[2], 22.4, 'ghost bead 3'), C(*c_[3], 22.4, 'ghost bead 4'), G(c_[1], c_[2], 2, 'ghost seg 2'), G(c_[2], c_[3], 2, 'ghost seg 3'), G(c_[3], c_[4], 2, 'ghost seg 4'),
    T('+7', gx(1), 748, 48, align='c', name='the tune\'s +7'), T('+2', gx(3), 748, 48, align='c', name='the tune\'s +2'),
    T('+2', gx(1), 800, 48, align='c', name='the swap\'s +2', own='s2'), G((gx(1) - 28, 810), (gx(1) + 28, 810), 3, 'underline', own='s2'),
    T('+7', gx(3), 800, 48, align='c', name='the swap\'s +7', own='s7'), G((gx(3) - 28, 810), (gx(3) + 28, 810), 3, 'underline', own='s7'),
    T('2 intervals changed', 340, 250, 44, plate=True), T('the sizes count too', 340, 316, 56, 'serif', plate=True)), 'corners')   # plated (LEAD-ANSWERS 131)
FILL.append(('12a to 12f, the recap', 'the chart under its question', (310, 74, 1609, 811)))
# the three cards: 24 px between them, across and down
addr = T('mercurypitch.com/pitch-training', 170, 458, 52, name='the address', own='itaddr')
it_card = flat(R(130, 96, 1010, 748, 'Interval Trainer card', own='it', out=2), T('Practise it.', 170, 150, 40, own='it'), T('Interval Trainer', 170, 250, 96, 'serif', own='it'),
               G((170, 272), (970, 272), 2, 'card rule'), R(170, 318, 210, 346, 'two-bead glyph'), T('two notes, the second always higher · sing them back', 226, 338, 32, own='it'),
               T('FREE', 170, 398, 30, 'mono', own='it'), addr,
               G((end_of(addr) - measure('pitch-training', 'outfit', 52)[0], 474), (end_of(addr), 474), 2, 'address underline', own='itaddr'),
               Para(['First set your voice range:', 'Settings › Singing Voice Range'], 170, 514, 30, 34, name='the range note', own='it', wt=500),
               T('then tap Interval Trainer', 170, 594, 32, own='it'),
               Para(['Sore, hoarse or unwell today? Just listen along.', 'Sing at about speaking volume, and stop immediately', 'if anything feels uncomfortable.'], 170, 652, 30, 34, 'inter', name='the card\'s care line', own='it'))
# LEAD-ANSWERS 141 (small ones): the rest card's eyebrow gets the card's own top padding, its ink 26 px under the panel's
# top, level with "Practise it."; its title and lines 6 px lower and the panel 6 px taller (y 96 to 356)
rest_card = flat(R(1034, 96, 1690, 356, 'rest card', own='rest', out=2), Para(['after "Effortful", "Uncomfortable"', 'or "Just listen today"'], 1064, 143.5, 30, 34, name='rest eyebrow', own='rest', wt=500),
                 T('Rest today', 1064, 250, 72, 'serif', own='rest'), Para(['Interval Trainer will be here when', 'your voice feels comfortable'], 1064, 302, 30, 34, name='rest lines', own='rest', wt=500))
_rp = [i for i in rest_card if i.name == 'rest eyebrow'][0].box()[1] - 96, [i for i in it_card if i.name == 'Practise it.'][0].box()[1]
if not (25 <= _rp[0] <= 27 and abs(96 + _rp[0] - _rp[1]) <= 1):
    FLIGHTS.append(f'12j: the rest card\'s eyebrow {_rp[0]:.1f} px under its top (LEAD-ANSWERS 141: the card\'s own padding, level with "Practise it.")')
leap_card = flat(R(1034, 374, 1690, 620, 'Leap card', own='leap', out=2), T('For your ear · no singing', 1064, 408, 30, own='leap', wt=500), T('Ear Lab\'s Leap', 1064, 475, 64, 'serif', own='leap'),
                 C(1072, 521, 8, 'glyph bead 1'), C(1090, 509, 8, 'glyph bead 2'), T('two notes: name the interval', 1112, 530, 30, own='leap'),
                 Para(['mercurypitch.com/ear-lab,', 'then tap Shape, then Leap'], 1064, 567, 30, 34, name='Leap address', own='leap'))
add('12k 512.5, the three cards', flat(it_card, rest_card, leap_card), 'right')
FILL.append(('12h to 12k, the cards', 'three cards', (130, 96, 1690, 748)))

# ------------------------------------------------------------------ S13 and S14: the tease and the end card
col = [C(480, y, 14, f'column bead {i + 1}') for i, y in enumerate((778, 514, 250))]
hook7 = [T('Why is your comfortable middle', 780, 330, 60, 'serif', name='hook line 1'), T('worth more than your highest note?', 780, 410, 60, 'serif', name='hook line 2')]
m13a = add('13a 518.0, one octave', flat(kick('NEXT TIME'), col[:2], G((684, 778), (684, 514), 2, 'right bracket'), T('an octave · 12', 704, 658, 36),
    T('Books often give a voice type two octaves.', 780, 330, 44)), 'right')
m13b = add('13b 523.5, two octaves and the hook', flat(col, G((684, 778), (684, 250), 2, 'right bracket'), T('2 octaves', 704, 526, 40), hook7), 'right')
pulse(m13b, '13b 523.01, the top bead', 1.2, ['column bead 3'], 'bead')
RINGS.append(('13b the top bead on "highest"', m13b, (480, 250), 28, 2))
FILL.append(('13, the tease', 'the column with its bracket, beside the hook', (300, 236, end_of(hook7[1]), 792)))
endc = flat(R(120, 80, 574, 180, 'lockup'), T('mercurypitch.com/pitch-training', 120, 320, 72, name='the address'), T('Interval Trainer and Leap are free', 120, 395, 44, wt=500),
            R(1560, 150, 1722, 388, 'the column, small'))
add('14 the end card', endc, 'end')
def col_box(t, t0=525.03, d=1.2):                # `end` 0.9 s later (LEAD-ANSWERS 131): 525.34 - 0.31
    u = ease['p2'](min(1, max(0, (t - t0) / d)))
    s_, dx, dy = 1 - 0.55 * u, 1425 * u, 37.5 * u
    return (s_ * 300 + dx, s_ * 250 + dy, s_ * 660 + dx, s_ * 792 + dy)
for t, what, it in ((525.49, 'the lockup as its wipe starts', endc[0]), (525.89, 'the address as it lands', endc[1]), (526.29, 'the free line as it lands', endc[2])):
    d = rr(col_box(t), it.box() if it.kind == 'type' else it.bbox())
    NOTES.append(f'  (14: the column is {d:.0f} px from {what}, {t})')
    if d < 40:
        FLIGHTS.append(f'14 the column in flight: {d:.0f} px from {what} at {t}')
# the two glyph beads leaving the Leap card for the column (514.20 to 515.80, power2.inOut): where they are when the cards have gone
for t in (514.50, 514.90):
    u = ease['p2']((t - 514.20) / 1.6)
    x = 1081 + (480 - 1081) * u
    NOTES.append(f'  (12k: the gliding beads are at about x {x:.0f} at {t}; the cards are gone by 514.50)')


# ------------------------------------------------------------------ run
def main():
    args = sys.argv[1:]
    if args[:1] == ['--fill']:
        print('| Beat | Subject | Box on screen | Of the width, of the height above the caption band |')
        print('| ---- | ------- | ------------- | --- |')
        for beat, subj, (x0, y0, x1, y1) in FILL:
            print(f'| {beat} | {subj} | {x1 - x0:.0f} x {y1 - y0:.0f} | {100 * (x1 - x0) / 1920:.0f} %, {100 * (y1 - y0) / 896:.0f} % |')
        return 0
    if args[:1] == ['--dump']:
        for m in M:
            if m.name.startswith(args[1]):
                print(m.name, '| hosts:', m.hosts)
                for it in m.items:
                    b = it.box() if it.kind == 'type' else it.bbox()
                    print(f'  {it.kind:6s} {it.name:44s} x {b[0]:7.1f} to {b[2]:7.1f}  y {b[1]:6.1f} to {b[3]:6.1f}' + (f'  ({it.size:.0f} px, baseline {it.base:.0f})' if it.kind == 'type' else ''))
        return 0
    fails = 0
    for m in M:
        bad, tight = check(m)
        print(('FAIL ' if bad else 'ok   ') + m.name + f'  ({sum(1 for i in m.items if i.kind == "type")} type, {sum(1 for i in m.items if i.kind == "stroke")} strokes)')
        for b in bad:
            print('       ' + b)
        if '--tight' in args:
            for d, what in tight:
                print(f'       tight {d:.1f} px: {what}')
        fails += len(bad)
        small = [t for t in m.items if t.kind == 'type' and t.size < 29.99]
        for t in small:
            print(f'       under 30 px: {t.name} ({t.size:.1f})'); fails += 1
    print()
    for n in NOTES:
        print(n)
    for f in FLIGHTS:
        print('FAIL flight ' + f); fails += 1
    for name, m, c, reach, w in RINGS:
        for r in ring(name, m, c, reach, w):
            print('FAIL ' + r); fails += 1
    pulses = sum(1 for m in M if m.name.startswith('pulse '))
    print(f'{len(M) - pulses} stills and {pulses} pulse peaks, {len(RINGS)} echo rings; flights and pulls checked; {fails} failures')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
