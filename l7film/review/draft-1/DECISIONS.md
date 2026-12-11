# Decisions: Lesson 7 film, Slides, sirens and your range

Numbered, stable ids, grouped by topic. A decision that changes keeps its number and says what
replaced it. The writer's record for draft 1 (3 December 2026): critics never read it. Facts are
cited by `FACTS.md` number; lines by `script.json` id (b = Merc, o = Tavi). Decisions 1 to 37 are
draft 1's. The questions for the director, each with a recommendation, are at the end (Q1 to
Q9); the documents cite them as "the director's question N".

## Sources

1. **The film follows Lesson 7 as it stands on main.** The series documents were read in the
   director's export, `series-main/` (`origin/main` at `d6394254e`, 2 December 2026), never in the
   repository's working tree, which is an older branch. The lesson page's code was read at the
   same commit with `git show`, and `tools/facts-check.py` reads it the same way, so no checkout
   can mislead it (FACTS, header). Lesson 7's own FACTS cites the code at two October commits;
   where a line number has moved, this film cites `d6394254e`.
2. **Two films were the model.** Lesson 6's for every document and tool, as the brief asks.
   Lesson 5's (`l5film/SCRIPT.md` and `script.json`) for the care of a voice lesson's film: it is
   the last film whose checkpoint the coach's gates bind, and Lesson 6's is a theory film with a
   sung turn.

## Structure

3. **The cold open is the page's own, and it starts on Lesson 6's last picture.** Frame 0 is the
   two-octave column, its middle half lit; the tune sounds at 0:00.6 with nothing drawn on the
   column (a sound by 1 s, CURIOSITY-MOMENTS § 3.2); Tavi's question lands at 0:04.9 and the
   predict is asked by 0:22. On the page Tavi speaks first and Play "Twinkle" follows; in the
   film the tune comes first, so the frame and a sound open it, as Lesson 6's film opened
   (FACTS 104). The tune is its first line, 4.0 s, both times: the first line alone spans the
   tune's nine semitones, and two lines twice would be 16 s of the first 45.
4. **The hook follows the reveal, as Tavi's question**, "So" before it, done by 0:44, as Lessons
   5 and 6's films place theirs. It is asked once the picture has shown both of its halves: on
   Merc's "you choose where the slice sits" the slice slides up into the dimmed top (her
   "highest note") and settles in the lit band (her "comfortable middle"). No line bridges to
   it. A working draft had her say "It could sit up high." first; it was cut for length, and
   because it added a statement to a line that should be a question (Q8).
5. **The recall follows the promise and asks one question**, Lesson 3's question 1 (what the
   vocal folds do for a higher note), Merc asking and answering with the page's feedback.
   Chapter 1's first line builds on it ("that stretch"). The page's "Four words you'll meet" has
   no line and no strip: each word arrives in its chapter as a chip beside the thing it names,
   which is where Lesson 6's director sent that film's four words (its call 11).
6. **Length: 8:53.7 on the scratch clock** (533.725 s; 70 lines, 1,005 words; Merc 145 and Tavi
   169 words a minute), 8.7 s over the brief's "about 8:45". By Lesson 6's ratio of voiced to
   scratch, 1.05, about 9:21 voiced.
   - The first assembly ran 10:13.7 by word rate (1,230 words). Cut to reach this: the tune's
     second line at the reveal; "It could sit up high."; the four-words line; chapter 1's
     restatement of the folds; chapter 2's computer model, and the gloss of the soft palate
     (on screen); chapter 4's "Because a note there may need the least push" as a line of its
     own (o11 says it), Tavi's guess after the hold with Merc's kind line (on screen), and
     "More push also makes a note louder and a little higher"; chapter 5's "where it changes
     gear" and "books draw them differently" (on screen); Lesson 3's care line and the doctor
     lines as voiced lines (on screen); the numbers in the recap's second answer; the card's
     sentences on the scores, the voice type and the famous singer, and its care line (on
     screen).
   - Next to go if the first voiced assembly passes 9:55, in order, in scratch seconds: o9 and
     "It can move.", b17 then opening "And a range can move." (2.7 s); b21, the word tessitura,
     which stays on screen (6.0 s); b9 and `q-siren`, chapter 1's small predict (6.6 s); b18's
     first sentence (2.5 s); b31, the six conditions, to the screen (18.2 s, Q1). About 36 s.
     Never the comfort line, the stop line, the register line, the cold open's predict, the
     three sirens, the study and its predict, the mix-up, chapter 5's predict or the turn.
   - Could come back if the owner prefers the page's fuller form: the doctor lines voiced, as
     Lesson 5's film (a net 13 s, Q1); the computer model (6.5 s); the tune's second line
     (4 s); the six bands' middle notes sung as the bands land, Merc's three and Tavi's three,
     the page's own buttons (3.5 s); Tavi's guess after chapter 4's hold with the kind line
     voiced (6.5 s); "More push also makes a note louder and a little higher" (4.5 s); the
     four-words line (5 s); quick-check question 2 (10 s); the Settings sentence (5 s); the
     claps heard in the tease (5.5 s, Q5).
