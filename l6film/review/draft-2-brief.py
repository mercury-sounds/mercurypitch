# One-off for the fix round after script critic 01 (applied once; not for re-running): brings
# BRIEF.md into line with the director's calls. Kept as the record of what the round changed there.
import re
p = 'BRIEF.md'; s = open(p).read()

def between(start, end, new):
    global s
    a = s.index(start); b = s.index(end, a)
    s = s[:a] + new + s[b:]

def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)

m = re.search(r'^length: .*$', s, re.M)
s = s[:m.start()] + "length: about 9 minutes; 9:14.5 on the scratch clock (script draft 2, local Kokoro) and 9:38.8 by word rate at Lesson 2's voiced pace (Merc 60 lines and 833 words, Tavi 14 lines and 143 words); the series' target is 6 to 9 minutes (MASTER-PLAN D6), Lessons 4 and 5 run 9:11 and 9:09, and the owner allows up to 10" + s[m.end():]

between('> Draft 1, 20 November 2026', '# Brief', '''> Draft 2, 20 November 2026, after script critic 01 (`review/script-01/REPORT.md`, ONE MORE PASS)
> and the director's calls on it (`LEAD-ANSWERS.md`); draft 1 is kept in `review/draft-1/`, and
> DECISIONS 38 to 52 say what changed and why. The second critic is the last before the storyboard.
> When the brief is approved it moves to
> `docs/plans/find-your-pitch/lessons/06-intervals/BRIEF.md`, which then becomes the source of
> truth, as Lesson 2's did. Lesson 6 is a theory lesson, so the vocal coach's gates do not bind it,
> but the director has the coach confirm the sing-along's care, and its lines are listed for the
> coach (FACTS § 3), as the page's are. The page itself is built and is a draft until the owner
> and the coach sign it off.

''')

between('- What they should do at the end:', '## Teaching', '''- What they should do at the end: answer the recap in their head, then practise in the app, in
  two beats (FACTS 93). First, one action: "Practise it. Interval Trainer plays two notes, the
  second always higher, then you sing them back." "Free: mercurypitch.com/pitch-training.", the
  address large, with one short line on screen for the voice range. Then, for anyone who found
  the singing effortful or uncomfortable, or listened along: "Rest today. Interval Trainer will
  be here when your voice feels comfortable." and "For your ear, Ear Lab's Leap plays two notes,
  going up or down, and you name the interval. It needs no singing." Small on the card: the
  first-visit line a typed address needs (FACTS 96) and the card's care line. The address again
  on the end card. The lesson's page goes first in the YouTube description.
  Next-episode tease: Lesson 7's tease line, "Books often give a voice type two octaves.", then
  its hook, "Why is your comfortable middle worth more than your highest note?", over its
  two-octave column, built from this film's octave stacked twice.

''')

between('### Hook', '### Length target', '''### Hook

The cold open is the page's own (LESSON.md, Cold open), and it starts where Lesson 5's film
stops: the same picture (seven beads on semitone rows, a dashed copy six rows up with a "?") and
the same tune, sung from C at 0:00.6. Merc says he will move the whole tune up six semitones;
Tavi guesses, sincerely, "If every note changes, isn't it a different tune?"; Merc asks the
page's predict aloud, "What will still match the version from C: some of the notes, or the gaps
between them?", by 0:20, with a 2 s hold and the two choices as pills. Then the line lifts off
the chart and slides up six rows into the dashed copy, the film's signature move, and Merc sings
it from F♯. The reveal keeps its tension (the director's call 5): Merc says only "Not one note
matches."; Tavi asks the lesson's hook, the page's title with "So" before it, while nothing has
yet said what did match (0:30 to 0:36); then Merc gives the answer the film goes on to unpack,
"The gaps: every gap is the same." The promise names what the cold open has not shown: steps and
leaps, intervals named by tunes, and the sung line. The recall from Lesson 4 comes after the
promise (MASTER-PLAN § 12 item 13). YouTube titles for Test & Compare are the series' own
(`youtube/YOUTUBE.md`, Lesson 6's row): "Why is 'Twinkle, Twinkle' the same tune on any starting
note?" (recommended, 61 characters); "Intervals explained: a tune is a pattern of distances"
(53); search-style, "What is an interval in music? Steps, leaps and transposing" (58). The
description's first line is the hook, word for word, and its second the lesson page's address;
the thumbnail's words are "Same tune?" over the contour drawn twice, the same shape at two
heights, which is this film's frame 0.

''')

