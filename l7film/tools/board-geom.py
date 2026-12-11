#!/usr/bin/env python3
"""The storyboard's geometry, checked: every still the board describes, and every move and pulse at 60 fps.

  python3 -I tools/board-geom.py            every check; exit 1 if anything fails
  python3 -I tools/board-geom.py --tight    also list every clearance from 12 to 16 px
  python3 -I tools/board-geom.py --fill     the frame-fill table only (markdown)
  python3 -I tools/board-geom.py --dump 8f  one still's boxes, in screen px (a name's start)
  python3 -I tools/board-geom.py --moves    each sampled move: its span, its frames, its least clearance

Lesson 7's board (STORYBOARD.md v2.1, HANDOFFS.md v2.1; LEAD-ANSWERS 46, 58, and 83 to 93). It holds their numbers as data
and checks, for each still and for each 1/60 s of each move and pulse:
  - type against the floor (12 px: nothing of a letter below y 828), the frame's margins (x 120 to 1800),
    the hosts' keep-outs and arcs, every stroke and every other type (12 px);
  - a capsule's, a chip's or a panel's own inner margin (12 px);
  - a hatch or a field's band edge under type: only under a plate (the type's box plus 4 px; a pill or a
    panel with its own ground is one), and then the plate, not the type, is what meets them;
  - no type under 30 px, and the essential labels (LEAD-ANSWERS 72) at 48 px or more on screen;
  - the frame-fill table.
The chart's and the guide's faint lines and fills are ground, not strokes, and are not in it. Type boxes are
measured from the film's font files (tools/board_lib.py). A number changed in HANDOFFS.md is changed here
first, and this script is run again. Times are the board clock's (tools/board-cues.json).
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # python3 -I leaves the script's folder off the path
sys.dont_write_bytecode = True                                     # leave no __pycache__ in tools/
import board_lib as B
from board_lib import T, Para, C, G, R, capsule, cap_base, measure, metrics, rr, end_of

FLOOR, LIM, FPS = 840, 12.0, 60
B.HOSTS.update({'right': [(1290, 300, 'l'), (1800, 300, 'l')], 'corners': [(110, 300, 'r'), (1800, 300, 'l')],
                'small': [(100, 240, 'r'), (1820, 240, 'l')], 'end': [(1290, 400, 'r'), (1610, 400, 'l')], None: []})
# LEAD-ANSWERS 72: the labels that are 48 px or more wherever they stand (by item name)
ESSENTIAL = {'middle', 'the ends', 'oo', 'lip trill', 'ng', 'Bass', 'Baritone', 'Tenor', 'Alto', 'Mezzo-soprano', 'Soprano',
             'Easy', 'Workable', 'Effortful', 'Uncomfortable', '9 of 24', 'Merc: lower', 'Tavi: an octave up'}


class Fr:
    """A framing: x' = s x + ox, y' = s y + oy."""

    def __init__(self, s, ox, oy):
        self.s, self.ox, self.oy = s, ox, oy

    def __call__(self, x, y):
        return (self.s * x + self.ox, self.s * y + self.oy)

    def mix(self, other, u):
        return Fr(self.s + (other.s - self.s) * u, self.ox + (other.ox - self.ox) * u, self.oy + (other.oy - self.oy) * u)


def about(s, cx, cy):
    return Fr(s, cx * (1 - s), cy * (1 - s))


class Z(R):
    """A zone of pattern (a hatch): type may not touch it or stand within 12 px of it, but under a plate."""

    def xf(self, f):
        (x0, y0), (x1, y1) = f(self.r[0], self.r[1]), f(self.r[2], self.r[3])
        return Z(x0, y0, x1, y1, self.name, self.own, 0)

    def dist(self, b):
        r = self.r
        dx = max(r[0] - b[2], b[0] - r[2], 0); dy = max(r[1] - b[3], b[1] - r[3], 0)
        return math.hypot(dx, dy) if (dx or dy) else -1.0


F0 = Fr(1, 0, 0)
F_COL = Fr(1.3, -60, -198)                 # about world (200, 660)
F_SIREN = about(1.06, 760, 384)
F_LISTEN = about(1.10, 540, 384)
F_CLIMB = about(1.08, 800, 494)
F_TURN = Fr(1.2, -240, -81.6)              # about world (1200, 408)
F_SING = Fr(1.5, -750, -156)               # about world (1500, 312)
EASE = {'lin': lambda u: u, 'p2': lambda u: 2 * u * u if u < 0.5 else 1 - 2 * (1 - u) ** 2, 'sine': lambda u: 0.5 * (1 - math.cos(math.pi * u)),
        'sineout': lambda u: math.sin(u * math.pi / 2), 'p2out': lambda u: 1 - (1 - u) ** 2, 'p3in': lambda u: u ** 3}
prog = lambda t, t0, d, e='p2': EASE[e](min(1.0, max(0.0, (t - t0) / d)))
lerp = lambda a, b, u: a + (b - a) * u
cap = lambda size, fam='outfit', wt=None: metrics(fam, size, wt)[0]
mid = lambda base, size, fam='outfit': base - cap(size, fam) / 2


def flat(*groups):
    out = []
    for g in groups:
        if g is None:
            continue
        out += flat(*g) if isinstance(g, (list, tuple)) else [g]
    return out


def xf(f, *items):
    return [i.xf(f) for i in flat(*items)]


def plated(t):
    t.plate = True
    return t


def ring_after(t, gap=16, r=24, name='ring timer'):
    """A ring timer: 16 px after the measured end of its line or pill, on the line's middle; r 24, 3 px stroke."""
    x = (t.r[2] + t.out) if isinstance(t, R) else end_of(t)
    y = (t.r[1] + t.r[3]) / 2 if isinstance(t, R) else mid(t.base, t.size, t.fam)
    return C(x + gap + r, y, r, name, w=3)


def pill(text, x0, cy, size=32, h=56, pad=24, wt=None, name=None):
    """A pill with its own ground: its type is plated by it."""
    fr, tx = capsule(text, x0, cy, size, h=h, pad=pad, wt=wt, name=name)
    tx.plate = True
    return [fr, tx]


def check7(items, hosts):
    """Every type box against the floor, the margins, the hosts, every stroke and zone and every other type."""
    bad, tight = [], []
    types = [i for i in items if i.kind == 'type']
    strokes = [i for i in items if i.kind == 'stroke']
    one_text = lambda a, b: a.own and a.own == b.own and str(a.own).startswith('text:')
    for t in types:
        b = t.box()
        if t.size < 29.99:
            bad.append(f'{t.name}: {t.size:.1f} px, under 30')
        if t.name in ESSENTIAL and t.size < 47.9:
            bad.append(f'{t.name}: {t.size:.1f} px, an essential label under 48')
        if not (b[3] <= FLOOR - LIM + 0.01 or b[1] >= FLOOR + LIM):
            bad.append(f'{t.name}: {FLOOR - b[3]:.1f} px over the floor')
        if b[0] < 120 - 0.5 or b[2] > 1800 + 0.5 or b[1] < 40:
            bad.append(f'{t.name}: outside the margins (x {b[0]:.0f} to {b[2]:.0f}, top {b[1]:.0f})')
        for keep, arcs in B.host_boxes(hosts):
            if rr(b, keep) <= 0:
                bad.append(f'{t.name}: inside a host\'s keep-out')
            elif rr(b, arcs) < LIM:
                bad.append(f'{t.name}: {rr(b, arcs):.1f} px from a host\'s arcs')
        for s in strokes:
            if isinstance(s, Z):
                if getattr(t, 'plate', False):
                    continue                                 # its plate (the box plus 4 px, or its capsule's or panel's ground) covers the pattern
                d = s.dist(b)
                if d < LIM - 0.01:
                    bad.append(f'{t.name} to {s.name}: {d:.1f} px, and no plate')
                continue
            if getattr(t, 'plate', False) and s.name.startswith('band edge (field)'):
                continue                                     # the field's band edge runs under its plate
            if isinstance(s, G) and s.own and s.own == t.own:
                continue                                     # its own underline, rule or leader
            d = s.dist(b)
            if s.own and s.own == t.own:                     # its own frame: the inner margin
                if d < LIM - 0.01:
                    bad.append(f'{t.name}: {d:.1f} px inside its own {s.name}')
                elif d < LIM + 4:
                    tight.append((d, f'{t.name} inside its own {s.name}'))
                continue
            if d < LIM - 0.01:
                bad.append(f'{t.name} to {s.name}: {d:.1f} px')
            elif d < LIM + 4:
                tight.append((d, f'{t.name} to {s.name}'))
    for i, a in enumerate(types):
        for b_ in types[i + 1:]:
            if one_text(a, b_):
                continue
            d = rr(a.box(), b_.box())
            if d < LIM - 0.01:
                bad.append(f'{a.name} to {b_.name}: {d:.1f} px')
            elif d < LIM + 4:
                tight.append((d, f'{a.name} to {b_.name}'))
    for s in strokes:
        if isinstance(s, Z) or s.name.startswith(('floor', 'field', 'band edge (field)', 'guide')):
            continue
        for keep, arcs in B.host_boxes(hosts):
            if rr(s.bbox(), keep) <= 0:
                bad.append(f'{s.name}: inside a host\'s keep-out')
    return bad, sorted(tight)


def least(items, hosts):
    """The least clearance of any type box in a frame: to a stroke, to other type, to the floor, to a host's arcs."""
    out = 1e9
    types = [i for i in items if i.kind == 'type']
    for t in types:
        b = t.box()
        out = min(out, FLOOR - b[3])
        for s in items:
            if s.kind != 'stroke' or isinstance(s, Z) or (s.own and s.own == t.own):
                continue
            if getattr(t, 'plate', False) and s.name.startswith('band edge (field)'):
                continue
            out = min(out, s.dist(b))
        for o in types:
            if o is not t and not (t.own and t.own == o.own and str(t.own).startswith('text:')):
                out = min(out, rr(b, o.box()))
        for keep, arcs in B.host_boxes(hosts):
            out = min(out, rr(b, arcs))
    return out


M, MOVES, FILL, NOTES = [], [], [], []


def add(name, items, hosts=None):
    M.append((name, flat(items), hosts))
    return M[-1]


def move(name, t0, t1, fn):
    """A move or a pulse, sampled every 1/60 s: fn(t) -> (items, hosts)."""
    MOVES.append((name, t0, t1, fn))


def pulse(name, t0, fn, k=1.2, d_up=0.15, d_back=0.6):
    """A counted pulse: up over 0.15 s and back over 0.6 s. fn(k) -> (items, hosts) with the pulsed things scaled k."""
    def at(t):
        u = (t - t0) / d_up if t < t0 + d_up else 1 - (t - t0 - d_up) / d_back
        return fn(1 + (k - 1) * max(0.0, min(1.0, u)))
    move('pulse ' + name, t0, t0 + d_up + d_back, at)


# ---------------------------------------------------------------- the column (HANDOFFS § The column)
def y_of(foot, h):
    return lambda n: foot - h * n


