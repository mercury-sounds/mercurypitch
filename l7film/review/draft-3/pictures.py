"""One-off: tools/script-draft.py for the last script pass. New picture notes (LEAD-ANSWERS 26 to 39),
the header, and Tavi's longest silence in the footer, from the clock.

  python3 -I review/draft-3/pictures.py
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p = os.path.join(ROOT, 'tools', 'script-draft.py')
s = open(p).read()

PICTURE = {
    's01-cold-open': (
        'Frame 0 is finished, and it is Lesson 6\'s last tease frame (its STORYBOARD 13b; `assets/lib/column.js`): the column two octaves tall, its bracket and "2 octaves" beside it, its middle half lit and its two ends dimmed, with no note names; Merc at the left and Tavi at the right. '
        'The column\'s semitones are lines: 25 lines bound its 24 steps, and whatever sits on the column sits on a line, never in a cell (LEAD-ANSWERS 36). '
        'Tavi speaks first, at 0.6 s: her question is the film\'s first sound, and it lands in type by her, dashed: "more notes = a better singer?". '
        'On Merc\'s first line a small tag names the tune, ""Twinkle, Twinkle"". On his predict the bracket\'s label grows to "2 octaves · 24 semitones", the lit band gets its word, "middle", and the hatched ends theirs, "the ends". '
        'Tavi\'s dashed question leaves as the pills land, "Most of it" and "Less than half", through the 2 s hold; then Tavi commits, and her dashed tag lands on the first pill: "most of it?". '
        'Then the tune\'s first line, once, and it draws as it plays: each note lights as an amber bead on its own line of the column, the beads joined by a thread running left to right beside it, so the play reads with the sound off. '
        'On "Less than half" a gold bracket joins the line of the lowest bead to the line of the highest, nine steps apart, with "the whole tune: 9 of 24 semitones" in place of the column\'s own label; the second pill checks, and under Tavi\'s pill her tag gives way to "a fair guess". '
        'On Merc\'s "slice" the pills and the tune\'s tag leave, and the bracketed tune lifts off as one piece and slides up the column into the dimmed top end and back, settling in the lit middle: "you choose where". '
        'On "where singing feels easiest" a chip of its own lands by Merc, clear of the column and level with neither the band nor its top (LEAD-ANSWERS 26): "comfortable middle: where singing feels easiest". Nothing is pinned to the band: it stays "middle". '
        'On Tavi\'s line the hook lands in type over the chip, the title\'s own words, "Why is your comfortable middle worth more than your highest note?", and stays to the cut; "you choose where" and the bracket\'s words leave as it lands, and the gold slice stays. '
        'About 20 words stand at the most: the hook\'s eleven, the chip\'s six, "middle" and "the ends".'),
    's02-title': 'Title sting: "Find Your Pitch · Lesson 07 · Slides, sirens and your range", with the hook in type under it, carried from the cold open.',
    's03-promise': (
        'Three short labels land as Merc names them, beside the column, which stands without its words here: "warm up: one gentle siren", "start to find your comfortable middle", "voice types: what they can and can\'t tell you". '
        'The promise names one warm-up, the one the viewer does (LEAD-ANSWERS 35).'),
    's04-recall': (
        'Chapter card "01 What a siren does" comes first, so the recall opens the chapter; from the cut the card has 1.7 s before the voice (LEAD-ANSWERS 35). '
        'Then "FROM LESSON 3": the two vocal folds seen from above, small, as Lesson 5\'s film drew them; the question in type, "A higher note: what are your vocal folds doing?". '
        'On the answer the folds stretch longer and thinner and their flutter quickens: "longer and tighter: faster". The folds stay up into the next scene, so Merc\'s "It stretches them" has its "them" on screen.'),
    's05-siren': (
        'The range chart grows beside the folds: the column at the left on its semitone lines (the lower voice\'s window, E2 to C5; the gutter names only the C and A lines), its middle half lit and labelled "middle", its ends hatched and labelled "the ends"; to its right, time runs left to right. '
        'On Merc\'s line the chip "siren: one smooth glide, up and back down" lands. No predict here. '
        'Then the signature, drawn as CURRICULUM shows it (LEAD-ANSWERS 38): as Merc sings, the siren\'s glowing amber line sweeps the chart from E3, the band lit and the ends dimmed, rising evenly for 2.8 s to C♯4, resting 0.4 s there and coming back down in 2.8 s; Merc rides the glide, rising and settling with the line. '
        'On Tavi\'s line the chip leaves, "no steps" lands on the line, then the turn at the top pulses inside the lit band and the two semitones left above it are marked: "turns round here". '
        'On Merc\'s "never asks for your whole range" both hatched ends pulse once, untouched by the line: "never the whole range" (LEAD-ANSWERS 26: the reason is the siren\'s, not the band\'s). '
        'On "When it\'s your turn" the marks on the line leave and three short labels land, "gentle", "about speaking volume", "only as high as is easy": 17 words with the band\'s and the ends\'. '
        'Beside the chart the care card, a card of its own, in the page\'s order: "Sore, hoarse or unwell today? Just listen along." and "Lesson 3\'s care lines still apply: stop if your voice feels scratchy or hoarse." The comfort line is voiced later, before the singing.'),
    's06-sounds': (
        'Chapter card "02 Lip trills and "ng"". The hill stays on the chart as a thin plain amber line, the "oo" siren just heard. '
        'At the chart\'s side stands a key of three rows, one row a sound, each with its own stroke and its name (LEAD-ANSWERS 36): a plain line, "oo" (ticked: just heard); a row of short dashes, "lip trill"; two thin lines a hair apart, "ng". No name is written on the chart, where the three lines end on one point. '
        'On Merc\'s first line the key\'s second row lights, with a small drawing of loose lips and the word "brrr". The predict, in words: pills "The line changes" and "The same line", through the 2.0 s hold (LEAD-ANSWERS 34). '
        'As the lip trill sounds, its line is drawn along the same path in its own stroke: short dashes, 22 to the second, wider than the plain line, with gaps that let it show; the buzz is in the stroke, never in the height. On "The same line" the second pill checks, and the pills leave. '
        'On Merc\'s next line the key\'s third row lights, with a small side view: the back of the tongue against the soft palate, an arrow out through the nose, "soft palate: the back of the roof of your mouth", "as in "sing""; as it sounds, its line is drawn along the same path again, as two thin lines just outside the dashes, one above and one below. '
        'So the three strokes are seen at once and none hides another: the plain line in the middle, the dashes over it, the pair outside. '
        'On Tavi\'s line the side view\'s words leave: "one line · three sounds". On her "why those two" the key\'s second and third rows pulse; on "partly close" each small drawing shows its narrowing, at the lips and at the back of the mouth: "partly closed". '
        'On Tavi\'s last question a card lands, "do they help singers?"; on the answer one line fills it, "studies that test singers: still few", and its mark stays a question mark, neither a tick nor a cross. '
        'The hosts sit small at the edge while the two drawings are up. At most 20 words stand, with the side view\'s two labels.'),
    's07-range': (
        'Chapter card "03 How many notes?". The column alone, larger, with "middle" and "the ends". On Merc\'s first line its two ends light in turn and a bracket spans it: "range: lowest note to highest"; then "2 octaves: a guide, not a rule". '
        'On his second line the bracket\'s words shrink to the chip "range", and the study\'s strip lands as a label of four words, with none of its numbers (LEAD-ANSWERS 34): "one study · repeated recordings". '
        'The bracket\'s two ends drift, each leaving faint ghosts a little above and below it: "varied by several semitones". The drift is a drawing, labelled "illustration": the study\'s summary gives no figure for any recording, and no count of recordings is drawn. At most 20 words stand.'),
    's08-middle': (
        'Chapter card "04 Why the middle?". Tavi\'s second question lands in type, dashed with a "?", the belief: "a good singer has the widest range?"; it leaves when Merc starts. '
        'The chart with the push gauge: a horizontal bar set above the chart, clear of the column\'s height, labelled "push", with "less" at its left end and "more" at its right and no numbers; under it, small, for as long as the gauge is on screen, "illustration: the shape, not measurements". '
        'On Merc\'s study a strip lands as a label of five words, with none of its numbers (LEAD-ANSWERS 34): "one small study · quietest notes"; it leaves as the pills land. '
        'The predict: pills "At the very bottom" and "Higher up", 2 s (LEAD-ANSWERS 32: neither pill holds the answer\'s reason); then Tavi commits, and her dashed tag lands on the first pill: "at the bottom?". '
        'Then a bead on the column\'s lowest line climbs to its highest, a semitone every quarter second, as its note sounds, and the gauge\'s fill follows: it shrinks to its least when the bead is a third of the way up, where the bead stays half a second longer, and grows to its most at the top. '
        'As the bead passes each note it leaves a dot beside the column, and the dots join into a trace. The trace has two axes, and the gauge and the column name them (LEAD-ANSWERS 36): its height is the note, the column\'s own axis; its distance to the right of the column is the push, the gauge\'s own axis, "less" nearest the column and "more" farthest. '
        'So the trace leans: it comes nearest the column a third of the way up and swings farthest at the top. Its nearest point is the note that seemed to need the least push; it is a point of the drawing, not a finding, and no number or note name marks it. '
        'Neither host sings the climb: both watch, with no sound arcs. '
        'On the reveal the second pill checks; then both pills and Tavi\'s tag leave, and where hers stood lands "a fair guess: higher notes do need more push"; the trace\'s nearest point is marked "least". '
        'On Merc\'s next line the kind line and the word "least" leave (the point stays), and a chip of its own hangs from the gauge bar\'s "less" end, off the chart\'s height axis and never on the band (LEAD-ANSWERS 26): "comfortable middle = tessitura: where singing feels easiest". The band keeps its one word, "middle". '
        'As that line ends the gold slice from the cold open comes back on the column, with "9 of 24", so that Tavi\'s conclusion rests on both, the slice and the study (LEAD-ANSWERS 28). About 20 words stand at any time. '
        'Then the mix-up card takes the frame, landing with Merc\'s line, with its two key phrases and no more: "Common mix-up: a good singer has the widest range" and "better: a slice, sung with ease, in your comfortable middle". '
        'Between them the slice in miniature, named (LEAD-ANSWERS 30), ""Twinkle": 9 of 24 semitones", and the trace in miniature with its one mark, "least".'),
    's09-types': (
        'Chapter card "05 Voice types". The chart\'s wide view, E2 to C6. As Merc names them the six bands land one by one, low to high, as overlapping chrome columns with their names only: Bass, Baritone, Tenor, Alto, Mezzo-soprano, Soprano; "tenor" and "alto", the two Tavi named, pulse once; the chip "voice type: a name for a kind of voice". '
        'No band carries a note name, here or later (LEAD-ANSWERS 34). Then the six are heard (LEAD-ANSWERS 33): low to high, half a second each, a bead lights at the middle of each band as its middle note sounds in the page\'s soft tone; no host sings, and both listen with no sound arcs. '
        'The bands dim to outlines without their names and the chip leaves. The predict: one range bar with two name tags, "Singer A" and "Singer B", and the pills "Yes, the same type" and "Not always", 2 s. Tavi does not guess here, so no "fair guess" line appears (LEAD-ANSWERS 34). '
        'On the reveal the second pill checks, the pills leave, and two labels land: "where it is most comfortable" and "how it sounds". '
        'On Merc\'s next line the labels leave and the bar splits into two with the same ends; on Singer A\'s an outlined bracket marks a span higher up, "could be a soprano"; on Singer B\'s an outlined bracket lower down, "could be a mezzo-soprano". '
        'The two brackets are outlines, never lit fills: "lit" is the drawing\'s middle only (LEAD-ANSWERS 26); and the screen says "could be", as the voice does. On Tavi\'s line: "1 range · 2 comfortable middles · 2 labels". '
        'On Merc\'s last line the two bars shrink to the side without their words and the six bands come back with their names, the stretches where neighbours overlap shaded: "the spans overlap" on one shaded stretch, and "a label, not a box". Small print: "broad bands; books draw them differently". At most 20 words stand.'),
    's10-sing': (
        'Chapter card "Sing it". The chart gives way to the guide: the siren\'s hill alone as an amber path on plain lines, with no column, no lit band and no note names, since nothing here is anyone\'s range; "warm-up: one gentle siren" beside it. '
        'The care card, above the caption band (nothing below y 864), holds two lines only: "Sore, hoarse or unwell today? Just listen along." in bold from Merc\'s second line, and the stop line when he says it in the next scene. '
        'The six conditions are voiced and captioned, not set as a block: as Merc says each "if", one small mark of six lights beside the comfort line, with no words (LEAD-ANSWERS 31). On his last line, "listening along? watch the line". "Nothing listens" beside the guide.'),
    's11-your-turn': (
        'On Merc\'s first line three short labels land along the hill: "easy low note", "only as far as is easy", "back down". They leave as Tavi\'s first question lands dashed by the hill, "hit your notes?", with its answer over it: "copy the slide, not the notes". '
        'Then her second, "voice flips?", and a small copy of the hill shows a break on the way up, the line jumping a little: "a change of register · every voice has them". The stop line joins the care card. '
        'Listen: Merc sings the siren on "ng", with sound arcs, and his own amber path lights left to right under a glowing head, labelled "Merc: lower". Tavi asks to try, and sings it an octave up, with sound arcs, on a path of her own drawn higher on the guide, labelled "Tavi: an octave up". The two paths are never lit together, and neither carries a note name. '
        'On "Now you" both paths fade into one plain dashed chrome hill, at neither\'s height, and a chrome head parks at its start; on "Notice" one label lands by it: "notice where it feels easiest". '
        'On "And glide" the window opens, "Your siren": the head sweeps the dashed hill at the siren\'s own 6.0 s and fades out at the hill\'s end, and for the window\'s last 2.0 s the dashed hill stands alone. There is no counter and no timer of any kind (LEAD-ANSWERS 27). '
        'Room tone only, Merc and Tavi still, with no arcs, no violet line and no reading. Nothing listens, nothing asks for more, and no band lights when it ends. '
        '"How did that feel?" and the four answers, "Easy · Workable · Effortful · Uncomfortable", through a 1.8 s hold; then they light in the order Merc takes them (LEAD-ANSWERS 27). '
        'First "Uncomfortable": "enough singing for today", and the doctor lines come up at full size on the care card as Merc says them, and stay 1 s after he ends. '
        'Then Tavi\'s dashed "effortful?" by the third answer, and Merc\'s reply: "rest before you sing again". '
        'Last "Easy" and "Workable" together: "one gentle siren, done"; it leaves as the question lands in type by the hill, "where did the glide feel easiest?", alone through its 1.5 s hold; then its answer under it: "near your comfortable middle". '
        'The scene ends on that, the line most viewers are on. One siren only: the film offers no "again".'),
    's12-recap': (
        'Three recap cards, each answered by the object that taught it, each question held 2.0 s (LEAD-ANSWERS 37). One: an empty stretch of the chart beside the column; on the answer the amber hill draws across it, "a smooth hill · no steps". '
        'Two: "the best singers have the widest range?", dashed; on the answer the gold slice lights on the column, ""Twinkle": 9 of 24 semitones". '
        'Three: one range bar; Tavi\'s guess, "not always?", lands by it; on the answer it splits into the two singers with their two outlined brackets. '
        'A clean break, then two cards in the page\'s order. First the rest card, landing with its line: "after "Effortful", "Uncomfortable" or listening along: rest today". '
        'Then the practise card, for "easy or workable": "Vocal Range Test", "glide · hold · sing back five notes", and the address large, "mercurypitch.com/vocal-range-test", "free, in your browser". '
        'Under them four short lines, small: "it scores the five notes and the hold"; "the span: today\'s measurement, not a score"; "a broad voice-type guide: a label, not a box" (LEAD-ANSWERS 39: the test\'s own page leads with that guide; the words are the page\'s and chapter 5\'s); '
        'and the comfort line, "Sore, hoarse or unwell today? Just listen along." (LEAD-ANSWERS 31: the card sends the viewer to two glides). The card keeps under half of the page\'s card; the rest goes in the description. The scene ends on 1.5 s with no voice.'),
    's13-next': '"Next time": Lesson 8\'s tease figure (CURIOSITY-MOMENTS § 2, Lesson 7\'s entry): a four-beat grid, two bars of it, the beats numbered 1 to 4, claps drawn as dots on 1 and 3, and a dashed row of dots on 2 and 4 with a "?"; the tease line in type, "Same song, same speed. Only the claps move."; Lesson 8\'s hook in type. Nothing sounds but the voices, and nothing says which beats are strong or what a backbeat is: that is Lesson 8\'s reveal.',
    's14-end': 'End card: "mercurypitch.com/vocal-range-test" large, "The Vocal Range Test is free, in your browser", the lockup; the tease figure small; Merc and Tavi to one side; the lower-left third clear for the next lesson\'s video and room for Subscribe.',
}

a = s.index('PICTURE = {')
b = s.index('def shown(text):')
s = s[:a] + 'PICTURE = {\n' + ''.join(f'    {k!r}: {v!r},\n' for k, v in PICTURE.items()) + '}\n' + s[b:]

def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:70], s.count(old))
    s = s.replace(old, new)

rep("""       'Draft 2, 3 December 2026, after the director\\'s calls (`LEAD-ANSWERS.md` 1 to 25) and script critic 01',
       '(`review/script-01/REPORT.md`). Generated from `script.json` by `tools/script-draft.py`. Lines as captions',""",
    """       'The last script pass, 3 December 2026, after the director\\'s calls (`LEAD-ANSWERS.md` 1 to 39) and script',
       'critics 01 and 02 (`review/script-01/REPORT.md`, `review/script-02/REPORT.md`). Generated from `script.json`',
       'by `tools/script-draft.py`. Text on screen (LEAD-ANSWERS 34): outside the cards (the chapter cards, the care',
       'card, the mix-up card, the recap, rest and practise cards, the end card) at most about 20 words stand at once,',
       'and each picture note says what leaves as the next thing lands. Lines as captions',""")
rep("""        f'Tavi\\'s question that sets the hook ends at {mmss(C["o2"]["end"])}; the viewer\\'s turn runs {mmss(C["turn"]["start"])} to {mmss(C["turn"]["end"])}.']""",
    """        f'Tavi\\'s question that sets the hook ends at {mmss(C["o2"]["end"])}; the viewer\\'s turn runs {mmss(C["turn"]["start"])} to {mmss(C["turn"]["end"])}. '
        f'Tavi\\'s longest silence is {quiet[0]:.1f} s, from {mmss(quiet[1])} ({quiet[3]}) to {mmss(quiet[2])} ({quiet[4]}).']""")
rep("""all_words = words['blue'] + words['orange']
""", """all_words = words['blue'] + words['orange']
# Tavi's longest silence: from the end of one of her lines or sung sounds to the start of her next
hers = [(C[e['id']]['start'], C[e['id']]['end'], e['id']) for e in script['events']
        if (e['type'] == 'line' and e['who'] == 'orange') or e.get('sound') == 'siren-ng-tavi']
quiet = max((b[0] - a[1], a[1], b[0], a[2], b[2]) for a, b in zip(hers, hers[1:]))
""")
open(p, 'w').write(s)
print('tools/script-draft.py: picture notes, header and footer written')
