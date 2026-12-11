"""The board's geometry kit: boxes, strokes, places, framings and the checks tools/board-geom.py runs.

Imported by tools/board-geom.py; nothing here is the film's. Since the touch-up after storyboard
critic 02 a type box is MEASURED, not estimated: PIL (FreeType, with raqm's kerning) reads the
film's own font files in assets/fonts/ and gives each string its advance and its ink above and
below the baseline:

  outfit  Outfit-wght.ttf, weight 600 unless a label says 500 or 700, tabular figures
  inter   Inter-opsz-wght.ttf, weight 400, optical size = the px size (14 to 32)
  mono    JetBrainsMono-wght.ttf, weight 500, tracking .18 em
  serif   InstrumentSerif-Italic.ttf
  (music  NotoMusic-Regular.ttf, for the sharp alone: no text font holds one. It is set as the
          kit's L.spell sets it: 0.92 of the text's size, raised 0.3 em)

A box runs from the string's advance start (or its ink, if the ink overhangs) to its advance end,
and from its own ink top to its own ink bottom, so "same" is lower than "Same" and "do" has no
descender. Rendered pixels may still differ by a pixel; the kit's WIDTHS.md confirms them.

Strokes are measured to their outer edge (LEAD-ANSWERS 79): an outline stroked outside its box (a pill or
capsule 2 px, a chip 1.5, a panel 2, a stair's rim 2: the kit's L.outlineRect) is an R whose `out` is that
width, so a clearance to it from outside is less by `out`, while type inside its own outline still measures
to the box (the ink's inner edge); a stroked circle (a dashed ring, a dashed bead, the ring timer) is a C
whose `w` is its stroke width, so its ink reaches r + w / 2; a segment (G) is already half its width wide.
"""
import math
import os

from PIL import ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.path.join(ROOT, 'assets', 'fonts')
FILES = {'outfit': 'Outfit-wght.ttf', 'inter': 'Inter-opsz-wght.ttf', 'mono': 'JetBrainsMono-wght.ttf',
         'serif': 'InstrumentSerif-Italic.ttf', 'music': 'NotoMusic-Regular.ttf'}
WEIGHT = {'outfit': 600, 'inter': 400, 'mono': 500, 'serif': 400, 'music': 400}
TRACK = {'mono': 0.18}
EM = 400                              # the size the files are read at; every measure scales from it
FLOOR = 840
X = lambda i: 420 + 160 * i          # chart units: bead i's column
Y = lambda k: 745 - 30 * k           # chart units: row k's centre (C4 = 0)
LINES = {'C': [0, 0, 7, 7, 9, 9, 7], 'Fs': [6, 6, 13, 13, 15, 15, 13], 'E': [4, 4, 11, 11, 13, 13, 11],
         'A': [-3, -3, 4, 4, 6, 6, 4], 'sw': [0, 0, 2, 2, 9, 9, 7], 'l2': [5, 5, 4, 4, 2, 2, 0]}
AULD = [(0, 0), (1, 5), (2.5, 5), (3, 5), (4, 9), (5, 7), (6.5, 5), (7, 7)]      # (column, row)
HOSTS = {'corners': [(110, 300, 'r'), (1800, 300, 'l')], 'small': [(100, 240, 'r'), (1820, 240, 'l')],
         'right': [(1290, 300, 'r'), (1800, 300, 'l')], 'end': [(1290, 400, 'r'), (1610, 400, 'l')], None: []}

_fonts, _runs = {}, {}


def _font(fam, wt, opsz):
    key = (fam, wt, opsz)
    if key not in _fonts:
        f = ImageFont.truetype(os.path.join(FONT_DIR, FILES[fam]), EM)
        try:
            axes = f.get_variation_axes()
        except Exception:
            axes = None                                   # a static file (the serif, the music font)
        if axes:
            vals = []
            for a in axes:
                nm = a['name'].decode() if isinstance(a['name'], bytes) else a['name']
                vals.append(wt if 'eight' in nm else min(max(opsz, a['minimum']), a['maximum']) if 'ptical' in nm else a['default'])
            f.set_variation_by_axes(vals)
        _fonts[key] = f
    return _fonts[key]