def column(xL, w, foot, h, words=48, band=True, hatch=True, field=None, name='column'):
    """The column at a place: its outline, the band's two edges, the two hatched ends, its two words (their size in
    world px; None for none); field = (x0, x1): the band's edges and the ends' hatch run on across the field."""
    y = y_of(foot, h)
    out = [R(xL, y(24), xL + w, foot, name=name + ' outline')]
    if band:
        out += [G((xL, y(6)), (xL + w, y(6)), 2, name + ' band foot edge'), G((xL, y(18)), (xL + w, y(18)), 2, name + ' band top edge')]
    if hatch:
        out += [Z(xL, y(24), xL + w, y(18), name='hatch (top end)'), Z(xL, y(6), xL + w, foot, name='hatch (foot end)')]
    if field:
        x0, x1 = field
        out += [G((x0, y(6)), (x1, y(6)), 2, 'band edge (field) foot'), G((x0, y(18)), (x1, y(18)), 2, 'band edge (field) top'),
                Z(x0, y(24), x1, y(18), name='hatch (field, top end)'), Z(x0, y(6), x1, foot, name='hatch (field, foot end)')]
    if words:
        c = 0.705 * words / 2
        out += [T('middle', xL - 16, y(12) + c, words, align='r'), T('the ends', xL - 16, y(21) + c, words, align='r')]
    return out


TUNE = [7, 7, 14, 14, 16, 16, 14]


def slice_(xL, w, foot, h, n0=7, r=9, frame_=True, beads=True, top=None, bot=None):
    """The slice: seven beads on their lines, and the gold frame, 3 px centred 2 px outside the column."""
    y = y_of(foot, h)
    out = []
    if beads:
        dx = w / 8
        out += [C(xL + dx * (i + 1), y(n - 7 + n0), r, f'tune bead {i + 1}') for i, n in enumerate(TUNE)]
    if frame_:
        out.append(R(xL - 2, y(top if top is not None else n0 + 9), xL + w + 2, y(bot if bot is not None else n0), name='gold frame', out=1.5))
    return out


def hill(x0, v, y0, y1, w=5, name='hill', upto=6.0):
    """A siren's path: up in 2.8 s, level 0.4 s, down in 2.8 s; drawn up to `upto` seconds."""
    pts = [(0, y0), (2.8, y1), (3.2, y1), (6.0, y0)]
    out = []
    for (ta, ya), (tb, yb) in zip(pts, pts[1:]):
        if upto <= ta:
            break
        te = min(tb, upto)
        ye = ya + (yb - ya) * (te - ta) / (tb - ta)
        out.append(G((x0 + v * ta, ya), (x0 + v * te, ye), w, f'{name} {len(out) + 1}'))
    return out


def hill_at(x0, v, y0, y1, t):
    """The head's place on a siren's path at t seconds of its 6."""
    t = max(0.0, min(6.0, t))
    y = y0 + (y1 - y0) * (t / 2.8) if t < 2.8 else y1 if t <= 3.2 else y1 + (y0 - y1) * (t - 3.2) / 2.8
    return (x0 + v * t, y)


# ================================================================== S1, the cold open (column at C0)
C0 = dict(xL=300, w=360, foot=778, h=22)
W1 = 48 / 1.3                                    # the two words in S1: 48 px at F-col
bracket0 = G((684, 250), (684, 778), 2, '2-octave bracket')
ticks0 = [G((678, y), (690, y), 2, f'bracket tick {i + 1}') for i, y in enumerate((778, 514, 250))]
beads0 = [C(480, y, 14, f'octave bead {i + 1}') for i, y in enumerate((778, 514, 250))]
lab2 = T('2 octaves', 704, 526, 40)
lab24 = T('2 octaves · 24 semitones', 704, 526, 40)
whole = T('the whole tune: 9 of 24 semitones', 704, 526, 40, name='9 of 24')
kick = lambda text: T(text, 120, 110, 30, 'mono', name='kicker')
belief1 = [T('more notes = a better singer?', 860, 360, 48, own='b1'), G((860, 374), (1487, 374), 3, 'her dashes', own='b1')]
tune_tag = T('“Twinkle, Twinkle”', 890, 180, 36)
p_most = pill('Most of it', 930, 262); p_less = pill('Less than half', 930, 336)
tag_most = T('most of it?', p_most[0].r[2] + 18, cap_base(262, 32), 32)
fair = T('a fair guess', p_most[0].r[2] + 18, cap_base(262, 32), 32)
check_less = C(930 - 19.5, 336, 11, 'pill check')
ycw = T('you choose where', 890, 410, 48, 'serif')
chip1 = [R(756, 690, 1156, 806, name='chip panel', own='chip', out=1.5), T('comfortable middle:', 776, 736, 36, own='chip', name='chip line 1'),
         T('where singing feels easiest', 776, 780, 30, own='chip', name='chip line 2')]
hook = [T('Why is your comfortable middle', 960, 130, 60, 'serif', 'c', own='text:hook', name='hook line 1'),
        T('worth more than your highest note?', 960, 200, 60, 'serif', 'c', own='text:hook', name='hook line 2')]
col_f0 = column(**C0, words=None, band=False, hatch=False)                       # frame 0's look: rows and bands are ground
col_lines = lambda words=W1, dim=False: column(**C0, words=None if dim else words, band=not dim, hatch=not dim)

add('1a 3.6, frame 0 with her belief (F0)', flat(kick('FIND YOUR PITCH · LESSON 07'), belief1, col_f0, bracket0, beads0, lab2), 'right')
move('1a the top bead on "more" (1.64)', 1.64, 2.39, lambda t: (flat(kick('FIND YOUR PITCH · LESSON 07'), col_f0, bracket0, beads0[:2],
     C(480, 250, 14 * (1 + 0.2 * max(0, 1 - abs((t - 1.79) / 0.6) if t > 1.79 else (t - 1.64) / 0.15)), 'octave bead 3'),
     C(480, 250, 14 + 14 * min(1, (t - 1.64) / 0.5), 'echo ring', w=2), lab2), 'right'))
move('1b the push F0 to F-col (4.31 to 5.61)', 4.31, 5.61, lambda t: (flat(belief1, xf(F0.mix(F_COL, prog(t, 4.31, 1.3)), col_f0, bracket0, beads0, lab2)), 'right'))
def beads_slide(t):
    its = []
    for i in range(3):
        u = prog(t, 6.29 + 0.08 * i, 0.6)
        y = (778, 514, 250)[i]
        its.append(C(lerp(480, 684, u), y, lerp(14, 5, u), f'octave bead {i + 1}'))
    return (flat(belief1, tune_tag, xf(F_COL, col_f0, bracket0, lab2, its)), 'right')
move('1b the three beads slide to the bracket (6.29 to 7.05)', 6.29, 7.05, beads_slide)
# LEAD-ANSWERS 152, 1: on "type," "2 octaves" pulses 1.2 about its left baseline, the band closed, no word or hatch yet
pulse('1c "2 octaves" on "type," (9.005)', 9.005, lambda k: (flat(belief1, tune_tag, xf(F_COL, column(**C0, words=None, band=True, hatch=False), bracket0, ticks0,
      T('2 octaves', 704, 526, 40 * k, name='2 octaves'))), 'right'), 1.2)
add('1c 14.5, the lines, the band and its two words (F-col)', flat(belief1, tune_tag, xf(F_COL, col_lines(), bracket0, ticks0, lab24)), 'right')   # both words up by 13.71 (LEAD-ANSWERS 150, item 11)
m1d = flat(tune_tag, p_most, p_less, ring_after(p_less[0]), xf(F_COL, col_lines(), bracket0, ticks0, lab24))
add('1d 19.8, the predict (F-col)', m1d, 'right')
for nm, t0, pl in (('"Most of it" (16.43)', 16.43, p_most), ('"Less than half" (17.50)', 17.50, p_less)):
    def f(k, pl=pl, t0=t0):
        c = pl[0].centre()
        other = [] if pl is p_most else p_most
        return (flat(tune_tag, belief1 if t0 < 15.8 else None, other, pl[0].about(c, k), plated(pl[1].about(c, k)), xf(F_COL, col_lines(), bracket0, ticks0, lab24)), 'right')
    pulse('1c the pill ' + nm, t0, f, 1.08)
add('1e 21.5, her guess on the first pill (F-col)', flat(tune_tag, p_most, p_less, tag_most, xf(F_COL, col_lines(), bracket0, ticks0, lab24)), 'right')
add('1f 26.4, the tune drawn (F-col)', flat(tune_tag, p_most, p_less, tag_most, xf(F_COL, col_lines(), bracket0, ticks0, lab24, slice_(**C0, frame_=False))), 'right')
def close(t):
    u = prog(t, 28.10, 0.8)
    return (flat(tune_tag, p_most, p_less, fair, check_less, xf(F_COL, col_lines(), bracket0, ticks0, lab24, slice_(**C0, top=lerp(24, 16, u), bot=lerp(0, 7, u)))), 'right')
move('1g the gold frame closes (28.10 to 28.90)', 28.10, 28.90, close)
add('1g 31.0, the slice and its count (F-col)', flat(tune_tag, p_most, p_less, fair, check_less, xf(F_COL, col_lines(), bracket0, ticks0, whole, slice_(**C0))), 'right')
def slide(t):
    up = 6 * (prog(t, 35.85, 0.575) - prog(t, 36.825, 0.575))                   # lines above where it was sung
    lift_ = 6 * (prog(t, 35.59, 0.2, 'lin') - prog(t, 37.40, 0.2, 'lin')) / 22  # the 6 px lift, in lines
    return (flat(ycw if t >= 35.80 else None, xf(F_COL, col_lines(), bracket0, ticks0, whole, slice_(**C0, n0=7 + up + lift_))), 'right')
move('1h the slice lifts, slides up six lines and comes back (35.59 to 37.60)', 35.59, 37.60, slide)
move('1i the pull F-col to F0 (37.60 to 38.80)', 37.60, 38.80, lambda t: (flat(ycw if t < 37.70 else None, xf(F_COL.mix(F0, prog(t, 37.60, 1.2)), column(**C0, words=None), bracket0, ticks0, slice_(**C0))), 'right'))   # zones full to 38.95 (LEAD-ANSWERS 85)
add('1i 41.9, the chip by Merc (F0)', flat(chip1, col_lines(dim=True), bracket0, ticks0, slice_(**C0)), 'right')   # "you choose where" out 37.40 to 37.70 (LEAD-ANSWERS 150, item 7)
add('1j 45.0, the hook (F0)', flat(hook, chip1, col_lines(dim=True), bracket0, ticks0, slice_(**C0)), 'right')
move('1j the top tick on "highest" (44.20)', 44.20, 44.95, lambda t: (flat(hook, chip1, col_lines(dim=True), bracket0, ticks0, slice_(**C0),
     C(684, 250, 6 + 6 * min(1, (t - 44.20) / 0.5), 'echo ring', w=2)), 'right'))
