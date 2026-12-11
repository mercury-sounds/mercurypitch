"""Write SCRIPT-DRAFT.md: the script as a reader sees it, before any final voice exists.

  python3 tools/script-draft.py

Reads script.json and the scene table in tools/gen-root.py (SCENES: id, first cue, title).
Lines are printed as captions write them (F♯, do re mi, mercurypitch.com/pitch-training ...), with
the facts each rests on; [coach] marks a line the lesson lists for the vocal coach. Each scene opens
with what the picture is for (PICTURE, below). Times are an estimate at Lesson 2's voiced pace,
Merc 2.32 and Tavi 3.08 words a second; the scratch clock is SCRIPT.md, from cues.json.
"""
import ast, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
script = json.load(open(os.path.join(ROOT, 'script.json')))
src = open(os.path.join(HERE, 'gen-root.py')).read()
SCENES = ast.literal_eval(re.search(r'^SCENES = (\[.*?^\])', src, re.S | re.M).group(1))
WHO = {'blue': 'MERC', 'orange': 'TAVI'}
# the voice's spellings, and how captions and the picture write them (FACTS 80)
SAY = [
    (r'\bmercurypitch dot com slash pitch training\b', 'mercurypitch.com/pitch-training'),
    (r'\bF sharp\b', 'F♯'),
    (r'\b[Dd]oh\b', lambda m: 'Do' if m.group(0)[0] == 'D' else 'do'),
    (r'\bray\b', 're'),
    (r'\bmee\b', 'mi'),
    (r'\bsoh\b', 'so'),
    (r'\blah\b', 'la'),
    (r'\bon ooh\b', 'on "ooh"'),
    (r"\bA's\b", 'As'),
]
PICTURE = {
    's01-cold-open': 'Frame 0 is finished, and it is Lesson 5\'s last tease frame: seven chrome beads on faint semitone rows, joined by a line, the first line of "Twinkle, Twinkle" from C, with no names and no numbers; six rows up, a dashed copy in ink-2 with a "?"; Merc at the left and Tavi at the right, watching. From 0.6 s Merc sings the line and each bead lights blue as it sounds. On Merc\'s first line an arrow runs from the line up to the dashed copy, "+6 semitones". Tavi\'s guess lands by the copy\'s "?": "a different tune?". The predict: two pills, "Some of the notes" and "The gaps between the notes", hold through the 2 s pause. Then the signature move, with no voice (`lift`, 1.4 s): the line lifts off its rows (a soft shadow under it, the rows dim), slides up six rows keeping its shape, and settles into the dashed copy, whose "?" stays; a faint chrome ghost stays on C. Merc sings it from F♯, the beads lighting. On "Not one note matches", each of the ghost\'s beads is tied to the moved bead above it and marked as a different note: "no note the same". Nothing yet says what did match: Tavi\'s hook lands in type in the "?"\'s place while the question is still open: Why can you start "Twinkle, Twinkle" on any note and it is still the same tune? Only on Merc\'s answer do the six gaps of the two lines pair up, each pair lit gold in turn, "every gap the same", and the second pill checks. The hook stays in type to the cut.',
    's02-title': 'Title sting: "Find Your Pitch · Lesson 06 · Intervals: the distance between notes".',
    's03-promise': 'Three short labels land along the tune line as Merc names them: "step or leap", "intervals by tunes you know", "one phrase · two starting notes".',
    's04-recall': '"FROM LESSON 4". Lesson 4\'s staircase, small, on D: its stairs with their do-re-mi names, the third marked "?"; the question in type, "In D major, which note is mi?". On the answer the first three stairs light in turn, D, E, F♯, "mi = F♯", then "the names move with home". Then "Four words you\'ll meet", each landing as Merc says it: interval, step, leap, transpose. They do not park at the frame\'s top edge for the six minutes to come: they leave with the scene, and each comes back in its own chapter, beside the thing it names, when Merc defines it (the storyboard settles where).',
    's05-shape': 'Chapter card "01 The shape of a tune". The cold open\'s compact line grows into the chart: the same seven beads on semitone rows, "one row = one semitone" beside the rows, pitch as height. As the line plays, a mark lands under each move as it sounds: "same", "up", "same", "up", "same", "down", a word with a small glyph, never a colour alone. Then one stroke traces the line\'s shape, the way a finger would, and "contour: which way" lands. On Merc\'s last line, "how far?" appears beside the big jump, unanswered.',
    's06-far': 'Chapter card "02 How far: intervals". "interval: the distance between two notes" comes back from the four words. Both lines stacked, the first above the second, as the song\'s words are written, fourteen beads, the syllables small under them ("Twin-kle, twin-kle, lit-tle star / How I won-der what you are"). During the 8 s the beads light as they sound and nothing is labelled: the count is the viewer\'s. In the 1.5 s pause, "How many big jumps?". Then the gap numbers land, one per move, in semitones, with a sign for down: 0, +7, 0, +2, 0, −2 / −2, 0, −1, 0, −2, 0, −2. The +7 is bracketed, "C up to G: 7 semitones", and its two beads light as its two notes sound; then "−2: a tone" on "lit-tle star" and "−1: a semitone" on "I won-der", each with its two notes. On Merc\'s rule two letter strips come up: F to E under "I won-der", the step just heard, its two letters side by side, and C (D E F) G under the leap, the three letters it passes ghosted between its two beads (the page\'s own Notice). Three words land, once each, each on one move of its kind: "step" on F to E, "leap" on C to G, "same" on a repeat; the other ten moves keep their numbers and take no word. Last, the tally: "1 leap · 6 steps · 6 repeats". Nothing else lands in these seven seconds. The hosts sit small at the edge.',
    's07-slide': 'Chapter card "03 Slide the whole tune". The first line alone on a tall chart, its six gap numbers between the beads (0, +7, 0, +2, 0, −2) and a letter under each bead (C C G G A A G). On Tavi\'s "You moved the tune six up" the cold open\'s slide replays small beside it, "+6". The predict: "Which changes?" and two pills, "The numbers" and "The letters", each pointing at its own strip under the notes, 1.5 s. The signature: on "lift" the line leaves its rows (a shadow, the rows dim); on "slide" it travels up four rows, keeping its shape, and settles; the gap numbers glow gold once, unchanged, and the letters under the beads flip to E E B B C♯ C♯ B; a faint chrome ghost stays on C. Merc sings it from E, the beads lighting. On "The letters" the second pill checks. Then down seven rows to A, below the ghost: the numbers glow gold again, the letters read A A E E F♯ F♯ E, and Merc sings it from A. "transpose: every note moved by the same interval" comes back from the four words. On Tavi\'s question the names switch flips from Letters to Do-re-mi; then the line visits its three starts once more, silent, and under the beads "do do so so la la so" never changes while the small letters do: "the names move with home (Lesson 4)". A slide is always silent; the tune plays only once the line has landed.',
    's08-swap': 'Chapter card "04 Is it the ups and downs?". The first line on C with its contour marks back under it ("same · up · same · up · same · down") and its gap numbers. The swapped version is drawn over it as the contrast case, dashed ink-2 with a "?": five of its beads sit on the tune\'s own (the 1st, 2nd, 5th, 6th and 7th), and the 3rd and 4th sit lower; the contour marks under both are the same, and the two rises\' numbers trade places, "2" where the tune has 7 and "7" where it has 2. "5 of 7 notes the same", "every up and down the same": both labels stay up through the reveal, which no longer says them. The predict: "Is it still "Twinkle"?" and the pills "Yes: most notes are the same" and "No: it changes", 2 s. Then the tune plays, its beads lighting blue, then the swapped version, its dashed beads lighting. The reveal: the second pill checks, and under the first lands the page\'s kind line, "a fair guess: most notes did match"; "2 intervals changed". Then the swapped version sounds again, alone, and its two traded gaps light as they sound: "2" under its first rise and "7" under its second, each beside the tune\'s own number, ghosted. No study card: the study is in the description. The mix-up card, its rows landing with the lines: "Common mix-up: a tune is a list of notes"; "change every note, keep the intervals: still "Twinkle"" (the cold open\'s two lines in miniature); "keep five notes, swap two intervals: not "Twinkle"" (the swap in miniature); "on a piano: a row of keys to press"; and the better idea, "a tune is a pattern of intervals". On Merc\'s "Right." Tavi\'s own words, "not a list of notes", get a tick.',
    's09-names': 'Chapter card "05 Names for the distances". The first line with its big jump bracketed; under it a strip of letters, C D E F G, counted "1 2 3 4 5" as Merc says them: "5 letters: a fifth"; then "7 semitones: perfect", and the bracket reads "P5 · 7", the short label Ear Lab uses. On "a tune you know" the anchor board grows from the bracket: its first row, "Perfect fifth · P5 · 7 · "twin-kle, twin-kle"", and the fifth sounds, its two beads lighting. Over the board, as its heading, the advice the voice no longer says: "hear a leap: which tune starts that way?". A second row waits with a "?": the first line of "Auld Lang Syne" draws as eight beads on the rows as Merc sings it, with no title yet; in the 1.5 s pause, "wider or narrower than a fifth?"; Tavi\'s guess lands by the "?", "narrower?". Then its first leap is bracketed, C D E F counted "1 2 3 4", "5 semitones", and the row fills, "Perfect fourth · P4 · 5 · "Should auld"". The two brackets stand side by side, from one C, as the fourth sounds and then the fifth, each lighting with its two notes: "the fifth: a tone wider". The third row lands with its line and its two notes, Merc\'s A3 and Tavi\'s A4: "Octave · P8 · 12 · Lesson 1\'s two As". Three rows, each with its two-bead figure; the tone\'s and the semitone\'s rows stay on the page. The hosts sit small at the edge until the octave, which they sing.',
    's10-sing': 'Chapter card "Sing it". The tune line tips into the guide: ten rows from do up to la, the six the tune sings named do, re, mi, fa, so and la, the four between them faint, with no letters; an amber path along the first line. The care block, above the caption band (nothing below y 864): "Sore, hoarse or unwell today? Just listen along." in bold, and under it the page\'s reasons to listen instead, in short ("hurts or uncomfortable · unusually hoarse or tired · usual notes suddenly gone · ill · talking or singing is hard work"); at its foot, from here to the end of the turn, the doctor lines in small type (30 px or more), carried whole. Two labels, "do = D3 · Merc" and "do = D4 · Tavi, an octave up"; "on the words · on do-re-mi · on "ooh""; "at about speaking volume"; the stop line added to the care block. "Nothing listens" beside the guide.',
    's11-your-turn': 'The first version. Listen: Merc and Tavi sing the first line together, an octave apart, both with sound arcs, the amber path lighting note by note. Get ready: do sounds once in both octaves and the do row lights. Then the viewer\'s turn: the amber goes, the rows turn plain chrome and the path is dashed chrome; a vertical chrome line sweeps along it for 4.8 s with a small counter ("Sing with the line"); room tone only, Merc and Tavi still, no violet line and no reading: nothing listens. "How did that feel?" and the four answers, "Easy · Workable · Effortful · Uncomfortable", each lighting with what it leads to: "rest before you sing again", "enough singing for today", and under both of those, "either way: just listen to the next one". On "Uncomfortable" the doctor lines grow to full size, and they hold there for 4 s with no voice (`rest`) before Merc speaks to anyone else. Then the readout changes, "do = F3 · do = F4", "+3 semitones" (the readout\'s only: no line says "higher"), and the whole path lifts and slides up three rows, its shape kept. Through the second version\'s listen, start note and sweep, "Resting? Just listen" stands beside the guide, as large as "Sing with the line". After it "How did that feel?" comes again, the four answers lit with their lines through a 1.5 s hold (`feel`); the doctor lines grow to full size on "uncomfortable" and hold there to the cut, through the hold and Merc\'s last line. Last, "one tune · two starting notes", and "transpose" comes back from the four words. All of it above the caption band.',
    's12-recap': 'Three recap cards, each answered by the object that taught it. One: the line on C and its moved copy on F♯, the six gap numbers lit gold on both ("the intervals"). Two: two beads sounding, C up to F; Tavi\'s guess, "a leap?"; then the bracket "P4 · 5" and the word "leap". Three: seven plain beads light as they sound, the swapped version with no dashes and no "?", the tune\'s own line a faint ghost behind it; on the answer it turns dashed and its two traded numbers are marked ("the sizes count too"). A clean break, then the practise card in two beats. First, Interval Trainer alone: its name, "two notes, the second higher · sing them back", and the address large, "mercurypitch.com/pitch-training", with "then tap Interval Trainer" under it; one short line, "First set your voice range: Settings › Singing Voice Range"; small, at the card\'s foot, the card\'s care line, word for word ("Sore, hoarse or unwell today? Just listen along. Sing at about speaking volume, and stop immediately if anything feels uncomfortable."). No first-visit line: a typed address opens the room with no intro (FACTS 96). Then the second beat, landing with its lines: the rest card, "after "Effortful", "Uncomfortable" or listening along": "Rest today", "Interval Trainer will be here when your voice feels comfortable"; and beside it Leap, "For your ear · no singing", "two notes: name the interval", "mercurypitch.com/ear-lab, then tap Shape, then Leap". What else the page\'s card says (four of its six intervals are this lesson\'s; it wants each note in the octave it plays) goes in the description, and so does the study. The scene ends on 2 s with no voice.',
    's13-next': '"Next time": this film\'s octave, chapter 5\'s third row (A3 to A4, "12"), stands up as a column, and a second one stacks on top of it: a column two octaves tall, "2 octaves", its middle half lit and its ends dimmed, Lesson 7\'s tease figure, with no tune on it and no note names; the tease line in type, "Books often give a voice type two octaves."; Lesson 7\'s hook in type. Nothing sounds but the voices.',
    's14-end': 'End card: "mercurypitch.com/pitch-training" large, "Interval Trainer and Leap are free" (no first-visit line, FACTS 96), the lockup; the tease figure small; Merc and Tavi to one side; the lower-left third clear for the next lesson\'s video and room for Subscribe.',
}
def shown(text):
    for pat, rep in SAY:
        text = re.sub(pat, rep, text)
    return text
