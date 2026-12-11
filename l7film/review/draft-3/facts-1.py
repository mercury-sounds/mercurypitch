"""One-off: FACTS.md for the last script pass, part 1: the header and section 1's table."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p = os.path.join(ROOT, 'FACTS.md')
s = open(p).read()

def between(a, b, new):
    """Replace from marker a up to (not including) marker b."""
    global s
    assert s.count(a) == 1 and s.count(b) == 1, (a[:50], s.count(a), b[:50], s.count(b))
    i, j = s.index(a), s.index(b)
    assert i < j
    s = s[:i] + new + s[j:]

def row(n, new):
    """Replace the whole table row that starts `| n | `."""
    global s
    m = re.findall(r'^\| %s \|.*$' % re.escape(n), s, re.M)
    assert len(m) == 1, (n, len(m))
    s = s.replace(m[0], new)

def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:70], s.count(old))
    s = s.replace(old, new)

between('`claim | source | how it was verified`', '**Which lesson was read.**',
'''`claim | source | how it was verified`, as the series' facts files are kept. This is the film's
facts file after the last script pass, 3 December 2026: the director's calls (`LEAD-ANSWERS.md` 1
to 39) on script critics 01 and 02 (`review/script-01/REPORT.md`, `review/script-02/REPORT.md`,
each ONE MORE PASS). There is no third round: the director checks this pass, and the script locks
for the storyboard. Draft 1 is kept in `review/draft-1/`, and the script as the second critic read
it in `review/draft-2/as-read-by-critic-02/`. No pass has added a fact number: each rewords 100 to
116 where a line, a sound or a picture changed. Nothing goes on screen or in a line that is not
here; each line's facts are listed beside it in `script.json` and `SCRIPT-DRAFT.md`. Line ids are
draft 1's: a changed line keeps its id; a new line takes a letter (o1a, b12a, b12b, o10a, o13a,
o13b, o13c, b38a, b40a, b42a, and in the last pass b13a, o6a, o13d and b40b); a new sound or hold
takes a name (`band-notes`, `notice`); and a dropped id (b9, b10, b18, b23, o9) is not reused.

''')
between('lines the film carries from the page and the director\'s rules for draft 2', 'Frequencies are f = 440',
'''lines the film carries from the page and the director's rules (for draft 2: no number from either
study, one name for the push, no "rows", how "ng" is said, Tavi's guesses; for the last pass: the
term defined at its first use, the reason in b11 and in b21, the holds, the chapter leads, the
branches' order, the six middle notes, and the words the picture notes may not use): 109
checks, all passing on 3 December 2026. ''')

row('1', '| 1 | The hook: "Why is your comfortable middle worth more than your highest note?" | in type, word for word, in s01 and on the title; Merc\'s b4 ends "Put it where singing feels easiest: your comfortable middle." and Tavi asks it in her own words, o2 (104); asked again as o10\'s first question; answered in a sentence by b21, "That\'s why your comfortable middle is worth more: a note there may need the least push." (109), after b19 and b20; b22 follows |')
row('5', '| 5 | The objectives, the misconception, the signature, the checkpoint and the practice drill follow the CURRICULUM card | b5 (the promise, which names one warm-up, a gentle siren: 104); o1, o10, b22 (the misconception); s05 (the signature, drawn as CURRICULUM shows it: LEAD-ANSWERS 38); s11 (the checkpoint); b53, b50 to b52 |')
row('10', '| 10 | Pitch is height: a glide up and back down draws a hill | o4, b44 ("on the chart": no line says "pitch line", 112), b45; every chart |')
row('21', '| 21 | The siren draws the same pitch line on "ng", on a lip trill and on "oo" | b12a (the predict), b12b, o6; `siren`, `siren-trill`, `siren-ng` on one path (102), each drawn in its own stroke and named in a key of three rows; s06 ("one line · three sounds") |')
row('23', '| 23 | Books often give a voice type two octaves, 24 semitones ("often": a second source\'s types run from 17 to 31) | b2 (with the page\'s "such as tenor or alto"), b3, b16; s01\'s label, "2 octaves · 24 semitones" |')
row('27', '| 27 | "Twinkle, Twinkle" spans 9 semitones, do up to la; in E, from E3 to C♯4 | b1 (it names the tune), b3 ("the whole tune stays inside nine semitones of twenty-four": one line is sung, and the whole tune fits), b4, b22, b47 (the slice); `twinkle-col`; the gold bracket, "the whole tune: 9 of 24 semitones" |')
row('30', '| 30 | In one small, preliminary study, adults with untrained voices sang their quietest note at pitches across their range; the air pressure a note needed seemed least near a comfortable pitch, and higher towards the top; so "a note there may need the least push" (the page\'s Step 4, its first sentence) | b19, b20; b21, the reason, in the page\'s words; `climb` and the gauge (109); hedged: "small", "seem", "seemed", "may". The design\'s numbers are neither said nor shown |')
row('32', '| 32 | Tessitura: the comfortable middle, where singing feels easiest | b4, which defines "comfortable middle" at its first use, as where singing feels easiest (LEAD-ANSWERS 26); b21, which names it tessitura; its chip in s01, and in s08 hanging from the gauge\'s "less" end, never on the band; b38, b40a and b40b, the noticing lines, rest on it |')
row('35', '| 35 | The lit band is a middle half: the column\'s, D♯3 to D♯4. A drawing convention borrowed from the app, never anyone\'s measured comfort | every chart; its one word is "middle", and it is never called "comfortable middle" or "tessitura"; o4 ("the lit middle"); nothing else is lit: the two singers\' spans are outlined brackets (LEAD-ANSWERS 26). CURRICULUM\'s signature calls the band "the comfortable band"; this fact calls it a drawing, and this fact wins (LEAD-ANSWERS 38); § 4 |')
row('38', '| 38 | Two singers who both reach from A3 to C6 could be a soprano, comfortable high, and a mezzo-soprano, comfortable lower | b25, b27, o13, b48, o14, b49; s09\'s two bars, each "could be", each span an outlined bracket |')
row('41', '| 41 | The app\'s six bands: Bass E2–E4, Baritone G2–G4, Tenor C3–C5, Alto F3–F5, Mezzo-soprano A3–A5, Soprano C4–C6 | b24 names the six as they land; `band-notes` sounds their middle notes (86); no band carries a note name on screen (LEAD-ANSWERS 34): the shaded overlaps carry "the spans overlap" |')
row('46', '| 46 | The siren cue: gentle, at about speaking volume, only as high as is easy; a lesson never asks for the whole range or rewards a wide one | b11, whose first sentence is the reason, "a siren never asks for your whole range" (LEAD-ANSWERS 26), then the cue; b34 |')
row('48', '| 48 | "Sore, hoarse or unwell today? Just listen along." before any singing beyond a comfortable hum | on screen with b11; voiced as b30 before the siren; on the practise card, on screen (113) |')
row('50', '| 50 | The comfort check\'s six conditions | b31: the page\'s one sentence, word for word, "if" on every clause (111) |')
row('53', '| 53 | The doctor lines | b42a, voiced once, word for word, on the "Uncomfortable" branch, the first of the three; their type is up through the line and `rest`, 1 s after it; the YouTube description (111) |')
row('60', '| 60 | "How did that feel?", its four answers and the lines each leads to | b39, `feel`; then b42 (without "Thanks for saying so.", LEAD-ANSWERS 15), o13d and b41, and b40 last (LEAD-ANSWERS 27, 34); the rest card, b53 |')
row('66a, 67a', '| 66a, 67a | It shows the lowest and highest notes the glides held and the span in semitones, and names the voice type the range overlaps most, "a broad guide, not a verdict" | b51 (the span); on the card, small, "a broad voice-type guide: a label, not a box" (LEAD-ANSWERS 39); the famous singer goes to the description (113) |')
row('85', '| 85 | The push gauge: the illustrative curve p = ((s − 8) / 16)², lowest a third of the way up, at F3; the note sounds at one fixed, quiet level | `climb`; s08\'s gauge, its trace and its small print (109) |')
row('86', '| 86 | Each of the six bands has a button that plays its middle note in the soft tone (E3, G3, C4, F4, A4, C5). Singer A and Singer B share A3 to C6, comfortable from E4 to E5 and from C4 to C5 | `band-notes`: the six middle notes, low to high (102, 110); s09\'s two bars; b27 |')
open(p, 'w').write(s)
print('FACTS part 1 written')