FILL.append(('1c to 1h, the predict, the tune and the slice (F-col)', 'the column with its two words, its bracket and label, and the pills',
             (xf(F_COL, T('the ends', 284, 329, W1, align='r'))[0].box()[0], 127, end_of(xf(F_COL, whole)[0]), 813.4)))

# ---------------------------------------------------------------- S2, the title; S1 to S2 and S2 to S3
title = [T('Slides, sirens and your range', 960, 360, 120, 'serif', 'c', name='the title'), T('Find Your Pitch · Lesson 07', 960, 460, 48, align='c')]
staff = [G((0, 584 + 28 * i), (1920, 584 + 28 * i), 2, f'staff line {i + 1}') for i in range(5)]
add('2 47.8, the title under the hook', flat(hook, title, staff), None)
bez = lambda p, u: tuple(sum(c * q[k] for c, q in zip(((1 - u) ** 3, 3 * (1 - u) ** 2 * u, 3 * (1 - u) * u * u, u ** 3), p)) for k in (0, 1))
ARRIVE = ((345, 624), (560, 430), (900, 520), (1060, 640))                       # the note, S1 to S2
FLIGHT = ((1060, 640), (900, 420), (600, 480), (480, 624))                       # and back, S2 to S3
def arrive(t):
    u = prog(t, 46.00, 0.9, 'sineout')
    x, y = bez(ARRIVE, u)
    return (flat(hook, title if t >= 46.76 else None, staff if t >= 46.505 else None, C(x, y, lerp(9, 22, prog(t, 46.60, 0.3, 'lin')), 'the note')), None)
move('1k to 2 the note flies to the staff (46.00 to 46.90)', 46.00, 46.90, arrive)
def flight(t):
    u = prog(t, 49.25, 1.0, 'sineout')
    x, y = bez(FLIGHT, u)
    return (flat(kick('BY THE END') if t >= 50.12 else None, column(**C0, words=None, band=False, hatch=False), C(x, y, lerp(22, 12, prog(t, 49.95, 0.3, 'lin')), 'the note')), 'corners')
move('2 to 3a the note flies back to the column (49.25 to 50.25)', 49.25, 50.25, flight)
NOTES.append(f'  (S1 to S2: at the cut, 46.505, the note is at ({bez(ARRIVE, EASE["sineout"](0.505 / 0.9))[0]:.0f}, {bez(ARRIVE, EASE["sineout"](0.505 / 0.9))[1]:.0f}))')
NOTES.append(f'  (S2 to S3: at the cut, 50.105, the note is at ({bez(FLIGHT, EASE["sineout"](0.855))[0]:.0f}, {bez(FLIGHT, EASE["sineout"](0.855))[1]:.0f}))')

# ---------------------------------------------------------------- S3, the promise (the column as plain lines)
col_plain = column(**C0, words=None, band=False, hatch=False)
prom = [T('warm up: one gentle siren', 760, 300, 44), T('start to find your comfortable middle', 760, 380, 44), T('voice types: what they can and can’t tell you', 760, 460, 44)]
# drawn as chapter 5's bands open (LEAD-ANSWERS 150, item 3): two sides, soft ends, no top or foot edge
six = [G((x, 630 - 22 * i), (x, 762 - 22 * i), 2, f'small outline {i + 1} ' + side) for i in range(6) for x, side in ((820 + 110 * i, 'left'), (890 + 110 * i, 'right'))]
add('3c 58.6, the promise complete', flat(kick('BY THE END'), prom, col_plain, six, C(480, 624, 12, 'the note')), 'corners')
def glide3(t):
    u = prog(t, 52.38, 0.65, 'sine') - prog(t, 53.13, 0.65, 'sine')
    return (flat(kick('BY THE END'), prom[:2], col_plain, C(480, 624 - 198 * u, 12, 'the note')), 'corners')   # both at ink-2 from 50.22 (LEAD-ANSWERS 156, 2)
move('3a the note glides up nine lines and back (52.38 to 53.78)', 52.38, 53.78, glide3)
FILL.append(('3, the promise', 'the column, three labels and six outlines', (300, 250, end_of(prom[2]), 778)))

# ---------------------------------------------------------------- S4, the recall
q4 = T('A higher note: what are your vocal folds doing?', 960, 190, 56, 'serif', 'c', name='the recall\'s question')
a4 = T('longer and tighter: faster', 960, 192, 64, 'serif', 'c', name='the recall\'s answer')
folds = lambda k=1.0: R(1210, 440 - 170 * k, 1550, 440 + 170 * k, name='the folds')
flab = T('vocal folds, from above', 1380, 700, 30, align='c')
add('4c 68.0, the question and its ring', flat(kick('FROM LESSON 3'), q4, ring_after(q4), flab, col_plain, folds(), C(480, 470, 12, 'the note')), 'corners')
add('4d 72.0, the answer; the folds stretched', flat(kick('FROM LESSON 3'), a4, flab, col_plain, folds(1.25), C(480, 470, 12, 'the note')), 'corners')
move('4b the note hops up seven lines (64.02 to 64.42)', 64.02, 64.42, lambda t: (flat(kick('FROM LESSON 3'), q4, col_plain,   # the question at ink-2 from 62.52 (LEAD-ANSWERS 156, 2)
     C(480 + 30 * math.sin(math.pi * prog(t, 64.02, 0.4, 'lin')), 624 - 154 * prog(t, 64.02, 0.4, 'p2'), 12, 'the note')), 'corners'))
move('4d the folds stretch (69.31 to 70.61)', 69.31, 70.61, lambda t: (flat(kick('FROM LESSON 3'), q4 if t < 69.80 else a4, flab, col_plain,
     folds(lerp(1, 1.25, prog(t, 69.31, 1.3))), C(480, 470, 12, 'the note')), 'corners'))
FILL.append(('4, the recall', 'the column and the folds under the question', (300, 148, 1550, 778)))

# ================================================================== S5, S6: the chart at P1
P1 = dict(xL=360, w=220, foot=648, h=22)
FX0, FX1, V1 = 580, 1660, 180
chart = lambda field=True, words=48: column(**P1, words=words, field=(FX0, FX1) if field else None)
hill1 = lambda w=5, upto=6.0, name='hill': hill(FX0, V1, 494, 296, w, name, upto)
chip_siren = capsule('siren: one smooth glide, up and back down', 603, 730, 36, h=62, pad=16)
no_steps = T('no steps', 660, 357, 36)
turn_br = G((1120, 296), (1120, 252), 2, 'the turn\'s bracket')
# LEAD-ANSWERS 151, item 4: the bracket (its stalk) has 10 px end ticks, and "turns round here" stands inside the band,
# no plate: 12 px under the band's top edge, 23 px over the falling line
turn_ticks = lambda c=(1120, 274), k=1: [G((c[0] + k * (1115 - c[0]), c[1] + k * (y - c[1])), (c[0] + k * (1125 - c[0]), c[1] + k * (y - c[1])), 2, f'the turn\'s bracket, {nm} tick') for y, nm in ((252, 'top'), (296, 'foot'))]
TURN = (1200, 292)
turns = T('turns round here', *TURN, 36)
never = plated(T('never the whole range', 620, 197, 36))
stanza = [T('gentle', 1120, 380, 30, align='c'), T('about speaking volume', 1120, 424, 30, align='c'), T('only as high as is easy', 1120, 468, 30, align='c')]
care5 = [R(440, 690, 1480, 822, name='care card', own='care', out=2), T('Sore, hoarse or unwell today? Just listen along.', 516, 738, 34, wt=700, own='care', name='comfort line'),
         T('Lesson 3’s care lines still apply: stop if your voice feels scratchy or hoarse.', 472, 794, 30, wt=500, own='care', name='Lesson 3\'s care line')]
def opening(t):
    u = prog(t, 73.59, 1.2)
    xL, w, foot = lerp(300, 360, u), lerp(360, 220, u), lerp(778, 648, u)
    words = [T('middle', xL - 16, foot - 264 + 16.9, 48, align='r'), T('the ends', xL - 16, foot - 462 + 16.9, 48, align='r')] if t >= 74.49 else []
    return (flat(column(xL, w, foot, 22, words=None), words, G((xL + w, foot), (lerp(660, 1150, u), foot), 1, 'field foot line'), folds(lerp(1.25, 1, u)), flab if t < 73.40 else None,
                 a4 if t < 73.50 else None, C(lerp(480, 470, u), lerp(470, 494, u), 12, 'the note')), 'corners')
move('5a the chart opens (73.59 to 74.79)', 73.59, 74.79, opening)
add('5b 77.5, the chart, the folds gone, the chip', flat(chip_siren, chart(field=False), C(470, 494, 10, 'the note')), 'corners')
def folds_stretch5(t):
    u = prog(t, 74.99, 0.8, 'sine') - prog(t, 75.79, 0.8, 'sine')
    return (flat(chart(field=False), folds(1 + 0.25 * u), C(470, 494 - 198 * u, 10, 'the note')), 'corners')
move('5b the folds stretch and ease back; the note glides with them (74.99 to 76.59)', 74.99, 76.59, folds_stretch5)
move('5b the note slides out to the field\'s edge (78.47 to 79.07)', 78.47, 79.07, lambda t: (flat(chip_siren, chart(field=False), C(lerp(470, 580, prog(t, 78.47, 0.6)), 494, 10, 'the note')), 'corners'))
def siren_push(t):
    f = F0.mix(F_SIREN, prog(t, 80.445, 6.0, 'lin'))
    ts = t - 80.445
    return (flat(chip_siren, xf(f, chart(), hill1(upto=ts), C(*hill_at(FX0, V1, 494, 296, ts), 10, 'the head'))), 'corners')
move('5c the siren under its push, F0 to F-siren (80.445 to 86.445)', 80.445, 86.445, siren_push)
move('5d the pull F-siren to F0 (86.75 to 87.95)', 86.75, 87.95, lambda t: (flat(chip_siren if t < 87.05 else None, xf(F_SIREN.mix(F0, prog(t, 86.75, 1.2)), chart(), hill1(4))), 'corners'))
m5d = flat(chart(), hill1(4), no_steps, turn_br, turn_ticks(), turns)
add('5d 92.0, "no steps" and "turns round here"', m5d, 'corners')
pulse('5d the bracket and "turns round here" on "purpose?" (92.63)', 92.63, lambda k: (flat(chart(), hill1(4), no_steps, G((1120, 252 + 44 * k), (1120, 252), 2, 'the turn\'s bracket'),
      turn_ticks(c=(1120, 252), k=k), T('turns round here', 1120 + (TURN[0] - 1120) * k, 252 + (TURN[1] - 252) * k, 36 * k)), 'corners'), 1.08)
# LEAD-ANSWERS 136: "no steps" and "turns round here" with its bracket leave on "a" and "siren" (94.95, 95.12), before
# "never the whole range" lands on "whole" (96.84), so the two never stand on the hatch's one row together
add('5e 97.5, "never the whole range"; the care card', flat(care5, chart(), hill1(4), never), 'corners')
add('5f 105.0, the stanza and the care card', flat(care5, chart(), hill1(4), never, stanza), 'corners')
FILL.append(('5c, the siren (F-siren)', 'the chart with its two words', (xf(F_SIREN, T('the ends', 344, 203, 48, align='r'))[0].box()[0], F_SIREN(0, 120)[1], F_SIREN(FX1, 0)[0], F_SIREN(0, 648)[1])))

