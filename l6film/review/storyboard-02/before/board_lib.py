"""The board's geometry kit: boxes, strokes, places, framings and the checks tools/board-geom.py runs.

Imported by tools/board-geom.py; nothing here is the film's. A type box is the critic's own model
(review/storyboard-01/work/geom.py), so a second reader's arithmetic agrees with this one:
width = chars x size x 0.5 (Outfit, Inter), 0.78 (JetBrains Mono with its .18em tracking) or 0.4
(Instrument Serif italic); the cap top is 0.7 x size over the baseline; a text with a descender
(g j p q y , ;) reaches 0.2 x size under it. Real fonts are measured in the lab stills.
"""
import math

W = {'outfit': 0.5, 'inter': 0.5, 'mono': 0.78, 'serif': 0.4}
CAP, DESC = 0.7, 0.2
FLOOR = 840
X = lambda i: 420 + 160 * i          # chart units: bead i's column
Y = lambda k: 745 - 30 * k           # chart units: row k's centre (C4 = 0)
LINES = {'C': [0, 0, 7, 7, 9, 9, 7], 'Fs': [6, 6, 13, 13, 15, 15, 13], 'E': [4, 4, 11, 11, 13, 13, 11],
         'A': [-3, -3, 4, 4, 6, 6, 4], 'sw': [0, 0, 2, 2, 9, 9, 7], 'l2': [5, 5, 4, 4, 2, 2, 0]}
AULD = [(0, 0), (1, 5), (2.5, 5), (3, 5), (4, 9), (5, 7), (6.5, 5), (7, 7)]      # (column, row)
HOSTS = {'corners': [(110, 300, 'r'), (1800, 300, 'l')], 'small': [(100, 240, 'r'), (1820, 240, 'l')],
         'right': [(1290, 300, 'r'), (1800, 300, 'l')], 'end': [(1290, 400, 'r'), (1610, 400, 'l')], None: []}


def place(s, dx, dy):
    f = lambda x, y: (s * x + dx, s * y + dy)
    f.s = s
    return f


def frame(s, ox, oy):
    return place(s, ox, oy)


F0 = frame(1, 0, 0)


class T:
    """A type box: text, x, baseline, size; align l, r or c; fam; a plate lets it sit on a stroke."""
    kind = 'type'

    def __init__(self, text, x, base, size, fam='outfit', align='l', plate=False, name=None, own=None):
        self.text, self.x, self.base, self.size, self.fam, self.align = text, x, base, size, fam, align
        self.plate, self.name, self.own = plate, name or text, own

    def box(self):
        w = W[self.fam] * self.size * len(self.text)
        x = self.x - (w if self.align == 'r' else w / 2 if self.align == 'c' else 0)
        d = DESC * self.size if any(c in self.text for c in 'gjpqy,;') else 0
        return (x, self.base - CAP * self.size, x + w, self.base + d)

    def xf(self, f):
        x, b = f(self.x, self.base)
        return T(self.text, x, b, self.size * f.s, self.fam, self.align, self.plate, self.name, self.own)


class Para(T):
    """A paragraph: several lines of one text, one object (its own leading is not a clearance)."""

    def __init__(self, lines, x, base, size, pitch, fam='outfit', name=None, own=None):
        T.__init__(self, max(lines, key=len), x, base, size, fam, 'l', False, name or lines[0], own)
        self.lines, self.pitch = lines, pitch

    def box(self):
        b = T.box(self)
        last = self.lines[-1]
        d = DESC * self.size if any(c in last for c in 'gjpqy,;') else 0
        return (b[0], self.base - CAP * self.size, b[2], self.base + self.pitch * (len(self.lines) - 1) + d)

    def xf(self, f):
        x, b = f(self.x, self.base)
        return Para(self.lines, x, b, self.size * f.s, self.pitch * f.s, self.fam, self.name, self.own)