def _run(text, fam, size, wt):
    """One font's run: (advance, ink left, ink right, ink above the baseline, ink below it), px at `size`."""
    key = (text, fam, round(size * 16), wt)
    if key not in _runs:
        f = _font(fam, wt, min(32, max(14, round(size))) if fam == 'inter' else 0)
        feats = ['tnum'] if fam == 'outfit' else None
        k = size / EM
        tr = TRACK.get(fam, 0) * size
        adv = f.getlength(text, features=feats) * k + tr * len(text)
        l, t, r, b = f.getbbox(text, anchor='ls', features=feats)
        _runs[key] = (adv, l * k, r * k + tr * (len(text) - 1), -t * k, b * k)
    return _runs[key]


def measure(text, fam='outfit', size=30, wt=None):
    """(advance, ink left, ink right, ink top above the baseline, ink bottom below it) of a string, in px.
    A sharp is set in the music font as the kit's L.spellInto sets it (LEAD-ANSWERS 86: 1.06 of the size, raised
    0.3 em, 0.06 em further after an italic capital, its ink grown by half its stroke: 0.8 px at 48 px in Outfit 600,
    in proportion to the size and the weight over 400, none in the serif); every other character in the text's own
    font."""
    wt = wt or WEIGHT[fam]
    x, left, right, top, bot = 0.0, 0.0, 0.0, 0.0, 0.0
    run = ''
    parts = []
    for ch in text:
        if ch == '♯':
            if run:
                parts.append((run, fam, wt)); run = ''
            parts.append((ch, 'music', 400))
        else:
            run += ch
    if run:
        parts.append((run, fam, wt))
    prev = ''
    for t, f, w in parts:
        if f == 'music':
            if fam == 'serif' and prev[-1:].isupper():
                x += 0.06 * size                           # after an italic capital
            sw = 0 if fam == 'serif' else size * 0.8 / 48 * max(0, (wt - 400) / 200) / 2
            adv, l, r, up, down = _run(t, f, size * 1.06, w)
            l, r, up, down = l - sw, r + sw, up + 0.3 * size + sw, down - 0.3 * size + sw
        else:
            adv, l, r, up, down = _run(t, f, size, w)
        left, right = min(left, x + l), max(right, x + r)
        top, bot = max(top, up), max(bot, down)
        x += adv
        prev = t
    return x, left, max(right, x), top, bot


def metrics(fam='outfit', size=30, wt=None):
    """The family's own heights at a size: (cap height, x-height, ascender, descender), px."""
    return (measure('H', fam, size, wt)[3], measure('x', fam, size, wt)[3], measure('dlkb', fam, size, wt)[3],
            measure('gjpqy', fam, size, wt)[4])


def place(s, dx, dy):
    f = lambda x, y: (s * x + dx, s * y + dy)
    f.s = s
    return f


def frame(s, ox, oy):
    return place(s, ox, oy)


F0 = frame(1, 0, 0)


class T:
    """A type box: text, x, baseline, size; align l, r or c; fam and weight; a plate lets it sit on a stroke."""
    kind = 'type'

    def __init__(self, text, x, base, size, fam='outfit', align='l', plate=False, name=None, own=None, wt=None):
        self.text, self.x, self.base, self.size, self.fam, self.align = text, x, base, size, fam, align
        self.plate, self.name, self.own, self.wt = plate, name or text, own, wt

    def adv(self):
        return measure(self.text, self.fam, self.size, self.wt)[0]

    def left(self):
        w = self.adv()
        return self.x - (w if self.align == 'r' else w / 2 if self.align == 'c' else 0)

    def box(self):
        w, l, r, top, bot = measure(self.text, self.fam, self.size, self.wt)
        x = self.left()
        return (x + l, self.base - top, x + r, self.base + bot)

    def xf(self, f):
        x, b = f(self.x, self.base)
        return T(self.text, x, b, self.size * f.s, self.fam, self.align, self.plate, self.name, self.own, self.wt)

    def pulsed(self, k):
        """The label at the peak of a counted pulse: scaled k about its own left baseline point."""
        return T(self.text, self.left(), self.base, self.size * k, self.fam, 'l', self.plate, self.name, self.own, self.wt)

    def about(self, c, k):
        """Scaled k about a point (a capsule's centre): for a pill's or a chip's pulse."""
        x0 = c[0] + k * (self.left() - c[0])
        return T(self.text, x0, c[1] + k * (self.base - c[1]), self.size * k, self.fam, 'l', self.plate, self.name, self.own, self.wt)


