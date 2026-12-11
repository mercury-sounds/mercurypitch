"""One-off: script draft 1 as data, written to script.json (kept for the record; script.json is the source from here on).

  python3 -I review/draft-1/build-script.py [--dry]
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
E = []
def mark(i, gap): E.append({'id': i, 'type': 'mark', 'gap': gap})
def line(i, text, facts, gap=None):
    e = {'id': i, 'type': 'line', 'who': 'blue' if i[0] == 'b' else 'orange', 'text': text, 'facts': facts}
    if gap is not None: e['gap'] = gap
    E.append(e)
def sound(i, name, dur, gap, facts): E.append({'id': i, 'type': 'sound', 'sound': name, 'dur': dur, 'gap': gap, 'facts': facts})
def pause(i, dur, gap, facts=None):
    e = {'id': i, 'type': 'pause', 'dur': dur, 'gap': gap}
    if facts: e['facts'] = facts
    E.append(e)
def sting(i, dur, gap): E.append({'id': i, 'type': 'sting', 'dur': dur, 'gap': gap})

# ---- cold open
mark('open', 0.6)
sound('twinkle-hid', 'twinkle', 4.0, 0.0, '27 to 29, 83, 101, 102 [coach] (listen only: the page\'s cold-open play, the tune\'s first line, with no note drawn)')
line('o1', 'If I could reach more notes, would I be a better singer?', '104 (her guess, LESSON.md\'s cold open word for word: the lesson\'s misconception as her question)', 0.3)
line('b1', 'Let\'s see how many a song asks for.', '104 (the page\'s Merc line, word for word)', 0.2)
line('b2', 'This column is two octaves: the span books often give one voice type. How much of it does "Twinkle, Twinkle" use: most of it, or less than half?', '23, 104 (the page\'s predict and its two choices)', 0.3)
pause('predict', 2.0, 0.35)
sound('twinkle-col', 'twinkle', 4.0, 0.35, '27 to 29, 83, 101, 102 [coach] (listen only: each note lights on the column as Merc sings it)')
line('b3', 'Less than half: nine semitones of the column\'s twenty-four.', '23, 27, 104 (the page\'s reveal, its first two sentences, in short)', 0.35)
line('b3a', 'A song asks for a slice of your voice, and you choose where the slice sits.', '104 (the page\'s reveal, its third sentence, word for word)', 0.3)
line('o2', 'So why is your comfortable middle worth more than your highest note?', '1, 104 (the hook, as her question)', 0.3)
pause('hook', 0.8, 0.4)
sting('title', 3.2, 0.4)
line('b4', 'By the end, you\'ll warm up with gentle sirens, lip trills and "ng", find your comfortable middle, and know what a voice type can and can\'t tell you.', '5, 104 (the page\'s promise, word for word)', 0.4)
line('b5', 'From Lesson 3: when you sing a higher note, what are your vocal folds doing?', '3, 105 (L3 quick check 1, word for word, after "From Lesson 3")', 0.6)
pause('q0', 1.8, 0.35)
line('b6', 'Vibrating faster. Stretched longer and tighter, they vibrate faster.', '3, 9, 105 (its answer and its feedback)', 0.35)
# ---- chapter 1
mark('act1', 0.7)
line('o3', 'What does a siren do?', '- (a question: Step 1\'s heading, word for word)', 2.2)
line('b8', 'A siren does that stretch smoothly: one glide up from a low note, and back down.', '8, 9, 106 (Step 1: "that stretch" is the recall\'s, just said)', 0.3)
line('b9', 'Watch the pitch line. Will it draw a staircase, or one smooth hill?', '10, 106 (the film\'s predict: quiz question 1\'s two shapes)', 0.3)
pause('q-siren', 1.5, 0.35)
sound('siren', 'siren-oo', 6.0, 0.35, '8, 21, 56, 82, 101, 102, 106 [coach] (listen only: Merc\'s siren, on "oo")')
line('b10', 'One smooth hill: it slides, and never steps.', '8, 10, 106', 0.35)
line('o4', 'It turned round inside the lit middle. On purpose?', '56, 106 (Step 1\'s Notice, as her question)', 0.3)
line('b11', 'On purpose. When you sing one, keep it gentle, at about speaking volume, and go only as high as is easy.', '46, 106 [coach] (Step 1\'s instruction, word for word after "On purpose.")', 0.3)
# ---- chapter 2
mark('act2', 0.7)
line('o5', 'Why lip trills and "ng"?', '- (a question: Step 2\'s heading, word for word)', 2.2)
line('b12', 'A lip trill sends the siren through loose, buzzing lips.', '11, 107 [coach] (Step 2, word for word)', 0.3)
sound('siren-trill', 'siren-trill', 6.0, 0.35, '21, 82, 101, 102, 107 [coach] (listen only: the same siren on a lip trill)')
line('b13', '"Ng" is the sound at the end of "sing": the back of your tongue touches the soft palate, so the sound leaves through your nose.', '12, 107 [coach] (Step 2; its gloss of the soft palate is on screen)', 0.35)
sound('siren-ng', 'siren-ng', 6.0, 0.35, '21, 82, 101, 102, 107 [coach] (listen only: the same siren on "ng")')
line('o6', 'Same line each time. So the siren is the shape, and the sound is my choice?', '21, 107 (Step 2\'s Notice, as her re-explanation)', 0.35)
line('b14', 'Yes. Both partly close the sound\'s way out, and voice teachers and therapists have long used them.', '13, 14, 107 [coach]', 0.3)
line('o7', 'So do they help singers?', '16, 107 (the page\'s question, as hers)', 0.3)
line('b16', 'That\'s still open. Studies that test singers are few, and most had no comparison group.', '16, 17, 107 [coach]', 0.3)
# ---- chapter 3
mark('act3', 0.7)
line('o8', 'How many notes can my voice reach?', '- (a question: Step 3\'s heading, word for word)', 2.2)
line('b17', 'Your range runs from your lowest note to your highest. The books\' two octaves are a guide, not a rule: some voices reach further.', '22, 23, 24, 25, 108 (Step 3, in short)', 0.3)
line('o9', 'So my range is one fixed number?', '26, 108 (her guess)', 0.3)
line('b18', 'It can move. In one study, adults were recorded three times a day, on two days a month or two apart. For the average adult, the lowest note, the highest note and the range each varied by several semitones.', '26, 108 (Step 3, word for word after "It can move.")', 0.3)
line('b19', 'And a song needs only part of it. "Twinkle" fits in many places, but in the lit middle it has room to spare at both ends.', '27, 84, 108 (Step 3\'s last sentence and its Notice)', 0.35)
# ---- chapter 4
mark('act4', 0.7)
line('o10', 'So why is the middle worth more? Doesn\'t a good singer have the widest range?', '1, 109 (Step 4\'s heading, then the mix-up card\'s belief as her question)', 2.2)
line('b21', 'In a small study, eight adults with untrained voices sang their quietest note at ten pitches across their range. Where did a note seem to need the least air pressure: at the bottom, or near a comfortable pitch?', '30, 109 [coach] (Step 4\'s study, word for word, then the film\'s predict)', 0.3)
pause('predict2', 2.0, 0.35)
sound('climb', 'climb', 4.35, 0.35, '85, 101, 102, 109 [coach] (listen only: the page\'s push note climbs the column, the gauge beside it; no host sings it)')
line('b22', 'Near a comfortable pitch, not at the bottom. The pressure seemed least there, and higher towards the top.', '30, 85, 109 [coach] (Step 4\'s finding, in its own hedged words)', 0.35)
line('b24', 'Singers call that comfortable middle, where singing feels easiest, your tessitoora.', '32, 100, 109 (Step 4, word for word)', 0.3)
line('o12', 'So a song needs a slice, and the middle may take the least push. The widest range doesn\'t make the best singer?', '27, 30, 109 (her re-explanation, with Step 4\'s "may need the least push", then the better idea as her question)', 0.35)
line('b25', 'Right. "A good singer has the widest range" is a common mix-up: a range is one number, easy to count and compare.', '109 (the mix-up card: its belief and why it seems right)', 0.3)
line('b26', 'The better idea: a song asks for a slice of your voice, sung with ease. Put the slice in your comfortable middle.', '109 (the mix-up card\'s better idea, word for word)', 0.3)
# ---- chapter 5
mark('act5', 0.7)
line('o13', 'So am I a tenor, or an alto?', '- (a question: Step 5\'s heading, word for word)', 2.2)
line('b27', 'Those are voice types: names for kinds of voice. Here are six.', '36, 41, 110', 0.3)
line('b28', 'Two singers have the same range. Same voice type?', '38, 110 (Step 5\'s predict, word for word)', 0.3)
pause('predict3', 2.0, 0.35)
line('b29', 'Not always. Teachers also listen for where a voice is most comfortable, and for its colour: how it sounds.', '37, 110 (Step 5\'s reveal)', 0.35)
line('b30', 'These two reach the same notes. One, comfortable high, could be a soprano. The other, comfortable lower, a metso-soprano.', '38, 86, 100, 110', 0.3)
line('o14', 'One range, two comfortable middles, two labels?', '38, 110 (Step 5\'s Notice, as her re-explanation)', 0.3)
line('b31', 'Yes. A voice type is a label, not a box: the spans overlap. A range alone can\'t name yours.', '39, 110', 0.3)
# ---- sing it
mark('sing', 0.7)
line('b32', 'Your turn: one gentle siren on "ng".', '5, 58, 111 [coach]', 2.2)
line('b34', 'Sore, hoarse or unwell today? Just listen along.', '48 [coach]', 0.3)
line('b35', 'Choose listening if anything hurts or singing has felt uncomfortable, if your voice feels unusually hoarse or tired, if notes you usually reach have suddenly gone, if you\'re ill, or if talking or singing feels like hard work today.', '50 [coach] (the comfort check\'s six conditions, word for word)', 0.3)
line('b36', 'Listening along? Rest your voice and watch the line.', '52, 111 [coach] (Lesson 5\'s film\'s line for a listener)', 0.3)
line('b37', 'Otherwise, copy my siren, or Tavi\'s, an octave up: the way it slides, not the exact notes.', '54, 56, 111 [coach] (the voice choice, and the page\'s cue)', 0.5)
line('b38', 'Hum "ng". Start on an easy low note, glide up only as far as is easy, and come back down, at about speaking volume.', '46, 58, 111 [coach] (Your turn, word for word after "Hum")', 0.3)
line('b39', 'If your voice flips on the way up, let it: that\'s a change of register, a switch between your voice\'s gears, which every voice has.', '57, 111 [coach] (the register line, word for word but for "(Lesson 11)")', 0.3)
line('b40', 'Stop immediately if anything feels uncomfortable.', '51 [coach]', 0.3)
line('b41', 'Listen first.', '56, 58, 111 [coach]', 0.4)
sound('siren-duo', 'siren-duo', 6.0, 0.4, '54, 56, 82, 101, 102, 111, 115 [coach] (Merc and Tavi, an octave apart, on "ng")')
line('b42', 'Breathe in.', '58, 111 [coach]', 0.5)
pause('breathe', 1.1, 0.0)
pause('turn', 6.0, 0.0, '58, 62, 111 [coach] (the viewer\'s siren: room tone only, nothing listens)')
line('b43', 'How did that feel? Easy, workable, effortful, or uncomfortable?', '60, 111 [coach]', 0.8)
pause('feel', 1.8, 0.35)
line('b44', 'Easy or workable? That\'s it: one gentle siren, done.', '60, 111 [coach] (the page\'s line for a siren that lit no band)', 0.3)
line('b45', 'Effortful? Keep it gentle: rest before you sing again.', '60, 111 [coach]', 0.3)
line('b46', 'Uncomfortable? Thanks for saying so. That\'s enough singing for today: rest your voice.', '60, 111 [coach]', 0.3)
pause('rest', 4.0, 0.6, '53, 111 [coach] (the doctor lines at full size, with no voice)')
# ---- recap
mark('recap', 1.2)
line('b48', 'Quick check.', '-')
line('b49', 'What does a siren look like on the pitch line?', '10, 112 (quiz question 1, word for word)', 0.35)
pause('q1', 1.8, 0.35)
line('b50', 'A smooth hill, up and back down, with no steps.', '8, 10, 112')
line('b51', 'A friend says the best singers have the widest range. What does this lesson suggest?', '112 (quiz question 3, word for word)', 0.35)
pause('q2', 1.8, 0.35)
line('b52', 'Not really: a song uses only a slice of a voice.', '27, 112')
line('b53', 'Two singers have exactly the same range. Are they the same voice type?', '112 (quiz question 4, word for word)', 0.35)
pause('q3', 1.8, 0.35)
line('o15', 'Not always?', '38, 112 (her guess, after the hold)', 0.2)
line('b54', 'Not always: where each voice is comfortable, and how it sounds, count too.', '33, 37, 39, 112', 0.2)
pause('break', 1.9, 0.6)
line('b55', 'Practise it. The Vocal Range Test has you glide up and back down and hold one comfortable note, then sing back five notes it plays.', '65a, 113 [coach] (the card, in short)', 0.0)
line('b56', 'It shows the span your glides held, in semitones: today\'s measurement, not a score. Keep the glides comfortable.', '26, 66a, 67a, 113 [coach] (the card)', 0.3)
line('b57', 'Free, in your browser: mercurypitch dot com slash vocal range test.', '68a, 71, 100, 113, 116 [coach] (the card; its care line is on screen)', 0.3)
line('b58', 'Felt effortful or uncomfortable, or listened along today? Rest today. The Vocal Range Test will be here when your voice feels comfortable.', '60, 113 [coach] (the rest card, after a question that says who it is for)', 0.8)
pause('card', 2.0, 0.35)
# ---- next
mark('next', 0.7)
line('b59', 'Next time.', '-', 0.2)
line('b60', 'Same song, same speed. Only the claps move.', '6, 114 (Lesson 8\'s tease line, word for word)', 0.35)
line('o16', 'Why does the same song feel different when you clap on 2 and 4 instead of 1 and 3?', '6, 114 (Lesson 8\'s hook, word for word)')
sting('end', 6.0, 1.3)

script = {'title': 'Find Your Pitch, Lesson 7: Slides, sirens and your range',
          'voices': {'blue': {'voice': 'am_michael', 'speed': 0.84}, 'orange': {'voice': 'af_heart', 'speed': 0.78}},
          'gap': 0.3, 'events': E}
nb = no = 0
MAP = {}
for e in E:
    if e['type'] == 'line':
        if e['who'] == 'blue':
            nb += 1; MAP[e['id']] = f'b{nb}'
        else:
            no += 1; MAP[e['id']] = f'o{no}'
        e['id'] = MAP[e['id']]
ids = [e['id'] for e in E]
assert len(ids) == len(set(ids)), 'duplicate id'
rate = {'blue': 151 / 60, 'orange': 162 / 60}
t = 0.0; words = {'blue': 0, 'orange': 0}; n = {'blue': 0, 'orange': 0}; held = 0.0; gaps = 0.0; acts = []
for e in E:
    g = e.get('gap', 0.3); t += g; gaps += g
    if e['type'] == 'mark' or e['id'] in ('title', 'end'): acts.append((e['id'], t))
    if e['type'] == 'line':
        k = len(e['text'].split()); words[e['who']] += k; n[e['who']] += 1; t += k / rate[e['who']]
    elif e['type'] != 'mark':
        t += e['dur']; held += e['dur']
print(f'estimate {int(t // 60)}:{t % 60:04.1f}  Merc {n["blue"]} lines {words["blue"]} words, Tavi {n["orange"]} lines {words["orange"]} words; held {held:.1f} s, gaps {gaps:.1f} s')
for a, b in zip(acts, acts[1:] + [('END', t)]): print(f'  {a[0]:8s} {a[1]:6.1f}  {b[1] - a[1]:5.1f} s')
if '--dry' not in sys.argv:
    json.dump(script, open(os.path.join(ROOT, 'script.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump(MAP, open(os.path.join(ROOT, 'review/draft-1/ids.json'), 'w'), indent=1)
    print('script.json written,', len(E), 'events')
