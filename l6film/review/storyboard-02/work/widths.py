import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fontm import measure
def w(text, fam, size, wg, est):
    tr = 0.18 if fam == 'mono' else 0
    adv, l, r, top, bot = measure(text, fam, size, wg, tr)
    print(f'{text!r:52s} {fam:6s} {size:5.1f}/{wg}: width {adv:7.1f} (est {est * size * len(text):7.1f})  top {top:5.1f} (est {0.7*size:5.1f})  below {bot:4.1f}')
    return adv
print('-- single letters and digits at 48 px, Outfit 600')
for t in 'C D E F G A B 0 1 2 3 4 5 7'.split():
    w(t, 'outfit', 48, 600, 0.5)
for t in ('+7', '+2', '+4', '−2', '−1', 'P5 · 7', 'P4 · 5', 'do', 're', 'mi', 'fa', 'so', 'la'):
    w(t, 'outfit', 48, 600, 0.5)
print('-- guide')
for t in ('do', 're', 'mi', 'fa', 'so', 'la', 'do = D3 · Merc', 'do = D4 · Tavi', 'do = F3 · Merc', 'do = F4 · Tavi'):
    w(t, 'outfit', 44, 600, 0.5); w(t, 'outfit', 52.8, 600, 0.5)
for t in ('an octave up', '+3 semitones', 'Nothing listens', 'one tune · two starting notes'):
    w(t, 'outfit', 30, 600, 0.5); w(t, 'outfit', 36, 600, 0.5)
print('-- questions and their rings')
w('Which changes?', 'outfit', 36, 600, 0.5)
w('How many big jumps?', 'outfit', 44, 600, 0.5)
w('In D major, which note is mi?', 'outfit', 44, 600, 0.5)
w('wider or narrower than a fifth?', 'outfit', 40, 600, 0.5)
w('Is it still "Twinkle"?', 'outfit', 36, 600, 0.5)
for q in ('What stayed the same?', 'A step or a leap?', 'Is this "Twinkle"?'):
    w(q, 'serif', 56, 400, 0.4)
print('-- other lines')
for t, f, s, g in (('a fair guess: most notes did match', 'outfit', 30, 500), ('Yes: most notes are the same', 'outfit', 32, 600), ('No: it changes', 'outfit', 32, 600),
                   ('THE BETTER IDEA', 'mono', 30, 500), ('a tune is a pattern of intervals', 'serif', 72, 400), ('enough singing for today', 'outfit', 30, 500),
                   ('rest before you sing again', 'outfit', 30, 500), ('either way: just listen to the next one', 'outfit', 30, 600),
                   ('weeks, see a doctor (a GP or an', 'inter', 40, 400), ('swallowing is hard, get help', 'inter', 40, 400), ('If hoarseness or discomfort lasts more', 'inter', 30, 400),
                   ('Sore, hoarse or unwell today?', 'outfit', 36, 700), ('Stop immediately if anything', 'outfit', 36, 700), ('feels uncomfortable.', 'outfit', 36, 700),
                   ('the distance between two notes', 'outfit', 30, 600), ('1 leap · 6 steps · 6 repeats', 'outfit', 36, 600), ('C up to G: 7 semitones', 'outfit', 36, 600),
                   ('Books often give a voice type two octaves.', 'outfit', 44, 600), ('worth more than your highest note?', 'serif', 60, 400), ('Why is your comfortable middle', 'serif', 60, 400),
                   ('+6 semitones', 'outfit', 43.2, 600), ('every gap the same', 'outfit', 43.2, 600), ('no note the same', 'outfit', 43.2, 600), ('a different tune?', 'outfit', 43.2, 600),
                   ('the fifth: a tone wider', 'outfit', 36, 600), ('5 letters: a fifth', 'outfit', 40, 600), ('7 semitones: perfect', 'outfit', 40, 600),
                   ('Change every note, keep the intervals:', 'outfit', 36, 600), ('Keep five notes, swap two intervals:', 'outfit', 36, 600), ('on a piano: a row of keys to press', 'outfit', 32, 600),
                   ('hear a leap: which tune starts that way?', 'outfit', 30, 500), ('"twin-kle, twin-kle"', 'outfit', 36, 600), ('Perfect fourth', 'outfit', 36, 600), ("Lesson 1's two As", 'outfit', 36, 600),
                   ('mercurypitch.com/pitch-training', 'outfit', 52, 600), ('two notes, the second higher · sing them back', 'outfit', 32, 600),
                   ('Sing at about speaking volume, and stop immediately', 'inter', 30, 400), ('Interval Trainer will be here when', 'outfit', 30, 500), ('after "Effortful", "Uncomfortable"', 'outfit', 30, 500),
                   ('two notes: name the interval', 'outfit', 30, 600), ('mercurypitch.com/ear-lab,', 'outfit', 30, 600), ('then tap Shape, then Leap', 'outfit', 30, 600), ('For your ear · no singing', 'outfit', 30, 500), ("Ear Lab's Leap", 'serif', 64, 400),
                   ('Interval Trainer', 'serif', 96, 400), ('Your turn.', 'serif', 110, 400), ('How did that feel?', 'serif', 64, 400), ('Intervals', 'serif', 170, 400), ('the distance between notes', 'serif', 84, 400),
                   ('Is it the ups and downs?', 'serif', 140, 400), ('Names for the distances', 'serif', 140, 400), ('04', 'serif', 250, 400), ('05', 'serif', 250, 400), ('Sing it', 'serif', 170, 400),
                   ('step or leap', 'outfit', 60, 600), ('intervals by tunes you know', 'outfit', 60, 600), ('one phrase · two starting notes', 'outfit', 60, 600),
                   ('contour: which way', 'serif', 64, 400), ('one row = one semitone', 'outfit', 34, 600), ('2 intervals changed', 'outfit', 44, 600), ('every up and down the same', 'outfit', 36, 600),
                   ('Twin-', 'outfit', 30, 500), ('won-', 'outfit', 30, 500), ('what', 'outfit', 30, 500), ('same', 'outfit', 36, 600), ('down', 'outfit', 36, 600),
                   ('Resting? Just listen', 'outfit', 32, 600), ('Sing with the line', 'outfit', 32, 600), ('Uncomfortable', 'outfit', 30, 600), ('Do-re-mi', 'outfit', 30, 600), ('transpose', 'outfit', 44, 600), ('interval', 'outfit', 44, 600),
                   ('FIND YOUR PITCH · LESSON 06', 'mono', 30, 500), ('04 · IS IT THE UPS AND DOWNS?', 'mono', 30, 500), ('05 · NAMES FOR THE DISTANCES', 'mono', 30, 500),
                   ('Interval Trainer and Leap are free', 'outfit', 44, 500), ('mercurypitch.com/pitch-training', 'outfit', 72, 600), ('like "Should auld"', 'outfit', 30, 600), ('a leap?', 'outfit', 40, 600), ('the names move with home', 'serif', 48, 400)):
    w(t, f, s, g, 0.78 if f == 'mono' else 0.4 if f == 'serif' else 0.5)
