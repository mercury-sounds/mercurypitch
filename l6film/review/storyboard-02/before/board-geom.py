#!/usr/bin/env python3
"""The storyboard's geometry, checked: every still the board describes, as boxes and strokes.

  python3 -I tools/board-geom.py            every check; exit 1 if anything fails
  python3 -I tools/board-geom.py --tight    also list every clearance from 12 to 16 px
  python3 -I tools/board-geom.py --fill     the frame-fill table only (markdown)
  python3 -I tools/board-geom.py --dump 7g  one still's boxes, in screen px (a name's start)

It holds STORYBOARD.md's and HANDOFFS.md's numbers as data and checks, for each still:
type against the floor (12 px), the frame's margins (x 120 to 1800), the hosts' keep-outs and
arcs, every stroke and every other type (12 px); a capsule's or a panel's own inner margin
(12 px); type in flight along its route; echo rings against type; and the frame-fill table.
The chart's faint rows are ground, not strokes, and are not in it. Type boxes are estimates
(tools/board_lib.py); the lab stills measure the real fonts. A number changed in HANDOFFS.md
is changed here first, and this script is run again.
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

# ------------------------------------------------------------------ S1, the cold open
A = place(1, 0, 0)
FL = frame(1.2, -184, -104)
kick = lambda text: T(text, 120, 110, 30, 'mono', name='kicker')
copy_beads = beads(A, LINES['Fs'], 20, 'copy bead')
qmark = T('?', 1430, 375, 64, name='the copy\'s "?"')
arrows = [G((X(i), Y(k) - 24), (X(i), Y(k) - 154), 1.5, f'arrow {i + 1}', own=f'arrow {i + 1}') for i, k in enumerate(LINES['C'])]
plus6 = T('+6 semitones', 1424, 455, 36)
guess = [T('a different tune?', 352, 345, 36, own='guess'), G((352, 356), (658, 356), 3, 'her underline', own='guess')]
slotA = T('no note the same', 352, 345, 36)
slotB = T('every gap the same', 352, 395, 36)
neq = [T('≠', X(i), Y(k) - 89 + 10.5, 30, align='c', plate=True, name=f'≠ {i + 1}', own=f'arrow {i + 1}') for i, k in enumerate(LINES['C'])]
pills = flat(capsule('Some of the notes', 680, 646, 32, h=56), capsule('The gaps between the notes', 680, 716, 32, h=56), C(1040, 646, 18, 'ring timer'))
check_of = lambda x0, cy, name: R(x0 - 31, cy - 9, x0 - 8, cy + 9, name)      # L.pill's check: 22 px, centred 20 px outside the pill's left end
pill_check = check_of(680, 716, 'pill 2\'s check')
hook = [T('Why can you start "Twinkle, Twinkle" on any note', 960, 130, 60, 'serif', 'c', name='hook line 1'),
        T('and it is still the same tune?', 960, 200, 60, 'serif', 'c', name='hook line 2')]

add('1a frame 0 (F0)', flat(kick('FIND YOUR PITCH · LESSON 06'), beads(A, LINES['C']), copy_beads, qmark), 'corners')
add('1c 11.5, her guess (F0)', flat(line(A, 'C'), copy_beads, qmark, arrows, plus6, guess), 'corners')
m1e = add('1e predict (F-lift)', flat(xf(FL, flat(line(A, 'C'), copy_beads, qmark, arrows, plus6, guess)), pills), 'corners')
moved, ghost = line(A, 'Fs', name='moved line'), line(A, 'C', name='ghost', w=2)
m1g = add('1g line-fs (F-lift)', flat(xf(FL, flat(moved, ghost, arrows, qmark, plus6)), pills), 'corners')
add('1h 29.8, not one note (F-lift)', flat(xf(FL, flat(moved, ghost, arrows, neq, qmark, plus6, slotA)), pills), 'corners')
add('1i 31.0, hook line 1 with the "?" (F-lift)', flat(xf(FL, flat(moved, ghost, arrows, neq, qmark, slotA)), pills, hook[0]), 'corners')
m1j = add('1j 38.9, the answer complete (F-lift)', flat(xf(FL, flat(moved, ghost, arrows, neq, slotA, slotB)), pills, pill_check, hook), 'corners')
for i, k in enumerate(LINES['C']):          # echo rings: each onset of line-c at F0, of line-fs at F-lift; the two first beads in 1i
    RINGS.append((f'1a line-c bead {i + 1}', M[0], A(X(i), Y(k)), 40))
    RINGS.append((f'1g line-fs bead {i + 1}', m1g, FL(X(i), Y(k) - 180), 48))
RINGS += [('1i ghost bead 1', m1j, FL(420, 745), 48), ('1i moved bead 1', m1j, FL(420, 565), 48)]
FILL.append(('1f, the lift (F-lift)', 'the two lines on their rows', (224, 232, 1616, 808)))

# ------------------------------------------------------------------ S2, the title
add('2 the title', flat(T('LESSON 06', 960, 150, 30, 'mono', 'c'), T('Intervals', 960, 330, 170, 'serif', 'c'), T('the distance between notes', 960, 440, 84, 'serif', 'c'),
    T('Find Your Pitch', 960, 510, 48, align='c'), G((0, 584), (1920, 584), 2, 'staff top line'), C(1060, 640, 22, 'title bead')))

# ------------------------------------------------------------------ S3, the promise
P0 = place(1, 0, -135)
FSTART = (1.5, -300, -215)
prom = [T('step or leap', 760, 540, 40), T('intervals by tunes you know', 700, 250, 40),
        T('one phrase · two starting notes', 760, 600, 40)]
add('3c 52.6, the promise whole (F0)', flat(line(P0, 'C'), prom, C(420, 520, 20, 'second start'), G((420, 586), (420, 544), 1.5, 'start arrow')))
def pull(t, t0=44.60, t1=52.40):
    u = ease['sine'](min(1, max(0, (t - t0) / (t1 - t0))))
    return frame(*[a + (b - a) * u for a, b in zip(FSTART, (1, 0, 0))])
for t, lab in ((44.42, None), (45.71, prom[0]), (47.94, prom[1]), (50.86, prom[2])):
    f = pull(t)
    items = xf(f, flat(line(P0, 'C'), [lab] if lab else []))
    for it in items:                         # in frame, 40 px or more from every edge
        b = it.box() if it.kind == 'type' else it.bbox()
        if b[0] < 40 or b[2] > 1880 or b[1] < 40:
            FLIGHTS.append(f'3 pull at {t}: {it.name} at x {b[0]:.0f} to {b[2]:.0f}, top {b[1]:.0f}: within 40 px of the frame')
    if lab:
        b = items[-1].box(); NOTES.append(f'  (3: "{lab.text}" lands at {t} on screen x {b[0]:.0f} to {b[2]:.0f}, y {b[1]:.0f} to {b[3]:.0f}, {lab.size * f.s:.0f} px)')

# ------------------------------------------------------------------ S4, the recall
STAIR = [(500 + 120 * n, 535 - 30 * h, nm) for n, (h, nm) in enumerate(zip((0, 2, 4, 5, 7, 9, 11, 12), 'do re mi fa so la ti do'.split()))]
stairs = flat([[R(x - 56, y, x + 56, 611, f'stair {n + 1}', own=f'stair {n + 1}'), T(nm, x, 599, 48, align='c', name=f'name {n + 1} "{nm}"', own=f'stair {n + 1}')]
               for n, (x, y, nm) in enumerate(STAIR)])
home = [R(472, 469, 528, 521, 'home mark'), T('D', 456, 521, 48, align='r')]
question4 = [T('In D major, which note is mi?', 920, 690, 44, align='c'), C(1284, 676, 18, 'ring timer')]
add('4b q0 (F0)', flat(kick('FROM LESSON 4'), stairs, home, T('?', 740, 401, 48, align='c', name='"?" over stair 3'), question4), 'corners')
add('4c 65.3, answered (F0)', flat(kick('FROM LESSON 4'), stairs, home, T('E', 620, 461, 48, align='c'), T('F♯', 740, 401, 48, align='c'),
    T('mi = F♯', 920, 690, 64, 'serif', 'c'), T('the names move with home', 920, 752, 48, 'serif', 'c')), 'corners')
chips4, x = [], 553
for w in ('interval', 'step', 'leap', 'transpose'):
    c = capsule(w, x, 722, 44, h=64, pad=14, name='chip ' + w); chips4 += c; x = c[0].r[2] + 24
add('4d 70.0, four words (F0)', flat(stairs, home, T('E', 620, 461, 48, align='c'), T('F♯', 740, 401, 48, align='c'),
    T("FOUR WORDS YOU'LL MEET", 920, 676, 30, 'mono', 'c'), chips4), 'corners')
FILL.append(('4, the recall', 'the staircase with its question', (444, 175, 1396, 752)))

# ------------------------------------------------------------------ S5, chapter 1
P1 = place(1.2, -144, -186)
marks = ['= same', '^ up', '= same', '^ up', '= same', 'v down']        # a glyph and a word
ch1 = flat(line(P1, 'C', 24), strip(P1, marks, 772, 36, 'gaps', name='mark'),
           G((300, 700), (300, 172), 2, 'the "higher" arrow'), T('higher', 314, 186, 30),
           G((344, 330), (344, 366), 2, 'one-row bracket'), T('one row = one semitone', 360, 360, 34))
add('5c 82.5, the legends (P1)', flat(kick('01 · THE SHAPE OF A TUNE'), line(P1, 'C', 24), ch1[-4:]), 'corners')
add('5h 109.5, chapter 1 whole (P1)', flat(ch1, T('contour: which way', 360, 262, 64, 'serif'), T('how far?', 352, 580, 44),
    G((552, 684), (552, 456), 2, 'the leap\'s measure'), G((552, 456), (720, 456), 1.5, 'measure hairline')), 'corners')
FILL.append(('5e to 5h, the marks and the trace (P1)', 'the chart and its strip', (264, 150, 1656, 779)))

# ------------------------------------------------------------------ S6, chapter 2: two bands at 0.75, the specimen
BA, BB = place(0.75, -25, -205), place(0.75, -25, 149)
SYL1, SYL2 = ['Twin-', 'kle,', 'twin-', 'kle,', 'lit-', 'tle', 'star'], ['How', 'I', 'won-', 'der', 'what', 'you', 'are']
band1, band2 = line(BA, 'C', 20, 'band 1'), line(BB, 'l2', 20, 'band 2')
syl = flat(strip(BA, SYL1, 414, 30, name='syllable'), strip(BB, SYL2, 768, 30, name='syllable 2'))
N1, N2 = ['0', '+7', '0', '+2', '0', '-2', '-2'], ['0', '-1', '0', '-2', '0', '-2']
num1 = lambda keep: strip(BA, [n if i in keep else None for i, n in enumerate(N1)], 466, 48, 'gaps', name='number 1.')
num2 = lambda keep: strip(BB, [n if i in keep else None for i, n in enumerate(N2)], 820, 48, 'gaps', name='number 2.')
SPY = lambda j: 606 - 48 * j                                      # the specimen's row centres (48 px rows, y 150 to 630)
def specimen(j1, j2, number=None, label=None):
    lo, hi = max(SPY(j1), SPY(j2)), min(SPY(j1), SPY(j2))
    out = [C(1440, SPY(j1), 24, 'specimen bead 1'), C(1570, SPY(j2), 24, 'specimen bead 2'),
           G((1352, lo), (1352, hi), 2, 'specimen measure'), G((1416, SPY(j1)), (1352, SPY(j1)), 1.5, 'hairline 1'),
           G((1546, SPY(j2)), (1352, SPY(j2)), 1.5, 'hairline 2')]
    if number:
        out.append(T(number, 1330, (lo + hi) / 2 + 22, 64, align='r', name='specimen number'))
    if label:
        out.append(T(label, 1180, 678, 36, name='specimen label'))
    return out
ladder = lambda rows: [T(l, 1222, SPY(j) + 16.8, 48, align='c', name='ladder ' + l) for l, j in rows]
chip_interval = flat(capsule('interval', 1180, 112, 30, h=52, pad=14, name='chip interval'), T('the distance between two notes', 1344, 122.5, 30))
jumps_q = [T('How many big jumps?', 1180, 122, 44), C(1640, 108, 18, 'ring timer')]
chip_step = capsule('step', 426, 542, 30, h=52, pad=14, name='chip step')
chip_leap = capsule('leap', 300, 256, 30, h=52, pad=14, name='chip leap')
same = T('same', 350, 326, 30, align='c')
tally = T('1 leap · 6 steps · 6 repeats', 1180, 678, 36)
k2 = kick('02 · HOW FAR: INTERVALS')
add('6c 121.5, the interval (F0)', flat(k2, band1, specimen(0, 7), chip_interval), 'small')
m6e = add('6e the listen (F0)', flat(band1, band2, syl, jumps_q), 'small')
F2 = frame(1.06, -42.8, -28.6)
add('6e the listen, pushed (F-two)', flat(xf(F2, flat(band1, band2, syl)), jumps_q), 'small')
m6f = add('6f 144.0, the leap measured', flat(band1, band2, syl, specimen(0, 7, '+7', 'C up to G: 7 semitones')), 'small')
m6g = add('6g 150.0, the tone', flat(band1, band2, syl, num1({1}), specimen(9, 7, '-2', 'a tone')), 'small')
m6h = add('6h 155.5, the semitone', flat(band1, band2, syl, num1({0, 1, 2, 3, 4, 5}), specimen(5, 4, '-1', 'a semitone')), 'small')
add('6i 157.6, the step and its letters', flat(band1, band2, syl, num1(set(range(7))), num2(set(range(6))), chip_step, specimen(5, 4), ladder([('F', 5), ('E', 4)])), 'small')
add('6i 164.0, chapter 2 whole', flat(band1, band2, syl, num1(set(range(7))), num2(set(range(6))), chip_step, chip_leap, same, tally,
    specimen(0, 7), ladder([('C', 0), ('D', 2), ('E', 4), ('F', 5), ('G', 7)])), 'small')
gapx = lambda i: 0.75 * (X(i) + 80) - 25
def number_route(b0, strip_base, gap):          # left baseline point: out of the specimen, down the corridor, along the strip
    return [(1266, b0), (1116, b0), (1116, strip_base), (gapx(gap) - 24, strip_base)], [64, 48, 48, 48]
for nm, m, b0, base, gap, skip in (('"+7" to its gap', m6f, 460, 466, 1, ()), ('"-2" to its gap', m6g, 244, 466, 5, ()),
                                   ('"-1" to its gap', m6h, 412, 820, 1, ())):
    route, sizes = number_route(b0, base, gap)
    FLIGHTS += flight('6 ' + nm, m, nm[1:3], route, sizes, skip=('specimen number', 'specimen label') + skip)
FILL.append(('6c to 6i, the count and the three gaps', 'the two bands with the specimen', (230, 140, 1680, 820)))

# ------------------------------------------------------------------ S7, chapter 3: seventeen rows
P7 = place(1, -60, -195)
LET = {'C': 'C C G G A A G', 'E': 'E E B B C♯ C♯ B', 'A': 'A A E E F♯ F♯ E'}
letters = lambda k: strip(P7, LET[k].split(), 706, 48, name='letter')
names7 = strip(P7, 'do do so so la la so'.split(), 756, 48, name='name')
nums7 = strip(P7, N1[:6], 806, 48, 'gaps', name='number')
k3 = kick('03 · SLIDE THE WHOLE TUNE')
whatif = [G((360, 526), (360, 440), 3, 'what-if up', own='whatif'), G((360, 574), (360, 620), 3, 'what-if down', own='whatif'),
          T('?', 394, 500, 48, name='what-if "?"')]
predict7 = flat(T('Which changes?', 1456, 640, 36), C(1740, 628, 18, 'ring timer'),
                capsule('The letters', 1456, 689, 30), capsule('The numbers', 1456, 789, 30))
arrows7 = [G((P7(X(i), 0)[0], P7(0, Y(k))[1] - 24), (P7(X(i), 0)[0], P7(0, Y(k + 4))[1] + 26), 1.5, f'arrow {i + 1}') for i, k in enumerate(LINES['C'])]
transpose7 = flat(capsule('transpose', 1456, 250, 30, h=52, pad=14, name='chip transpose'), T('every note moved', 1456, 318, 30), T('by the same interval', 1456, 358, 30))
switch7 = flat(capsule('Letters', 1456, 689, 30, pad=14, name='chip Letters'), capsule('Do-re-mi', 1456, 789, 30, pad=14, name='chip Do-re-mi'))
ghost7 = line(P7, 'C', name='ghost', w=2)
add('7b 171.8, her what-if', flat(k3, line(P7, 'C'), letters('C'), nums7, whatif), 'small')
add('7d q-slide', flat(line(P7, 'C'), letters('C'), nums7, predict7), 'small')
add('7g 194.5, up four', flat(line(P7, 'E'), ghost7, arrows7, T('+4', 1356, 297, 48), letters('E'), nums7, predict7[:1], predict7[2:],
    check_of(1456, 689, 'the letters pill\'s check')), 'small')
add('7i 203.0, down seven', flat(line(P7, 'A'), ghost7, letters('A'), nums7), 'small')
add('7j 210.5, transposing', flat(line(P7, 'A'), ghost7, letters('A'), nums7, transpose7), 'small')
add('7l 223.5, the names', flat(line(P7, 'C'), letters('C'), names7, nums7, transpose7, switch7,
    T('the names move', 1456, 430, 30), T('with home (Lesson 4)', 1456, 470, 30)), 'small')
add('7l 218.3, the visit to E', flat(line(P7, 'E'), ghost7, letters('E'), names7, nums7, transpose7, switch7), 'small')
FILL.append(('7e to 7h, the slides', 'the tall chart and its strips', (280, 145, 1440, 806)))

# ------------------------------------------------------------------ S8, chapter 4
P8 = place(1, -60, -105)
marks8 = strip(P8, marks, 700, 36, 'gaps', name='mark')
nums8 = strip(P8, N1[:6], 756, 48, 'gaps', name='number')
swapn = flat([[T(t, P8(X(i) + 80, 0)[0], 808, 48, align='c', name='swap number ' + t, own='swap ' + t),
               G((P8(X(i) + 80, 0)[0] - 26, 818), (P8(X(i) + 80, 0)[0] + 26, 818), 3, 'swap underline ' + t, own='swap ' + t)] for i, t in ((1, '+2'), (3, '+7'))])
sw = [P8(X(i), Y(k)) for i, k in enumerate(LINES['sw'])]
copy8 = flat([C(*sw[i], 30, f'dashed ring {i + 1}') for i in (0, 1, 4, 5, 6)], [C(*sw[i], 20, f'dashed bead {i + 1}') for i in (2, 3)],
             [G(sw[i], sw[i + 1], 3, f'dashed seg {i + 1}') for i in range(6)], T('?', 1366, 452, 64, name='the copy\'s "?"'))
lab8 = [T('every up and down the same', 300, 240, 36), T('5 of 7 notes the same', 300, 295, 36), T('2 intervals changed', 300, 360, 44)]
predict8 = flat(T('Is it still "Twinkle"?', 800, 208, 36), capsule('Yes: most notes are the same', 800, 258, 32, h=56),
                capsule('No: it changes', 1344, 258, 32, h=56), C(1656, 258, 18, 'ring timer'))
kind8 = T('a fair guess: most notes did match', 824, 319, 30)
k4 = kick('04 · IS IT THE UPS AND DOWNS?')
base8 = flat(line(P8, 'C'), marks8, nums8)
add('8c 239.5, the dashed copy', flat(k4, base8, copy8, swapn, lab8[:2]), 'small')
add('8e predict2', flat(base8, copy8, swapn, lab8[:2], predict8), 'small')
FSW = frame(1.06, -51.6, -49.2)          # about world (860, 820): the strips' foot holds, the chart opens upward
add('8f compare, pushed (F-swap)', flat(xf(FSW, flat(base8, copy8, swapn, lab8[:2])), predict8), 'small')
add('8g 263.9, the reveal', flat(base8, copy8, swapn, lab8, predict8, kind8, check_of(1344, 258, 'the No pill\'s check')), 'small')
add('8i 270.5, the replay, large', flat(line(P8, 'Fs', name='moved line'), line(P8, 'C', name='ghost', w=2)), 'small')
card8 = flat(T('Change every note, keep the intervals:', 300, 210, 36), T('still "Twinkle"', 300, 266, 48, 'serif'), R(1180, 150, 1640, 340, 'miniature 1'),
             T('Keep five notes, swap two intervals:', 300, 380, 36), T('not "Twinkle"', 300, 436, 48, 'serif'), R(1180, 362, 1640, 481, 'miniature 2'),
             T('not a list of notes', 300, 520, 40), R(696, 498, 720, 520, 'her check'),
             T('COMMON MIX-UP', 300, 580, 30, 'mono'), T('a tune is a list of notes', 300, 622, 36, own='belief'),
             G((300, 634), (750, 634), 3, 'belief underline', own='belief'), T('on a piano: a row of keys to press', 300, 674, 32),
             R(1180, 612, 1500, 682, 'the keys'), T('THE BETTER IDEA', 300, 728, 30, 'mono'), T('a tune is a pattern of intervals', 300, 792, 72, 'serif'))
add('8k 292.0, the mix-up card', card8, 'small')
FILL.append(('8c to 8h, the swap', 'the chart and its three strips', (280, 175, 1440, 820)))
FILL.append(('8i to 8k, the mix-up card', 'five rows and two miniatures', (300, 150, 1640, 806)))

# ------------------------------------------------------------------ S9, chapter 5
PA, PB, PC = place(1.15, -133, -299), place(1.15, -133, -379), place(1, 40, -330)
RULER = 300                                                        # the ruler in the rows' left margin, x on screen
def ruler(pl, top_k, letters, label, stem=False):
    yC, yT = pl(0, Y(0))[1], pl(0, Y(top_k))[1]
    xb = pl(X(1 if top_k == 5 else 2), 0)[0] - 23                  # the upper bead's left edge (the second bead, or the third)
    out = [G((RULER, yC), (RULER, yT), 2, 'ruler'), G((RULER, yC), (pl(X(0), 0)[0] - 23, yC), 1.5, 'ruler hairline, low'),
           G((RULER, yT), (xb, yT), 1.5, 'ruler hairline, high')]
    for n, (l, k) in enumerate(letters):                           # two columns, so letters one row apart never crowd
        y = pl(0, Y(k))[1] + 16.8
        xl = 262 if n % 2 == 0 else 182
        out += [T(l, xl, y, 48, align='c', name='ladder ' + l), T(str(n + 1), xl - 40, y, 48, align='c', name=f'count {n + 1}')]
    if label:
        out.append(T(label, 274, yT - 33, 48, align='r', name=f'"{label}" on the ruler'))
    if stem:                                                       # the short stem from the ruler's foot to the board's top edge
        out.append(G((RULER, yC), (RULER, 535), 1.5, 'ruler stem'))
    return out
FIFTH, FOURTH = (('C', 0), ('D', 2), ('E', 4), ('F', 5), ('G', 7)), (('C', 0), ('D', 2), ('E', 4), ('F', 5))
k5 = kick('05 · NAMES FOR THE DISTANCES')
lab9 = [T('5 letters: a fifth', 980, 410, 40), T('7 semitones: perfect', 980, 470, 40)]
add('9c 305.0, the letters counted (P5a)', flat(k5, line(PA, 'C', 20), ruler(PA, 7, FIFTH, None)), 'small')
add('9d 311.0, the fifth named (P5a)', flat(line(PA, 'C', 20), ruler(PA, 7, FIFTH, 'P5 · 7'), lab9), 'small')
up = place(1, 0, -80)
board = lambda rows: flat(R(270, 535, 1650, 787, 'the board', own='board'), T('hear a leap: which tune starts that way?', 300, 571, 30, name='board heading', own='board'),
    [[R(300, b - 36, 380, b + 10, f'row figure {i + 1}'), [T(t, x, b, 36, name=f'row {i + 1} {t}', own='board') for t, x in zip(r, (410, 800, 980)) if t]]
     for i, (r, b) in enumerate(zip(rows, (631, 695, 759)))])
R1, R2, R3 = ('Perfect fifth', 'P5 · 7', '"twin-kle, twin-kle"'), ('Perfect fourth', 'P4 · 5', '"Should auld"'), ('Octave', 'P8 · 12', 'Lesson 1\'s two As')
add('9g 321.0, the board opens (P5b)', flat(line(PB, 'C', 20), ruler(PB, 7, FIFTH, 'P5 · 7', stem=True), xf(up, lab9), board([R1])), 'small')
auld = lambda pl, n=8: flat([C(*pl(X(c), Y(k)), 20 * pl.s, f'second tune bead {i + 1}') for i, (c, k) in enumerate(AULD[:n])],
                             [G(pl(X(AULD[i][0]), Y(AULD[i][1])), pl(X(AULD[i + 1][0]), Y(AULD[i + 1][1])), 4 * pl.s, f'second tune seg {i + 1}') for i in range(n - 1)])
add('9j q-auld (P5b)', flat(auld(PB), T('wider or narrower than a fifth?', 900, 420, 40), C(1570, 406, 18, 'ring timer'),
    board([R1, ('?', '', '')])), 'small')
add('9k 334.5, her guess on the board (P5b)', flat(auld(PB), T('wider or narrower than a fifth?', 900, 420, 40),
    board([R1, ('narrower?', '', '')])), 'small')
add('9l 342.0, the fourth named (P5b)', flat(auld(PB), ruler(PB, 5, FOURTH, 'P4 · 5', stem=True), T('"Auld Lang Syne"', 900, 400, 48, 'serif'),
    T('4 letters · 5 semitones', 900, 452, 36), board([R1, R2])), 'small')
yC, yF, yG = PB(0, Y(0))[1], PB(0, Y(5))[1], PB(0, Y(7))[1]
x5c, x5g = PB(X(2), 0)[0], PB(X(3), 0)[0]
pair5 = flat(C(x5c, yC, 23, 'fifth C'), C(x5g, yG, 23, 'fifth G'), G((x5c, yC), (x5g, yG), 4.6, 'fifth seg'),
             G((x5c, yC - 23), (x5c, yG), 2, 'the fifth\'s measure'), G((x5c, yG), (x5g - 23, yG), 1.5, 'the fifth\'s hairline'),
             T('P5 · 7', x5g + 40, yG + 17, 48, name='"P5 · 7" by the G'))
wider = [G((PB(X(1), 0)[0] + 23, yF), (x5c - 28, yF), 1.5, 'level line'), G((x5c - 28, yF), (x5c - 28, yG), 2, 'two-row bracket'),
         T('the fifth: a tone wider', x5c - 42, 222, 36, align='r')]
add('9m 346.0, side by side (P5b)', flat(auld(PB, 2), ruler(PB, 5, (), 'P4 · 5', stem=True), pair5, wider, board([R1, R2])), 'small')
oct9 = flat(C(1180, PC(0, Y(-3))[1], 20, 'A3'), C(1340, PC(0, Y(9))[1], 20, 'A4'),
            G((1180, PC(0, Y(-3))[1] - 20), (1180, PC(0, Y(9))[1]), 2, 'the octave\'s measure'), G((1180, PC(0, Y(9))[1]), (1320, PC(0, Y(9))[1]), 1.5, 'octave hairline'),
            T('A3 · Merc', 1136, PC(0, Y(-3))[1] + 12, 36, align='r'), T('A4 · Tavi', 1384, PC(0, Y(9))[1] + 12, 36))
add('9n 352.0, the octave (P5c)', flat(oct9, board([R1, R2, R3])), 'corners')
FILL.append(('9c to 9e, the letters counted (P5a)', 'the band of rows with its ruler, ladder and labels', (130, 230, 1730, 575)))
FILL.append(('9f to 9n, the names', 'the band of rows over the board', (130, 150, 1730, 787)))

# ------------------------------------------------------------------ S10 and S11: the guide, the care block, the turn
FT = frame(1.2, -168, -90)
GY = lambda j: 500 - 24 * j                                        # the guide's row centres (world; thirteen rows, y 200 to 512)
def guide(j0, sweep=None, ghost_j0=None):
    out = []
    for nm, j, col in (('do', 0, 0), ('re', 2, 1), ('mi', 4, 0), ('fa', 5, 1), ('so', 7, 0), ('la', 9, 1)):      # two columns of names
        out.append(T(nm, 986 if col == 0 else 930, GY(j0 + j) + 15.4, 44, align='r', name='name ' + nm))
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
def readout(a, b, plus=False):
    out = [C(1008, 540.6, 6, 'blue dot'), T(f'do = {a} · Merc', 1030, 556, 44, name='readout Merc'),
           C(1008, 584.6, 6, 'orange dot'), T(f'do = {b} · Tavi', 1030, 600, 44, name='readout Tavi'), T('an octave up', 1350, 600, 30)]
    if plus:
        out.append(T('+3 semitones', 1350, 556, 30))
    return out
nothing = T('Nothing listens', 1000, 640, 30)
yourturn = T('Your turn.', 260, 200, 110, 'serif')
care10 = flat(yourturn, R(260, 240, 296, 276, 'care icon'), Para(['Sore, hoarse or unwell today?', 'Just listen along.'], 310, 268, 36, 42, name='the comfort line'),
              Para(['hurts or uncomfortable ·', 'unusually hoarse or tired ·', 'usual notes suddenly gone · ill ·', 'talking or singing is hard work'], 260, 352, 30, 34, name='the conditions'),
              T('on the words · on do-re-mi · on "ooh"', 260, 494, 30), T('at about speaking volume', 260, 528, 30),
              Para(['Stop immediately if anything', 'feels uncomfortable.'], 260, 572, 36, 42, name='the stop line'),
              Para(['If hoarseness or discomfort lasts more', 'than a couple of weeks, see a doctor', '(a GP or an ear, nose and throat', 'specialist). If it\'s very painful, or',
                    'breathing or swallowing is hard, get', 'help straight away.'], 260, 648, 30, 34, 'inter', name='the doctor lines, small'))
add('10f 378.0, the care block whole (F0)', flat(care10, guide(0), readout('D3', 'D4'), nothing), 'corners')
status = [T('Listen', 260, 270, 32), T('Get ready', 260, 312, 32), T('Sing with the line', 260, 354, 32)]
resting = T('Resting? Just listen', 260, 396, 32)
stop11 = Para(['Stop immediately if anything', 'feels uncomfortable.'], 260, 460, 36, 42, name='the stop line')
doc_small = Para(['If hoarseness or discomfort lasts more', 'than a couple of weeks, see a doctor', '(a GP or an ear, nose and throat', 'specialist). If it\'s very painful, or',
                  'breathing or swallowing is hard, get', 'help straight away.'], 260, 560, 30, 34, 'inter', name='the doctor lines, small')
doc_full = Para(['If hoarseness or discomfort', 'lasts more than a couple of', 'weeks, see a doctor (a GP or an', 'ear, nose and throat', 'specialist). If it\'s very',
                 'painful, or breathing or', 'swallowing is hard, get help', 'straight away.'], 260, 500, 40, 45, 'inter', name='the doctor lines, full size')
feel = flat(T('How did that feel?', 260, 200, 64, 'serif'), capsule('Easy', 260, 262, 30), capsule('Workable', 384, 262, 30),
            capsule('Effortful', 260, 326, 30), T('rest before you sing again', 459, 336.5, 30),
            capsule('Uncomfortable', 260, 390, 30), T('enough singing for today', 519, 400.5, 30),
            G((246, 300), (246, 416), 2, 'either-way bracket'), T('either way: just listen to the next one', 260, 452, 30))
add('10g 383.9, the block closed up (F-turn)', flat(yourturn, status, stop11, doc_small, xf(FT, flat(guide(0), readout('D3', 'D4'), nothing))), 'corners')
add('11c turn-d, mid-sweep (F-turn)', flat(yourturn, status, stop11, doc_small, xf(FT, flat(guide(0, sweep=2.5), readout('D3', 'D4'), nothing))), 'corners')
add('11c turn-d, the sweep at its start and end (F-turn)', flat(yourturn, xf(FT, flat(guide(0, sweep=0.0), guide(0, sweep=4.8)[-2:], readout('D3', 'D4'), nothing))), 'corners')
add('11e rest, the doctor lines at full size (F-turn)', flat(feel, doc_full, G((241, 472), (241, 512), 6, 'reading mark'), xf(FT, flat(guide(0), readout('D3', 'D4'), nothing))), 'corners')
add('11d 400.0, the answers with the stop line (F-turn)', flat(feel[:10], stop11, doc_small, xf(FT, flat(guide(0), readout('D3', 'D4'), nothing))), 'corners')
add('11g turn-f, mid-sweep (F-turn)', flat(yourturn, status, resting, stop11, doc_small, xf(FT, flat(guide(3, sweep=2.5), readout('F3', 'F4', plus=True), nothing))), 'corners')
add('11j 441.0, one tune, two starting notes (F-turn)', flat(feel[:11], doc_full, xf(FT, flat(guide(3, ghost_j0=0), T('one tune · two starting notes', 1000, 640, 30),
    capsule('transpose', 1180, 440, 30, h=52, pad=14, name='chip transpose')))), 'corners')
FILL.append(('10b to 10g, the task and the care (F0)', 'the care block beside the guide', (260, 123, 1640, 824)))
FILL.append(('11a to 11g, the turn (F-turn)', 'the guide and its lines, beside the block', (895, 100, 1800, 685)))

# ------------------------------------------------------------------ S12: the recap and the cards
PR = place(1.12, -70.8, -163.6)
def qline(text):
    return [T(text, 960, 116, 56, 'serif', 'c', name='the question'), C(960 + 0.4 * 56 * len(text) / 2 + 46, 100, 18, 'ring timer')]
kq = kick('QUICK CHECK')
gx = lambda g: PR(X(g) + 80, 0)[0]
c_, f_ = [PR(X(i), Y(k)) for i, k in enumerate(LINES['C'])], [PR(X(i), Y(k)) for i, k in enumerate(LINES['Fs'])]
gold = [T(n, gx(g), (c_[g][1] + c_[g + 1][1] + f_[g][1] + f_[g + 1][1]) / 4 + 16.8, 48, align='c', name=f'gold number {g + 1} "{n}"') for g, n in enumerate(N1[:6])]
add('12b 454.5, card 1', flat(kq, qline('What stayed the same?'), line(PR, 'C'), line(PR, 'Fs', name='copy line'), gold, T('the intervals', 960, 772, 64, 'serif', 'c')), 'corners')
c2, f2 = PR(X(2), Y(0)), PR(X(3), Y(5))
add('12d 469.0, card 2', flat(kq, qline('A step or a leap?'), C(*c2, 22.4, 'C'), C(*f2, 22.4, 'F'), G((c2[0], c2[1] - 22.4), (c2[0], f2[1]), 2, 'measure'),
    G((c2[0], f2[1]), (f2[0] - 22.4, f2[1]), 1.5, 'hairline'), T('a leap?', f2[0] + 42, f2[1] + 12, 40, own='guess'),
    G((f2[0] + 42, f2[1] + 24), (f2[0] + 182, f2[1] + 24), 3, 'her underline', own='guess'),
    T('P4 · 5', c2[0] - 18, (c2[1] + f2[1]) / 2 - 10, 48, align='r'), T('like "Should auld"', c2[0] - 18, (c2[1] + f2[1]) / 2 + 36, 30, align='r')), 'corners')
s_ = [PR(X(i), Y(k)) for i, k in enumerate(LINES['sw'])]
add('12f 484.9, card 3', flat(kq, qline('Is this "Twinkle"?')[:1], [C(*q, 22.4, f'swapped bead {i + 1}') for i, q in enumerate(s_)], [G(s_[i], s_[i + 1], 3, f'swapped seg {i + 1}') for i in range(6)],
    C(*c_[2], 22.4, 'ghost bead 3'), C(*c_[3], 22.4, 'ghost bead 4'), G(c_[1], c_[2], 2, 'ghost seg 2'), G(c_[2], c_[3], 2, 'ghost seg 3'), G(c_[3], c_[4], 2, 'ghost seg 4'),
    T('+7', gx(1), 748, 48, align='c', name='the tune\'s +7'), T('+2', gx(3), 748, 48, align='c', name='the tune\'s +2'),
    T('+2', gx(1), 800, 48, align='c', name='the swap\'s +2', own='s2'), G((gx(1) - 26, 810), (gx(1) + 26, 810), 3, 'underline', own='s2'),
    T('+7', gx(3), 800, 48, align='c', name='the swap\'s +7', own='s7'), G((gx(3) - 26, 810), (gx(3) + 26, 810), 3, 'underline', own='s7'),
    T('2 intervals changed', 340, 250, 44), T('the sizes count too', 340, 316, 56, 'serif')), 'corners')
FILL.append(('12a to 12f, the recap', 'the chart under its question', (310, 75, 1609, 811)))
it_card = flat(R(130, 96, 1010, 748, 'Interval Trainer card', own='it'), T('Practise it.', 170, 150, 40, own='it'), T('Interval Trainer', 170, 250, 96, 'serif', own='it'),
               G((170, 272), (970, 272), 2, 'card rule'), R(170, 318, 210, 346, 'two-bead glyph'), T('two notes, the second higher · sing them back', 226, 338, 32, own='it'),
               T('FREE', 170, 398, 30, 'mono', own='it'), T('mercurypitch.com/pitch-training', 170, 458, 52, name='the address', own='itaddr'),
               G((586, 472), (976, 472), 2, 'address underline', own='itaddr'),
               Para(['First set your voice range:', 'Settings › Singing Voice Range'], 170, 512, 30, 34, name='the range note', own='it'),
               T('then tap Interval Trainer', 170, 592, 32, own='it'),
               Para(['Sore, hoarse or unwell today? Just listen along.', 'Sing at about speaking volume, and stop immediately', 'if anything feels uncomfortable.'], 170, 650, 30, 34, 'inter', name='the card\'s care line', own='it'))
rest_card = flat(R(1040, 96, 1690, 350, 'rest card', own='rest'), Para(['after "Effortful", "Uncomfortable"', 'or listening along'], 1070, 138, 30, 34, name='rest eyebrow', own='rest'),
                 T('Rest today', 1070, 244, 72, 'serif', own='rest'), Para(['Interval Trainer will be here when', 'your voice feels comfortable'], 1070, 296, 30, 34, name='rest lines', own='rest'))
leap_card = flat(R(1040, 364, 1690, 606, 'Leap card', own='leap'), T('For your ear · no singing', 1070, 400, 30, own='leap'), T('Ear Lab\'s Leap', 1070, 463, 64, 'serif', own='leap'),
                 C(1078, 510, 8, 'glyph bead 1'), C(1096, 498, 8, 'glyph bead 2'), T('two notes: name the interval', 1116, 519, 30, own='leap'),
                 Para(['mercurypitch.com/ear-lab,', 'then tap Shape, then Leap'], 1070, 552, 30, 34, name='Leap address', own='leap'))
add('12k 512.5, the three cards', flat(it_card, rest_card, leap_card), 'right')
FILL.append(('12h to 12k, the cards', 'three cards', (130, 96, 1690, 748)))

# ------------------------------------------------------------------ S13 and S14: the tease and the end card
col = [C(480, y, 14, f'column bead {i + 1}') for i, y in enumerate((778, 514, 250))]
hook7 = [T('Why is your comfortable middle', 780, 330, 60, 'serif', name='hook line 1'), T('worth more than your highest note?', 780, 410, 60, 'serif', name='hook line 2')]
m13a = add('13a 518.0, one octave', flat(kick('NEXT TIME'), col[:2], G((684, 778), (684, 514), 2, 'right bracket'), T('an octave · 12', 704, 658, 36),
    T('Books often give a voice type two octaves.', 780, 330, 44)), 'right')
m13b = add('13b 523.5, two octaves and the hook', flat(col, G((684, 778), (684, 250), 2, 'right bracket'), T('2 octaves', 704, 526, 40), hook7), 'right')
RINGS.append(('13b the top bead on "highest"', m13b, (480, 250), 28))
FILL.append(('13, the tease', 'the column with its bracket, beside the hook', (300, 236, 1596, 792)))
endc = flat(R(120, 80, 574, 180, 'lockup'), T('mercurypitch.com/pitch-training', 120, 320, 72, name='the address'), T('Interval Trainer and Leap are free', 120, 395, 44),
            R(1560, 150, 1722, 388, 'the column, small'))
add('14 the end card', endc, 'end')
def col_box(t, t0=524.13, d=1.2):
    u = ease['p2'](min(1, max(0, (t - t0) / d)))
    s_, dx, dy = 1 - 0.55 * u, 1425 * u, 37.5 * u
    return (s_ * 300 + dx, s_ * 250 + dy, s_ * 660 + dx, s_ * 792 + dy)
for t, what, box in ((524.59, 'the lockup as its wipe starts', (120, 80, 574, 180)), (524.99, 'the address as it lands', (120, 269.6, 1236, 334.4)),
                     (525.39, 'the free line as it lands', (120, 364, 868, 404))):
    d = rr(col_box(t), box)
    NOTES.append(f'  (14: the column is {d:.0f} px from {what}, {t})')
    if d < 40:
        FLIGHTS.append(f'14 the column in flight: {d:.0f} px from {what} at {t}')
# the two glyph beads leaving the Leap card for the column (514.20 to 515.80, power2.inOut): where they are when the cards have gone
for t in (514.50, 514.90):
    u = ease['p2']((t - 514.20) / 1.6)
    x = 1087 + (480 - 1087) * u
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
    for name, m, c, reach in RINGS:
        for r in ring(name, m, c, reach):
            print('FAIL ' + r); fails += 1
    print(f'{len(M)} stills, {len(RINGS)} echo rings; flights and pulls checked; {fails} failures')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
