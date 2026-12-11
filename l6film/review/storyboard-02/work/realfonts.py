"""Run the board's own stills (tools/board-geom.py's data) with real font metrics instead of the 0.5/0.4 em estimates.
Reads tools/ only; writes nothing there."""
import sys, os, runpy, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.normpath(os.path.join(HERE, '..', '..', '..', 'tools'))
sys.path.insert(0, TOOLS); sys.path.insert(0, HERE)
import board_lib as BL
from fontm import measure
from PIL import ImageFont

WG = {'outfit': 600, 'inter': 400, 'mono': 500, 'serif': 400}
_sharp = ImageFont.truetype(os.path.join(os.path.dirname(TOOLS), 'assets', 'fonts', 'NotoMusic-Regular.ttf'), 200)
SHARP_ADV = _sharp.getlength('♯') / 200.0

def real(text, fam, size):
    tr = 0.18 if fam == 'mono' else 0.0
    n = text.count('♯')
    t = text.replace('♯', '').replace('›', '>').replace('≠', '=').replace('−', '-')
    if not t:
        return SHARP_ADV * size * n, 0.7 * size, 0.0
    adv, l, r, top, bot = measure(t, fam, size, WG[fam], tr)
    return adv + SHARP_ADV * size * n, top, max(bot, 0.0)

def tbox(self):
    w, top, bot = real(self.text, self.fam, self.size)
    x = self.x - (w if self.align == 'r' else w / 2 if self.align == 'c' else 0)
    return (x, self.base - top, x + w, self.base + bot)

def pbox(self):
    ws = [real(l, self.fam, self.size) for l in self.lines]
    w = max(a[0] for a in ws)
    return (self.x, self.base - ws[0][1], self.x + w, self.base + self.pitch * (len(self.lines) - 1) + ws[-1][2])

EST_T, EST_P = BL.T.box, BL.Para.box
if '--est' not in sys.argv:
    BL.T.box = tbox
    BL.Para.box = pbox
argv = sys.argv
sys.argv = ['board-geom.py']
ns = runpy.run_path(os.path.join(TOOLS, 'board-geom.py'), run_name='geom')
sys.argv = argv
M = ns['M']
if __name__ == '__main__':
    fails = 0
    for m in M:
        bad, tight = BL.check(m)
        if bad:
            print('FAIL ' + m.name)
            for b in bad:
                print('       ' + b)
            fails += len(bad)
    print(fails, 'failures with real font metrics over', len(M), 'stills')