# ---------------------------------------------------------------- S6 (hosts at Small)
KEYB = 757
key = lambda tick=False: flat(G((240, 740), (360, 740), 10, 'key sample "oo"'), T('oo', 388, KEYB, 48),
                              G((500, 740), (620, 740), 20, 'key sample, the lip trill'), T('lip trill', 648, KEYB, 48),
                              G((840, 740), (960, 740), 24, 'key sample "ng"'), T('ng', 988, KEYB, 48))
# the workbench: small, and grown about its lower-right corner. LEAD-ANSWERS 151, item 8: S6 draws the whole workbench
# WB_DY lower while it is small (18 (1 - u) at the grow's u), clear of the band's lower edge at F-listen (y 529.2); the
# kit's small panel is y 524 to 700
WB_DY = 18
WB_S, WB_L = (1240, 524 + WB_DY, 1700, 700 + WB_DY), (700, 220, 1700, 700)
wb = lambda r=WB_S: R(*r, name='workbench panel', own='wb', out=2)
wbt = lambda *a, **k: plated(T(*a, own='wb', **k))
# LEAD-ANSWERS 109 and 131: the drawings are one group that scales with the panel (1 + u), so a grown drawing is the
# small one at twice its size, about the point WB_C that centres `b14`'s pair (the side view and the lips at its right)
# in the grown panel: 2 x the pair's centre less the panel's centre, (1732, 764). The type comes and goes on its own once
# the panel has landed. `b13` (LEAD-ANSWERS 130): the lips leave with "brrr" in the small panel, the panel grows with
# nothing in it, and the side view draws on at its grown size; `b14`: the side view, and the lips that come back at its
# right as it grows (LIPS_R). The kit's numbers (assets/lib/bench.js L.BENCH), as HANDOFFS § The workbench has them.
LIPS_S, SIDE_S, LIPS_R = (1262, 537, 1442, 687), (1262, 537, 1462, 687), (1490, 537, 1670, 687)
_pair = (min(SIDE_S[0], LIPS_R[0]), min(SIDE_S[1], LIPS_R[1]), max(SIDE_S[2], LIPS_R[2]), max(SIDE_S[3], LIPS_R[3]))
WB_C = (2 * (_pair[0] + _pair[2]) / 2 - (WB_L[0] + WB_L[2]) / 2, 2 * (_pair[1] + _pair[3]) / 2 - (WB_L[1] + WB_L[3]) / 2)
assert WB_C == (1732, 764), WB_C
big = lambda b, s=2: tuple(WB_C[i % 2] - s * (WB_C[i % 2] - v) for i, v in enumerate(b))
WB_X = big(SIDE_S)[2] + 12                                                         # the grown type: 12 px right of the side view's box (1204)
# item 9: the side view centred in the small panel while it holds one drawing (x 1370 to 1570): SIDE_DX in the group's
# own px, so s x SIDE_DX on screen at the grow's scale s
SIDE_DX = 108
sh = lambda b, dx=0, dy=0: (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)
at_u = lambda b, u, dx=0: sh(big(sh(b, dx), 1 + u), 0, WB_DY * (1 - u))            # a drawing's box at the grow's u
lips_s = [wb(), R(*at_u(LIPS_S, 0), name='the lips'), wbt('brrr', 1480, 624 + WB_DY, 36)]
side_s = [wb(), R(*at_u(SIDE_S, 0, SIDE_DX), name='the side view')]
side_l = [wb(WB_L), R(*big(SIDE_S), name='the side view'), wbt('as in “sing”', WB_X, 350, 44), wbt('soft palate:', WB_X, 470, 44),
          plated(Para(['the back of the roof', 'of your mouth'], WB_X, 524, 36, 44, own='wb', name='the soft palate\'s gloss'))]
both_l = [wb(WB_L), R(*big(LIPS_R), name='the lips'), R(*big(SIDE_S), name='the side view'), wbt('partly closed', 1200, 660, 44, align='c')]
ask_l = [wb(WB_L), C(880, 460, 90, 'the "?" ring', own='qm', w=3), wbt('do they help singers?', 1010, 450, 64), wbt('studies that test singers: still few', 1010, 530, 36)]
p_chg = pill('The line changes', 660, 580); p_same = pill('The same line', 660, 652)
one_line = T('one line · three sounds', 240, 692, 36)
add('6c 114.5, the key and the lips', flat(key(), lips_s, chart(), hill1(4)), 'small')
add('6d 117.7, the predict', flat(key(), lips_s, p_chg, p_same, ring_after(p_same[0]), chart(), hill1(4)), 'small')
for nm, t0, pl in (('"The line changes" (115.03)', 115.03, p_chg), ('"The same line" (115.73)', 115.73, p_same)):
    def f(k, pl=pl):
        c = pl[0].centre()
        return (flat(key(), lips_s, p_chg if pl is p_same else None, pl[0].about(c, k), plated(pl[1].about(c, k)), chart(), hill1(4)), 'small')
    pulse('6d the pill ' + nm, t0, f, 1.08)
def trill_push(t):
    f = F0.mix(F_LISTEN, prog(t, 119.035, 6.0, 'lin'))
    ts = t - 119.035
    return (flat(key(), lips_s, p_chg, p_same, xf(f, chart(), hill1(4), hill1(10, ts, 'the dashes'), C(*hill_at(FX0, V1, 494, 296, ts), 10, 'the head'))), 'small')
move('6e the lip trill under its push, F0 to F-listen (119.035 to 125.035)', 119.035, 125.035, trill_push)
def grow(t0, t1_unused, a, b, content):
    def at(t):
        u = prog(t, t0, (t1_unused - t0) if t1_unused else 0.8)
        r = tuple(lerp(p, q, u) for p, q in zip(a, b))
        g = u if a == WB_S else 1 - u                                              # the grow's u: the drawings at 1 + g
        return (flat(key(), wb(r), content(t, g)), 'small')
    return at
# LEAD-ANSWERS 151, item 2: the side view draws on with the grow, outline first, scaling with the panel
move('6g the workbench grows over the dimmed chart, the side view drawing on in it (126.70 to 127.50)', 126.70, 127.50, grow(126.70, 0, WB_S, WB_L, lambda t, g: [R(*at_u(SIDE_S, g), name='the side view')]))
move('6g the side view\'s inner lines draw on (127.50 to 128.90; LEAD-ANSWERS 158)', 127.50, 128.90, lambda t: (flat(key(), wb(WB_L), R(*big(SIDE_S), name='the side view')), 'small'))
add('6g 133.5, the side view, large (F-listen; the chart dimmed, its words hidden)', flat(key(), side_l), 'small')
move('6g the workbench eases back (135.30 to 135.96), the side view to the small panel\'s centre; the chart up from 135.50', 135.30, 135.96, grow(135.30, 135.96, WB_L, WB_S, lambda t, g: [R(*at_u(SIDE_S, g, SIDE_DX * (1 - g)), name='the side view')] + (xf(F_LISTEN, chart(), hill1(10, 6, 'the dashes')) if t >= 135.50 else [])))
def ng_held(t):
    ts = t - 135.955
    return (flat(key(), side_s, xf(F_LISTEN, chart(), hill1(10, 6, 'the dashes'), hill1(24.5, ts, 'the pair'), C(*hill_at(FX0, V1, 494, 296, ts), 10, 'the head'))), 'small')
move('6h "ng" drawn at F-listen (135.955 to 141.955)', 135.955, 141.955, ng_held)
move('6i the pull F-listen to F0 (142.26 to 143.46)', 142.26, 143.46, lambda t: (flat(key(), side_s, xf(F_LISTEN.mix(F0, prog(t, 142.26, 1.2)), chart(), hill1(24.5, 6, 'three strokes'))), 'small'))
m6i = flat(key(), one_line, side_s, chart(), hill1(24.5, 6, 'three strokes'))
add('6i 147.0, the key and "one line · three sounds"', m6i, 'small')
def key_pulse(k):
    out = [G((240, 740), (360, 740), 10, 'key sample "oo"'), T('oo', 388, KEYB, 48), one_line]
    for x0, x1, w, nm, tx in ((500, 620, 20, 'key sample, the lip trill', 'lip trill'), (840, 960, 24, 'key sample "ng"', 'ng')):
        cx = (x0 + x1 + 28 + measure(tx, 'outfit', 48)[0]) / 2
        sx = lambda x: cx + k * (x - cx)
        out += [G((sx(x0), 740), (sx(x1), 740), w * k, nm), T(tx, sx(x1 + 28), 740 + k * (KEYB - 740), 48 * k)]
    return (flat(out, side_s, chart(), hill1(24.5, 6, 'three strokes')), 'small')
pulse('6i the key\'s second and third entries on "those" (147.97)', 147.97, key_pulse, 1.08)
# the side view leaves the small panel's centre in the grow's first 0.5 s; the lips come in at its right after it (149.50 to 149.80)
move('6j the workbench grows again (149.00 to 149.80)', 149.00, 149.80, grow(149.00, 0, WB_S, WB_L, lambda t, g: [R(*at_u(SIDE_S, g, SIDE_DX * (1 - prog(t, 149.00, 0.5))), name='the side view')] + ([R(*at_u(LIPS_R, g), name='the lips')] if t >= 149.50 else [])))
add('6j 156.0, both drawings and "partly closed" (the chart dimmed)', flat(key(), one_line, both_l), 'small')
add('6k 166.0, the open question (the chart dimmed)', flat(key(), one_line, ask_l), 'small')
pulse('6k the "?" on "open." (161.09)', 161.09, lambda k: (flat(key(), one_line, wb(WB_L), C(880, 460, 90 * k, 'the "?" ring', own='qm', w=3), ask_l[2]), 'small'), 1.08)
FILL.append(('6e and 6h, the two sounds (F-listen)', 'the chart over the key and the workbench', (xf(F_LISTEN, T('the ends', 344, 203, 48, align='r'))[0].box()[0], F_LISTEN(0, 120)[1], F_LISTEN(FX1, 0)[0], 770)))
FILL.append(('6g, 6j and 6k, the workbench grown', 'the panel with its drawings', WB_L))

# ---------------------------------------------------------------- S7, the column alone (P3)
P3 = dict(xL=520, w=414, foot=727, h=25.3)
col3 = column(**P3)
rb = lambda top=120, foot=727: [G((962, top), (962, foot), 2, 'the range\'s bracket'), C(962, top, 8, 'end bead, top'), C(962, foot, 8, 'end bead, foot')]
r1 = T('range: lowest note to highest', 990, 380, 40); r2 = T('2 octaves: a guide, not a rule', 990, 440, 36)
chip_range = capsule('range', 990, 424, 30, h=54, pad=14)
study7 = T('one study · repeated recordings', 990, 330, 32); varied = T('varied by several semitones', 990, 520, 36)
chip_ill = capsule('illustration', 990, 594, 30, h=54, pad=14)
ghosts = [G((952, 120 + d), (972, 120 + d), 2, f'ghost tick, top {d:+.0f}') for d in (-50.6, -25.3, 25.3, 50.6)] + [G((952, 727 + d), (972, 727 + d), 2, f'ghost tick, foot {d:+.0f}') for d in (-50.6, -25.3, 25.3, 50.6)]
def to_p3(t):
    u = prog(t, 169.25, 1.2)
    xL, w, foot, h = lerp(360, 520, u), lerp(220, 414, u), lerp(648, 727, u), lerp(22, 25.3, u)
    return (flat(key() if t < 169.35 else None, column(xL, w, foot, h)), 'small')
