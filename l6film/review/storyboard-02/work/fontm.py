"""Real font metrics with PIL/FreeType: width, ink top and bottom relative to the baseline."""
import os
from functools import lru_cache
from PIL import ImageFont, features
FD = '/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/assets/fonts'
FILES = {'outfit': 'Outfit-wght.ttf', 'inter': 'Inter-opsz-wght.ttf', 'mono': 'JetBrainsMono-wght.ttf', 'serif': 'InstrumentSerif-Italic.ttf'}

@lru_cache(maxsize=None)
def font(fam, size, wght):
    f = ImageFont.truetype(os.path.join(FD, FILES[fam]), 200)
    if fam != 'serif':
        try:
            axes = f.get_variation_axes()
            vals = []
            for a in axes:
                nm = a['name'] if isinstance(a['name'], str) else a['name'].decode()
                if 'eight' in nm or nm.lower() == 'wght':
                    vals.append(wght)
                elif 'ptical' in nm or nm.lower() == 'opsz':
                    vals.append(min(max(size, a['minimum']), a['maximum']))
                else:
                    vals.append(a['default'])
            f.set_variation_by_axes(vals)
        except Exception as e:
            print('variation failed', fam, e)
    return f

def measure(text, fam, size, wght=600, tracking=0.0):
    """Returns (advance width, ink left offset, ink right offset, ink top above baseline, ink bottom below baseline) in px at `size`."""
    f = font(fam, int(size) if fam == 'inter' else 0, wght)
    k = size / 200.0
    adv = f.getlength(text) * k + tracking * size * len(text)
    l, t, r, b = f.getbbox(text, anchor='ls')     # relative to the baseline's left point
    extra = tracking * size * (len(text) - 1)
    return adv, l * k, r * k + extra, -t * k, b * k

if __name__ == '__main__':
    print('raqm', features.check('raqm'))
    for fam, w in (('outfit', 600), ('outfit', 500), ('outfit', 700), ('inter', 400), ('mono', 500), ('serif', 400)):
        f = font(fam, 30, w)
        try:
            print(fam, w, [(a['name'], a['minimum'], a['default'], a['maximum']) for a in f.get_variation_axes()])
        except Exception as e:
            print(fam, 'no axes', e)
    for text, fam, size, w, est in (('mercurypitch.com/pitch-training', 'outfit', 72, 600, 0.5), ('Interval Trainer and Leap are free', 'outfit', 44, 500, 0.5),
                                    ('Why can you start "Twinkle, Twinkle" on any note', 'serif', 60, 400, 0.4), ('C', 'outfit', 48, 600, 0.5), ('+7', 'outfit', 48, 600, 0.5),
                                    ('FIND YOUR PITCH · LESSON 06', 'mono', 30, 500, 0.78), ('If hoarseness or discomfort lasts more', 'inter', 30, 400, 0.5)):
        tr = 0.18 if fam == 'mono' else 0
        m = measure(text, fam, size, w, tr)
        print(f'{text!r:55s} {fam} {size}: adv {m[0]:.0f} (est {est * size * len(text):.0f}), ink x {m[1]:.1f}..{m[2]:.1f}, top {m[3]:.1f} (est {0.7 * size:.1f}), bottom {m[4]:.1f}')
