"""One-off: FACTS.md for the last script pass, part 2: the film's own facts, 100 to 116, and 2a."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p = os.path.join(ROOT, 'FACTS.md')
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

# ---- 100
rep('''sound" (b5, b14, b29, o5) or "the "ng" sound, as in "sing"" (b34)''', '''sound" (b14, b29, o5) or "the "ng" sound, as in "sing"" (b34)''')
# ---- 101
rep('''101. **One voice, three timbres.** Every sound is the synthesised "ooh" of the app's demo voice, as''',
    '''101. **One voice, three timbres, and one tone that is no voice.** Every sung sound is the synthesised "ooh" of the app's demo voice, as''')
rep('''     The push note (`climb`) is the "ooh" at half the level, the page's 0.1 against 0.2. Two''',
    '''     The push note (`climb`) is the "ooh" at half the level, the page's 0.1 against 0.2. The
     six bands' middle notes (`band-notes`, LEAD-ANSWERS 33) are not sung: they are the page's
     soft tone, as its band buttons play them: partials 1, .3, .11, .05, .024, .012 through a
     3,400 Hz lowpass at Q 0.5, with no vibrato, at 0.13 against the "ooh"'s 0.2. Two''')
rep('''     `LIP_TRILL` (`kit/timbre.ts:19-26`, `:29-32`, `:53-81`); `PUSH_GAIN`
     (`lesson-07/range-toy.ts:52`);''', '''     `LIP_TRILL` (`kit/timbre.ts:19-26`, `:29-32`, `:53-81`); `PUSH_GAIN`
     (`lesson-07/range-toy.ts:52`); the soft tone (`kit/sound.ts:186`, `NOTE_GAIN` `:54`, its
     lowpass `:248`) and `playBand` (`lesson-07/range-toy.ts:567-571`);''')
# ---- 102
between('102. **The film\'s sounds, at their exact pitches', '103. **The bed and the silences',
'''102. **The film's sounds, at their exact pitches, contours and lengths.** None belongs to a
     recording; each is drawn on screen from the same numbers it is synthesised from. The tune
     runs at 0.5 s a crotchet and 1.0 s a minim, the page's pace. A siren's path is linear in
     semitones between its points.

     | Sound (cues) | Who sings | Timbre | Notes or path | Length | Lesson's fact |
     | ------------ | --------- | ------ | ------------- | ------ | ------------- |
     | `twinkle` (`twinkle-col`) | Merc | "ooh", each note its own voice | the first line from E3: E3 E3 B3 B3 C♯4 C♯4, then B3 a minim | 4.0 s | 27, 83 |
     | `siren-oo` (`siren`) | Merc | "ooh" | E3 at 0 s, up to C♯4 at 2.8 s, C♯4 held to 3.2 s, back down to E3 at 6.0 s | 6.0 s | 56, 82 |
     | `siren-trill` | Merc | lip trill | the same path | 6.0 s | 82 |
     | `siren-ng` (`siren-ng`, `model-merc`) | Merc | "ng" | the same path | 6.0 s | 54, 56, 82 |
     | `siren-ng-tavi` (`model-tavi`) | Tavi | "ng" | the same path an octave up: E4 at 0 s, C♯5 at 2.8 s, held to 3.2 s, E4 at 6.0 s | 6.0 s | 54, 56, 82 |
     | `climb` | no host | "ooh" at half level | every note of the column, A2 up to A4, for 0.25 s, each move a 0.02 s slide up a semitone; F3, the curve's lowest point, for 0.5 s more (2.0 to 2.75 s); A4 from 6.5 s, held 0.5 s | 7.0 s | 85 |
     | `band-notes` | no host | the soft tone, at 0.65 of the "ooh" | the six bands' middle notes, low to high, 0.5 s each: E3 at 0 s (Bass), G3 at 0.5 s (Baritone), C4 at 1.0 s (Tenor), F4 at 1.5 s (Alto), A4 at 2.0 s (Mezzo-soprano), C5 at 2.5 s (Soprano) | 3.0 s | 41, 86 |
     | `turn` (a pause) | none | room tone only | the viewer's siren: the guide's head sweeps the dashed hill in 6.0 s and fades at its end; the hill stands alone for 2.0 s; no counter | 8.0 s | 58, 62 |

     The notes' frequencies:

     | Note | MIDI | Hz | Note | MIDI | Hz | Note | MIDI | Hz |
     | ---- | ---- | ------ | ---- | ---- | ------ | ---- | ---- | ------ |
     | A2 | 45 | 110.00 | B3 | 59 | 246.94 | F4 | 65 | 349.23 |
     | D♯3 | 51 | 155.56 | C4 | 60 | 261.63 | A4 | 69 | 440.00 |
     | E3 | 52 | 164.81 | C♯4 | 61 | 277.18 | C5 | 72 | 523.25 |
     | F3 | 53 | 174.61 | D♯4 | 63 | 311.13 | C♯5 | 73 | 554.37 |
     | G3 | 55 | 196.00 | E4 | 64 | 329.63 |  |  |  |

     A2 and A4 are the column's ends, D♯3 and D♯4 the lit band's, F3 the push curve's lowest
     point; E3, G3, C4, F4, A4 and C5 are the six bands' middle notes (a band's lowest and
     highest notes, halved: `bandMiddle`). A siren's rate is 9 semitones in 2.8 s, 3.21
     semitones a second. The column is 24 semitones, so the climb makes 24 moves through 25
     notes: the picture and the voice say "twenty-four semitones", never "rows" (LEAD-ANSWERS
     23). Differences from the page, each on purpose:
     - The page plays the tune's first two lines, 8.0 s, once with its notes hidden and once on
       the column; the film plays the first line, 4.0 s, once, after the predict, drawing as it
       plays (LEAD-ANSWERS 17). The first line alone runs from do up to la, so it spans the
       tune's 9 semitones (27; `facts-check.py`), and b3 says that the whole tune stays inside
       them (LEAD-ANSWERS 29).
     - The page's Step 1 siren plays on "ng" (`range-toy.ts:320`); the film's first siren is on
       "oo", the series' own timbre, so each new sound arrives with its name (LEAD-ANSWERS 3).
     - The page's push note repeats every 0.15 s (`hold-repeat.ts:19`). The film's moves every
       0.25 s and stays 0.5 s more on the curve's lowest point, so the dip can be seen
       (LEAD-ANSWERS 17). At 0.15 s the dip lasted 1.35 s of a 4.35 s climb.
     - The page sings the model in one voice, the one chosen. The film sings it twice, in turn:
       Merc's, then Tavi's an octave up (LEAD-ANSWERS 16). Draft 1's duo is gone.
     - The page plays a band's middle note for 1 s when its button is pressed
       (`range-toy.ts:54`, `:567-571`). The film plays the six in a row, low to high, 0.5 s
       each, straight after their names (LEAD-ANSWERS 33): chapter 5 had no sound at all, in a
       lesson that is heard. No host sings them: C5 is above Merc's presets and E3 below
       Tavi's (115).

     Every onset and length is in `tools/facts-check.py` (`SOUNDS`; `--md` prints them) | the
     page's code: the tune (`lesson-07/range-data.ts:154-164`), the siren (`:63-72`, `:96-103`),
     the column (`:51-58`), the bands and their middle notes (`:286-297`), the push note
     (`range-toy.ts:482-494`), the way a path is sung (`kit/sound.ts:409-423`;
     `kit/run.ts:132-151`) | code, read; `facts-check.py` compares its data with those files
     and its lengths with `script.json`. The mixer's pitches are to be measured in the sound
     round
''')
# ---- 103
rep('''     line and every sound, and in four pauses that keep only the room tone.
     - `breathe` and `turn`: the viewer breathes and sings alone, as the page's take is silent.
     - `feel` and `rest`: care holds, as in Lesson 6's film.''',
    '''     line and every sound, and in five pauses that keep only the room tone.
     - `breathe` and `turn`: the viewer breathes and sings alone, as the page's take is silent.
     - `feel`, `rest` and `notice`: care holds, as in Lesson 6's film. `notice` is the 1.5 s
       after "Where did the glide feel easiest?" (LEAD-ANSWERS 27).''')
# ---- 104 to 107
between('104. **The cold open and the promise**', '108. **Chapter 3, the range**',
'''104. **The cold open and the promise** (LEAD-ANSWERS 17, 20, 24, 26, 29, 35, 37). Frame 0 is
     Lesson 6's tease figure (L6 film FACTS 94) as its last shot holds it: the two-octave column
     with its middle half lit, its ends dimmed and "2 octaves" beside it, with no tune and no
     note names. Tavi speaks first: o1, LESSON.md's Tavi line word for word, is the film's first
     sound, at 0.6 s (the lesson's misconception as her question; the belief has no data behind
     it as a measured belief, so it is voiced only as a question). b1 is LESSON.md's Merc line
     with the tune named, "Let's see how many notes "Twinkle" asks for." (the page: "how many a
     song asks for"; no line of the film says what "a song" asks for, § 5). b2 is the page's
     predict as Merc would say it, with both units and the page's "such as tenor or alto", so
     that "voice type" has an example at its first use: "Books often give a voice type, such as
     tenor or alto, two octaves, twenty-four semitones. Will "Twinkle" use most of it, or less
     than half?", over a 2.0 s hold (`predict`; CURIOSITY-MOMENTS § 3.2's 2 s). o1a: after the
     hold Tavi commits to the tempting answer, "Most of it?", so the kind line has someone to
     answer. `twinkle-col` is then the tune's one playing, its first line, each note lighting on
     the column as it sounds. The page's reveal is "Less than half. The whole tune spans 9
     semitones, from do up to la, and the column spans 24. A song asks for a slice of your
     voice, and you choose where the slice sits. This lesson is about where." The film's is b3,
     "Less than half: the whole tune stays inside nine semitones of twenty-four." (one line was
     sung, so the line says that all of the tune fits: 27), and b4, the page's next sentence
     with "This song" for "A song" (the lesson's facts hold one tune, 109), then "Put it where
     singing feels easiest: your comfortable middle.": the mix-up card's better idea, with the
     term defined at its first use (32), so that nobody takes the lit band for it. o2 is the
     hook as Tavi would ask it, "Why is that worth more than my highest note?"; the hook itself
     (1) is in type, word for word, here and on the title. b5 is the page's promise with two
     changes: "a gentle siren" for "gentle sirens, lip trills and "ng"" (the viewer warms up
     with one siren and is never asked for a lip trill: LEAD-ANSWERS 35), and "start to find
     your comfortable middle" (LEAD-ANSWERS 14: nothing in a film listens, so it can only
     start). It keeps the series' place, after the title | LESSON.md, Header and Cold open;
     `learn/07.html:366`, `:396-400`, `:458`, `:499`; `lesson-07/cold-open.ts`;
     CURIOSITY-MOMENTS § 2 (Lesson 7) and § 3.2 | carried, and read in the built page;
     `facts-check.py` compares o1, b1, b2, b3, b4, o2 and b5 with it
105. **The recall** (LEAD-ANSWERS 22, 35). Chapter 1's card comes first, so the recall opens the
     chapter and "stretched longer and tighter" sits five seconds before Merc's "It stretches
     them". Each chapter's lead, from the last line before its card to its first line, is 2.2 s
     (0.5 s to the cut and 1.7 s of card; it was 2.9 s). b6 is Lesson 3's quick-check question
     1, word for word after "From Lesson 3:", and b7 is its feedback, word for word, which holds
     its answer. The page asks Lesson 3's questions 1 and 4; the film carries one, as Lessons 5
     and 6's films did. Merc asks it. The page's "Four words you'll meet" has no line and no
     strip in the film: each word arrives in its chapter, as a chip beside the thing it names
     | LESSON.md, Recall and Four words; `lesson-03/quiz-questions.ts:32-37` | carried;
     `facts-check.py`
106. **Chapter 1, the siren** (LEAD-ANSWERS 15, 17, 20, 26, 38). o3 is Step 1's heading. b8 is
     Step 1's second sentence as Merc would say it, "It stretches them smoothly: one glide, up
     from a low note and back down." There is no predict here: b8 and the chip have already
     said "one smooth glide". `siren` is Merc's siren, the signature, drawn as CURRICULUM shows
     it: the siren's glowing line sweeping the chart, the band lit and the ends dimmed. The band
     is labelled "middle" (LEAD-ANSWERS 38). The siren is on "oo", where the page's Step 1 plays
     "ng" (102). o4 is what Tavi saw, in Step 1's words ("it draws a hill", "sliding, never
     stepping"), then Step 1's Notice ("turns round inside the lit middle") as her question.
     b11 answers it with a reason of the siren's own, "On purpose: a siren never asks for your
     whole range." (46), so the turn inside the band is not made a mark of ease; then Step 1's
     instruction, word for word after "When it's your turn": no line asks anyone to sing here,
     and the sirens of chapters 1 and 2 are for listening. With b11 the screen shows, on the
     care card and in the page's order, the comfort line (48) and Lesson 3's care line (47); the
     comfort line is voiced before the singing (b30). No line says "pitch line": the term's one
     use was in the recap, which now says "the chart" (112) | LESSON.md, Step 1 and Quick check
     1 | carried
107. **Chapter 2, lip trills and "ng"** (LEAD-ANSWERS 17, 19, 23, 34, 36, 37). o5 is Step 2's
     heading, worded for the sound (100). b12 is Step 2's first sentence, word for word. b12a is
     the film's predict, "Will the line change?", Step 2's Notice turned round, straight after
     b12's "through loose, buzzing lips", with its pills in words, over a 2.0 s hold (`q-trill`;
     1.5 s before the last pass). b12b is its reveal, "The same line." b13 is Step 2's second
     sentence, without "at the back of the roof of your mouth", which is on screen beside the
     drawing. Each siren sounds straight after its description, on the path of chapter 1; each
     line is drawn in its own stroke, and a key of three rows names the three, so no two names
     share a point and no stroke hides another (LEAD-ANSWERS 36). o6 is Step 2's Notice ("the
     siren is the shape; the sound is your choice") as her re-explanation, and b13a is Merc's
     "Yes." Then the chapter's question is Tavi's own: o6a, "Then why those two?", and b14
     answers it, naming both: "Both the lip trill and the "ng" sound partly close the sound's
     way out, and voice teachers and therapists have long used them." (Before the last pass
     Merc quoted her question back to her.) o7 is the page's "Do they help singers?" as her
     question, and b15 its answer, in the page's words: "Studies that test singers are still
     few" (Step 2), "most had no comparison group" and "still open" (quiz question 2's
     feedback). The film says nothing more of what these exercises do: no benefit, no
     protection, no model (15, § 5) | LESSON.md, Step 2 and Quick check 2 | carried
''')
# ---- 109 to 113
between('109. **Chapter 4, the middle, and the mix-up**', '114. **Next time**',
'''109. **Chapter 4, the middle, and the mix-up** (LEAD-ANSWERS 12, 13, 17, 18, 20, 24, 26, 28, 30,
     32, 34, 36). o10 is Step 4's heading, then the mix-up card's belief as her question. b19 is
     the study's gist in one sentence, with none of its design's numbers, then the film's own
     predict, "at the very bottom, or higher up?": neither choice holds the word "comfortable",
     so the question no longer gives its answer away, and both are places the chart shows; over
     a 2.0 s hold (`predict2`). The film has one name for what the study measured, "push" ("push
     of breath" at its first use), the gauge's own word; "air pressure" is not said. o10a: Tavi
     commits to the tempting answer, "At the bottom?", and the kind line that answers her says
     "a fair guess: higher notes do need more push" (31). `climb` is the page's push note, as
     its Try plays it, with the gauge above the chart, slowed so the dip can be seen (102). On
     the page the Merc of the chart's voice mouths it (`range-toy.ts:492`); in the film it
     belongs to no host (LEAD-ANSWERS 4). As the note climbs it leaves a trace beside the
     column: the trace's height is the note, the column's own axis, and its distance from the
     column is the push, the gauge's own axis; its nearest point is the note that seemed to need
     the least push (LEAD-ANSWERS 36). The film gives the trace's shape no name: the words and
     the notes say what the study found, least near a comfortable pitch and greater towards the
     top (LEAD-ANSWERS 34). b20 is the reveal: it opens on the pill's own words, "Higher up:",
     then Step 4's ("near a comfortable pitch", "seemed least", "towards the top"). The gauge's
     small print, "illustration: the shape, not measurements" (the page's "An illustration of
     what a small study suggests: the shape, not measurements.", in short), is on screen for as
     long as the gauge is. b21 then answers the hook in a sentence, with Step 4's own reason,
     and names the term: "That's why your comfortable middle is worth more: a note there may
     need the least push. Singers call it your tessitura." (1, 30, 32; the page's step opens
     "Because a note there may need the least push."). b4 defined the words at their first use,
     so b21 does not define them again; its chip does, "comfortable middle = tessitura: where
     singing feels easiest", hanging from the gauge bar's "less" end, off the chart's height
     axis. The band keeps its one word, "middle" (35). Before o11 the gold slice from the cold
     open comes back on the column, so that her conclusion rests on both, the slice and the
     study. o11 is the better idea as her question, in the words of the page's one-sentence
     challenge. b22 is draft 1's b22 and b23 in one: "Right.", the mix-up named word for word as
     "a common mix-up" (the card's own name; no line says most people think it; naming the
     belief aloud is the series' misconception beat, LEAD-ANSWERS 35), then the card's better
     idea with "a song like "Twinkle"" for "a song", as the recap says it: the lesson's facts
     hold one tune, so the film does not say what songs in general ask for. The mix-up card
     keeps its two key phrases, the belief and the better idea, with the slice in miniature,
     named ""Twinkle": 9 of 24 semitones", and the trace in miniature. The slice is voiced three
     times in the film: b4, b22 and b47 | LESSON.md, Step 4 and its Common mix-up card; Wrap,
     One-sentence challenge; `learn/07.html:859-860` (the small print) | carried;
     `facts-check.py` compares b19 to b22 with the rules above
110. **Chapter 5, voice types** (LEAD-ANSWERS 20, 21, 26, 33, 34). o12 is Step 5's heading. b24
     is the four words' "Voice type" ("a name for a kind of voice"), then the app's six, named
     as they land (41). `band-notes` follows the names: each band's middle note, low to high,
     half a second each, in the page's soft tone, as the page's band buttons play them (86,
     102). No host sings them, so the chapter is heard and no host leaves the notes of its own
     voice. No band carries a note name on screen: the shaded overlaps carry "the spans
     overlap". b25 is Step 5's predict, word for word, over a 2.0 s hold (`predict3`). Tavi does
     not guess here, so no "a fair guess" line appears: it stands only where she has guessed, in
     the cold open and in chapter 4. (She commits to this question's right answer in the recap,
     o14.) b26 is its reveal as Merc would say it, without "where it changes gear (Lesson 11)".
     b27 is the reveal's example: each singer "could be" a type, on screen as in the voice, and
     no note is named aloud (100). Each singer's comfortable span is an outlined bracket on her
     bar, never a lit fill: "lit" is the drawing's middle only (LEAD-ANSWERS 26). o13 is Step
     5's Notice as her re-explanation. b28 is Step 5's "A voice type is a label, not a box: the
     spans overlap", then "A range alone can't name yours.", the film's answer to o12, which
     rests on 39 | LESSON.md, Step 5; `lesson-07/range-data.ts:286-297`;
     `lesson-07/range-toy.ts:53-54`, `:567-571` | carried; `facts-check.py`
111. **Sing it, and the viewer's turn** (LEAD-ANSWERS 2, 5, 12, 14, 15, 16, 27, 31, 34). One
     gentle siren on the "ng" sound, once, the CURRICULUM's checkpoint, after the comfort line.
     - **Before it.** b29 names it a warm-up and opens "Next,": the turn is announced once, as
       "Now you", when it comes. b30 is the comfort line. b31 is the comfort check's six
       conditions as the page's one sentence, word for word, with "if" on every clause, so that
       no clause is heard as a statement about the listener. They are voiced, as in Lesson 5's
       film, because here the sound goes up the voice as far as the viewer takes it. b32 is
       Lesson 5's film's line for a listener.
     - **The instructions are answers.** b34 is Your turn, word for word after "hum the "ng"
       sound, as in "sing"". Tavi then asks the learner's two questions: o13a, "Do I have to hit
       your notes?", answered by the page's cue (b33); o13b, "What if my voice flips on the way
       up?", answered by the register line (b35). b36 is the stop line.
     - **The model goes in turn.** b37 and `model-merc`: Merc's siren on "ng". o13c and
       `model-tavi`: Tavi asks to try, and sings it an octave up (playbook rule 16, "Tavi
       tries"). Each has its own path on the guide, labelled "Merc: lower" and "Tavi: an octave
       up", with no note names. They never sing together (101).
     - **The turn.** b38, "Now you. Notice where it feels easiest. Breathe in.": what to notice
       is said before the glide, so that the question after it can be answered (32). `breathe`,
       1.1 s, as Lesson 5's film; b38a, "And glide.", the start cue, as the window opens;
       `turn`, 8.0 s: the head sweeps the dashed hill at the siren's own 6.0 s and fades at its
       end, and the hill stands alone for 2.0 s, so "How did that feel?" does not land on
       someone still gliding. There is no counter: a count that ran on after the head stopped
       read as "keep going". Nothing listens: no microphone, no line for the viewer, no reading,
       no lit band (59), and the hosts stand still with no sound arcs.
     - **After it.** b39 and `feel`, 1.8 s. Then the three branches, in an order that lets most
       viewers leave the turn on their own line (LEAD-ANSWERS 27; the coach confirms the
       order). First "Uncomfortable": b42, the page's line without "Thanks for saying so." (in
       a film nobody has said anything), and b42a, the doctor lines (53), word for word, voiced
       once, as in Lesson 5's film; their type is up through the line and `rest`, 1.0 s after
       it. Then "Effortful": Tavi asks it, o13d, "What if it felt effortful?", and b41 is the
       page's line as his answer. Last "Easy or workable": b40, the page's line after a siren
       that lit no band; then the noticing line, for that answer only, in two parts with a hold
       between them: b40a, "Where did the glide feel easiest?", `notice`, 1.5 s, and b40b,
       "That's near your comfortable middle." It rests on 32 (the comfortable middle is where
       singing feels easiest), claims nothing about the lit band, and is how the film keeps its
       promise to "start to find" it. The doctor lines no longer sit against "Quick check."

     The care card shows two lines only, the comfort line and the stop line; the six
     conditions are voiced and captioned, not set as a block (LEAD-ANSWERS 23). Not in the
     film: the page's optional warm-up, its "Again", its reading lines and "What this does"
     | LESSON.md, Sing it; `learn/07.html:1268-1275`, `:1299`, `:1398-1412`;
     `lesson-07/siren-lines.ts:11-16`; L5 film `SCRIPT.md` (s11, s12); MERC-BIBLE § 2; playbook
     rule 16 | carried; `facts-check.py` compares b30, b31, b33 to b36, b40 to b42a with the
     page. Every line here but Tavi's four is on the coach's list (§ 3)
112. **The recap** (LEAD-ANSWERS 10, 18, 37). Three of the page's four quick-check questions,
     each asked by Merc, each over a 2.0 s hold (1.8 s before the last pass): question 1 with
     "the chart" for "the pitch line" (b44: no earlier line of the film says "pitch line";
     answered by b45, its right answer), question 3 word for word (b46, answered by b47, its
     right answer with "a song like "Twinkle"" for "a song") and question 4 word for word (b48;
     Tavi commits "Not always?" after the hold, o14; b49 is its right answer). Question 2, on
     the studies, stays on the page. Each answer is shown by the object that taught it: the
     hill, the slice, the two singers | LESSON.md, Quick check | carried
113. **The rest card, then the practise card** (LEAD-ANSWERS 14, 15, 23, 31, 39). The page shows
     the rest card instead of the practise card after "Effortful", "Uncomfortable" or "Just
     listen today" (60). A film cannot know, so the rest card comes first: b53, the page's "Rest
     today" card after a question that says who it is for. Then the Vocal Range Test, for the
     others: b50 opens "Felt easy or workable? Practise it." and is the page's first two
     sentences in one, with "five notes from the middle of your range" (65a), the phrase that
     ties the test to the film's idea; b51 is "your span in semitones" with the page's "today's
     measurement, not a score" and "Keep the glides comfortable." (the guard against rewarding
     a span, kept whole: LEAD-ANSWERS 35); b52 is "Free, in your browser:" and the address. On
     screen, in under half the page's card's words (46 of its 131): the three tasks, the
     address, and four short lines: "it scores the five notes and the hold"; "the span: today's
     measurement, not a score"; "a broad voice-type guide: a label, not a box"; and the comfort
     line, "Sore, hoarse or unwell today? Just listen along." (48). The voice-type line is
     there because the test's own page leads with that guide (116); its words are that page's
     ("a broad voice-type guide") and chapter 5's ("a label, not a box"), and it gives nobody a
     type. The comfort line is there because the card sends the viewer to two glides. The
     famous singer and the rest of the card go in the YouTube description, with the lesson's
     page first | LESSON.md, Wrap, Practise it; `learn/07.html:1711-1729` | carried
''')
# ---- 116
between('116. **What the address opens.**', '### 2a. How the pipeline makes',
'''116. **What the address opens.** mercurypitch.com/vocal-range-test is the test's own document,
     not the main app, so a first visit meets no First Light; its own one-screen overview and,
     in some regions, a cookie banner are the test's own screens. So neither the card nor the
     end card carries a first-visit line. The director walked
     `dev.mercurypitch.com/vocal-range-test` on 3 December 2026, at a phone's size and a
     desktop's, never production (LEAD-ANSWERS 39): it opens the test's own page, "Find your
     vocal range." and "Test my vocal range", with no First Light, no console error and no
     request to production. Its lead says the result "leads with both notes, your span in
     semitones and a broad voice-type guide", and its FAQ says "Treat the label as a guide, not
     a verdict." So the practise card carries one small line on that guide (113) | L7 FACTS 64,
     72a (`src/e2e/lesson-marker.spec.ts`); the director's walk (`l7-walk/report.json` in the
     session scratchpad) | carried from the lesson's reading of the code, and walked on dev by
     the director

''')
# ---- 2a
rep('''| Tavi's siren on "ng", alone, an octave up | the "ng" siren on the path 12 semitones higher | as Lesson 6's Tavi notes |
''', '''| Tavi's siren on "ng", alone, an octave up | the "ng" siren on the path 12 semitones higher | as Lesson 6's Tavi notes |
| The six bands' middle notes (no host's) | one soft tone a note: six partials (1, .3, .11, .05, .024, .012), each at the level a 3,400 Hz lowpass leaves it, no vibrato, a short attack and release, at 0.65 of the "ooh" | `ooh(midi, dur, amp)` with the soft tone's partials and no vibrato: a few lines |
''')
rep('''Every sound a host makes in this film is synthesised in `tools/mix.py`''', '''Every sound in this film, a host's or not, is synthesised in `tools/mix.py`''')
open(p, 'w').write(s)
print('FACTS part 2 written')