move('7b the column grows to P3 (169.25 to 170.45)', 169.25, 170.45, to_p3)
add('7c 179.5, the range and its two labels', flat(col3, rb(), r1, r2), 'small')
add('7d 190.9, the drift with every ghost tick', flat(col3, rb(), chip_range, study7, varied, chip_ill, ghosts), 'small')
def drift(t):
    # LEAD-ANSWERS 151, item 1 (range.js L.RANGE): a range that moves. The foot's visits start 0.5 s after the top's;
    # in five visits both ends move the same way
    seq_t = (0, 25.3, 50.6, 25.3, 0, -50.6, 0, -25.3, 0)
    seq_f = (0, 25.3, 50.6, 25.3, 0, -25.3, -50.6, 0, 0)
    def pos(seq, lag):
        k = max(0.0, (t - 181.19 - lag) / 1.2)
        a, b = int(k), k - int(k)
        return lerp(seq[min(a, 8)], seq[min(a + 1, 8)], EASE['sine'](min(1, b / (0.95 / 1.2))))   # 0.95 s of travel, 0.25 s of rest
    return (flat(col3, rb(120 + pos(seq_t, 0), 727 + pos(seq_f, 0.5)), chip_range, chip_ill, study7 if t >= 182.76 else None, varied if t >= 189.46 else None, ghosts), 'small')
move('7d the bracket\'s ends drift (181.19 to 190.79)', 181.19, 190.79, drift)
FILL.append(('7c to 7d, the range', 'the column with its two words, its bracket and labels', (320.5, 69, end_of(r1), 778)))

# ---------------------------------------------------------------- S8, the gauge and the climb (P4)
P4 = dict(xL=420, w=280, foot=758, h=22)
G0, GW = 720, 700
fill = lambda n: 0.12 + 0.88 * ((n - 8) / 16) ** 2
tx_ = lambda n: G0 + GW * fill(n); ty_ = lambda n: 758 - 22 * n
col4 = column(**P4)
gauge = [R(G0, 120, G0 + GW, 144, name='the gauge\'s bar'),      # stroked inside y 120 to 144 (LEAD-ANSWERS 90): no outside stroke
         T('less', G0, 100, 30), T('push', G0 + GW / 2, 100, 36, align='c'), T('more', G0 + GW, 100, 30, align='r'),
         T('illustration: the shape, not measurements', G0, 188, 30, 'inter', name='the gauge\'s print')]
trace = lambda upto=24: [G((tx_(n), ty_(n)), (tx_(n + 1), ty_(n + 1)), 3, f'trace {n}') for n in range(int(upto))] + [C(tx_(n), ty_(n), 5, f'dot {n}') for n in range(int(upto) + 1)]
# her belief and the study's label inside the field, each on its plate (LEAD-ANSWERS 157, items 4 and 8): the belief's
# underline (y 545) 12 px clear of the line n 9 edge to edge, 15 px centre to centre
belief8 = [plated(T('a good singer has the widest range?', 760, 531, 36, own='b8')), G((760, 545), (1340, 545), 3, 'her dashes', own='b8')]
study8 = plated(T('one small study · quietest notes', 740, 534, 48))
p_bot = pill('At the very bottom', 1080, 560); p_up = pill('Higher up', 1080, 634)
tag_bot = T('at the bottom?', p_bot[0].r[2] + 18, cap_base(560, 32), 32)
fair8 = [plated(T('a fair guess:', 940, cap_base(560, 32) - 22, 32)), plated(T('higher notes do need more push', 940, cap_base(560, 32) + 22, 32))]   # two lines, inside the field (157, item 8)
least_ = T('least', tx_(8) + 20, ty_(8) + 13, 36)
chip8 = [R(150, 62, 690, 178, name='the term\'s chip', own='chip8', out=1.5), T('comfortable middle = tessitura', 172, 108, 36, own='chip8', name='chip line 1'),
         T('where singing feels easiest', 172, 152, 30, own='chip8', name='chip line 2'), G((690, 132), (720, 132), 2, 'the tie')]
def to_p4(t):
    u = prog(t, 193.90, 1.2)
    xL, w, foot, h = lerp(520, 420, u), lerp(414, 280, u), lerp(727, 758, u), lerp(25.3, 22, u)
    return (flat(column(xL, w, foot, h)), 'small')
move('8b the column moves to P4 (193.90 to 195.10)', 193.90, 195.10, to_p4)
add('8b 198.5, her belief', flat(belief8, col4), 'small')
add('8c 210.0, the gauge and the study\'s label', flat(study8, col4, gauge), 'small')
add('8d 215.5, the predict', flat(p_bot, p_up, ring_after(p_up[0]), col4, gauge), 'small')
for nm, t0, pl in (('"At the very bottom" (211.68)', 211.68, p_bot), ('"Higher up" (213.35)', 213.35, p_up)):
    def f(k, pl=pl):
        c = pl[0].centre()
        return (flat(p_bot if pl is p_up else None, pl[0].about(c, k), plated(pl[1].about(c, k)), col4, gauge), 'small')
    pulse('8c the pill ' + nm, t0, f, 1.08)
add('8e 217.5, her guess on the first pill', flat(p_bot, p_up, tag_bot, col4, gauge), 'small')
def note_n(ts):
    """The climbing note's line at ts seconds of `climb` (FACTS 102): a line every 0.25 s, 0.5 s more on n 8."""
    if ts < 2.0:
        return min(8, int(ts / 0.25))
    if ts < 2.75:
        return 8
    return min(24, 9 + int((ts - 2.75) / 0.25))
def climb(t):
    f = F0.mix(F_CLIMB, prog(t, 218.105, 7.0, 'lin'))
    n = note_n(t - 218.105)
    x = tx_(n)
    marks = [C(560, ty_(n), 10, 'the climbing note'), G((x, 230), (x, ty_(n)), 1, 'the hairline'), G((x, 144), (x, 150), 2, 'the fill\'s tick')]
    return (flat(p_bot, p_up, tag_bot, xf(f, col4, gauge, trace(n), marks)), 'small')
move('8f the climb under its push, F0 to F-climb (218.105 to 225.105)', 218.105, 225.105, climb)
move('8g the pull F-climb to F0 (226.54 to 227.74)', 226.54, 227.74, lambda t: (flat(p_bot, p_up, tag_bot, C(1080 - 19.5, 634, 11, 'pill check'), xf(F_CLIMB.mix(F0, prog(t, 226.54, 1.2)), col4, gauge, trace())), 'small'))
add('8g 231.0, the kind line', flat(fair8, col4, gauge, trace()), 'small')
add('8h 240.0, the chip, "least" and the slice back', flat(chip8, col4, gauge, trace(), least_, slice_(**P4, r=8)), 'small')
# the mix-up card: one figure, the chart shrunk once (0.636); the tune's label left of the column (LEAD-ANSWERS 69)
CARD = dict(xL=760, w=174, foot=604, h=14)
mx = lambda n: 946 + 434 * fill(n); my = lambda n: 604 - 14 * n
mtrace = [G((mx(n), my(n)), (mx(n + 1), my(n + 1)), 3, f'small trace {n}') for n in range(24)]
card_p = R(290, 100, 1420, 790, name='mix-up card', own='card', out=2)          # it fits what it holds: 40 px past the axis's end (157, item 8)
row1 = [T('COMMON MIX-UP', 330, 162, 30, 'mono', own='card'), T('a good singer has the widest range', 330, 232, 60, 'serif', own='card', name='the belief'), G((330, 246), (1056, 246), 3, 'its dashes', own='card')]
row2 = [T('BETTER', 330, 668, 30, 'mono', own='card'), T('a slice, sung with ease, in your comfortable middle', 330, 736, 56, 'serif', own='card', name='the better idea')]
tune_lab = [Para(['“Twinkle”:', '9 of 24 semitones'], 744, 432, 48, 58, name='9 of 24', own='tl'), G((744 - 380.4, 502), (744 - 380.4 + 150.5, 502), 2, 'the gold rule', own='tl')]
tune_lab[0].x = 744 - 380.4                                                      # right-aligned at x 744 by its longer line
least_c = T('least', mx(8) + 20, my(8) + 13, 36)
maxis = [G((946, 628), (1380, 628), 2, 'the push axis', own='card'), T('push', 1380, 670, 30, align='r', own='card', name='the axis\'s push')]   # the trace keeps an axis (157, item 8)
fig = flat(column(**CARD, words=None), slice_(**CARD, r=5), mtrace, least_c, maxis)
def shrink(t):
    u = prog(t, 245.48, 0.8)
    xL, w, foot, h = lerp(420, 760, u), lerp(280, 174, u), lerp(758, 604, u), lerp(22, 14, u)
    g0, gw = lerp(720, 946, u), lerp(700, 434, u)
    px = lambda n: g0 + gw * fill(n); py = lambda n: foot - h * n
    tr = [G((px(n), py(n)), (px(n + 1), py(n + 1)), 3, f'trace {n}') for n in range(24)]
    return (flat(card_p, column(xL, w, foot, h, words=None), slice_(xL, w, foot, h, r=lerp(8, 5, u)), tr, T('least', px(8) + 20, py(8) + 13, 36)), 'small')
move('8j the chart shrinks into the card (245.48 to 246.28)', 245.48, 246.28, shrink)
add('8j 257.5, the mix-up card complete', flat(card_p, row1, row2, fig, tune_lab), 'small')
FILL.append(('8f, the climb (F-climb)', 'the column, the trace and the gauge over them', (xf(F_CLIMB, T('the ends', 404, 313, 48, align='r'))[0].box()[0], F_CLIMB(0, 66)[1], F_CLIMB(1420, 0)[0], F_CLIMB(0, 758)[1])))
FILL.append(('8j, the mix-up card', 'two rows of type round one figure', (290, 100, 1420, 790)))

# ---------------------------------------------------------------- S9, the six bands and the two singers
LO = (40, 43, 48, 53, 57, 60); NAMES = ('Bass', 'Baritone', 'Tenor', 'Alto', 'Mezzo-soprano', 'Soprano')
bx = lambda i: 222 + 252 * i
btop = lambda i: 658 - 12 * (LO[i] + 24 - 40); bfoot = lambda i: 658 - 12 * (LO[i] - 40)
bands = [R(bx(i), btop(i), bx(i) + 216, bfoot(i), name='band ' + NAMES[i]) for i in range(6)]
def bname(i):
    if NAMES[i] == 'Mezzo-soprano':
        p = Para(['Mezzo-', 'soprano'], bx(i) + 108, btop(i) - 76, 48, 52, name='Mezzo-soprano')
        p.align = 'c'
        return p
    return T(NAMES[i], bx(i) + 108, btop(i) - 24, 48, align='c')