7. **The page's five steps are five chapters**, each with a chapter card ("01 What a siren
   does", "02 Lip trills and "ng"", "03 How many notes?", "04 Why the middle?", "05 Voice
   types"), then "Sing it", the recap and "Next time": marks `act1` to `act5`, `sing`, `recap`
   and `next`, each cut 0.15 s before its mark. Fourteen scenes; the practise card is the recap
   scene's second half, after a clean break (`break`), as in Lessons 5 and 6's films.
8. **Each chapter opens on Tavi's question, the step's heading** (playbook rule 4), word for
   word. Chapter 4's carries the misconception as a second question.

## Teaching

9. **Every Tavi line is a question, a sincere guess or a re-explanation put as a question**
   (playbook rule 2); `facts-check.py` checks that each ends as a question.

   | Line | Kind |
   | ---- | ---- |
   | o1 | sincere guess, as a question: the lesson's misconception (the page's line) |
   | o2 | why: the hook |
   | o3, o5, o8, o12 | the step's heading: a what, a why, a how many, and "am I a tenor, or an alto?" |
   | o4 | what she saw, then a question: "On purpose?" |
   | o6 | re-explanation: the siren is the shape, the sound is my choice? |
   | o7 | the open question: do they help singers? |
   | o9 | sincere guess: my range is one fixed number? |
   | o10 | why (the step's heading), then the misconception as a question |
   | o11 | re-explanation of both demonstrations, then the better idea as her question |
   | o13 | re-explanation: one range, two comfortable middles, two labels? |
   | o14 | a guess she commits after the recap's last hold |
   | o15 | why: Lesson 8's hook |
10. **The misconception is voiced three times and answered twice.** As the page's question in
    the cold open (o1); as the card's belief, put as a question, at the head of chapter 4
    (o10); and as its opposite, reached by Tavi herself (o11), which Merc confirms: "Right."
    The two answers are demonstrations, never a telling-off: a tune's slice of the column, and
    the study. Merc names the mix-up, word for word, only after she has left it, and says why
    it seems right. He never says "wrong", and never that most people think it (FACTS § 5).
11. **A hold before every reveal, one a chapter at most**: the cold open's predict with pills
    (`predict`, 2.0 s, the page's), chapter 4's (`predict2`, 2.0 s, the film's own, on the
    source's own contrast) and chapter 5's (`predict3`, 2.0 s, the page's); a shorter one in
    chapter 1 (`q-siren`, 1.5 s: a staircase or a smooth hill); the recall's and the recap's
    three (1.8 s). Chapters 2 and 3 have none: chapter 2 names two sounds and ends on a
    question nobody can answer yet, and chapter 3's surprise is Tavi's guess (o9), answered at
    once. `breathe`, `turn`, `feel` and `rest` are the viewer's own, not predicts.
12. **The signature is the siren's line, and it is drawn three times on one trace.** Chapter
    1: the glowing line sweeps the chart and turns round inside the lit band. Chapter 2: the
    same hill again on a lip trill and on "ng", exactly over the first. So "one line, three
    sounds" is seen before Tavi says it, and the line that the viewer copies in the turn is
    already familiar.
13. **Chapter 4 puts the study before the "because".** The page's step opens "Because a note
    there may need the least push", which would answer the predict that follows. The film asks
    first: where did a note seem to need the least air pressure, at the bottom or near a
    comfortable pitch? The first choice is the fair guess, since higher notes do need more
    pressure (31), and the kind line says so on screen.
14. **The evidence for the warm-ups stays as modest as the lesson has it.** The film says what
    the two sounds are, that both partly close the sound's way out, that voice teachers and
    therapists have long used them, and that whether they help singers is still open: studies
    that test singers are few, and most had no comparison group. It claims no benefit and no
    protection, and it leaves out the computer model, a finding with no "so what" the house
    rules allow (the source's "more efficient and economic" is off the page too).
15. **Chapter 5 names no note and no voice type of anyone's.** The six bands are on screen
    with the app's names and spans; "Here are six" is all the voice says of them. The two
    singers "reach the same notes", and each "could be" a type. Tavi's own question, tenor or
    alto, is answered by "A range alone can't name yours" (39).
16. **Merc sings every demonstration; Tavi sings the model with him.** Playbook rule 16's
    middle step ("Tavi tries") is the two of them singing the siren together before the
    viewer, an octave apart, as in Lesson 6's film. A solo siren for Tavi in chapter 2 would
    have to sit above the lower voice's chart (her C♯5 is one row over its top).

## Safety and the turn

17. **One siren, once.** The CURRICULUM's checkpoint. No warm-up before it (the page's is
    optional, and the siren is itself the gentlest task of the lesson), no "Again", no second
    version, no slow version.
18. **The care is between Lesson 5's film and Lesson 6's** (Q1). Voiced before a note is sung:
    the comfort line, the comfort check's six conditions word for word, the listener's line,
    the voice line, the stop line. On screen, not voiced: Lesson 3's care line, and the doctor
    lines, small from the comfort line and at full size for 4 s with no voice after
    "Uncomfortable?". The reasons to choose listening matter to every viewer before the siren,
    so they are said; the doctor lines matter to few, are long, and read better than they
    listen.
19. **Both hosts sing the model together, an octave apart**, so a low or a high voice hears its
    own, as Lessons 5 and 6's films did. The page sings one voice, the one chosen.
20. **The turn is the siren's own 6.0 s**, after "Breathe in" and 1.1 s (Q4). The guide is
    the hill alone: no column, no lit band, no note names, a head that sweeps it as a clock.
    Nothing listens, so there is no reading and no band lights afterwards; the Easy and
    Workable line is the page's for a siren that lit none.
21. **No host sings the note that climbs the column** (Q3). On the page the Merc of the
    chart's voice mouths it; in the film a host seen to sing two octaves, into the dimmed top,
    would model what the lesson asks nobody to do.
22. **Never reward the span.** No count of the viewer's semitones, no score, no celebration
    anywhere in the turn; the slice and the bowl both make the middle the prize; the practise
    card says the test's span is "today's measurement, not a score" and to keep the glides
    comfortable; the recap's second question asks the misconception back; and no line or label
    invites anyone higher (BRIEF, Must never appear).

## Sound

23. **One voice, three timbres, and the first siren on "oo"** (Q2). The synthesised "ooh" for
    the tune, the first siren and the climbing note; the page's "ng" and lip trill, made from
    it, in chapter 2 and the turn (FACTS 101, § 2a). The page's Step 1 siren is on "ng". The
    film's is on the plain voice, so the signature is heard in the series' own timbre and the
    two new sounds each arrive with a name and a drawing.
24. **The bed is an open fifth on E**, the film's home note (the tune's do and the siren's
    first note), in the transitions and the dressed pauses; room tone only in `predict`,
    `breathe`, `turn`, `feel` and `rest` (FACTS 103).
25. **No line runs over a sound, and a slide is silent.** The slice's slides in the cold open
    and chapter 3 run under Merc's words; the storyboard may ask for a pause there instead.

## Practice

26. **The Vocal Range Test in two beats**, as Lesson 6's card: one action with its address,
    then the rest card. The page's card is seven sentences. Voiced: what the test asks for,
    that its span is not a score, the address, and the rest card. On screen: what it scores,
    what it names, and the care line. The description carries the card whole.
27. **The tease is a silent figure** (Q5): Lesson 8's grid with claps on 1 and 3 and a dashed
    row on 2 and 4, the tease line and the hook. Nothing sounds but the voices, as in Lesson
    6's tease.

## Picture

28. **The range chart is the persistent object** (BRIEF, Signature object): sung on, swept,
    slid on, measured, shared, then left for the guide. The hosts leave or sit small while
    chapter 2's drawings and chapter 5's bands are built (playbook rule 13).
29. **The bottom 17 % stays clear** (nothing essential below y 896), and the care block keeps
    above y 864 with the doctor lines at 30 px or more, as Lessons 4 to 6's critics asked.
30. **Amber is the model, gold is the slice, and violet is not used.** The chart is a pitch
    canvas, so the hosts' lines are the app's target amber; gold marks only the tune's span on
    the column; no singer's line is drawn, because nothing listens. Lit and dimmed carry a
    word and a hatch.
31. **The PICTURE lines are a starting point for the storyboard**, not a storyboard: they say
    what each scene must show, and what must read with the sound off.

## Tools and files

32. **`script.json` keeps Lesson 6's schema** (title, voices, gap, events of type mark, line,
    sound, pause and sting; `facts` on lines, sounds and pauses; `[coach]` inside a `facts`
    string). A sound event names its sound, so one sound has two cues (`twinkle` at
    `twinkle-hid` and `twinkle-col`).
33. **Line ids run in order**, b1 to b55 and o1 to o15, renumbered once after the cuts, before
    anything cited them (`review/draft-1/ids.json` keeps the map). From here they are stable.
34. **The scratch voices are Lessons 5 and 6's**: Merc `am_michael` at 0.84 and Tavi `af_heart`
    at 0.78, in `tools/scratch-voices.json` and in `script.json`'s `voices`.
35. **The tools changed only where draft 1 needs it**: `gen-root.py` (the scene table),
    `script-draft.py` (the spellings and pictures), `script-md.py` (the title), and
    `facts-check.py`, rewritten, because this film's sounds are paths, not notes. Every other
    tool and kit module is marked in `tools/CHANGES.md` with what is still Lesson 6's.
36. **The root is generated and checks clean**: fourteen placeholder scenes, the scratch voice
    as its soundtrack (`MIX=voice`), `check` at 0 errors and 0 warnings. Nothing was rendered.
37. **No sound in this round**: every pitch, path and length is a specification for the mixer
    (FACTS 101 to 103), held as data in `tools/facts-check.py`.

## Questions for the director

Each has a recommendation; the draft follows it.

- **Q1. Which care lines are voiced?** Draft: the comfort line, the six conditions, the
  listener's line and the stop line voiced; Lesson 3's care line and the doctor lines on screen,
  the doctor lines 4 s clear at full size (8:53.7). The other two ways: everything voiced, as
  Lesson 5's film (about 9:07 on the scratch clock, about 9:35 voiced); or the conditions on
  screen too, as Lesson 6's film (about 8:36). **Recommended: as drafted**, and the coach
  confirms.
- **Q2. The first siren's sound.** Draft: "oo" in chapter 1, then the lip trill and "ng" in
  chapter 2. The page's Step 1 plays "ng". **Recommended: "oo" first.**
- **Q3. The note that climbs the column in chapter 4.** Draft: it sounds, quietly, and no host
  sings it. Alternatives: silent, the bead and the gauge alone (the picture carries the idea;
  the gauge draws what a note needs, not how it sounds); or sung by Merc, as the page has it.
  **Recommended: as drafted; silent if the coach would rather no two-octave climb is heard.**
- **Q4. The viewer's turn.** Draft: 6.0 s, the siren's own length, after "Breathe in" and
  1.1 s. The page's take runs until the singer stops, up to 10 s. Alternative: 8.0 s, with the
  head sweeping the middle 6. **Recommended: 6.0 s, for the coach to confirm.**
- **Q5. The tease.** Draft: silent, a figure and two lines. Alternative: Merc sings the first
  line at Lesson 8's 90 beats a minute with claps on 1 and 3 (about 5.5 s more, and Lesson 8's
  click and clap would have to be specified in this film). **Recommended: silent.**
- **Q6. How is "ng" said by the final voices?** The scratch voice reads the letters. A person
  would hum the sound itself, the end of "sing". **Recommended: the sound itself, with a note
  to each take that carries it (b5, b29, b34, o5, b13); captions write "ng" either way.** If
  the cast cannot, the letters.
- **Q7. Length.** 8:53.7 against "about 8:45". **Recommended: accept it** (Lesson 6's scratch
  clock was 8:51.5, and 9:21 voiced leaves 39 s under the owner's 10:00). If not, DECISIONS 6's
  first two cuts bring it to 8:45.
- **Q8. The hook's set-up.** Draft: no line between "you choose where the slice sits" and
  Tavi's "So why is your comfortable middle worth more than your highest note?"; the slice's
  slide carries it. If the critic finds the question arrives unasked for, the fallback is one
  short Tavi line before it ("It could sit up high.", 2 s). **Recommended: as drafted; let the
  critic say.**
- **Q9. The recap's three.** Draft: the page's questions 1, 3 and 4 (the siren's shape, the
  misconception, the two singers). Question 2, on the studies, stays on the page.
  **Recommended: as drafted.**