class Para(T):
    """A paragraph: several lines of one text, one object (its own leading is not a clearance)."""

    def __init__(self, lines, x, base, size, pitch, fam='outfit', name=None, own=None, wt=None):
        T.__init__(self, max(lines, key=len), x, base, size, fam, 'l', False, name or lines[0], own, wt)
        self.lines, self.pitch = lines, pitch

    def box(self):
        ms = [measure(l, self.fam, self.size, self.wt) for l in self.lines]
        return (self.x + min(m[1] for m in ms), self.base - ms[0][3], self.x + max(m[2] for m in ms),
                self.base + self.pitch * (len(self.lines) - 1) + ms[-1][4])

    def xf(self, f):
        x, b = f(self.x, self.base)
        return Para(self.lines, x, b, self.size * f.s, self.pitch * f.s, self.fam, self.name, self.own, self.wt)


class C:
    """A stroke circle: a bead (its lit halo is r + 12, so 12 px from the bead clears the halo). A stroked ring (a
    dashed ring or bead, the ring timer) gives its stroke width w: its ink reaches r + w / 2 (LEAD-ANSWERS 79)."""
    kind = 'stroke'

    def __init__(self, cx, cy, r, name='bead', own=None, w=0):
        self.cx, self.cy, self.r, self.name, self.own, self.w = cx, cy, r, name, own, w

    def xf(self, f):
        x, y = f(self.cx, self.cy)
        return C(x, y, self.r * f.s, self.name, self.own, self.w * f.s)

    def pulsed(self, k):
        return C(self.cx, self.cy, self.r * k, self.name, self.own, self.w * k)

    def dist(self, b):
        dx = max(b[0] - self.cx, 0, self.cx - b[2]); dy = max(b[1] - self.cy, 0, self.cy - b[3])
        return math.hypot(dx, dy) - self.r - self.w / 2

    def bbox(self):
        e = self.r + self.w / 2
        return (self.cx - e, self.cy - e, self.cx + e, self.cy + e)


class G:
    """A stroke segment (a joining line, an arrow, a measure, a hairline, an underline)."""
    kind = 'stroke'

    def __init__(self, a, b, w=2, name='line', own=None):
        self.a, self.b, self.w, self.name, self.own = a, b, w, name, own

    def xf(self, f):
        return G(f(*self.a), f(*self.b), self.w * f.s, self.name, self.own)

    def dist(self, b, n=60):
        best = 1e9
        for i in range(n + 1):
            t = i / n; x = self.a[0] + t * (self.b[0] - self.a[0]); y = self.a[1] + t * (self.b[1] - self.a[1])
            best = min(best, math.hypot(max(b[0] - x, 0, x - b[2]), max(b[1] - y, 0, y - b[3])))
        return best - self.w / 2

    def bbox(self):
        return (min(self.a[0], self.b[0]), min(self.a[1], self.b[1]), max(self.a[0], self.b[0]), max(self.a[1], self.b[1]))


class R:
    """A stroke rectangle: a capsule, a chip, a panel. Type it frames names it in `own`. `out`: the width of an
    outline stroked outside the box (LEAD-ANSWERS 79): a clearance from outside is measured to its outer edge."""
    kind = 'stroke'

    def __init__(self, x0, y0, x1, y1, name='frame', own=None, out=0):
        self.r, self.name, self.own, self.out = (x0, y0, x1, y1), name, own, out

    def xf(self, f):
        (x0, y0), (x1, y1) = f(self.r[0], self.r[1]), f(self.r[2], self.r[3])
        return R(x0, y0, x1, y1, self.name, self.own, self.out * f.s)

    def about(self, c, k):
        r = self.r
        return R(c[0] + k * (r[0] - c[0]), c[1] + k * (r[1] - c[1]), c[0] + k * (r[2] - c[0]), c[1] + k * (r[3] - c[1]), self.name, self.own, self.out * k)

    def centre(self):
        return ((self.r[0] + self.r[2]) / 2, (self.r[1] + self.r[3]) / 2)

    def dist(self, b):
        r = self.r
        if b[0] >= r[0] and b[2] <= r[2] and b[1] >= r[1] and b[3] <= r[3]:      # inside: distance to the nearest edge
            return min(b[0] - r[0], r[2] - b[2], b[1] - r[1], r[3] - b[3])
        dx = max(r[0] - b[2], b[0] - r[2], 0); dy = max(r[1] - b[3], b[1] - r[3], 0)
        return math.hypot(dx, dy) - self.out if (dx or dy) else -1.0

    def bbox(self):
        r, o = self.r, self.out
        return (r[0] - o, r[1] - o, r[2] + o, r[3] + o)