rate = {'blue': 2.32, 'orange': 3.08}
first = {cue: (sid, title) for sid, cue, title in SCENES}
out = ['# Script draft: Find Your Pitch, Lesson 6, "Intervals: the distance between notes"', '',
       'Draft 3, 20 November 2026, after script critics 01 and 02 and the director\'s calls. Generated from `script.json`',
       'by `tools/script-draft.py`. Lines as captions',
       'write them; the voice spells the solfège "doh, ray, mee, soh, lah", the sharp "F sharp" and the address',
       '"mercurypitch dot com slash pitch training" (FACTS 80). Times are estimates at Lesson 2\'s voiced pace;',
       'the scratch clock is SCRIPT.md. Each line ends with the facts it rests on (Lesson 6 FACTS 1 to 72 in docs;',
       'the film\'s from 80 in `FACTS.md`; "L7 FACTS 23" is another lesson\'s); `[coach]` marks a line the lesson',
       'lists for the vocal coach (`FACTS.md`, The vocal coach\'s lines).', '']
t = 0.0
def mmss(x):
    x = round(x, 1)  # round first, so 359.96 prints 6:00.0, never 5:60.0
    return f'{int(x // 60)}:{x % 60:04.1f}'
def note(e):
    return f" _[{e['facts']}]_" if e.get('facts') else ''
