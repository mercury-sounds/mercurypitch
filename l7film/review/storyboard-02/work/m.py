# own measure: PIL, the film's font files; independent of tools/board_lib.py
import sys, os
from PIL import ImageFont
FD = sys.argv[1]
EM = 1000
def font(fam, wt=None, opsz=None):
    fn = {'outfit':'Outfit-wght.ttf','inter':'Inter-opsz-wght.ttf','mono':'JetBrainsMono-wght.ttf','serif':'InstrumentSerif-Italic.ttf'}[fam]
    f = ImageFont.truetype(os.path.join(FD, fn), EM)
    try:
        axes = f.get_variation_axes()
    except Exception:
        axes = None
    if axes:
        vals = []
        for a in axes:
            nm = a['name'].decode() if isinstance(a['name'], bytes) else a['name']
            if 'eight' in nm: vals.append(wt)
            elif 'ptical' in nm: vals.append(min(max(opsz or 14, a['minimum']), a['maximum']))
            else: vals.append(a['default'])
        f.set_variation_by_axes(vals)
    return f
def meas(text, fam='outfit', size=30, wt=None):
    wt = wt or {'outfit':600,'inter':400,'mono':500,'serif':400}[fam]
    f = font(fam, wt, min(32, max(14, round(size))))
    feats = ['tnum'] if fam == 'outfit' else None
    k = size / EM
    tr = 0.18 * size if fam == 'mono' else 0
    adv = f.getlength(text, features=feats) * k + tr * len(text)
    l, t, r, b = f.getbbox(text, anchor='ls', features=feats)
    return adv, l * k, r * k + tr * (len(text) - 1), -t * k, b * k   # advance, ink l, ink r, above, below
if __name__ == '__main__':
    rows = [
     ('Easy','outfit',48,None),('Workable','outfit',48,None),('Effortful','outfit',48,None),('Uncomfortable','outfit',48,None),
     ('enough singing for today','outfit',40,500),('rest before you sing again','outfit',40,500),('one gentle siren, done','outfit',40,500),
     ('If hoarseness or discomfort lasts more than a couple of weeks,','inter',40,None),
     ('see a doctor (a GP or an ear, nose and throat specialist).','inter',40,None),
     ('If it’s very painful, or breathing or swallowing is hard,','inter',40,None),('get help straight away.','inter',40,None),
     ('“Twinkle”:','outfit',48,None),('9 of 24 semitones','outfit',48,None),('9 of 24','outfit',48,None),
     ('oo','outfit',48,None),('lip trill','outfit',48,None),('ng','outfit',48,None),
     ('Mezzo-','outfit',48,None),('soprano','outfit',48,None),('Soprano','outfit',48,None),('Baritone','outfit',48,None),
     ('notice where it feels easiest','outfit',54,None),
     ('Sore, hoarse or','outfit',36,700),('unwell today?','outfit',36,700),('Just listen along.','outfit',36,700),
     ('Stop immediately','outfit',36,700),('if anything feels','outfit',36,700),('uncomfortable.','outfit',36,700),
     ('Nothing listens','outfit',36,None),('listening along?','outfit',36,None),('watch the line','outfit',36,None),
     ('more notes = a better singer?','outfit',48,None),('the whole tune: 9 of 24 semitones','outfit',52,None),
     ('where did the glide feel easiest?','serif',52,None),('near your comfortable middle','serif',52,None),
     ('middle','outfit',48,None),('the ends','outfit',48,None),('push','outfit',36,None),
     ('Merc: lower','outfit',57.6,None),('Tavi: an octave up','outfit',57.6,None),
     ('soft palate:','outfit',44,None),('the back of the roof','outfit',36,None),('of your mouth','outfit',36,None),('as in “sing”','outfit',44,None),
     ('QUICK CHECK','mono',30,None),('How did that feel?','serif',64,None),('Your siren','serif',64,None),
     ('Sore, hoarse or unwell today? Just listen along.','outfit',34,700),
     ('Lesson 3’s care lines still apply: stop if your voice feels scratchy or hoarse.','outfit',30,500),
     ('Slides, sirens and your range','serif',120,None),('Why is your comfortable middle','serif',60,None),('worth more than your highest note?','serif',60,None),
     ('1 range · 2 comfortable middles · 2 labels','outfit',40,None),('could be a mezzo-soprano','outfit',40,None),
     ('a change of register · every voice has them','outfit',36,None),('copy the slide, not the notes','outfit',43.2,None),
     ('easy low note','outfit',36,None),('only as far as is easy','outfit',36,None),('back down','outfit',36,None),
    ]
    for t, fam, s, wt in rows:
        a, l, r, up, dn = meas(t, fam, s, wt)
        print(f'{a:8.1f} adv  ink {l:5.1f}..{r:7.1f}  up {up:5.1f} down {dn:5.1f}  | {fam} {s} {wt or ""} | {t}')