def rr(a, b):
    return math.hypot(max(a[0] - b[2], b[0] - a[2], 0), max(a[1] - b[3], b[1] - a[3], 0))


def cap_base(cy, size, fam='outfit', wt=None):
    """A capsule's baseline: the family's ascender and descender centred on the capsule's centre line,
    the same for every word, so two capsules in a row share a baseline whatever their letters."""
    _, _, asc, desc = metrics(fam, size, wt)
    return cy + (asc - desc) / 2


def capsule(text, x0, cy, size, h=54, pad=24, fam='outfit', name=None, x1=None, wt=None, out=None):
    """A pill, chip or capsule: its frame and its text. Its width is the text's measured advance plus two pads. Its
    outline is stroked outside the box (`out`): a chip's (pad 14) 1.5 px, a pill's or capsule's 2 px, as the kit."""
    w = measure(text, fam, size, wt)[0]
    x1 = x1 if x1 is not None else x0 + w + 2 * pad
    nm = name or text
    out = out if out is not None else (1.5 if pad <= 14 else 2)
    return [R(x0, cy - h / 2, x1, cy + h / 2, name='capsule ' + nm, own=nm, out=out), T(text, x0 + pad, cap_base(cy, size, fam, wt), size, fam, name=nm, own=nm, wt=wt)]


def end_of(t):
    """A type box's right edge: where a ring timer or a check is placed from."""
    return t.box()[2]


def beads(pl, rows, r=20, name='bead', cols=None, w=0):
    """Beads on rows; w: a dashed bead's stroke width (its ink reaches r + w / 2)."""
    cols = cols or range(len(rows))
    return [C(*pl(X(c), Y(k)), r * pl.s, f'{name} {i + 1}', w=w * pl.s) for i, (c, k) in enumerate(zip(cols, rows))]


def joins(pl, rows, w=4, name='line', cols=None):
    cols = list(cols or range(len(rows)))
    pts = [pl(X(c), Y(k)) for c, k in zip(cols, rows)]
    return [G(pts[i], pts[i + 1], w * pl.s, f'{name} seg {i + 1}') for i in range(len(pts) - 1)]


def line(pl, key, r=20, name=None, w=4):
    name = name or 'line ' + key
    return beads(pl, LINES[key], r, name) + joins(pl, LINES[key], w, name)


def strip(pl, texts, base, size, at='beads', fam='outfit', name='strip', wt=None):
    """One label under each bead (at='beads') or between each pair (at='gaps'); x by the place, baseline on screen."""
    out = []
    for i, t in enumerate(texts):
        if t is None:
            continue
        x = pl(X(i) + (80 if at == 'gaps' else 0), 0)[0]
        out.append(T(t, x, base, size, fam, 'c', name=f'{name} {i + 1} "{t}"', wt=wt))
    return out


def host_boxes(where):
    out = []
    for x, size, face in HOSTS[where]:
        w, h = 0.53 * size / 2, 0.64 * size
        arc = 40 * size / 300
        body = (x - w, FLOOR - h, x + w, FLOOR)
        keep = (body[0] - 20, body[1] - 20, body[2] + 20, FLOOR)
        arcs = (body[2], body[1], body[2] + arc, FLOOR) if face == 'r' else (body[0] - arc, body[1], body[0], FLOOR)
        out.append((keep, arcs))
    return out


class Moment:
    def __init__(self, name, items, hosts=None, note=''):
        self.name, self.items, self.hosts, self.note = name, [i for i in items if i is not None], hosts, note