class CPara(Para):
    """A paragraph whose lines are each centred on x."""
    def box(self):
        ms = [measure(l, self.fam, self.size, self.wt) for l in self.lines]
        w = max(m[2] for m in ms)
        return (self.x - w / 2, self.base - ms[0][3], self.x + w / 2, self.base + self.pitch * (len(self.lines) - 1) + ms[-1][4])
    def xf(self, f):
        x, b = f(self.x, self.base)
        return CPara(self.lines, x, b, self.size * f.s, self.pitch * f.s, self.fam, self.name, self.own, self.wt)
def bname(i):
    if NAMES[i] == 'Mezzo-soprano':
        return CPara(['Mezzo-', 'soprano'], bx(i) + 108, btop(i) - 76, 48, 52, name='Mezzo-soprano')
    return T(NAMES[i], bx(i) + 108, btop(i) - 24, 48, align='c')
bnames = [bname(i) for i in range(6)]
tq = [T('tenor?', bx(2) + 108, btop(2) - 24, 36, align='c'), T('alto?', bx(3) + 108, btop(3) - 24, 36, align='c')]
chip9 = T('voice type: a name for a kind of voice', 250, 742, 32)
mids = [C(bx(i) + 108, btop(i) + 144, 12, 'middle bead ' + NAMES[i]) for i in range(6)]
RANK = (1, 3, 5, 4, 2, 0)                                                        # the farthest first (LEAD-ANSWERS 166, item 3)
def step_out(t):
    its = [R(760, 268, 934, 604, name='the column, bare')] if t < 261.22 else []          # at the card's place (LEAD-ANSWERS 88)
    for i in range(6):
        u = prog(t, 260.20 + 0.18 * RANK[i], 0.4)
        if t >= 260.20 + 0.18 * RANK[i]:
            its.append(R(lerp(760, bx(i), u), lerp(268, btop(i), u), lerp(934, bx(i) + 216, u), lerp(604, bfoot(i), u), name='band ' + NAMES[i]))
    return (flat(its, tq if t >= 261.71 else None), 'small')
move('9b six outlines step out of the column at the card\'s place (260.20 to 261.50)', 260.20, 261.90, step_out)
add('9b 262.3, six outlines and her two tags', flat(bands, tq), 'small')
add('9c 270.9, six named bands and the chip', flat(chip9, bands, bnames, mids), 'small')
move('9d the middle beads\' echo rings (271.19 to 274.19)', 271.19, 274.19, lambda t: (flat(chip9, bands, bnames, mids,
     [C(bx(i) + 108, btop(i) + 144, 12 + 12 * min(1, (t - 271.19 - 0.5 * i) / 0.5), 'echo ring', w=2) for i in range(6) if 0 <= t - 271.19 - 0.5 * i <= 0.5]), 'small'))
BAR_Y = (150, 636)
bar = lambda x0, name='the range bar', w=260: R(x0, BAR_Y[0], x0 + w, BAR_Y[1], name=name)
bar1 = lambda: bar(700, w=520)                                                   # the two singers' bars, together (LEAD-ANSWERS 91)
tags1 = [T('Singer A', 830, 128, 36, align='c'), T('Singer B', 1090, 128, 36, align='c')]
p_yes = pill('Yes, the same type', 1280, 330); p_not = pill('Not always', 1280, 404)
w1 = T('where it is most comfortable', 1260, 340, 40); w2 = T('how it sounds', 1260, 400, 40)
same = [G((686, 150), (686, 636), 3, 'the range bracket'), T('same range', 666, 407, 40, align='r', name='same range')]   # 275.25 to 288.23 (157, item 5)
add('9f 279.5, the predict', flat(p_yes, p_not, ring_after(p_not[0]), bar1(), tags1, same), 'small')
for nm, t0, pl in (('"Yes, the same type" (276.90)', 276.90, p_yes), ('"Not always" (277.75)', 277.75, p_not)):
    def f(k, pl=pl):
        c = pl[0].centre()
        return (flat(p_yes if pl is p_not else None, pl[0].about(c, k), plated(pl[1].about(c, k)), bar1(), tags1, same), 'small')
    pulse('9e the pill ' + nm, t0, f, 1.08)
add('9g 287.5, the two labels', flat(bar1(), tags1, w1, w2, same), 'small')
barsAB = lambda u=1: [bar(lerp(700, 440, u), 'bar A'), bar(lerp(700, 1220, u), 'bar B'), T('Singer A', lerp(822, 570, u), 128, 36, align='r' if u < 1 else 'c'), T('Singer B', lerp(838, 1350, u), 128, 36, align='l' if u < 1 else 'c')]
def split(t):
    u = prog(t, 288.30, 0.8)
    a, b_ = lerp(700, 440, u), lerp(960, 1220, u)
    return (flat(bar(a, 'bar A'), bar(b_, 'bar B'), T('Singer A', lerp(830, 570, u), 128, 36, align='c'), T('Singer B', lerp(1090, 1350, u), 128, 36, align='c')), 'small')
move('9h the bar splits (288.30 to 289.10)', 288.30, 289.10, split)
brA = G((714, 294), (714, 510), 3, 'bracket A'); brB = G((1494, 366), (1494, 582), 3, 'bracket B')
could = [T('could be a soprano', 570, 692, 40, align='c'), T('could be a mezzo-soprano', 1350, 692, 40, align='c')]
sum9 = T('1 range · 2 comfortable middles · 2 labels', 960, 780, 40, align='c')
two = flat(bar(440, 'bar A'), bar(1220, 'bar B'), T('Singer A', 570, 128, 36, align='c'), T('Singer B', 1350, 128, 36, align='c'), brA, brB, could)
add('9i 299.0, the two singers and her summary', flat(two, sum9), 'small')
fin9 = [T('a label, not a box', 250, 742, 56, 'serif'), T('the spans overlap', 660, 742, 36), T('broad bands; books draw them differently', 1020, 742, 30, 'inter')]
add('9j 305.0, six bands, the D4 line across them, two texts in the shelf', flat(fin9[:2], bands, bnames, G((222, 394), (1698, 394), 2, 'the D4 line')), 'small')   # 166, item 2
add('9j 307.5, six bands and three texts on one baseline', flat(fin9, bands, bnames), 'small')
FILL.append(('9c to 9d, the six bands', 'six bands with their names', (222, bnames[4].box()[1], 1698, 658)))
FILL.append(('9e to 9f, one range, two singers', 'one bar under its two tags, its bracket, and the pills', (same[1].box()[0], tags1[0].box()[1], p_yes[0].r[2], 636)))
FILL.append(('9g, what else a teacher hears', 'the bar, its bracket and two labels', (same[1].box()[0], tags1[0].box()[1], end_of(w1), 636)))
FILL.append(('9h to 9i, the two singers', 'two bars with their brackets and labels', (could[0].box()[0], 102, could[1].box()[2], 700)))

# ================================================================== S10, S11: the guide and the turn
yj = lambda j: 600 - 18 * j
GX0, GV = 900, 133.333
PAIR = 8                                                                         # the "ng" pair: two 2 px lines 8 px either side of the path
ghill = lambda j0, upto=6.0, name='hill': hill(GX0, GV, yj(j0), yj(j0 + 9), 2 * PAIR + 2, name, upto)   # the pair as one band, 18 px across
ghead = lambda j0, ts, r=5: C(*hill_at(GX0, GV, yj(j0), yj(j0 + 9), ts), r, 'the head')
ng_tag = [G((906, 198), (966, 198), 24, 'the "ng" sample'), T('ng', 994, 215, 48, plate=True)]   # its name on a plate (LEAD-ANSWERS 164)
# with the push to F-sing the tag moves down 70, so it stands on its own line under "Your siren" (LEAD-ANSWERS 164)
ng_at = lambda dy: [G((906, 198 + dy), (966, 198 + dy), 24, 'the "ng" sample'), T('ng', 994, 215 + dy, 48, plate=True)]
ng_low = ng_at(70)
title10 = T('warm-up: one gentle siren', 900, 130, 56, 'serif')
RING_Y, RING_R = 486, 18
rings = lambda k=None, i=None: [C(274 + 48 * j, RING_Y, RING_R * (k if (k and j == i) else 1), f'mark {j + 1}', own='care', w=2) for j in range(6)]
comfort = Para(['Sore, hoarse or', 'unwell today?', 'Just listen along.'], 256, 344, 36, 42, name='the comfort line', own='care', wt=700)
stop = Para(['Stop immediately', 'if anything feels', 'uncomfortable.'], 256, 560, 36, 42, name='the stop line', own='care', wt=700)
care = lambda with_stop=False, k=None, i=None: flat(R(236, 250, 570, 676, name='care card', own='care', out=2), comfort, rings(k, i), stop if with_stop else None)
nl = kick('NOTHING LISTENS')                                                     # the section's kicker, 312.80 to 451.20 (LEAD-ANSWERS 86)
la = Para(['listening along?', 'watch the line'], 256, 770, 36, 44, name='the listener\'s line')
add('10e 339.5, the care card, the guide and its title (F0)', flat(care(), nl, la, title10, ghill(2), ng_tag), 'corners')
add('10b 312.9, the hill drawn; the head at its start and at its end (F0)', flat(nl, title10, ghill(2), ghead(2, 0), ghead(2, 6.0)), 'corners')
for i, t0 in enumerate((320.93, 323.61, 327.77, 331.01, 332.86, 336.57)):
    def f(k, i=i):
        return (flat(care(k=k, i=i), nl, title10, ghill(2), ng_tag), 'corners')
    pulse(f'10d mark {i + 1} fills ({t0})', t0, f, 1.2)
    move(f'10d mark {i + 1}\'s echo ring ({t0})', t0, t0 + 0.5, (lambda i, t0: lambda t: (flat(care(), nl, title10, ghill(2), ng_tag,
         C(274 + 48 * i, RING_Y, RING_R + 10 * min(1, (t - t0) / 0.5), 'echo ring', own='care', w=2)), 'corners'))(i, t0))
lab3 = [T('easy low note', 940, 600, 30), T('only as far as is easy', 1300, 372, 30, align='c'), T('back down', 1540, 440, 30)]
asin = T('as in “sing”', 1074, 215, 36)
move('11a the push F0 to F-turn (340.91 to 342.31)', 340.91, 342.31, lambda t: (flat(care(), nl, la, xf(F0.mix(F_TURN, prog(t, 340.91, 1.4)), ghill(2), ng_tag)), 'corners'))
pulse('11a the "ng" tag on "sound," (342.58)', 342.58, lambda k: (flat(care(), nl, la, xf(F_TURN, ghill(2), ng_tag[0], T('ng', 994, 215, 48 * k, plate=True))), 'corners'), 1.2)
def demo(t):
    ts = 2.8 * prog(t, 347.62, 2.28, 'sine') + 0.4 * prog(t, 349.90, 0.8, 'lin') + 2.8 * prog(t, 350.70, 1.5, 'sine')
    return (flat(care(), nl, la, xf(F_TURN, ghill(2), ng_tag, ghead(2, ts), lab3[0], lab3[1] if t >= 348.56 else None, lab3[2] if t >= 350.95 else None)), 'corners')
