"""One-off: tools/script-draft.py for draft 2. New picture notes (LEAD-ANSWERS 13, 15 to 17, 20, 21, 23, 24),
the header, and every time taken from the scratch clock (cues.json), the footer included (LEAD-ANSWERS 24).

  python3 -I review/draft-2/pictures.py
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p = os.path.join(ROOT, 'tools', 'script-draft.py')
s = open(p).read()

PICTURE = {
    's01-cold-open': 'Frame 0 is finished, and it is Lesson 6\'s last tease frame (its STORYBOARD 13b; `assets/lib/column.js`): the column two octaves tall, its bracket and "2 octaves" beside it, its middle half lit and its two ends dimmed, with no note names; Merc at the left and Tavi at the right. Tavi speaks first, at 0.6 s: her question is the film\'s first sound, and it lands in type by her, dashed: "more notes = a better singer?". On Merc\'s predict the bracket\'s label grows to "2 octaves · 24 semitones", the lit band gets its word, "middle", and the hatched ends theirs, "the ends". The predict: two pills, "Most of it" and "Less than half", through the 2 s hold; then Tavi commits, and her dashed tag lands on the first pill: "most of it?". Then the tune, once, and it draws as it plays: each note lights as an amber bead on its own semitone of the column, the beads joined by a line running left to right beside it, so the play reads with the sound off. On "Less than half" a gold bracket joins the tune\'s lowest bead to its highest, "9 of 24 semitones", the second pill checks, and under Tavi\'s pill lands "a fair guess". On Merc\'s "slice" the bracketed tune lifts off as one piece and slides up the column into the dimmed top end and back, settling in the lit middle: "you choose where". Nothing is pinned to the band on "comfortable middle": the band stays "middle". On Tavi\'s line the hook lands in type, the title\'s own words, "Why is your comfortable middle worth more than your highest note?", set clear of the column, level with neither the band nor its top, and stays to the cut.',
    's02-title': 'Title sting: "Find Your Pitch · Lesson 07 · Slides, sirens and your range", with the hook in type under it, carried from the cold open.',
    's03-promise': 'Three short labels land beside the column as Merc names them: "warm up: sirens, lip trills, "ng"", "start to find your comfortable middle", "voice types: what they can and can\'t tell you".',
    's04-recall': 'Chapter card "01 What a siren does" comes first, so the recall opens the chapter. Then "FROM LESSON 3": the two vocal folds seen from above, small, as Lesson 5\'s film drew them; the question in type, "A higher note: what are your vocal folds doing?". On the answer the folds stretch longer and thinner and their flutter quickens: "longer and tighter: faster". The folds stay up into the next scene, so Merc\'s "It stretches them" has its "them" on screen.',
    's05-siren': 'The range chart grows beside the folds: the column at the left on its semitones (the lower voice\'s window, E2 to C5; the gutter names only the C and A lines), its middle half lit and labelled "middle", its ends hatched and labelled "the ends"; to its right, time runs left to right. On Merc\'s line the chip "siren: one smooth glide, up and back down" lands. No predict here. Then the signature: as Merc sings, an amber line draws left to right from E3, its head glowing, rising evenly for 2.8 s to C♯4, resting 0.4 s there and coming back down in 2.8 s; Merc rides the glide, rising and settling with the line. On Tavi\'s line "no steps" lands on the line, then the turn at the top pulses inside the lit band and the two semitones left above it are marked: "turns round here". On Merc\'s answer three short labels, "gentle", "about speaking volume", "only as high as is easy", and under them, in the page\'s order, the comfort line and Lesson 3\'s care line: "Sore, hoarse or unwell today? Just listen along." and "Lesson 3\'s care lines still apply: stop if your voice feels scratchy or hoarse." The comfort line is voiced later, before the singing.',
    's06-sounds': 'Chapter card "02 Lip trills and "ng"". The hill stays on the chart as a faint amber trace. Three chips stand in a row over it: "oo" (ticked: just heard), "lip trill" and "ng". On Merc\'s first line "lip trill" lights, with a small drawing of loose lips and the word "brrr". The predict, in words: pills "The line changes" and "The same line", through the 1.5 s hold. As the lip trill sounds, its line is drawn over the trace in its own texture, a row of short dashes, 22 to the second, on the same path to the pixel: the buzz is in the stroke, never in the height. On "The same line" the second pill checks. On Merc\'s next line "ng" lights, with a small side view: the back of the tongue against the soft palate, an arrow out through the nose, "soft palate: the back of the roof of your mouth", "as in "sing""; as it sounds, its line is drawn in its own texture too, a soft double stroke, on the same path again. Each line carries its name where it ends: "oo", "lip trill", "ng". On Tavi\'s line: "one line · three sounds". On "partly close" each small drawing shows its narrowing, at the lips and at the back of the mouth: "partly closed". On Tavi\'s question a card lands, "do they help singers?"; on the answer one line fills it, "studies that test singers: still few", and its mark stays a question mark, neither a tick nor a cross. The hosts sit small at the edge while the two drawings are up.',
    's07-range': 'Chapter card "03 How many notes?". The column alone, larger. On Merc\'s first line its two ends light in turn and a bracket spans it: "range: lowest note to highest" (the chip "range"); then "2 octaves: a guide, not a rule". On his second line the study\'s design lands in words, with none of its numbers, "one study · adults · recorded again and again", and the bracket\'s two ends drift, each leaving faint ghosts a little above and below it: "varied by several semitones". The drift is a drawing, labelled "illustration": the study\'s summary gives no figure for any recording, and no count of recordings is drawn.',
    's08-middle': 'Chapter card "04 Why the middle?". Tavi\'s two questions land in type; the second, "a good singer has the widest range?", is the belief, dashed with a "?". The chart with the push gauge beside the column: a horizontal bar labelled "push for its quietest note", "less" and "more" at its ends and no numbers; under it, small, for as long as it is on screen, "An illustration of what a small study suggests: the shape, not measurements." On Merc\'s study its design lands in words, with none of its numbers: "one small study · adults, untrained voices · their quietest note · pitches across their range". The predict: pills "At the bottom" and "Near a comfortable pitch", 2 s; then Tavi commits, and her dashed tag lands on the first pill: "at the bottom?". Then a bead on the column\'s lowest note climbs to its highest, a semitone every quarter second, as its note sounds, and the gauge follows the curve: it empties to its least a third of the way up, where the bead stays half a second longer, and fills most towards the top; the curve is left drawn beside the column as the bead passes, a shallow bowl. Neither host sings it: both watch, with no sound arcs. On the reveal the second pill checks, the bowl\'s lowest point is marked "least" and its top "more", and under Tavi\'s pill lands "a fair guess: higher notes do need more push". By the "least" mark, never on the band, a chip of its own: "comfortable middle = tessitura: where singing feels easiest". The band keeps its one word, "middle". On Tavi\'s last line her dashed belief gets its answer. The mix-up card, at about half its page\'s words, landing with Merc\'s line: "Common mix-up: a good singer has the widest range"; "easy to count and compare"; the slice and the bowl in miniature, with no words; and "better: a slice, sung with ease, in your comfortable middle".',
    's09-types': 'Chapter card "05 Voice types". The chart\'s wide view, E2 to C6. As Merc names them the six bands land one by one, low to high, as overlapping chrome columns with their names only: Bass, Baritone, Tenor, Alto, Mezzo-soprano, Soprano; "tenor" and "alto", the two Tavi named, pulse once; the chip "voice type: a name for a kind of voice". The spans wait. The predict: one range bar, A3 to C6, with two name tags, "Singer A" and "Singer B", and the pills "Yes, the same type" and "Not always", 2 s. On the reveal the second pill checks, under the first lands "a fair guess: a range is easy to compare", and two labels land: "where it is most comfortable" and "how it sounds". On Merc\'s next line the bar splits into two with the same ends; in Singer A\'s a band from E4 to E5 lights, "could be a soprano"; in Singer B\'s a band from C4 to C5, "could be a mezzo-soprano": the screen says "could be", as the voice does. On Tavi\'s line: "1 range · 2 comfortable middles · 2 labels". On Merc\'s last line the six bands come back behind the two bars, each now with its span written up it (Bass E2–E4, Baritone G2–G4, Tenor C3–C5, Alto F3–F5, Mezzo-soprano A3–A5, Soprano C4–C6), their overlaps shaded: "a label, not a box". Small print: "The broad bands the Vocal Range Test uses. Books draw them differently."',
    's10-sing': 'Chapter card "Sing it". The chart gives way to the guide: the siren\'s hill alone as an amber path on plain lines, with no column, no lit band and no note names, since nothing here is anyone\'s range; "warm-up: one gentle siren" beside it. The care frame, above the caption band (nothing below y 864), holds two lines only: "Sore, hoarse or unwell today? Just listen along." in bold from Merc\'s second line, and the stop line when he says it in the next scene. The six conditions are voiced and captioned, not set as a block: as Merc says each, one small mark of six lights beside the comfort line, with no words. On his last line, "listening along? watch the line". "Nothing listens" beside the guide.',
    's11-your-turn': 'On Merc\'s first line three short labels land along the hill: "easy low note", "only as far as is easy", "back down". Tavi\'s first question lands dashed by the hill, "hit your notes?", and its answer over it: "copy the slide, not the notes". Her second, "voice flips?", and a small copy of the hill shows a break on the way up, the line jumping a little: "a change of register · every voice has them". The stop line joins the care frame. Listen: Merc sings the siren on "ng", with sound arcs, and his own amber path lights left to right under a glowing head, labelled "Merc: lower". Tavi asks to try, and sings it an octave up, with sound arcs, on a path of her own drawn higher on the guide, labelled "Tavi: an octave up". The two paths are never lit together, and neither carries a note name. On "Now you" both paths fade into one plain dashed chrome hill, at neither\'s height, and a chrome head parks at its start. On "And glide" the window opens: the head sweeps the dashed hill at the siren\'s own 6.0 s, then rests at the hill\'s end for 2.0 s while a small counter finishes its 8 ("Your siren"); room tone only, Merc and Tavi still, with no arcs, no violet line and no reading. Nothing listens, nothing asks for more, and no band lights when it ends. "How did that feel?" and the four answers, "Easy · Workable · Effortful · Uncomfortable", through a 1.8 s hold; then each lights as Merc speaks to it: "one gentle siren, done", and for that answer only the chip from chapter 4 comes back by the hill, "where it felt easiest: near your comfortable middle"; "rest before you sing again"; "enough singing for today". On "Uncomfortable" the doctor lines come up at full size as Merc says them, and stay 1 s after he ends, to the cut. One siren only: the film offers no "again".',
    's12-recap': 'Three recap cards, each answered by the object that taught it. One: an empty stretch of the chart beside the column; on the answer the amber hill draws across it, "a smooth hill · no steps". Two: "the best singers have the widest range?", dashed; on the answer the gold slice lights on the column, "a slice: 9 of 24 semitones". Three: one range bar, A3 to C6; Tavi\'s guess, "not always?", lands by it; on the answer it splits into the two singers with their two lit bands. A clean break, then two cards in the page\'s order. First the rest card, landing with its line: "after "Effortful", "Uncomfortable" or listening along: rest today". Then the practise card, for "easy or workable": "Vocal Range Test", "glide · hold · sing back five notes", and the address large, "mercurypitch.com/vocal-range-test", "free, in your browser"; two short lines, small: "it scores the five notes and the hold" and "the span: today\'s measurement, not a score". It keeps under half of the page\'s card; the rest goes in the description. The scene ends on 2 s with no voice.',
    's13-next': '"Next time": Lesson 8\'s tease figure (CURIOSITY-MOMENTS § 2, Lesson 7\'s entry): a four-beat grid, two bars of it, the beats numbered 1 to 4, claps drawn as dots on 1 and 3, and a dashed row of dots on 2 and 4 with a "?"; the tease line in type, "Same song, same speed. Only the claps move."; Lesson 8\'s hook in type. Nothing sounds but the voices, and nothing says which beats are strong or what a backbeat is: that is Lesson 8\'s reveal.',
    's14-end': 'End card: "mercurypitch.com/vocal-range-test" large, "The Vocal Range Test is free, in your browser", the lockup; the tease figure small; Merc and Tavi to one side; the lower-left third clear for the next lesson\'s video and room for Subscribe.',
}

a = s.index('PICTURE = {')
b = s.index('def shown(text):')
s = s[:a] + 'PICTURE = {\n' + ''.join(f'    {k!r}: {v!r},\n' for k, v in PICTURE.items()) + '}\n' + s[b:]

# everything after the pictures: the clock is cues.json's
a = s.index('def shown(text):')
s = s[:a] + '''def shown(text):
    for pat, rep in SAY:
        text = re.sub(pat, rep, text)
    return text
first = {cue: (sid, title) for sid, cue, title in SCENES}
# Since draft 2 (LEAD-ANSWERS 24) every time here is the scratch clock's: cues.json, as tools/cues.py wrote it from
# the scratch voices, and assets/scenes.js for the cuts, so this file and SCRIPT.md cannot disagree.
cues = json.load(open(os.path.join(ROOT, 'cues.json')))
C, TOTAL = cues['cues'], cues['total']
_s = open(os.path.join(ROOT, 'assets/scenes.js')).read()
CUTS = json.loads(_s[_s.index('=') + 1:].strip().rstrip(';'))
missing = [e['id'] for e in script['events'] if e['id'] not in C]
if missing:
    raise SystemExit('script-draft.py: cues.json does not hold ' + ' '.join(missing) + ': run tools/cues.py first')
out = ['# Script draft: Find Your Pitch, Lesson 7, "Slides, sirens and your range"', '',
       'Draft 2, 3 December 2026, after the director\\'s calls (`LEAD-ANSWERS.md` 1 to 24) and script critic 01',
       '(`review/script-01/REPORT.md`). Generated from `script.json` by `tools/script-draft.py`. Lines as captions',
       'write them; the voice spells "metso-soprano" and the address',
       '"mercurypitch dot com slash vocal range test" (FACTS 100). Times are the scratch clock\\'s (`cues.json`,',
       'local Kokoro), the same as SCRIPT.md\\'s. Each line ends with the facts it rests on (Lesson 7 FACTS 1 to 88',
       'in docs; the film\\'s from 100 in `FACTS.md`); `[coach]` marks a line or a sound the lesson',
       'lists for the vocal coach (`FACTS.md`, The vocal coach\\'s lines).', '']
def mmss(x):
    x = round(x, 1)  # round first, so 359.96 prints 6:00.0, never 5:60.0
    return f'{int(x // 60)}:{x % 60:04.1f}'
def note(e):
    return f" _[{e['facts']}]_" if e.get('facts') else ''
words = {'blue': 0, 'orange': 0}
lines = {'blue': 0, 'orange': 0}
speech = {'blue': 0.0, 'orange': 0.0}
for i, e in enumerate(script['events']):
    c = C[e['id']]
    if i == 0 or e['id'] in first:
        sid, title = first.get(None if i == 0 else e['id'], first.get(e['id']))
        out += ['', f'## {sid}: {title} ({mmss(CUTS[sid]["start"])})', '', f'_Picture:_ {PICTURE.get(sid, "")}', '']
    t = c['start']
    if e['type'] == 'line':
        out.append(f"- `{mmss(t)}` **{WHO[e['who']]}:** {shown(e['text'])} _[{e.get('facts', '?')}]_")
        words[e['who']] += len(e['text'].split())
        lines[e['who']] += 1
        speech[e['who']] += c['dur']
    elif e['type'] == 'sound':
        out.append(f"- `{mmss(t)}` _Sound: {e['sound']} ({e['dur']:.2f} s)._{note(e)}")
    elif e['type'] == 'pause':
        out.append(f"- `{mmss(t)}` _Pause: {e['id']} ({e['dur']:.1f} s)._{note(e)}")
    elif e['type'] == 'sting':
        out.append(f"- `{mmss(t)}` _Sting: {e['id']} ({e['dur']:.1f} s)._")
all_words = words['blue'] + words['orange']
out += ['', f'Running time {mmss(TOTAL)} on the scratch clock ({TOTAL:.3f} s). Merc: {lines["blue"]} lines, {words["blue"]} words; Tavi: '
        f'{lines["orange"]} lines, {words["orange"]} words ({100 * words["orange"] / all_words:.0f} % of the words, '
        f'{100 * lines["orange"] / (lines["blue"] + lines["orange"]):.0f} % of the lines); {mmss(speech["blue"] + speech["orange"])} of speech. '
        f'Tavi\\'s question that sets the hook ends at {mmss(C["o2"]["end"])}; the viewer\\'s turn runs {mmss(C["turn"]["start"])} to {mmss(C["turn"]["end"])}.']
open(os.path.join(ROOT, 'SCRIPT-DRAFT.md'), 'w').write('\\n'.join(out) + '\\n')
print('SCRIPT-DRAFT.md written,', mmss(TOTAL), '| Merc', lines['blue'], 'lines', words['blue'], 'words | Tavi',
      lines['orange'], 'lines', words['orange'], 'words | hook ends', mmss(C['o2']['end']))
'''
def sub(old, new):
    global s
    assert s.count(old) == 1, (old[:70], s.count(old))
    s = s.replace(old, new)
sub('''with
the facts each rests on; [coach] marks a line the lesson lists for the vocal coach. Each scene opens
with what the picture is for (PICTURE, below). Times are an estimate at Lesson 2's voiced pace,
Merc 2.32 and Tavi 3.08 words a second; the scratch clock is SCRIPT.md, from cues.json.''',
'''with
the facts each rests on; [coach] marks a line the lesson lists for the vocal coach. Each scene opens
with what the picture is for (PICTURE, below). Since draft 2 the times are the scratch clock's
(cues.json and assets/scenes.js, as SCRIPT.md's): run tools/cues.py and tools/gen-root.py first.''')
sub("    (r'\\btessitoora\\b', 'tessitura'),\n", "")
open(p, 'w').write(s)
print('tools/script-draft.py set for draft 2')