words = {'blue': 0, 'orange': 0}
lines = {'blue': 0, 'orange': 0}
speech = 0.0
marks = {}
ends = {}
for i, e in enumerate(script['events']):
    if i == 0 or e['id'] in first:
        sid, title = first.get(None if i == 0 else e['id'], first.get(e['id']))
        out += ['', f'## {sid}: {title} (~{mmss(t)})', '', f'_Picture:_ {PICTURE.get(sid, "")}', '']
    t += e.get('gap', script.get('gap', 0.3))
    marks[e['id']] = t
    if e['type'] == 'line':
        n = len(e['text'].split())
        out.append(f"- `{mmss(t)}` **{WHO[e['who']]}:** {shown(e['text'])} _[{e.get('facts', '?')}]_")
        t += n / rate[e['who']]
        ends[e['id']] = t
        speech += n / rate[e['who']]
        words[e['who']] += n
        lines[e['who']] += 1
    elif e['type'] == 'sound':
        out.append(f"- `{mmss(t)}` _Sound: {e['sound']} ({e['dur']:.2f} s)._{note(e)}")
        t += e['dur']
    elif e['type'] == 'pause':
        out.append(f"- `{mmss(t)}` _Pause: {e['id']} ({e['dur']:.1f} s)._{note(e)}")
        t += e['dur']
    elif e['type'] == 'sting':
        out.append(f"- `{mmss(t)}` _Sting: {e['id']} ({e['dur']:.1f} s)._")
        t += e['dur']
turns = ' and '.join(f'{mmss(marks[k])} to {mmss(marks[k] + 4.8)}' for k in ('turn-d', 'turn-f'))
out += ['', f'Estimated running time {mmss(t)}. Merc: {lines["blue"]} lines, {words["blue"]} words; Tavi: '
        f'{lines["orange"]} lines, {words["orange"]} words; about {mmss(speech)} of speech. The hook question ends at '
        f'about {mmss(ends["o2"])}; the viewer\'s two turns run {turns}.']
open(os.path.join(ROOT, 'SCRIPT-DRAFT.md'), 'w').write('\n'.join(out) + '\n')
print('SCRIPT-DRAFT.md written,', mmss(t), '| Merc', lines['blue'], 'lines', words['blue'], 'words | Tavi',
      lines['orange'], 'lines', words['orange'], 'words | hook ends', mmss(ends['o2']))
