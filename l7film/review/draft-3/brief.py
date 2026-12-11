"""One-off: BRIEF.md for the last script pass (LEAD-ANSWERS 26 to 39)."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p = os.path.join(ROOT, 'BRIEF.md')
s = open(p).read()

def between(a, b, new):
    global s
    assert s.count(a) == 1 and s.count(b) == 1, (a[:50], s.count(a), b[:50], s.count(b))
    i, j = s.index(a), s.index(b)
    assert i < j
    s = s[:i] + new + s[j:]

def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:70], s.count(old))
    s = s.replace(old, new)

rep('easiest; warm up with gentle sirens; and treat', 'easiest; warm up with a gentle siren; and treat')
rep('length: at most 9:04 on the scratch clock (LEAD-ANSWERS 25); the locked script runs 9:03.6 (local Kokoro), about 9:31 with the final voices at the ratio the director counts on;',
    'length: at most 9:10 on the scratch clock (LEAD-ANSWERS 35); the script runs 9:09.4 (local Kokoro), about 9:37 with the final voices at the ratio the director counts on;')
between('> Draft 2, 3 December 2026,', '> `docs/plans/find-your-pitch/lessons/07-slides-sirens-range/BRIEF.md`',
'''> The last script pass, 3 December 2026, after the director's calls (`LEAD-ANSWERS.md` 1 to 39)
> on script critics 01 and 02 (`review/script-01/REPORT.md`, `review/script-02/REPORT.md`, each
> ONE MORE PASS). There is no third round: the director checks this pass, and the script locks
> for the storyboard. Draft 1 is kept in `review/draft-1/`, the script as the second critic read
> it in `review/draft-2/as-read-by-critic-02/`, and DECISIONS 38 to 69 say what changed and why.
> When the brief is approved it moves to
''')
rep('''first-visit line: the test is its own page and opens with no intro (FACTS 116; the director
  walks it on dev at the storyboard). The address again on the end card.''',
'''first-visit line: the test is its own page and opens with no intro (FACTS 116; the director
  walked it on dev on 3 December). The card also carries, small, the comfort line and "a broad
  voice-type guide: a label, not a box". The address again on the end card.''')
rep('''2. Start to find your comfortable middle: know that a song like this one uses a slice of a''',
    '''2. Start to find your comfortable middle: know that a song like "Twinkle" uses a slice of a''')
between('The cold open is the page\'s own, in the page\'s order (LESSON.md, Cold open), and it starts where', '### Length target',
'''The cold open is the page's own, in the page's order (LESSON.md, Cold open), and it starts where
Lesson 6's film stops: the same picture (a column two octaves tall, its middle half lit and its
ends dimmed, "2 octaves" beside it, no tune and no note names). Tavi speaks first, at 0:00.6:
"If I could reach more notes, would I be a better singer?" Merc answers "Let's see how many
notes "Twinkle" asks for." and asks the page's predict aloud, with both units and the page's
"such as tenor or alto": will "Twinkle" use most of two octaves, or less than half? (by 0:18.5,
with a 2 s hold and the two choices as pills). Tavi commits: "Most of it?" Then the tune's first
line, once, each note lighting on its line of the column as it sounds, and the reveal: "Less
than half: the whole tune stays inside nine semitones of twenty-four." A gold bracket closes
round the tune, the slice; on "you choose where the slice sits" it slides up into the dimmed
top and settles back in the lit middle; Merc says "Put it where singing feels easiest: your
comfortable middle.", so the term is defined at its first use, with a chip of its own clear of
the band; and Tavi asks, in her own words, "Why is that worth more than my highest note?"
(0:42.5 to 0:45.2). The hook itself lands in type, word for word, and stays on the title. The
promise keeps the series' place after the title (0:50.1) and names what the cold open has not
shown: a warm-up (one gentle siren), starting to find your comfortable middle, and what a voice
type can and can't say. Chapter 1's card comes next, and the recall from Lesson 3 opens the
chapter. YouTube titles for Test & Compare are the series' own (`youtube/YOUTUBE.md`, Lesson
7's row): "Why is your comfortable middle worth more than your highest note?" (recommended, 65
characters); "How to find your vocal range, gently" (36); "Sirens, slides and your range: a
gentle warm-up" (47). The description's first line is the hook, word for word, and its second
the lesson page's address; the thumbnail's words are "Find your middle" over the siren's line
on the chart, the middle band lit and the ends dim.

''')
between('At most 9:04 on the scratch clock for the locked script (LEAD-ANSWERS 25; draft 2\'s ceiling was', '### Misconceptions (Tavi voices them sincerely; a demonstration breaks them)',
'''At most 9:10 on the scratch clock (LEAD-ANSWERS 35; the ceiling was 9:00 for draft 2 and 9:04
when b21 came back); MASTER-PLAN D6 sets episodes at 6 to 9 minutes, with a cap of 20, and the
owner allowed 10. The script runs 9:09.4 (549.435 s; local Kokoro: Merc at 142 words a minute,
Tavi at 176), about 9:37 with the final voices at the director's ratio. Speech is 7:02.3 (79
lines, 1,032 words: Merc 58 lines and 862 words, Tavi 21 lines and 170 words); the film's
sounds, pauses and stings are 1:25.4; the authored gaps 0:41.6.

The last pass's calls added more than the critic counted: 23 s on the clock, against the 12 s
its report estimated (b11's reason, b21's, the six middle notes, the noticing hold and the
longer cold open are the largest). The three cuts the director took returned 8 s (the promise,
the chapter leads, b31 as one sentence). So the ceiling is held by pace, with no line lost to
it: the gaps between lines closed by 0.05 to 0.1 s each (5.5 s over 73 gaps), three holds that
no call sets were shortened (1.7 s), and where a call left the writer a choice the shorter
form was taken. DECISIONS 68 lists each, and what comes back if the ceiling moves.

''')
rep('''bottom, and more towards the top). Merc then defines the comfortable middle aloud, as
   where singing feels easiest (b21). He names the mix-up only after Tavi has left it, word''',
'''bottom, and more towards the top). Merc then answers the hook in a sentence, with the
   page's own reason (b21): "That's why your comfortable middle is worth more: a note there
   may need the least push." The term was defined at its first use, in the cold open (b4), so
   nobody takes the lit band for it. He names the mix-up only after Tavi has left it, word''')
rep('''"middle" always, never "comfortable middle" (LEAD-ANSWERS 13). In the cold open''',
    '''"middle" always, never "comfortable middle" (LEAD-ANSWERS 13, 38). In the cold open''')
rep('''is drawn twice more over its own trace, on a lip trill and on "ng", each in its own texture. In''',
    '''is drawn twice more along its own path, on a lip trill and on "ng", each in its own stroke. In''')
rep('''and a note climbs it. In chapter 5 it widens, and six voice types overlap on it, then two
singers share one bar of it.''', '''and a note climbs it. In chapter 5 it widens, six voice types overlap on it and are heard, a
note each, and then two singers share one bar of it.''')
rep('''round inside the lit band. Then the same hill is drawn again, exactly over its own trace, in
   dashes for the lip trill and in a soft double stroke for "ng". This is the CURRICULUM's
   signature.
3. **The bowl.** A note climbs the column a semitone at a time while the gauge beside it
   empties, waits, then fills, and leaves a shallow bowl beside the column.''',
'''round inside the lit band. Then the same hill is drawn again, along the same path, in dashes
   for the lip trill and as a pair of thin lines for "ng", with a key of three rows to name
   them. This is the CURRICULUM's signature, drawn as it shows it (LEAD-ANSWERS 38).
3. **The climb.** A note climbs the column a semitone at a time while the gauge above the chart
   shrinks, waits, then grows; the trace it leaves comes nearest the column a third of the way
   up and swings away towards the top.''')
between('One gentle siren, up and back down, on the "ng" sound, once (the CURRICULUM\'s checkpoint), named', '### Practice link',
'''One gentle siren, up and back down, on the "ng" sound, once (the CURRICULUM's checkpoint), named
a warm-up: "Next, a warm-up", so the turn itself is announced once, as "Now you". Before it: the
comfort line ("Sore, hoarse or unwell today? Just listen along."); the comfort check's six
conditions, voiced as the page's one sentence, "if" on every clause; a line for anyone
listening along; the page's Your turn ("hum the "ng" sound, as in "sing". Start on an easy low
note, glide up only as far as is easy, and come back down, at about speaking volume."). Then
Tavi asks the learner's two questions, and Merc's instructions are the answers: "Do I have to
hit your notes?" ("No. Copy the way my voice slides, not the exact notes.") and "What if my
voice flips on the way up?" ("Let it: that's a change of register ... which every voice has.").
The stop line. The model goes in turn, never together: Merc sings the siren on "ng" (6.0 s),
then Tavi asks to try and sings it an octave up (6.0 s), each on a path of its own, labelled
"Merc: lower" and "Tavi: an octave up". "Now you. Notice where it feels easiest. Breathe in.",
1.1 s, "And glide.", and the viewer has 8.0 s of room tone: a head sweeps a dashed hill in the
siren's own 6.0 s and fades at its end, and the hill stands alone for 2.0 s, with no counter.
Then "How did that feel?" and its four answers, taken in an order that lets most viewers leave
on their own line (the coach confirms it). First "Uncomfortable", with the doctor lines voiced
once, their type up through the line and 1 s after. Then "Effortful": Tavi asks it ("What if it
felt effortful?"), and Merc gives the page's line. Last "Easy or workable", with the page's
line and, for that answer only, the noticing line in two parts: "Where did the glide feel
easiest?", a 1.5 s hold, "That's near your comfortable middle." One siren only: no "Again".
Nothing listens: no microphone, no line for the viewer, no reading, no lit band, no range. The
care card holds the comfort line and the stop line, above the caption band (nothing below y
864); the six conditions are voiced and captioned, not set as a block.

''')
rep('''comfortable"; and the address, large. On screen, in under half the page's card's words: the
three tasks, the address, "it scores the five notes and the hold" and "the span: today's
measurement, not a score".''',
'''comfortable"; and the address, large. On screen, in under half the page's card's words (46 of
131): the three tasks, the address, and four short lines: "it scores the five notes and the
hold"; "the span: today's measurement, not a score"; "a broad voice-type guide: a label, not a
box" (the test's own page leads with that guide: LEAD-ANSWERS 39); and the comfort line, since
the card sends the viewer to two glides (LEAD-ANSWERS 31).''')
rep('''every one of her 19 lines is a question, a sincere guess or a re-explanation put as a question
(the audit is DECISIONS 9); two open on "So". She voices the misconception, asks each chapter's
question (the page's headings are hers), commits to the tempting answer after two predicts''',
'''every one of her 21 lines is a question, a sincere guess or a re-explanation put as a question
(the audit is DECISIONS 9); two open on "So". She voices the misconception, asks each chapter's
question (the page's headings are hers) and chapter 2's second one ("Then why those two?"),
commits to the tempting answer after two predicts''')
rep('''"Right." when she reaches the lesson's idea herself. In the turn she asks what a learner would
ask, then tries the siren herself, an octave above Merc.''',
'''"Right." when she reaches the lesson's idea herself. In the turn she asks what a learner would
ask, then tries the siren herself, an octave above Merc, and after it she asks for one of the
feeling branches ("What if it felt effortful?"). Her longest silence is 54.6 s, across the care
lines before the turn (it was 93.9 s).''')
between('Labels, not a transcript (playbook rule 9; LEAD-ANSWERS 23): the type names what the picture', '## Brand',
'''Labels, not a transcript (playbook rule 9; LEAD-ANSWERS 23, 34): the type names what the picture
is, and never repeats a spoken sentence. Outside the cards (the chapter cards, the care card,
the mix-up card, the recap, rest and practise cards, the end card) at most about 20 words stand
at once; `SCRIPT-DRAFT.md`'s picture notes say what leaves as each new thing lands.

- The cold open: the column with "2 octaves · 24 semitones", its lit band "middle" and its
  dimmed ends; Tavi's "more notes = a better singer?"; the tune's name; the pills "Most of it"
  and "Less than half", Tavi's tag on the first; the tune drawing on the column as it plays, a
  bead on a line for each note; the gold bracket, "the whole tune: 9 of 24 semitones", the
  second pill checked and "a fair guess" under hers; the slice sliding up into the dimmed top
  and back; the chip "comfortable middle: where singing feels easiest", clear of the column;
  the hook in type, clear of the band.
- The promise as three short labels, the first "warm up: one gentle siren".
- The recall: chapter card 01, "FROM LESSON 3", the folds stretching, "longer and tighter:
  faster".
- Chapter 1: "siren: one smooth glide, up and back down"; the line sweeping the chart, turning
  round inside the lit band; "no steps"; "turns round here"; "never the whole range" as the
  ends pulse; "gentle · about speaking volume · only as high as is easy", with the care card
  beside them: the comfort line and Lesson 3's care line.
- Chapter 2: a key of three rows, "oo", "lip trill", "ng", each with its stroke; the lips and
  "brrr"; the pills "The line changes" and "The same line"; the lip trill's line in dashes and
  the "ng" line as a pair of thin lines, along the first's path, none hiding another; the
  tongue at the soft palate, "as in "sing""; "one line · three sounds"; "partly closed"; the
  card "do they help singers?" with "studies that test singers: still few", its mark a
  question mark.
- Chapter 3: the bracket "range: lowest note to highest"; "2 octaves: a guide, not a rule"; the
  label "one study · repeated recordings"; the bracket's ends drifting, "varied by several
  semitones", "illustration".
- Chapter 4: Tavi's dashed "a good singer has the widest range?"; the gauge above the chart,
  "push", "less" and "more", with its small print; the label "one small study · quietest
  notes"; the pills "At the very bottom" and "Higher up", Tavi's tag on the first; the note
  climbing, the gauge shrinking, waiting and growing, the trace beside the column; "a fair
  guess: higher notes do need more push"; "least"; the chip "comfortable middle = tessitura:
  where singing feels easiest", hanging from the gauge's "less" end; the gold slice back on the
  column; then the mix-up card with its two key phrases and the slice in miniature, named.
- Chapter 5: the six bands landing with their names as Merc says them, and no note names; a
  bead at the middle of each band as its note sounds; one range bar with two name tags; the
  pills "Yes, the same type" and "Not always"; the bar splitting into two, each with an
  outlined bracket, "could be a soprano" and "could be a mezzo-soprano"; "1 range · 2
  comfortable middles · 2 labels"; the shaded overlaps, "the spans overlap", then "a label, not
  a box".
- Sing it: "warm-up: one gentle siren"; the care card's two lines; six small marks lighting
  with the six conditions; "Nothing listens"; the labels along the hill; Tavi's two questions
  and their answers; "Merc: lower", then "Tavi: an octave up", each on its own path; "notice
  where it feels easiest"; the dashed hill and its sweeping head, "Your siren", with no
  counter; "How did that feel?" and its four answers, lit in the order they are taken; the
  doctor lines at full size while they are said; Tavi's "effortful?"; and last "where did the
  glide feel easiest?", held, then "near your comfortable middle".
- The recap's three cards, each answered by the object that taught it; after a clean break,
  the rest card, then the practise card, with the comfort line and the voice-type guide line.
- The tease: the four-beat grid, claps on 1 and 3, the dashed row on 2 and 4 with its "?"; the
  tease line and Lesson 8's hook; the end card's address.
- Nothing essential below y 896, the bottom 17 % of the frame, which stays clear for captions
  (MASTER-PLAN D11); the care card keeps above y 864, as Lessons 4, 5 and 6's did.

''')
rep('''- Every sung sound: the synthesised "ooh" and the two timbres made from it, "ng" and the lip
  trill (FACTS 101), at the exact pitches and on the exact paths of FACTS 102.''',
'''- Every sung sound: the synthesised "ooh" and the two timbres made from it, "ng" and the lip
  trill (FACTS 101), at the exact pitches and on the exact paths of FACTS 102. The six voice
  types' middle notes are the page's soft tone, and no host sings them.''')
rep('''`q-trill`, `predict2`, `predict3`, `q1`, `q2`, `q3`, `break`, `card`). It is silent under every
  line and every sound, and in `breathe`, `turn`, `feel` and `rest`, which keep only the room
  tone.''', '''`q-trill`, `predict2`, `predict3`, `q1`, `q2`, `q3`, `break`, `card`). It is silent under every
  line and every sound, and in `breathe`, `turn`, `feel`, `rest` and `notice`, which keep only
  the room tone.''')
rep('''over the tune, a siren, the climbing note or the viewer's turn; a slide is silent.''',
    '''over the tune, a siren, the climbing note, the six middle notes or the viewer's turn; a slide
  is silent.''')
rep('''- What songs in general ask for: the film says "this song", "a song like this one", "a song
  like "Twinkle"".''', '''- What songs in general ask for: the film says "this song" and "a song like "Twinkle"".
- A counter or a timer in the viewer's turn, or anything that moves on after the hill's end.
- A note name on a voice-type band or on a singer's bar; a singer's span as a lit fill (only
  the drawing's middle is lit).
- "A fair guess" where Tavi has not guessed.
- More than about 20 words standing outside a card; a study's design set as a sentence.
- A name for the shape the gauge's trace makes: the film says what the study found, and stops.''')
rep('''- Production state: script draft 2 with b21 restored (call 25), locked for the second script
  critic, with scratch voices and a scratch clock (`cues.json`,
  `PACING.md`, `SCRIPT.md`, `SCRIPT-DRAFT.md`).''',
'''- Production state: the script after its last pass (calls 26 to 39), for the director's check
  and the lock, with scratch voices and a scratch clock (`cues.json`,
  `PACING.md`, `SCRIPT.md`, `SCRIPT-DRAFT.md`).''')
between('- For the storyboard: nothing may sit on the column before `predict` ends;', 'the recall stay up for Merc\'s "It stretches them".',
'''- For the storyboard (LEAD-ANSWERS 36 and the calls before it): nothing may sit on the column
  before `predict` ends; the column's semitones are lines, and a bead sits on a line, never in a
  cell, so the bracket spans 9 steps of 24; the three sirens share one path, each in its own
  stroke, with a key of three rows and no stroke hiding another; the band is "middle", and the
  term's chip stands apart from it, by Merc in the cold open and at the gauge's "less" end in
  chapter 4; the gauge sits above the chart and keeps its small print for as long as it is up;
  the trace's height is the note and its distance from the column the push, and its nearest
  point is the least push; no voice-type band and no singer's bar carries a note name, and the
  singers' spans are outlined brackets; chapter 2's two drawings and chapter 5's six bands are
  dense, so build them a piece at a time and send the hosts to the edge; the guide in the turn
  carries no column, no band and no note names, and Merc's and Tavi's paths are never lit
  together; the viewer's head fades at the hill's end and nothing counts; the doctor lines stay
  1 s after they are said; outside the cards about 20 words stand at the most; and the folds
  from ''')
open(p, 'w').write(s)
print('BRIEF written')
