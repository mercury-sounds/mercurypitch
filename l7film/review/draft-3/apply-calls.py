"""The last script pass: the director's calls 26 to 39 (LEAD-ANSWERS.md) on script critic 02
(review/script-02/REPORT.md), applied to the script as that critic read it.

  python3 -I review/draft-3/apply-calls.py

Reads review/draft-2/as-read-by-critic-02/script.json (the locked draft 2, 9:03.6) and writes
script.json. It starts from that copy every time, so it can be run again after a wording change.
Ids are stable: a changed line keeps its id, a new one takes a letter (b13a, o6a, o13d,
b40b) or a name (`band-notes`, `notice`).
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = os.path.join(ROOT, 'review/draft-2/as-read-by-critic-02/script.json')
s = json.load(open(src))
TAIL = '\n' if open(src).read().endswith('\n') else ''
ev = s['events']
by = {e['id']: e for e in ev}

def text(i, t, facts=None):
    by[i]['text'] = t
    if facts is not None:
        by[i]['facts'] = facts

def after(i, *new):
    k = [e['id'] for e in ev].index(i) + 1
    ev[k:k] = list(new)
    for e in new:
        by[e['id']] = e

def move(ids, after_id):
    """Take these events out, in order, and put them back after after_id."""
    took = [by[i] for i in ids]
    for e in took:
        ev.remove(e)
    k = [e['id'] for e in ev].index(after_id) + 1
    ev[k:k] = took

line = lambda i, who, t, facts, gap: {'id': i, 'type': 'line', 'who': who, 'text': t, 'facts': facts, 'gap': gap}

# ---- the cold open (calls 26, 29, 37)
text('b1', 'Let\'s see how many notes "Twinkle" asks for.',
     '27, 104 (changed, LEAD-ANSWERS 37: the page\'s Merc line with the tune named, so no line says what "a song" asks for)')
text('b2', 'Books often give a voice type, such as tenor or alto, two octaves, twenty-four semitones. Will "Twinkle" use most of it, or less than half?',
     '23, 104 (changed, LEAD-ANSWERS 37: the page\'s "such as tenor or alto"; without ": this column", for length: the column carries the two units as its label)')
text('b3', 'Less than half: the whole tune stays inside nine semitones of twenty-four.',
     '23, 27, 104 (changed, LEAD-ANSWERS 29: "the whole tune", the page\'s reveal: one line was sung, and all of it fits)')
text('b4', 'This song asks for a slice of your voice, and you choose where the slice sits. Put it where singing feels easiest: your comfortable middle.',
     '27, 32, 104, 109 [coach] (changed, LEAD-ANSWERS 26: "comfortable middle" is defined at its first use, as where singing feels easiest)')
# ---- the promise (call 35)
text('b5', 'By the end, you\'ll warm up with a gentle siren, start to find your comfortable middle, and know what a voice type can and can\'t tell you.',
     '5, 104 (changed, LEAD-ANSWERS 35: the page\'s promise with "a gentle siren", the one warm-up the viewer does, and "start to find")')
# ---- the chapter leads, 2.9 s to 2.2 s (call 35): 0.5 s before the cut and 1.7 s of card before the voice
for mark, first in (('act1', 'b6'), ('act2', 'o5'), ('act3', 'o8'), ('act4', 'o10'), ('act5', 'o12'), ('sing', 'b29')):
    by[mark]['gap'] = 0.5
    by[first]['gap'] = 1.7
# ---- holds (calls 34, 37): every predict 2.0 s, and the recap's three 2.0 s
for p in ('q-trill', 'q1', 'q2', 'q3'):
    by[p]['dur'] = 2.0
# ---- chapter 1 (calls 26, 37)
text('b11', 'On purpose: a siren never asks for your whole range. When it\'s your turn, keep it gentle, at about speaking volume, and go only as high as is easy.',
     '46, 47, 48, 106 [coach] (changed, LEAD-ANSWERS 26: the reason comes first, in fact 46\'s words; the comfort line and Lesson 3\'s care line are on screen here)')
text('b12a', 'Will the line change?',
     '21, 107 (changed for length: b12 has just said "through loose, buzzing lips"; the film\'s predict, its hold now 2.0 s, LEAD-ANSWERS 34)')
# ---- chapter 2 (call 37): Tavi asks "Then why those two?", and Merc answers
after('o6',
      line('b13a', 'blue', 'Yes.', '21, 107 (new, LEAD-ANSWERS 37: his answer to her re-explanation, alone, so the next question is hers)', 0.3),
      line('o6a', 'orange', 'Then why those two?', '13, 107 (new, LEAD-ANSWERS 37: the question b14 answers is hers now)', 0.25))
text('b14', 'Both the lip trill and the "ng" sound partly close the sound\'s way out, and voice teachers and therapists have long used them.',
     '13, 14, 100, 107 [coach] (changed, LEAD-ANSWERS 37: the answer alone, naming both; the question is Tavi\'s)')
# ---- chapter 4 (calls 28, 30, 32)
text('b19', 'In one small study, adults with untrained voices sang their quietest note at pitches across their range. Where did a note seem to need the least push of breath: at the very bottom, or higher up?',
     '30, 109 [coach] (changed, LEAD-ANSWERS 32: the predict no longer holds its answer; the study\'s gist, with none of its numbers; "push" throughout)')
text('b20', 'Higher up: near a comfortable pitch. The push seemed least there, and greater towards the top.',
     '30, 85, 109 [coach] (changed, LEAD-ANSWERS 32: it opens on the pill\'s own words)')
text('b21', 'That\'s why your comfortable middle is worth more: a note there may need the least push. Singers call it your tessitoora.',
     '1, 30, 32, 100, 109 [coach] (changed, LEAD-ANSWERS 28: the hook answered in a sentence, with Step 4\'s reason; its chip hangs from the gauge\'s "less" end, never on the band)')
by['o11']['facts'] = '109 (the better idea as her question; the gold slice is back on the column before it, LEAD-ANSWERS 28)'
text('b22', 'Right. "A good singer has the widest range" is a common mix-up. The better idea: a song like "Twinkle" asks for a slice of your voice, sung with ease, in your comfortable middle.',
     '27, 109 [coach] (changed, LEAD-ANSWERS 30: "a song like "Twinkle"", as the recap says it; the mix-up is still named aloud, call 35)')
# ---- chapter 5 (calls 33, 34)
after('b24', {'id': 'band-notes', 'type': 'sound', 'sound': 'band-notes', 'dur': 3.0, 'gap': 0.3,
              'facts': '41, 86, 101, 102, 110 [coach] (new, LEAD-ANSWERS 33: listen only: each band\'s middle note in the page\'s soft tone, low to high, half a second each; no host sings them)'})
# ---- Sing it (calls 27, 31, 34, 35)
text('b29', 'Next, a warm-up: one gentle siren, on the "ng" sound.',
     '5, 58, 100, 111 [coach] (changed, LEAD-ANSWERS 27: "Next", so the turn is announced once, as "Now you")')
text('b31', 'Choose listening if anything hurts or singing has felt uncomfortable, if your voice feels unusually hoarse or tired, if notes you usually reach have suddenly gone, if you\'re ill, or if talking or singing feels like hard work today.',
     '50, 111 [coach] (changed, LEAD-ANSWERS 31: the page\'s one sentence, word for word, "if" on every clause, so none is heard as a statement about the listener)')
text('b38', 'Now you. Notice where it feels easiest. Breathe in.',
     '32, 58, 111 [coach] (changed, LEAD-ANSWERS 27: what to notice is said before the glide, so the question after it can be answered)')
by['turn']['facts'] = '58, 62, 111 [coach] (the viewer\'s siren, 8.0 s of room tone; nothing listens; LEAD-ANSWERS 27: no counter, and the head fades at the hill\'s end)'
# the feeling branches: Uncomfortable (with the doctor lines), Effortful (Tavi asks it), Easy or workable last
move(['b42', 'b42a', 'rest'], 'feel')
by['b42']['gap'] = 0.35
by['b42']['facts'] = '60, 111 [coach] (changed, LEAD-ANSWERS 27: its place, first of the three branches; without "Thanks for saying so.")'
by['b42a']['facts'] = '53, 111 [coach] (changed, LEAD-ANSWERS 27: its place; the doctor lines, word for word, voiced once)'
after('rest', line('o13d', 'orange', 'What if it felt effortful?', '60, 111 (new, LEAD-ANSWERS 34: the learner\'s question for one feeling branch; her long silence breaks here)', 0.4))
move(['b41'], 'o13d')
text('b41', 'Keep it gentle: rest before you sing again.',
     '60, 111 [coach] (changed, LEAD-ANSWERS 34: the page\'s line as his answer to Tavi\'s "What if it felt effortful?")')
by['b41']['gap'] = 0.25
move(['b40', 'b40a'], 'b41')
by['b40']['gap'] = 0.3
by['b40']['facts'] = '60, 111 [coach] (changed, LEAD-ANSWERS 27: its place, last, so most viewers leave the turn on their own line)'
text('b40a', 'Where did the glide feel easiest?',
     '32, 111 [coach] (changed, LEAD-ANSWERS 27: the question alone, then a hold)')
after('b40a',
      {'id': 'notice', 'type': 'pause', 'dur': 1.5, 'gap': 0.0, 'facts': '32, 111 [coach] (new, LEAD-ANSWERS 27: a hold for the viewer\'s own answer; room tone only)'},
      line('b40b', 'blue', 'That\'s near your comfortable middle.', '32, 111 [coach] (new id, LEAD-ANSWERS 27: b40a\'s second sentence, after the hold; for the "Easy or workable" answer only)', 0.2))
# ---- the recap (call 37): "pitch line" is not said before it, so question 1 asks about the chart
text('b44', 'What does a siren look like on the chart?',
     '10, 112 (changed, LEAD-ANSWERS 37: quiz question 1 with "the chart" for "the pitch line", a term no earlier line says)')
# ---- the recap and the cards (calls 31, 39): no voiced change; the practise card's two small lines are picture notes
by['b52']['facts'] = '48, 68a, 71, 100, 113, 116 [coach] (the card; on it, the comfort line and "a broad voice-type guide: a label, not a box", LEAD-ANSWERS 31, 39)'
# ---- the pace, to hold the 9:10 ceiling (call 35) with every call taken: no line is lost to it
PACE = os.environ.get('PACE', '1') == '1'
if PACE:
    prev = None
    for e in ev:
        g = e.get('gap', s.get('gap', 0.3))
        if prev is not None and e['type'] != 'mark' and prev['type'] != 'mark' and e['type'] != 'sting':
            if e['type'] == 'line' and prev['type'] == 'line':
                if e['who'] != prev['who']:
                    g = min(g, 0.5 if e['id'] == 'o3' else 0.2)      # the hosts answer each other; o3 opens a scene
                elif g in (0.3, 0.35):
                    g = 0.25                                          # a host's own next line
            elif e['type'] == 'sound' or prev['type'] == 'sound':
                g = min(g, 0.3)                                       # into and out of a sound
            elif e['type'] == 'pause' and g == 0.35:
                g = 0.3                                               # into a hold
            elif prev['type'] == 'pause' and e['type'] == 'line' and g in (0.3, 0.35):
                g = 0.2                                               # out of a hold
            elif prev['type'] == 'pause' and e['id'] == 'o13d':
                g = 0.3
        e['gap'] = g
        prev = e
    by['break']['dur'] = 1.0      # 1.9: the pause between the recap and the two cards
    by['hook']['dur'] = 0.5       # 0.8: after Tavi's question, before the title
    by['card']['dur'] = 1.5       # 2.0: the practise card after the address is said
    by['recap']['gap'] = 0.9      # 1.2: the turn's last line to the recap's cut
    by['next']['gap'] = 0.5       # 0.7: the practise card to the tease's cut
    by['b40']['gap'] = 0.4        # a beat before the last feeling branch, the one most viewers are on
    by['o11']['gap'] = 0.5        # the gold slice comes back on the column before Tavi's conclusion (call 28)
open(os.path.join(ROOT, 'script.json'), 'w').write(json.dumps(s, ensure_ascii=False, indent=1) + TAIL)
n = [e for e in ev if e['type'] == 'line']
print(len(ev), 'events,', len(n), 'lines; Merc', sum(e['who'] == 'blue' for e in n), 'Tavi', sum(e['who'] == 'orange' for e in n),
      '| words', sum(len(e['text'].split()) for e in n), 'Tavi', sum(len(e['text'].split()) for e in n if e['who'] == 'orange'))