class C:
    """A stroke circle: a bead (its lit halo is r + 12, so 12 px from the bead clears the halo)."""
    kind = 'stroke'

    def __init__(self, cx, cy, r, name='bead', own=None):
        self.cx, self.cy, self.r, self.name, self.own = cx, cy, r, name, own

    def xf(self, f):
        x, y = f(self.cx, self.cy)
        return C(x, y, self.r * f.s, self.name, self.own)

    def dist(self, b):
        dx = max(b[0] - self.cx, 0, self.cx - b[2]); dy = max(b[1] - self.cy, 0, self.cy - b[3])
        return math.hypot(dx, dy) - self.r

    def bbox(self):
        return (self.cx - self.r, self.cy - self.r, self.cx + self.r, self.cy + self.r)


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
    """A stroke rectangle: a capsule, a chip, a panel. Type it frames names it in `own`."""
    kind = 'stroke'

    def __init__(self, x0, y0, x1, y1, name='frame', own=None):
        self.r, self.name, self.own = (x0, y0, x1, y1), name, own

    def xf(self, f):
        (x0, y0), (x1, y1) = f(self.r[0], self.r[1]), f(self.r[2], self.r[3])
        return R(x0, y0, x1, y1, self.name, self.own)

    def dist(self, b):
        r = self.r
        if b[0] >= r[0] and b[2] <= r[2] and b[1] >= r[1] and b[3] <= r[3]:      # inside: distance to the nearest edge
            return min(b[0] - r[0], r[2] - b[2], b[1] - r[1], r[3] - b[3])
        dx = max(r[0] - b[2], b[0] - r[2], 0); dy = max(r[1] - b[3], b[1] - r[3], 0)
        return math.hypot(dx, dy) if (dx or dy) else -1.0

    def bbox(self):
        return self.r


def rr(a, b):
    return math.hypot(max(a[0] - b[2], b[0] - a[2], 0), max(a[1] - b[3], b[1] - a[3], 0))


def capsule(text, x0, cy, size, h=52, pad=24, fam='outfit', name=None, x1=None):
    """A pill, chip or capsule: its frame and its text, the ink centred in the height."""
    w = W[fam] * size * len(text)
    d = DESC * size if any(c in text for c in 'gjpqy,;') else 0
    base = cy + (CAP * size - d) / 2
    x1 = x1 if x1 is not None else x0 + w + 2 * pad
    nm = name or text
    return [R(x0, cy - h / 2, x1, cy + h / 2, name='capsule ' + nm, own=nm), T(text, x0 + pad, base, size, fam, name=nm, own=nm)]


def beads(pl, rows, r=20, name='bead', cols=None):
    cols = cols or range(len(rows))
    return [C(*pl(X(c), Y(k)), r * pl.s, f'{name} {i + 1}') for i, (c, k) in enumerate(zip(cols, rows))]


def joins(pl, rows, w=4, name='line', cols=None):
    cols = list(cols or range(len(rows)))
    pts = [pl(X(c), Y(k)) for c, k in zip(cols, rows)]
    return [G(pts[i], pts[i + 1], w * pl.s, f'{name} seg {i + 1}') for i in range(len(pts) - 1)]


def line(pl, key, r=20, name=None, w=4):
    name = name or 'line ' + key
    return beads(pl, LINES[key], r, name) + joins(pl, LINES[key], w, name)


def strip(pl, texts, base, size, at='beads', fam='outfit', name='strip'):
    """One label under each bead (at='beads') or between each pair (at='gaps'); x by the place, baseline on screen."""
    out = []
    for i, t in enumerate(texts):
        if t is None:
            continue
        x = pl(X(i) + (80 if at == 'gaps' else 0), 0)[0]
        out.append(T(t, x, base, size, fam, 'c', name=f'{name} {i + 1} "{t}"'))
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
                continue
            if d < lim - 0.01:
                bad.append(f'{t.name} to {s.name}: {d:.1f} px')
            elif d < lim + 4:
                tight.append((d, f'{t.name} to {s.name}'))
    for i, a in enumerate(types):
        for b_ in types[i + 1:]:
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


def flight(name, m, mover, route, sizes, steps=120, lim=12.0, skip=()):
    """A type box moving along a polyline (its left baseline point), its size interpolated leg by leg, against a moment."""
    bad = {}
    legs = list(zip(route, route[1:]))
    for li, (p, q) in enumerate(legs):
        for i in range(steps + 1):
            u = i / steps
            x, base = p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1])
            size = sizes[li] + u * (sizes[li + 1] - sizes[li])
            b = T(mover, x, base, size).box()
            for it in m.items:
                if it.name in skip or it.name == mover:
                    continue
                d = rr(b, it.box()) if it.kind == 'type' else it.dist(b)
                if d < lim - 0.01 and d < bad.get(it.name, (99,))[0]:
                    bad[it.name] = (round(d, 1), f'leg {li + 1} at {u:.2f}')
    return [f'{name}: {k} {v[0]} px ({v[1]})' for k, v in bad.items()]


def ring(name, m, c, reach, lim=12.0, skip=()):
    """An echo ring grown to `reach` from its bead's centre, against every type box of a moment."""
    out = []
    for t in m.items:
        if t.kind == 'type' and t.name not in skip:
            b = t.box()
            d = math.hypot(max(b[0] - c[0], 0, c[0] - b[2]), max(b[1] - c[1], 0, c[1] - b[3])) - reach
            if d < lim - 0.01:
                out.append(f'{name}: ring to {t.name} {d:.1f} px')
    return out