move('11a the head shows the glide, silent (347.62 to 352.20)', 347.62, 352.20, demo)
add('11a 353.5, three labels on the hill (F-turn)', flat(care(), nl, la, xf(F_TURN, ghill(2), ng_tag, lab3)), 'corners')
add('11a 344.5, "as in “sing”" beside the tag (F-turn)', flat(care(), nl, la, xf(F_TURN, ghill(2), ng_tag, asin)), 'corners')
hq = [T('hit your notes?', 1100, 290, 36, own='hq'), G((1100, 304), (1338, 304), 3, 'her dashes', own='hq')]
ha = T('copy the slide, not the notes', 1100, 352, 36)                         # under its question (LEAD-ANSWERS 164)
vf = [T('voice flips?', 1100, 290, 36, own='vf'), G((1100, 304), (1278, 304), 3, 'her dashes', own='vf')]
reg = T('a change of register · every voice has them', 1100, 352, 30)
small_hill = R(1330, 232, 1560, 312, name='the small hill')
add('11b 360.0, her first question and its answer (F-turn)', flat(care(), nl, la, xf(F_TURN, ghill(2), ng_tag, hq, ha)), 'corners')
add('11c 370.0, her second question, the small hill and the register line (F-turn)', flat(care(), nl, la, xf(F_TURN, ghill(2), ng_tag, vf, reg, small_hill)), 'corners')
ml = [T('Merc: lower', 1300, 520, 48, align='c'), C(1151, 503, 6, 'blue dot')]
tl = [T('Tavi: an octave up', 1300, 322, 48, align='c'), C(1084, 305, 6, 'orange dot')]
def model(j0, t0, extra):
    return lambda t: (flat(care(True), nl, la, xf(F_TURN, ng_tag, extra, ghead(j0, t - t0))), 'corners')
move('11e Merc\'s model, the head between the pair (376.14 to 382.14)', 376.14, 382.14, model(2, 376.14, flat(ghill(2), ml)))
move('11f Tavi\'s model (384.925 to 390.925)', 384.925, 390.925, model(14, 384.925, flat(ghill(2), ghill(14, name='Tavi\'s hill'), ml, tl)))
add('11f 390.9, two paths and their labels (F-turn)', flat(care(True), nl, la, xf(F_TURN, ng_tag, ghill(2), ghill(14, name='Tavi\'s hill'), ml, tl)), 'corners')
notice = T('notice where it feels easiest', 1300, 426, 36, align='c')
ys = T('Your siren', 256, 200, 64, 'serif')
move('11g the push F-turn to F-sing (391.85 to 393.05)', 391.85, 393.05, lambda t: (flat(care(True), nl, la, xf(F_TURN.mix(F_SING, prog(t, 391.85, 1.2)), ng_at(70 * prog(t, 391.85, 1.2)), ghill(8, name='the viewer\'s hill'), ghead(8, 0))), 'corners'))
def window(t):
    ts = t - 397.025
    k = 1 + 0.15 * math.sin(math.pi * min(1, max(0, (t - 394.93) / 1.1))) if t < 396.03 else 1
    k *= 1 - (1 - 4 / 7.5) * prog(t, 403.025, 2.0, 'lin')                  # the head shrinks as it fades (r 7.5 to 4 on screen)
    return (flat(care(True), nl, la, ys if t >= 394.11 else None, xf(F_SING, ng_low, ghill(8, name='the viewer\'s hill'), notice, ghead(8, max(0, ts), 5 * k))), 'corners')
move('11h to 11i the breath and the viewer\'s window, F-sing (394.93 to 405.025)', 394.93, 405.025, window)
move('11j the pull F-sing to F-turn, the guide going (405.025 to 406.225)', 405.025, 406.225, lambda t: (flat(care(True) if t < 406.04 else None, nl, la if t < 405.64 else None, ys if t < 406.31 else None,
     xf(F_SING.mix(F_TURN, prog(t, 405.025, 1.2)), ng_low if t < 405.6 else None, ghill(8, name='the viewer\'s hill'), notice if t < 405.64 else None)), 'corners'))
# the feel block, centred, the guide hidden (LEAD-ANSWERS 57)
fq = T('How did that feel?', 960, 300, 64, 'serif', 'c')                          # the block 100 px lower (LEAD-ANSWERS 92)
def answers(x=None):
    # the critic's sizes (LEAD-ANSWERS 164): 56 px type, 96 high, pad 36, 24 apart; the row centred on x 960
    out, x0 = [], 0 if x is None else x
    for tx in ('Easy', 'Workable', 'Effortful', 'Uncomfortable'):
        fr, t_ = capsule(tx, x0, 400, 56, h=96, pad=36)
        out += [fr, t_]
        x0 = fr.r[2] + 24
    return out if x is not None else answers(960 - (out[-2].r[2] - out[0].r[0]) / 2)
caps = answers()
cap_c = lambda i: (caps[2 * i].r[0] + caps[2 * i].r[2]) / 2
line_u = T('enough singing for today', cap_c(3), 504, 48, align='c', wt=500)       # the slot 48 px, baseline 504 (LEAD-ANSWERS 164)
line_e = T('rest before you sing again', cap_c(2), 504, 48, align='c', wt=500)
line_ok = T('one gentle siren, done', (caps[0].r[0] + caps[2].r[2]) / 2, 504, 48, align='c', wt=500)
DOC4 = ['If hoarseness or discomfort lasts more than a couple of weeks,', 'see a doctor (a GP or an ear, nose and throat specialist).',
        'If it’s very painful, or breathing or swallowing is hard,', 'get help straight away.']
doc = CPara(DOC4, 960, 600, 40, 60, 'inter', name='the doctor lines', own='doc')
doc_ul = [G((960 - 963.8 / 2, 672), (960 - 963.8 / 2 + 215.0, 672), 2, 'underline "see a doctor"', own='doc'), G((960 - 387.7 / 2, 792), (960 + 387.7 / 2, 792), 2, 'underline "get help straight away."', own='doc')]
add('11j 411.5, the four answers', flat(nl, fq, caps), 'corners')
add('11k 433.5, "Uncomfortable", its line and the doctor lines', flat(nl, fq, caps, line_u, doc, doc_ul), 'corners')
# the reading line: linear in time from each line's first word to its last, 12 px under the baseline; it fades between lines (LEAD-ANSWERS 87)
READ = ((416.86, 420.83), (421.29, 426.58), (427.31, 431.43), (431.93, 433.25))
def reading(t):
    out = []
    for i, (a, b) in enumerate(READ):
        if a <= t <= (READ[i + 1][0] if i < 3 else 433.25):
            w = measure(DOC4[i], 'inter', 40)[0]
            out.append(G((960 - w / 2, 612 + 60 * i), (960 - w / 2 + w * min(1, (t - a) / (b - a)), 612 + 60 * i), 2, 'the reading line', own='doc'))
    return (flat(nl, fq, caps, line_u, doc, out), 'corners')
move('11k the reading line under the doctor lines (416.86 to 433.25)', 416.86, 433.25, reading)
add('11l 439.2, "Effortful" and its line', flat(nl, fq, caps, line_e), 'corners')
add('11m 444.0, "Easy" and "Workable" and their line', flat(nl, fq, caps, line_ok), 'corners')
wq = T('where did the glide feel easiest?', 180, 380, 52, 'serif'); wa = T('near your comfortable middle', 180, 450, 52, 'serif')
add('11n 450.5, the noticing line and its answer beside the guide (F-turn)', flat(nl, wq, wa, xf(F_TURN, ghill(8, name='the viewer\'s hill'))), 'corners')
FILL.append(('10b to 10e, the care (F0)', 'the care card beside the guide', (236, title10.box()[1], 1700, la.box()[3])))
FILL.append(('11e to 11f, the two models (F-turn)', 'the guide beside the care card', (236, F_TURN(0, 168)[1], 1800, la.box()[3])))
FILL.append(('11i, the viewer\'s siren (F-sing)', 'the guide beside the care card', (236, F_SING(0, 168)[1], 1800, la.box()[3])))
FILL.append(('11j, 11l, 11m, after the turn', 'the question, four answers and their line', (caps[0].r[0], fq.box()[1], caps[-2].r[2], line_u.box()[3])))
FILL.append(('11k, the doctor lines', 'the question, the answers, the line and four doctor lines', (caps[0].r[0], fq.box()[1], caps[-2].r[2], doc.box()[3])))
FILL.append(('11n, the noticing line (F-turn)', 'the two lines beside the guide', (180, F_TURN(0, 168)[1], 1800, F_TURN(0, 600)[1])))

# ================================================================== S12, the recap and the cards
PR = dict(xL=360, w=220, foot=668, h=22)
chartR = column(**PR, field=(FX0, FX1))
kq = kick('QUICK CHECK')
Q1 = T('What does a siren look like?', 960, 110, 56, 'serif', 'c', name='question 1')
Q2 = [T('the best singers have the widest range?', 960, 110, 52, 'serif', 'c', name='question 2', own='q2'), G((960 - 351.7, 124), (960 + 351.7, 124), 3, 'its dashes', own='q2')]
Q3 = T('Same range: the same voice type?', 960, 110, 56, 'serif', 'c', name='question 3')
A1 = [T('a smooth hill', 960 - 442.5 / 2, 750, 56, 'serif', own='text:a1'), T('· no steps', 960 - 442.5 / 2 + 442.5 - 170.9, 750, 56, 'serif', own='text:a1')]
hillR = hill(FX0, V1, 668 - 154, 668 - 352, 4)
A2 = [T('“Twinkle”: 9 of 24 semitones', 620, 432, 48, name='9 of 24', own='a2'), G((620 + 612.5 - 380.4, 444), (620 + 612.5 - 380.4 + 150.5, 444), 2, 'the gold rule', own='a2')]
add('12a 456.7, question 1 over the empty chart', flat(kq, Q1, ring_after(Q1), chartR), 'corners')
add('12a 451.6, the noticing lines carried across the cut (they leave 451.67 to 451.97, before the gliding lines reach them; the kicker lands 451.83)', flat(wq, wa), 'corners')
def kick12(t):
    # the kicker lands on "Quick" (451.83) while the noticing lines rise out (451.67 to 451.97, power2.in, a cubic, 24 px): the
    # two overlap in time (LEAD-ANSWERS 174, item 4). The kicker stands at its place here: its 18 px slide in from the
    # left is every kicker's entrance (L.kicker), which no still or move holds to the margins
    u = min(1, max(0, (t - 451.67) / 0.3))
    lines = [T('where did the glide feel easiest?', 180, 380 - 24 * u ** 3, 52, 'serif'), T('near your comfortable middle', 180, 450 - 24 * u ** 3, 52, 'serif')] if t < 451.97 else []
    return (flat(kq if t >= 451.83 else None, lines), 'corners')