between('### Length target', '### Misconceptions', '''### Length target

About 9 minutes. Draft 2 runs 9:14.5 on the scratch clock (local Kokoro: Merc at 152 words a
minute, Tavi at 163), inside the director's 9:20, and 9:38.8 by word rate at Lesson 2's voiced
pace. Lesson 4's voiced film ran about 30 s past its word-rate estimate; if this one does, the
voiced cut passes 10:00 by about 9 s, so the cuts in DECISIONS 6 are likely to be needed once the
final voices are in (DECISIONS 50). Speech is 6:21; the film's sounds, pauses and stings are
1:59, because this lesson is heard: eleven tunes, eight bare intervals and two sung turns.
Draft 2 is 9.9 s longer than draft 1: the calls added three sounds, 5.5 s of care holds and
five short lines, and took out about 45 words.

''')

between('### Misconceptions', '### Signature object and its transformation', '''### Misconceptions (Tavi voices them sincerely; a demonstration breaks them)

1. "A tune is a list of notes, so changing the notes changes the tune" (the CURRICULUM card's;
   the cold open, o1: "If every note changes, isn't it a different tune?"). Broken by sound: every
   note moves up six semitones, not one is the same, and it is still the tune.
2. "So is it the ups and downs I remember?" (chapter 4, o9): the tune as its contour. Broken by
   the swapped version, which keeps five of the seven notes and every up and down, changes two
   sizes, and is not the tune. It is heard three times: after the tune, alone with its two
   traded gaps lit, and as the recap's last question. One study of familiar tunes backs it, as a
   card and one spoken clause (FACTS 34).

Chapter 3 carries no misconception since draft 2: Tavi asks a what-if that builds on the cold
open ("That was six up. Does it hold anywhere: up four, or down?"), and the viewer predicts what
is new there, which of the two strips under the notes changes, the numbers or the letters. In
chapter 4 Tavi puts the two demonstrations together and says the right idea as a question (o10,
"A tune isn't a list of notes?"); Merc answers "Right.", then names the mix-up she has left, why
it seems right, and the better idea. He calls it "a common mix-up", never "what most people
think": the lesson has no data for that.

''')

between('### Checkpoint (sung)', '### Practice link', '''### Checkpoint (sung)

One line, the first line of "Twinkle, Twinkle", from two starting notes three semitones apart
(the CURRICULUM's "a short phrase starting on two different notes"; the director's answer 2). It
is half the page's exercise, which is the first two lines; the line is 4.8 s and needs no breath
mark (FACTS 91). Before it: the task, the comfort line ("Sore, hoarse or unwell today? Just
listen along."), the voice line with the page's three ways to sing it ("on the words, on
do-re-mi, or on "ooh""), "Sing at about speaking volume.", the stop line, and the order ("We sing
it first. Then one note to start you, and the line is yours."). Merc and Tavi sing the line
together an octave apart, from D3 and D4; do sounds once in both octaves; then the viewer has
4.8 s of room tone while the guide's line sweeps the path. Then "How did that feel?", with the
page's lines for Effortful and Uncomfortable, ending "and just listen to the next one"; the
doctor lines stand at full size for 4 s with no voice; then, for Easy and Workable, the page's
"Now the other version, from a new note.", from F3 and F4, with "Resting? Just listen" beside
the guide throughout. No line says "higher": "+3 semitones" is the readout's. After the second
version "How did that feel?" is asked again, and then "One tune, two starting notes: that's
transposing." Nothing listens: no microphone, no line for the viewer, no reading. The comfort
check's six conditions and the doctor lines are on screen, not voiced, as in Lesson 4's film;
the coach confirms (the director's answer 3). The whole care block sits above the caption band
(nothing below y 864).

''')