def check(m, lim=12.0, xmin=120, xmax=1800, quiet=False):
    """Every type box of a moment against the floor, the frame's margins, the hosts, every stroke and every other type."""
    bad = []
    types = [i for i in m.items if i.kind == 'type']
    strokes = [i for i in m.items if i.kind == 'stroke']
    tight = []
    one_text = lambda a, b: a.own and a.own == b.own and str(a.own).startswith('text:')      # two lines of one text: its own leading
    for t in types:
        b = t.box()
        if not (b[3] <= FLOOR - lim or b[1] >= FLOOR + lim):
            bad.append(f'{t.name}: {FLOOR - b[3]:.1f} px over the floor')
        if b[0] < xmin - 0.5 or b[2] > xmax + 0.5 or b[1] < 40:
            bad.append(f'{t.name}: outside the margins (x {b[0]:.0f} to {b[2]:.0f}, top {b[1]:.0f})')
        for keep, arcs in host_boxes(m.hosts):
            if rr(b, keep) <= 0:
                bad.append(f'{t.name}: inside a host\'s keep-out')
            elif rr(b, arcs) < lim:
                bad.append(f'{t.name}: {rr(b, arcs):.1f} px from a host\'s arcs')
        for s in strokes:
            if isinstance(s, G) and s.own and s.own == t.own:
                continue                                     # its own underline or leader, or a plated label's own stroke
            d = s.dist(b)
            if s.own and s.own == t.own:                     # its own frame: the inner margin
                if d < lim - 0.01:
                    bad.append(f'{t.name}: {d:.1f} px inside its own {s.name}')
                elif d < lim + 4:
                    tight.append((d, f'{t.name} inside its own {s.name}'))
                continue
            if d < lim - 0.01:
                bad.append(f'{t.name} to {s.name}: {d:.1f} px')
            elif d < lim + 4:
                tight.append((d, f'{t.name} to {s.name}'))
    for i, a in enumerate(types):
        for b_ in types[i + 1:]:
            if one_text(a, b_):
                continue
            d = rr(a.box(), b_.box())
            if d < lim - 0.01:
                bad.append(f'{a.name} to {b_.name}: {d:.1f} px')
            elif d < lim + 4:
                tight.append((d, f'{a.name} to {b_.name}'))
    for s in strokes:                                        # no stroke inside a host's keep-out
        for keep, arcs in host_boxes(m.hosts):
            if rr(s.bbox(), keep) <= 0 and not s.name.startswith('floor'):
                bad.append(f'{s.name}: inside a host\'s keep-out')
    return bad, sorted(tight)


def flight(name, m, mover, p, q, s0, s1, fam='outfit', out_by=0.35, in_from=0.65, steps=200, lim=12.0, skip=()):
    """A label flying in a straight line from p to q (its left baseline point), its size going from s0 to s1.
    It fades out by `out_by` of the way and in from `in_from`, so only those two stretches are checked."""
    bad = {}
    for i in range(steps + 1):
        u = i / steps
        if out_by < u < in_from:
            continue                                         # not on screen: nothing to clear
        b = T(mover, p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1]), s0 + u * (s1 - s0), fam).box()
        for it in m.items:
            if it.name in skip or it.name == mover:
                continue
            d = rr(b, it.box()) if it.kind == 'type' else it.dist(b)
            if d < lim - 0.01 and d < bad.get(it.name, (99,))[0]:
                bad[it.name] = (round(d, 1), f'at {u:.2f} of the way')
    return [f'{name}: {k} {v[0]} px ({v[1]})' for k, v in bad.items()]


def ring(name, m, c, reach, w=2.0, lim=12.0, skip=()):
    """An echo ring grown to `reach` (its centre line) from its bead's centre, against every type box of a moment.
    `w`: its stroke on screen (2 px, 2.4 under F-lift's 1.2): its ink reaches reach + w / 2 (LEAD-ANSWERS 98)."""
    out = []
    for t in m.items:
        if t.kind == 'type' and t.name not in skip:
            b = t.box()
            d = math.hypot(max(b[0] - c[0], 0, c[0] - b[2]), max(b[1] - c[1], 0, c[1] - b[3])) - reach - w / 2
            if d < lim - 0.01:
                out.append(f'{name}: ring to {t.name} {d:.1f} px')
    return out
