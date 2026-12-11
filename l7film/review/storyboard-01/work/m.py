import sys
sys.path.insert(0, '/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/tools')
sys.dont_write_bytecode = True
from board_lib import *
def box(text, x, base, size, fam='outfit', align='l', wt=None):
    b = T(text, x, base, size, fam, align, wt=wt).box()
    return tuple(round(v,1) for v in b)
if __name__ == '__main__':
    tests = [
     ('2 octaves', 704, 526, 40, 'outfit', 'l', None),
     ('2 octaves · 24 semitones', 704, 526, 40, 'outfit', 'l', None),
     ('the whole tune: 9 of 24 semitones', 704, 526, 40, 'outfit', 'l', None),
     ('middle', 284, 527, 36, 'outfit', 'r', None),
     ('the ends', 284, 327, 30, 'outfit', 'r', None),
     ('turns round here', 1124, 274, 36, 'outfit', 'l', None),
     ('never the whole range', 600, 197, 36, 'outfit', 'l', None),
     ('no steps', 640, 357, 36, 'outfit', 'l', None),
     ('comfortable middle:', 776, 736, 36, 'outfit', 'l', None),
     ('where singing feels easiest', 776, 780, 30, 'outfit', 'l', None),
     ('Why is your comfortable middle', 960, 130, 60, 'serif', 'c', None),
     ('worth more than your highest note?', 960, 200, 60, 'serif', 'c', None),
     ('Slides, sirens and your range', 960, 360, 120, 'serif', 'c', None),
     ('Find Your Pitch · Lesson 07', 960, 460, 48, 'outfit', 'c', None),
     ('illustration: the shape, not measurements', 720, 184, 30, 'inter', 'l', None),
     ('least', 824, 595, 36, 'outfit', 'l', None),
    ]
    for t in tests:
        print(t[0], '->', box(*t))