between('### Practice link', "### The hosts' roles", '''### Practice link

Interval Trainer, the page's practice card (LESSON.md, Wrap, Practise it): reached at
mercurypitch.com/pitch-training, then tapped; free (FACTS 39, 40, 44). The card comes in two
beats (the director's call 7). The first holds one action: Interval Trainer's name, one voiced
sentence, the address large, and one short line for the voice range, which the drill needs set
(42). The second holds the rest card and, for the ear and for anyone resting their voice, Ear
Lab's Leap at mercurypitch.com/ear-lab, under Shape (45, 46, 46a). A typed address meets the
app's intro on a first visit, so the card and the end card say how to close it, small, as Lesson
4's film does (96); the path is walked on dev before the card is built. The YouTube description
carries the lesson's page first, both links with `?lesson=06`, which steps the intro aside, and
the two sentences of the page's card the film leaves out (four of its six intervals; the octave
it wants).

''')

between("### The hosts' roles", '### What must read with the sound off', '''### The hosts' roles

Merc (blue) teaches: he states each predict and both quiz questions, sings every tune and
interval, moves the line and names what happened in the lesson's plain words. Tavi (orange, she)
asks: every one of her 14 lines is a question, a sincere guess or a re-explanation in her own
words (the audit is DECISIONS 10, as draft 2 leaves it). She voices both misconceptions, asks
each chapter's question (the page's headings are hers), commits a guess after two of the holds
("Narrower?", "A leap?") and is told "Right." when she reaches the lesson's idea herself. She
sings the octave's upper A and every line of the turn with Merc, an octave above him. They leave
or sit small at the edge during the dense diagrams (chapter 2's numbers, chapter 5's board) and
stand still, with no sound arcs, while the viewer sings. Captions name them "MERC:" and "TAVI:",
never by colour (MASTER-PLAN § 12 item 1).

''')

