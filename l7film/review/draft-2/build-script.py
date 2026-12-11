"""One-off: script draft 2 as data, written to script.json after the director's calls (LEAD-ANSWERS 1 to 24)
and script critic 01. Ids are draft 1's: a changed line keeps its id, a new line takes a letter, and a
dropped id (b9, b10, b18, b21, b23, o9) is not reused. Kept for the record; script.json is the source.

The length (LEAD-ANSWERS 22: at most 9:00, DECISIONS 6's cuts in order): cut 1 (o9 and "It can move.") and cut 2
(b21, whole: "tessitura" and the comfortable middle's definition stay on their chip) are taken. With those two the
film is under 9:00, so cut 3, the small predict that call 17 moved to chapter 2, is not.

  python3 -I review/draft-2/build-script.py [--dry]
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

# ---- cold open: Tavi first, then "Let's see", the predict, her guess, then the tune drawing as it plays
mark('open', 0.6)
line('o1', 'If I could reach more notes, would I be a better singer?', '104 (her guess, LESSON.md\'s cold open word for word: the lesson\'s misconception as her question; the film\'s first sound)', 0.0)
line('b1', 'Let\'s see how many a song asks for.', '104 (the page\'s Merc line, word for word)', 0.2)
line('b2', 'Books often give a voice type two octaves, twenty-four semitones: this column. Will "Twinkle, Twinkle" use most of it, or less than half?', '23, 104 (the page\'s predict and its two choices, as Merc would say it)', 0.3)
pause('predict', 2.0, 0.35)
line('o1a', 'Most of it?', '104 (new: she commits to the tempting answer, after the hold)', 0.2)
sound('twinkle-col', 'twinkle', 4.0, 0.35, '27 to 29, 83, 101, 102 [coach] (listen only: each note lights on the column as Merc sings it)')
line('b3', 'Less than half: nine semitones of twenty-four.', '23, 27, 104 (the page\'s reveal, its first two sentences, in short)', 0.35)
line('b4', 'This song asks for a slice of your voice, and you choose where the slice sits. Put it in your comfortable middle.', '27, 104, 109 [coach] (changed: the page\'s reveal with "this song", then the mix-up card\'s better idea in five words)', 0.3)
line('o2', 'Why is that worth more than my highest note?', '1, 104 (changed: the hook in her own words; the title keeps it in type)', 0.3)
pause('hook', 0.8, 0.4)
sting('title', 3.2, 0.4)
line('b5', 'By the end, you\'ll warm up with gentle sirens, lip trills and the "ng" sound, start to find your comfortable middle, and know what a voice type can and can\'t tell you.', '5, 100, 104 (changed: the page\'s promise, with "the "ng" sound" and "start to find")', 0.4)
# ---- chapter 1: its card, then the recall opens it
mark('act1', 0.7)
line('b6', 'From Lesson 3: when you sing a higher note, what are your vocal folds doing?', '3, 105 (L3 quick check 1, word for word, after "From Lesson 3")', 2.2)
pause('q0', 1.8, 0.35)
line('b7', 'Stretched longer and tighter, they vibrate faster.', '3, 9, 105 (changed: its feedback, which holds its answer)', 0.35)
line('o3', 'What does a siren do?', '- (a question: Step 1\'s heading, word for word)', 0.6)
line('b8', 'It stretches them smoothly: one glide, up from a low note and back down.', '8, 9, 106 (changed: Step 1 as Merc would say it)', 0.3)
sound('siren', 'siren-oo', 6.0, 0.35, '8, 21, 56, 82, 101, 102, 106 [coach] (listen only: Merc\'s siren, on "oo")')
line('o4', 'One smooth hill, with no steps. And it turned round inside the lit middle: on purpose?', '8, 10, 56, 106 (changed: what she saw, in Step 1\'s words, then its Notice as her question)', 0.35)
line('b11', 'On purpose. When it\'s your turn, keep it gentle, at about speaking volume, and go only as high as is easy.', '46, 47, 48, 106 [coach] (changed: "When it\'s your turn"; the comfort line and Lesson 3\'s care line are on screen here)', 0.3)
# ---- chapter 2
mark('act2', 0.7)
line('o5', 'Why lip trills, and why the "ng" sound?', '100 (changed: Step 2\'s heading, worded for the sound)', 2.2)
line('b12', 'A lip trill sends the siren through loose, buzzing lips.', '11, 107 [coach] (Step 2, word for word)', 0.3)
line('b12a', 'Through buzzing lips, will the line change?', '21, 107 (new: the film\'s predict, moved here from chapter 1)', 0.3)
pause('q-trill', 1.5, 0.35)
sound('siren-trill', 'siren-trill', 6.0, 0.35, '21, 82, 101, 102, 107 [coach] (listen only: the same siren on a lip trill)')
line('b12b', 'The same line.', '21, 107 (new: the reveal)', 0.35)
line('b13', '"Ng" is the sound at the end of "sing": the back of your tongue touches the soft palate, so the sound leaves through your nose.', '12, 107 [coach] (Step 2; its gloss of the soft palate is on screen)', 0.35)
sound('siren-ng', 'siren-ng', 6.0, 0.35, '21, 82, 101, 102, 107 [coach] (listen only: the same siren on "ng")')
line('o6', 'So the siren is the shape, and the sound is my choice?', '21, 107 (Step 2\'s Notice, as her re-explanation)', 0.35)
line('b14', 'Yes. Why those two? Both the lip trill and the "ng" sound partly close the sound\'s way out, and voice teachers and therapists have long used them.', '13, 14, 100, 107 [coach] (changed: it answers her opening question)', 0.3)
line('o7', 'Do they help singers?', '16, 107 (the page\'s question, as hers)', 0.3)
line('b15', 'That\'s still open. Studies that test singers are few, and most had no comparison group.', '16, 17, 107 [coach]', 0.3)
# ---- chapter 3
mark('act3', 0.7)
line('o8', 'How many notes can my voice reach?', '- (a question: Step 3\'s heading, word for word)', 2.2)
line('b16', 'Your range runs from your lowest note to your highest. Two octaves is a guide, not a rule: voices differ.', '22, 23, 24, 25, 108 (changed: "voices differ")', 0.3)
line('b17', 'And a range can move. Across recordings in one study, the average adult\'s lowest note, highest note and range each varied by several semitones.', '26, 108 (changed: the study\'s gist, with none of its numbers)', 0.3)
# ---- chapter 4
mark('act4', 0.7)
line('o10', 'Why is the middle worth more? Doesn\'t a good singer have the widest range?', '1, 109 (Step 4\'s heading, then the mix-up card\'s belief as her question)', 2.2)
line('b19', 'In one small study, adults with untrained voices sang their quietest note at pitches across their range. Where did a note seem to need the least push of breath: at the bottom, or near a comfortable pitch?', '30, 109 [coach] (changed: the study\'s gist, with none of its numbers, then the film\'s predict; "push" throughout)', 0.3)
pause('predict2', 2.0, 0.35)
line('o10a', 'At the bottom?', '31, 109 (new: she commits to the tempting answer, after the hold)', 0.2)
sound('climb', 'climb', 7.0, 0.35, '85, 101, 102, 109 [coach] (listen only: the page\'s push note climbs the column, the gauge beside it; no host sings it)')
line('b20', 'Near a comfortable pitch. The push seemed least there, and greater towards the top.', '30, 85, 109 [coach] (changed: "push")', 0.35)
line('o11', 'Then the widest range doesn\'t make the best singer?', '109 (changed: the better idea as her question)', 0.35)
line('b22', 'Right. "A good singer has the widest range" is a common mix-up. The better idea: a song like this one asks for a slice of your voice, sung with ease, in your comfortable middle.', '27, 109 [coach] (changed: b22 and b23 in one; "a song like this one"; why it seems right is on the card)', 0.3)
# ---- chapter 5
mark('act5', 0.7)
line('o12', 'So am I a tenor, or an alto?', '- (a question: Step 5\'s heading, word for word)', 2.2)
line('b24', 'Voice types are names for kinds of voice: bass, baritone, tenor, alto, metso-soprano, soprano.', '36, 41, 100, 110 (changed: the six named as they land)', 0.3)
line('b25', 'Two singers have the same range. Same voice type?', '38, 110 (Step 5\'s predict, word for word)', 0.3)
pause('predict3', 2.0, 0.35)
line('b26', 'Not always. Teachers also listen for where a voice is most comfortable, and for how it sounds.', '37, 110 (changed: Step 5\'s reveal, as Merc would say it)', 0.35)
line('b27', 'One is most comfortable up high, and could be a soprano. The other, lower down, could be a metso-soprano.', '38, 86, 100, 110 (changed: as Merc would say it)', 0.3)
line('o13', 'One range, two comfortable middles, two labels?', '38, 110 (Step 5\'s Notice, as her re-explanation)', 0.3)
line('b28', 'Yes. A voice type is a label, not a box: the spans overlap. A range alone can\'t name yours.', '39, 110', 0.3)
# ---- sing it
mark('sing', 0.7)
line('b29', 'Your turn to warm up: one gentle siren, on the "ng" sound.', '5, 58, 100, 111 [coach] (changed: a warm-up, and "the "ng" sound")', 2.2)
line('b30', 'Sore, hoarse or unwell today? Just listen along.', '48 [coach]', 0.3)
line('b31', 'Choose listening if any of these is true. Anything hurts, or singing has felt uncomfortable. Your voice feels unusually hoarse or tired. Notes you usually reach have suddenly gone. You\'re ill. Or talking or singing feels like hard work today.', '50, 111 [coach] (changed: the comfort check\'s six conditions, the page\'s words, said as a list)', 0.3)
line('b32', 'Listening along? Rest your voice and watch the line.', '52, 111 [coach] (Lesson 5\'s film\'s line for a listener)', 0.3)
line('b34', 'Otherwise, hum the "ng" sound, as in "sing". Start on an easy low note, glide up only as far as is easy, and come back down, at about speaking volume.', '46, 58, 100, 111 [coach] (changed: Your turn, word for word after "as in "sing"")', 0.5)
line('o13a', 'Do I have to hit your notes?', '56, 111 (new: the learner\'s question)', 0.3)
line('b33', 'No. Copy the way my voice slides, not the exact notes.', '54, 56, 111 [coach] (changed: the page\'s cue, as his answer)', 0.2)
line('o13b', 'What if my voice flips on the way up?', '57, 111 (new: the learner\'s question, in the register line\'s words)', 0.3)
line('b35', 'Let it: that\'s a change of register, a switch between your voice\'s gears, which every voice has.', '57, 111 [coach] (changed: the register line, as his answer)', 0.2)
line('b36', 'Stop immediately if anything feels uncomfortable.', '51 [coach]', 0.3)
line('b37', 'Listen first.', '56, 58, 111 [coach]', 0.4)
sound('model-merc', 'siren-ng', 6.0, 0.4, '54, 56, 82, 101, 102, 111, 115 [coach] (changed: Merc alone, on "ng")')
line('o13c', 'Can I try it, an octave up?', '54, 111 (new: Tavi tries, playbook rule 16)', 0.35)
sound('model-tavi', 'siren-ng-tavi', 6.0, 0.35, '54, 56, 82, 101, 102, 111, 115 [coach] (new: Tavi alone, an octave up, on "ng")')
line('b38', 'Now you. Breathe in.', '58, 111 [coach] (changed)', 0.5)
pause('breathe', 1.1, 0.0)
line('b38a', 'And glide.', '58, 111 [coach] (new: the start cue, as the window opens)', 0.0)
pause('turn', 8.0, 0.0, '58, 62, 111 [coach] (changed: the viewer\'s siren, 8.0 s of room tone; nothing listens)')
line('b39', 'How did that feel? Easy, workable, effortful, or uncomfortable?', '60, 111 [coach]', 0.6)
pause('feel', 1.8, 0.35)
line('b40', 'Easy or workable? That\'s it: one gentle siren, done.', '60, 111 [coach] (the page\'s line for a siren that lit no band)', 0.3)
line('b40a', 'Where did the glide feel easiest? That\'s near your comfortable middle.', '32, 111 [coach] (new: the noticing line, for this answer only)', 0.3)
line('b41', 'Effortful? Keep it gentle: rest before you sing again.', '60, 111 [coach]', 0.4)
line('b42', 'Uncomfortable? That\'s enough singing for today: rest your voice.', '60, 111 [coach] (changed: without "Thanks for saying so.")', 0.3)
line('b42a', 'If hoarseness or discomfort lasts more than a couple of weeks, see a doctor (a GP or an ear, nose and throat specialist). If it\'s very painful, or breathing or swallowing is hard, get help straight away.', '53, 111 [coach] (new as a line: the doctor lines, word for word, voiced once)', 0.3)
pause('rest', 1.0, 0.0, '53, 111 [coach] (changed: the doctor lines\' type stays 1 s after the line)')
# ---- recap
mark('recap', 1.2)
line('b43', 'Quick check.', '-')
line('b44', 'What does a siren look like on the pitch line?', '10, 112 (quiz question 1, word for word)', 0.35)
pause('q1', 1.8, 0.35)
line('b45', 'A smooth hill, up and back down, with no steps.', '8, 10, 112')
line('b46', 'A friend says the best singers have the widest range. What does this lesson suggest?', '112 (quiz question 3, word for word)', 0.35)
pause('q2', 1.8, 0.35)
line('b47', 'Not really: a song like "Twinkle" uses only a slice of a voice.', '27, 112 (changed: "a song like "Twinkle"")')
line('b48', 'Two singers have exactly the same range. Are they the same voice type?', '112 (quiz question 4, word for word)', 0.35)
pause('q3', 1.8, 0.35)
line('o14', 'Not always?', '38, 112 (her guess, after the hold)', 0.2)
line('b49', 'Not always: where each voice is comfortable, and how it sounds, count too.', '33, 37, 39, 112', 0.2)
pause('break', 1.9, 0.6)
line('b53', 'Felt effortful or uncomfortable, or listened along today? Rest today. The Vocal Range Test will be here when your voice feels comfortable.', '60, 113 [coach] (changed: the rest card comes first)', 0.0)
line('b50', 'Felt easy or workable? Practise it. The Vocal Range Test has you glide up and back down, hold one comfortable note, then sing back five notes from the middle of your range.', '65a, 113 [coach] (changed: who it is for, and "from the middle of your range" back)', 0.6)
line('b51', 'It shows your span in semitones: today\'s measurement, not a score. Keep the glides comfortable.', '26, 66a, 67a, 113 [coach] (the card)', 0.3)
line('b52', 'Free, in your browser: mercurypitch dot com slash vocal range test.', '68a, 71, 100, 113, 116 [coach] (the card; its care line is on screen)', 0.3)
pause('card', 2.0, 0.35)
# ---- next
mark('next', 0.7)
line('b54', 'Next time.', '-', 0.2)
line('b55', 'Same song, same speed. Only the claps move.', '6, 114 (Lesson 8\'s tease line, word for word)', 0.35)
line('o15', 'Why does the same song feel different when you clap on 2 and 4 instead of 1 and 3?', '6, 114 (Lesson 8\'s hook, word for word)')
sting('end', 6.0, 1.3)

script = {'title': 'Find Your Pitch, Lesson 7: Slides, sirens and your range',
          'voices': {'blue': {'voice': 'am_michael', 'speed': 0.84}, 'orange': {'voice': 'af_heart', 'speed': 0.78}},
          'gap': 0.3, 'events': E}
ids = [e['id'] for e in E]
assert len(ids) == len(set(ids)), 'duplicate id'
rate = {'blue': 145 / 60, 'orange': 169 / 60}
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
    print('script.json written,', len(E), 'events')