move('12a the kicker lands while the noticing lines leave (451.67 to 452.28)', 451.67, 452.28, kick12)
add('12b 461.0, the hill and its two phrases', flat(kq, Q1, A1, chartR, hillR), 'corners')
add('12c 468.5, question 2', flat(kq, Q2, ring_after(Q2[0]), chartR), 'corners')
# question 2's answer where question 1's stood, the column's words gone with it (LEAD-ANSWERS 172, item 6)
A2b = T('not really · only a slice', 960, 750, 56, 'serif', 'c', name='question 2\'s answer', own='text:a2b')
add('12d 474.5, the slice and its label', flat(kq, Q2, column(**PR, field=(FX0, FX1), words=None), slice_(**PR, r=8), A2, A2b), 'corners')
add('12d 471.0, "not really" under question 2, the column\'s words still up', flat(kq, Q2, chartR, slice_(**PR, r=8), T('not really', A2b.box()[0], 750, 56, 'serif', own='text:a2b')), 'corners')
barR = lambda x0, name='the range bar', w=260: R(x0, 150, x0 + w, 636, name=name)
guess12 = [T('not always?', 960, 692, 36, align='c', own='g12'), G((864, 706), (1056, 706), 3, 'her dashes', own='g12')]
add('12e 481.5, question 3 over one bar', flat(kq, Q3, ring_after(Q3), barR(700, w=520)), 'corners')
def split12(t):
    u = prog(t, 485.10, 0.8)
    return (flat(kq, Q3, guess12, C(1083, 680, 11, 'her check'), barR(lerp(700, 380, u), 'bar A'), barR(lerp(960, 1280, u), 'bar B')), 'corners')
move('12f the bar splits (485.10 to 485.90)', 485.10, 485.90, split12)
add('12f 488.5, two bars, two brackets, her guess checked', flat(kq, Q3, guess12, C(1083, 680, 11, 'her check'), barR(380, 'bar A'), barR(1280, 'bar B'),
    G((654, 294), (654, 510), 3, 'bracket A'), G((1554, 366), (1554, 582), 3, 'bracket B')), 'corners')
rest = flat(R(1034, 96, 1690, 388, name='rest card', own='rest', out=2), Para(['after “Effortful”, “Uncomfortable”', 'or listening along'], 1062, 150, 30, 38, name='rest eyebrow', own='rest'),
            T('Rest today', 1062, 268, 72, 'serif', own='rest'), G((1062, 286), (1322, 286), 2, 'the rule under "Rest today"', own='rest'), Para(['The Vocal Range Test will be here when', 'your voice feels comfortable'], 1062, 322, 30, 38, name='rest lines', own='rest', wt=500))
prac = flat(R(130, 96, 1010, 820, name='practise card', own='prac', out=2), T('Felt easy or workable?', 162, 150, 30, own='prac'), T('Practise it.', 162, 200, 36, own='prac'),
            T('Vocal Range Test', 162, 296, 96, 'serif', own='prac'), G((162, 330), (980, 330), 2, 'card rule', own='prac'), R(162, 360, 298, 400, name='the glyph'),
            T('glide · hold · sing back five notes', 322, 390, 36, own='prac'), T('mercurypitch.com/vocal-range-test', 162, 470, 48, own='prac', name='the address'),
            T('free, in your browser', 162, 524, 30, own='prac'),
            Para(['it scores the five notes and the hold', 'the span: today’s measurement, not a score', 'a broad voice-type guide: a label, not a box'], 162, 592, 30, 42, name='the card\'s notes', own='prac', wt=500),
            T('Sore, hoarse or unwell today? Just listen along.', 162, 766, 30, own='prac', wt=500, name='the card\'s comfort line'))
# 12h: the rest card lands large in the free frame, left of the hosts, and moves to its top-right place on
# "comfortable." (500.61 to 501.25, power2.inOut), at rest before the practise card's panel draws (LEAD-ANSWERS 172, item 2)
REST_BIG = Fr(1.5, 110 - 1034 * 1.5, 228 - 96 * 1.5)
add('12h 495.0, the rest card large, left of the hosts', xf(REST_BIG, rest), 'right')
move('12h the rest card moves to its place (500.61 to 501.25)', 500.61, 501.25, lambda t: (xf(REST_BIG.mix(F0, prog(t, 500.61, 0.64)), rest), 'right'))
add('12h 500.0, the rest card', rest, 'right')
add('12k 528.5, the two cards', flat(rest, prac), 'right')
FILL.append(('12a to 12d, the recap\'s chart', 'the chart under its question, over its answer', (160.5, Q1.box()[1], FX1, A1[0].box()[3])))
FILL.append(('12e, question 3', 'one bar under the question', (Q3.box()[0], Q3.box()[1], ring_after(Q3).bbox()[2] if hasattr(ring_after(Q3), 'bbox') else 1357, 636)))
FILL.append(('12f, the two bars', 'two bars under the question, her guess between them', (380, Q3.box()[1], 1554, guess12[0].box()[3])))
FILL.append(('12h to 12k, the cards', 'two cards', (130, 96, 1690, 820)))

# ---------------------------------------------------------------- S13, S14: the tease and the end card
gx = lambda k: 235 + 70 * k
grid = flat(R(200, 300, 760, 620, name='the grid'), [T(str(k % 4 + 1), gx(k), 366, 48, align='c', name=f'beat {k + 1}') for k in range(8)], [C(gx(k), 450, 14, f'clap {k + 1}') for k in (0, 2, 4, 6)])
dashed = flat([C(gx(k), 550, 14, f'dashed clap {k + 1}', w=3) for k in (1, 3, 5, 7)], T('?', 784, 567, 48, name='the row\'s "?"'))
tease = Para(['Same song, same speed.', 'Only the claps move.'], 840, 330, 44, 60, name='the tease line')
hook8 = Para(['Why does the same song', 'feel different when you clap', 'on 2 and 4 instead of 1 and 3?'], 840, 300, 60, 80, 'serif', name='Lesson 8\'s hook')
add('13a 535.6, the grid and the tease line', flat(kick('NEXT TIME'), tease, grid, dashed), 'right')
add('13b 542.5, Lesson 8\'s hook', flat(hook8, grid, dashed), 'right')
pulse('13b the row\'s "?" (542.20)', 542.20, lambda k: (flat(hook8, grid, dashed[:4], T('?', 784, 567, 48 * k, name='the row\'s "?"')), 'right'), 1.2)
move('13a the claps on "claps" (534.82)', 534.82, 535.93, lambda t: (flat(kick('NEXT TIME'), tease, grid[:9],
     [C(gx(k), 450, 14 * (1 + 0.2 * max(0, min(1, (t - 534.82 - 0.12 * i) / 0.15) if t < 534.97 + 0.12 * i else 1 - (t - 534.97 - 0.12 * i) / 0.6)), f'clap {k + 1}') for i, k in enumerate((0, 2, 4, 6))]), 'right'))
endc = flat(R(120, 80, 574, 180, name='lockup'), T('mercurypitch.com/vocal-range-test', 120, 320, 64, name='the address'), T('The Vocal Range Test is free, in your browser', 120, 395, 44, wt=500), R(1470, 150, 1722, 294, name='the grid, small'))
add('14 the end card', endc, 'end')
def grid_box(t, t0=542.925, d=1.2):
    u = EASE['p2'](min(1, max(0, (t - t0) / d)))
    s_, dx, dy = 1 - 0.55 * u, 1380 * u, 15 * u
    return R(s_ * 200 + dx, s_ * 300 + dy, s_ * 760 + dx, s_ * 620 + dy, name='the grid, in flight')
move('13b to 14 the grid shrinks to the end card (542.925 to 544.125)', 543.235, 544.125, lambda t: (flat(grid_box(t), endc[0], endc[1] if t >= 543.785 else None), 'end' if t >= 543.985 else None))
FILL.append(('13, the tease', 'the grid beside the hook', (200, hook8.box()[1], end_of(hook8), 620)))


# ------------------------------------------------------------------ run
def main():
    args = sys.argv[1:]
    if args[:1] == ['--fill']:
        print('| Beat | Subject | Box on screen | Of the width, of the height |')
        print('| ---- | ------- | ------------- | --------------------------- |')
        for beat, subj, (x0, y0, x1, y1) in FILL:
            print(f'| {beat} | {subj} | {x1 - x0:.0f} x {y1 - y0:.0f} | {100 * (x1 - x0) / 1920:.0f} %, {100 * (y1 - y0) / 896:.0f} % |')
        return 0
    if args[:1] == ['--dump']:
        for name, items, hosts in M:
            if name.startswith(args[1]):
                print(name, '| hosts:', hosts)
                for it in items:
                    b = it.box() if it.kind == 'type' else it.bbox()
                    print(f'  {it.kind:6s} {it.name:44s} x {b[0]:7.1f} to {b[2]:7.1f}  y {b[1]:6.1f} to {b[3]:6.1f}' + (f'  ({it.size:.0f} px, baseline {it.base:.0f})' if it.kind == 'type' else ''))
        return 0
    fails, still_least, move_least = 0, (1e9, ''), (1e9, '')
    for name, items, hosts in M:
        bad, tight = check7(items, hosts)
        d = least(items, hosts)
        if d < still_least[0]:
            still_least = (d, name)
        if '--moves' not in args:
            print(('FAIL ' if bad else 'ok   ') + name + f'  ({sum(1 for i in items if i.kind == "type")} type, {sum(1 for i in items if i.kind == "stroke")} strokes)')
        for b in bad:
            print('       ' + b)
        if '--tight' in args:
            for d_, what in tight:
                print(f'       tight {d_:.1f} px: {what}')
        fails += len(bad)
    frames = 0
    for name, t0, t1, fn in MOVES:
        n = int(round((t1 - t0) * FPS))
        seen, worst = {}, 1e9
        for i in range(n + 1):
            t = t0 + i / FPS
            items, hosts = fn(t)
            items = flat(items)
            bad, _ = check7(items, hosts)
            worst = min(worst, least(items, hosts))
            for b in bad:
                seen.setdefault(b.split(':')[0] if ' to ' not in b else b.rsplit(':', 1)[0], (t, b))
        frames += n + 1
        if worst < move_least[0]:
            move_least = (worst, name)
        print(('FAIL ' if seen else 'ok   ') + name + f'  ({n + 1} frames' + (f', least clearance {worst:.1f} px)' if worst < 1e8 else ', no type near)'))
        for k, (t, b) in seen.items():
            print(f'       first at {t:.3f}: {b}')
        fails += len(seen)
    print()
    for n in NOTES:
        print(n)
    print(f'{len(M)} stills (least clearance {still_least[0]:.1f} px: {still_least[1]});')
    print(f'{len(MOVES)} moves and pulses, {frames} frames at {FPS} fps (least clearance {move_least[0]:.1f} px: {move_least[1]}); {fails} failures')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