between('### What must read with the sound off', '## Brand', '''### What must read with the sound off (captions on)

- The cold open: the seven beads and their dashed copy with its "?"; the beads lighting; "+6
  semitones"; Tavi's "a different tune?"; the pills "Some of the notes" and "The gaps between the
  notes"; the line lifting off its rows and sliding into the copy, a ghost left on C; "no note
  the same"; the hook in type, in the "?"'s place; only then the six gaps pairing up, "every gap
  the same", the second pill checked.
- The promise as three short labels: "step or leap", "intervals by tunes you know", "one phrase ·
  two starting notes".
- The recall: "FROM LESSON 4"; the staircase on D, "mi = F♯", "the names move with home"; then
  "Four words you'll meet", each landing as it is said: interval, step, leap, transpose. They
  leave with the scene, and each comes back in its chapter beside the thing it names.
- Chapter 1: "one row = one semitone"; the six marks, "same · up · same · up · same · down", each a
  word with a glyph; the traced shape, "contour: which way"; "how far?".
- Chapter 2: both lines stacked with their syllables; "How many big jumps?"; the thirteen gap
  numbers, signed; "C up to G: 7 semitones"; "a tone", "a semitone"; the letters under two moves,
  A to G "next letter: a step" and C (D E F) G "skips three: a leap"; "step", "leap" or "same"
  under every number; "1 leap · 6 steps · 6 repeats".
- Chapter 3: "+6" from the cold open; the pills "The numbers" and "The letters"; the line lifted,
  the rows dim, a ghost on C; the letters under the beads changing at each landing while the six
  numbers light gold, unchanged; "transpose: every note moved by the same interval"; the names
  switch, "do do so so la la so" staying under three starts.
- Chapter 4: the dashed copy with its "?", "5 of 7 notes the same", "every up and down the
  same", the two traded numbers; the pills "Yes: most notes are the same" and "No: it changes",
  and under the first, "a fair guess: most notes did match"; "2 intervals changed"; the swapped
  line again with its two traded gaps lighting; the study card; the mix-up card's rows and its
  better idea; a tick on Tavi's "not a list of notes".
- Chapter 5: "5 letters: a fifth", "7 semitones: perfect", "P5 · 7"; "wider or narrower than a
  fifth?" and Tavi's "narrower?"; the two brackets side by side, "the fifth: a tone wider"; the
  anchor board's three rows, each with its tune and its two-bead figure.
- Sing it: the care block (the comfort line in bold, the six reasons in short, the doctor lines
  in small type, then the stop line), "Nothing listens"; "do = D3 · Merc" and "do = D4 · Tavi, an
  octave up"; "Listen", "Get ready", "Sing with the line"; "How did that feel?" and its four
  answers, each with what it leads to, "just listen to the next one" for the two who rest; the
  doctor lines at full size, alone, for 4 s; "do = F3 · do = F4", "+3 semitones", the path
  sliding up; "Resting? Just listen" beside the guide through the second version; "How did that
  feel?" again; "one tune · two starting notes".
- The recap's three cards, each answered by the tune line, the third a line of plain beads that
  turns dashed on the answer; after a clean break, the practise card in two beats: Interval
  Trainer with its address large, then the rest card and Leap.
- The tease: this film's octave stood up and stacked twice into a two-octave column, its middle
  half lit; the tease line and Lesson 7's hook; the end card's address.
- Nothing essential below y 896, the bottom 17 % of the frame, which stays clear for captions
  (MASTER-PLAN D11); the care block keeps above y 864, as Lessons 4 and 5's did.

''')

sub('''- Any invitation to sing louder, higher or longer; "as high as you can"; a third version, or a
  repeat of either.''',
'''- Any invitation to sing louder, higher or longer, in a line or on screen beside the guide ("+3
  semitones" is the readout's only, and no line says "higher"); "as high as you can"; a third
  version, or a repeat of either.
- "Sing with the line" shown to everyone on the second version with nothing for a viewer who is
  resting: "Resting? Just listen" stands beside it.''')
sub('''- Lesson 7's answer in the tease: how much of the column a song takes, "9 semitones", "less
  than half", or the tune drawn on the column.''',
'''- Lesson 7's answer in the tease: how much of the column a song takes, "9 semitones", "less
  than half", or the tune drawn on the column; note names on the column, which would make it one
  voice type's.''')
sub('''- Production state: script draft 1, with scratch voices and a scratch clock (`cues.json`,''',
    '''- Production state: script draft 2, with scratch voices and a scratch clock (`cues.json`,''')
sub('''Next: the director reads the script,
  then a fresh script critic, then the storyboard.''',
    '''Next: the second script critic, the last before the storyboard.''')
sub('''- For the storyboard: chapter 2 puts thirteen numbers and their words on screen, so build them
  in the order the voice names them (the leap, the two steps, then the rest), never together;
  chapter 5's board grows a row at a time; keep the dashed copy's "?" in frame 0 until the hook
  replaces it.''',
'''- For the storyboard: chapter 2 puts thirteen numbers and their words on screen, so build them
  in the order the voice names them (the leap, the two steps, then the rest), never together;
  chapter 5's board grows a row at a time; keep the dashed copy's "?" in frame 0 until the hook
  replaces it; the four words need a place that is not the frame's top edge (the director's call
  11); and in the recap the swapped line is drawn plain until its answer.''')
open(p, 'w').write(s)
print('BRIEF.md brought into line with the calls')
