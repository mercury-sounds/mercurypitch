"""Write SCRIPT-DRAFT.md: the script as a reader sees it, before any final voice exists.

  python3 tools/script-draft.py

Reads script.json and the scene table in tools/gen-root.py (SCENES: id, first cue, title).
Lines are printed as captions write them (tessitura, mezzo-soprano, mercurypitch.com/vocal-range-test), with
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
# the voice's spellings, and how captions and the picture write them (FACTS 100)
SAY = [
    (r'\bmercurypitch dot com slash vocal range test\b', 'mercurypitch.com/vocal-range-test'),
    (r'\btessitoora\b', 'tessitura'),
    (r'\bmetso-soprano\b', 'mezzo-soprano'),
]
PICTURE = {
    's01-cold-open': 'Frame 0 is finished, and it is Lesson 6\'s last tease frame (its STORYBOARD 13b; `assets/lib/column.js`): the column two octaves tall, twenty-four faint rows, its bracket and "2 octaves" beside it, its middle half lit and its two ends dimmed, with no note names; Merc at the left and Tavi at the right. From 0.6 s Merc sings the first line of "Twinkle, Twinkle" and nothing is drawn on the column: no bead, no line, nothing that shows a height (the page hides them too), so the picture cannot answer the question to come. Tavi\'s guess lands in type by her, dashed: "more notes = a better singer?". On Merc\'s predict the lit band gets its word, "middle", the hatched ends theirs, "the ends", and "the span books often give one voice type" lands by the bracket. The predict: two pills, "Most of it" and "Less than half", through the 2 s hold. Then the tune again, and now each note lights as an amber bead on its own row of the column, the beads joined by a line running left to right beside it. On "Less than half" a gold bracket joins the tune\'s lowest bead to its highest, "9 of 24 semitones", and the second pill checks; under the first lands the page\'s kind line, "a fair guess: it uses six of its scale\'s seven notes". On Merc\'s "slice" the bracketed tune lifts off as one piece and slides up the column into the dimmed top end and back, settling in the lit middle: "you choose where". Tavi\'s hook lands in type beside the column, "comfortable middle" level with the lit band and "highest note" with the column\'s top, and stays to the cut.',
    's02-title': 'Title sting: "Find Your Pitch · Lesson 07 · Slides, sirens and your range".',
    's03-promise': 'Three short labels land beside the column as Merc names them: "warm up: sirens, lip trills, "ng"", "find your comfortable middle", "voice types: what they can and can\'t tell you".',
    's04-recall': '"FROM LESSON 3". The two vocal folds seen from above, small, as Lesson 5\'s film drew them. The question in type, "A higher note: what are your vocal folds doing?". On the answer the folds stretch longer and thinner and their flutter quickens: "stretched longer and tighter: they vibrate faster". The page\'s four words (range, siren, lip trill, voice type) get no strip of their own in the film: each arrives in its own chapter as a chip beside the thing it names.',
    's05-siren': 'Chapter card "01 What a siren does". The range chart: the column at the left on its semitone rows (the lower voice\'s window, E2 to C5; the gutter names only the C and A rows), its middle half lit and labelled "middle", its ends hatched and labelled "the ends"; to its right, time runs left to right. On Merc\'s first line the chip "siren: one smooth glide, up and back down" lands. The predict: two small drawings as pills, a staircase and a smooth hill, through the 1.5 s hold. Then the signature: as Merc sings, an amber line draws left to right from the E3 row, its head glowing, rising evenly for 2.8 s to C♯4, resting 0.4 s there and coming back down in 2.8 s. One smooth hill with no steps, and it turns round inside the lit band, two rows under its top. Merc rides the glide, rising and settling with the line. On "One smooth hill" the hill pill checks and "slides, never steps" lands on the line. On Tavi\'s line the turn at the top pulses inside the lit band and the two rows left above it are marked: "turns round here". On Merc\'s answer three short labels: "gentle", "about speaking volume", "only as high as is easy".',
    's06-sounds': 'Chapter card "02 Lip trills and "ng"". The hill stays on the chart as a faint amber trace. Three chips stand in a row over it: "oo" (ticked: just heard), "lip trill" and "ng". On Merc\'s first line "lip trill" lights, with a small drawing of loose lips and the word "brrr"; as it sounds the line is drawn again over its own trace, the same hill to the pixel, and its glowing head shimmers 22 times a second, in its brightness, never in its height. On Merc\'s second line "ng" lights, with a small side view: the back of the tongue against the soft palate, an arrow out through the nose, "soft palate: the back of the roof of your mouth", "as in "sing""; as it sounds the line is drawn a third time on the same trace, its glow softer. On Tavi\'s line the three chips sit over one line: "one line · three sounds". On "partly close" each small drawing shows its narrowing, at the lips and at the back of the mouth: "the sound\'s way out, partly closed". On Tavi\'s question a card lands, "do they help singers?"; on the answer two lines fill it, "studies that test singers: still few" and "most had no comparison group", and its mark stays a question mark, neither a tick nor a cross. The hosts sit small at the edge while the two drawings are up.',
    's07-range': 'Chapter card "03 How many notes?". The column alone, larger. On Merc\'s first line its two ends light in turn and a bracket spans it: "range: lowest note to highest" (the chip "range"); then "2 octaves: a guide, not a rule", with a fainter stretch beyond each end for the voices that reach further. Tavi\'s guess lands by the bracket, dashed: "one fixed number?". On Merc\'s study six small brackets stand in a row, "3 recordings in a day" twice, "a month or two apart", their ends on slightly different rows, and the big bracket\'s ends drift between them: "varied by several semitones". The six heights are a drawing, labelled "illustration": the study\'s summary gives no figures. On Merc\'s last line the gold slice from the cold open comes back on the column, "9 of 24"; it slides up, and a readout names the place, never a key, "moved up 5: reaching into the dimmed top end"; down, "reaching into the dimmed bottom end"; then home, "all of it in the lit middle", the row or two it has to spare at each end ticked. A slide is silent.',
    's08-middle': 'Chapter card "04 Why the middle?". Tavi\'s two questions land in type; the second, "a good singer has the widest range?", is the belief, dashed with a "?". The chart with the push gauge beside the column: a horizontal bar labelled "push for its quietest note", "less" and "more" at its ends and no numbers; under it, small, for as long as it is on screen, "An illustration of what a small study suggests: the shape, not measurements." On Merc\'s study: "one small study · 8 adults · untrained voices · quietest note · 10 pitches". The predict: pills "At the bottom" and "Near a comfortable pitch", 2 s. Then a bead on the column\'s bottom row climbs to its top, a row at a time, as its note sounds, and the gauge follows the curve: it empties to its least a third of the way up and fills most towards the top; the curve is left drawn beside the column as the bead passes, a shallow bowl whose lowest point sits inside the lit band. Neither host sings it: both watch, with no sound arcs. On the reveal the second pill checks, the bowl\'s lowest point is marked "least" and its top "more"; under the first pill, "a fair guess: higher notes do need more pressure". On Merc\'s next line the band\'s word "middle" becomes "comfortable middle", and the term lands beside it: "tessitura". On Tavi\'s line her two halves tick in turn (the slice; the least push), and her dashed belief gets its answer. The mix-up card, its rows landing with the lines: "Common mix-up: a good singer has the widest range"; "why it seems right: one number, easy to count and compare"; "a song: 9 of 24 semitones" (the slice in miniature); "least push near a comfortable pitch: one small study" (the bowl in miniature); and the better idea, "a slice of your voice, sung with ease, in your comfortable middle".',
    's09-types': 'Chapter card "05 Voice types". The chart\'s wide view, E2 to C6. On Merc\'s first line the six bands land low to high as overlapping chrome columns, each with its name and span written up it (Bass E2–E4, Baritone G2–G4, Tenor C3–C5, Alto F3–F5, Mezzo-soprano A3–A5, Soprano C4–C6); "tenor" and "alto", the two Tavi named, pulse once; the chip "voice type: a name for a kind of voice". Small print: "The broad bands the Vocal Range Test uses. Books draw them differently." The predict: one range bar, A3 to C6, with two name tags, "Singer A" and "Singer B", and the pills "Yes, the same type" and "Not always", 2 s. On the reveal the second pill checks, under the first lands "a fair guess: a range is easy to compare", and two labels land: "where it is most comfortable" and "its colour: how it sounds". On Merc\'s next line the bar splits into two with the same ends; in Singer A\'s a band from E4 to E5 lights, "probably a soprano"; in Singer B\'s a band from C4 to C5, "probably a mezzo-soprano". On Tavi\'s line: "1 range · 2 comfortable middles · 2 labels". On Merc\'s last line the six bands come back behind the two bars with their overlaps shaded: "a label, not a box".',
    's10-sing': 'Chapter card "Sing it". The chart gives way to the guide: the siren\'s hill alone as an amber path on plain rows, with no column, no lit band and no note names, since nothing here is anyone\'s range. The care block, above the caption band (nothing below y 864): "Sore, hoarse or unwell today? Just listen along." in bold; under it the six reasons, each lighting as Merc says it ("anything hurts, or singing has felt uncomfortable · unusually hoarse or tired · usual notes suddenly gone · ill · talking or singing feels like hard work"); "Lesson 3\'s care lines still apply: stop if your voice feels scratchy or hoarse."; at its foot, from here to the end of the turn, the doctor lines in small type (30 px or more), carried whole. On Merc\'s last line, "Listening along? Rest your voice and watch the line". "Nothing listens" beside the guide.',
    's11-your-turn': 'Two labels on the guide, "Merc: from E3" and "Tavi: an octave up, from E4", and "copy the way it slides, not the exact notes". On "Hum" short labels land along the hill: "start: an easy low note", "up: only as far as is easy", "back down", and "at about speaking volume". On the register line a small copy of the hill shows a break on the way up, the line jumping a little: "a flip: a change of register · every voice has them". The stop line joins the care block. Listen: Merc and Tavi sing the siren together on "ng", an octave apart, both with sound arcs, the amber path lighting left to right under a glowing head. On "Breathe in" the path turns to plain dashed chrome and the head parks at its start. Then the viewer\'s turn: a chrome head sweeps the dashed hill for 6.0 s with a small counter ("Your siren, on "ng""); room tone only, Merc and Tavi still, with no arcs, no violet line and no reading. Nothing listens, and no band lights when it ends. "How did that feel?" and the four answers, "Easy · Workable · Effortful · Uncomfortable", through a 1.8 s hold; then each lights with what it leads to as Merc says it: "one gentle siren, done", "rest before you sing again", "enough singing for today". On "Uncomfortable" the doctor lines grow to full size, and they hold there for 4 s with no voice (`rest`), to the cut. One siren only: the film offers no "again".',
    's12-recap': 'Three recap cards, each answered by the object that taught it. One: an empty stretch of the chart beside the column; on the answer the amber hill draws across it, "a smooth hill · no steps". Two: "the best singers have the widest range?", dashed; on the answer the gold slice lights on the column, "a slice: 9 of 24 semitones". Three: one range bar, A3 to C6; Tavi\'s guess, "not always?", lands by it; on the answer it splits into the two singers with their two lit bands, "where it is comfortable · how it sounds". A clean break, then the practise card in two beats. First, the Vocal Range Test alone: its name, "glide up and back down · hold one comfortable note · sing back five notes", and the address large, "mercurypitch.com/vocal-range-test", "free, in your browser"; three short lines, small: "it scores the five notes and the hold", "the span is today\'s measurement, not a score", "it names the voice type your range overlaps most, and a famous singer of that type: a broad guide, not a verdict"; at the card\'s foot its care line, "Sore, hoarse or unwell today? Just listen along. Keep the glides comfortable." Then the second beat, landing with its line: the rest card, "after "Effortful", "Uncomfortable" or listening along": "Rest today", "The Vocal Range Test will be here when your voice feels comfortable". The rest of the page\'s card goes in the description. The scene ends on 2 s with no voice.',
    's13-next': '"Next time": Lesson 8\'s tease figure (CURIOSITY-MOMENTS § 2, Lesson 7\'s entry): a four-beat grid, two bars of it, the beats numbered 1 to 4, claps drawn as dots on 1 and 3, and a dashed row of dots on 2 and 4 with a "?"; the tease line in type, "Same song, same speed. Only the claps move."; Lesson 8\'s hook in type. Nothing sounds but the voices, and nothing says which beats are strong or what a backbeat is: that is Lesson 8\'s reveal.',
    's14-end': 'End card: "mercurypitch.com/vocal-range-test" large, "The Vocal Range Test is free, in your browser", the lockup; the tease figure small; Merc and Tavi to one side; the lower-left third clear for the next lesson\'s video and room for Subscribe.',
}
def shown(text):
    for pat, rep in SAY:
        text = re.sub(pat, rep, text)
    return text
rate = {'blue': 2.32, 'orange': 3.08}
first = {cue: (sid, title) for sid, cue, title in SCENES}
out = ['# Script draft: Find Your Pitch, Lesson 7, "Slides, sirens and your range"', '',
       'Draft 1, 3 December 2026, before the director\'s read and the script critic. Generated from `script.json`',
       'by `tools/script-draft.py`. Lines as captions',
       'write them; the voice spells "tessitoora", "metso-soprano" and the address',
       '"mercurypitch dot com slash vocal range test" (FACTS 100). Times are estimates at Lesson 2\'s voiced pace;',
       'the scratch clock is SCRIPT.md. Each line ends with the facts it rests on (Lesson 7 FACTS 1 to 88 in docs;',
       'the film\'s from 100 in `FACTS.md`); `[coach]` marks a line or a sound the lesson',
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
turns = f"{mmss(marks['turn'])} to {mmss(marks['turn'] + 6.0)}"
out += ['', f'Estimated running time {mmss(t)}. Merc: {lines["blue"]} lines, {words["blue"]} words; Tavi: '
        f'{lines["orange"]} lines, {words["orange"]} words; about {mmss(speech)} of speech. The hook question ends at '
        f'about {mmss(ends["o2"])}; the viewer\'s turn runs {turns}.']
open(os.path.join(ROOT, 'SCRIPT-DRAFT.md'), 'w').write('\n'.join(out) + '\n')
print('SCRIPT-DRAFT.md written,', mmss(t), '| Merc', lines['blue'], 'lines', words['blue'], 'words | Tavi',
      lines['orange'], 'lines', words['orange'], 'words | hook ends', mmss(ends['o2']))
