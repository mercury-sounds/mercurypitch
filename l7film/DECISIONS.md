# Decisions: Lesson 7 film, Slides, sirens and your range

Numbered, stable ids, grouped by topic. A decision that changes keeps its number and says what
replaced it. The writer's record for draft 1 (3 December 2026): critics never read it. Facts are
cited by `FACTS.md` number; lines by `script.json` id (b = Merc, o = Tavi). Decisions 1 to 37 are
draft 1's; where draft 2 changed one, a "Draft 2" note under it says what replaced it. Decisions
38 to 52 are draft 2's: the director's answers to draft 1's nine questions (38; `LEAD-ANSWERS.md`
2 to 10), the director's own notes (39; call 12), the twelve calls on script critic 01 (40 to
51; calls 13 to 24; `review/script-01/REPORT.md`), and the ids, files, tools and facts (52).
Decision 53 is the director's call on draft 2 (call 25): b21 restored, and the script locked for
its second critic at 9:03.6. Decisions 54 to 69 are the last script pass: the director's calls
on script critic 02 (54 to 67; calls 26 to 39; `review/script-02/REPORT.md`), the length (68)
and the ids, files, tools and facts (69). Draft 1 is kept in `review/draft-1/`, and draft 2 as first handed
back (8:57.2) in `review/draft-2/as-accepted/`. Draft 1's questions, Q1 to Q9, stay at the end with their
answers.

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
   Draft 2: Tavi speaks first, at 0:00.6, and the tune plays once, after the predict, drawing on
   the column as it plays (44). Draft 1's first, hidden playing is gone.
4. **The hook follows the reveal, as Tavi's question**, "So" before it, done by 0:44, as Lessons
   5 and 6's films place theirs. It is asked once the picture has shown both of its halves: on
   Merc's "you choose where the slice sits" the slice slides up into the dimmed top (her
   "highest note") and settles in the lit band (her "comfortable middle"). No line bridges to
   it. A working draft had her say "It could sit up high." first; it was cut for length, and
   because it added a statement to a line that should be a question (Q8).
   Draft 2: replaced by 47. Merc ends the reveal "Put it in your comfortable middle.", Tavi asks
   "Why is that worth more than my highest note?", and the hook is in type, word for word, there
   and on the title.
5. **The recall follows the promise and asks one question**, Lesson 3's question 1 (what the
   vocal folds do for a higher note), Merc asking and answering with the page's feedback.
   Chapter 1's first line builds on it ("that stretch"). The page's "Four words you'll meet" has
   no line and no strip: each word arrives in its chapter as a chip beside the thing it names,
   which is where Lesson 6's director sent that film's four words (its call 11).
   Draft 2: chapter 1's card comes before the recall, so the recall opens the chapter (49). b7
   is the feedback alone, which holds the answer.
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
   Draft 2: 8:57.2 on the scratch clock (537.220 s; 74 lines, 995 words), under the director's
   ceiling of 9:00 (LEAD-ANSWERS 22). The calls put the first assembly of draft 2 at 9:32 by
   word rate, and tighter wording alone leaves it at 9:07.0 (the clock's 8:57.2 and the two
   cuts' 9.8 s). The rule is that over 9:00 this list's cuts are taken in order. Taken: **cut
   1**, o9 and "It can move." (b17 opens "And a range can move."); **cut 2**, b21, the tessitura line,
   whole: the word and the comfortable middle's definition stay on their chip, and Step 4's "a
   note there may need the least push" is no longer said (6.5 s). With those two the film is
   under 9:00, so **cut 3 is not taken**: it is the small predict, which call 17 moved to
   chapter 2 (b12a, `q-trill`, b12b: 6.0 s). What is left of the reserve, in order: cut 3; cut
   4 is gone with b18 (45); cut 5, b31 to the screen (18.7 s), which calls 2 and 23 now bar, so
   it needs the director's word. Never the comfort line, the stop line, the doctor lines, the
   register answer, the cold open's and chapter 4's predicts, the sirens, the model in turn or
   the turn. On the clock: with cut 1 alone the film is 9:03.7, so cut 2 was needed. If the
   ceiling moves to 9:04, b21 comes back (6.5 s); at 9:07, o9 too, as the director worded it
   ("Once it's measured, is that my range for good?" / "No, it can move.", 3.3 s). The first
   working version of draft 2 took cut 3 before cut 2 was whole (9:00.4, then 8:57.7); that was
   out of order and was undone.
   Call 25 (53): the ceiling is 9:04 and b21 is back, as a definition of the term; the film is
   9:03.6. So one reserve cut stands, cut 1 (o9), and it stays cut. Left in reserve, in order:
   b21 again (6.4 s); cut 3, chapter 2's predict (6.0 s); cut 5, b31 to the screen, only on the
   director's word.
   The last pass (68): the ceiling is 9:10 and the film is 9:09.4. Call 28 gives b21 the
   hook's answer, so it is no longer in reserve; call 34 sets chapter 2's hold, so cut 3 was not
   taken; calls 31 and 35 keep b31 voiced. The ceiling is held by pace instead, and 68 says
   what comes back if it moves.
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
   Draft 2: 19 lines, each still a question (`facts-check.py`); two open on "So" (o6, o12).

   | Line | Kind |
   | ---- | ---- |
   | o1 | sincere guess, as a question: the lesson's misconception; now the film's first sound |
   | o1a, o10a | new: the tempting wrong answer, committed after a predict's hold |
   | o2 | why: the hook in her own words ("that", "my") |
   | o3, o5, o8, o12 | the step's heading; o5 worded for "the "ng" sound" |
   | o4 | what she saw (a hill, no steps), then "on purpose?" |
   | o6 | re-explanation: the siren is the shape, the sound is my choice? |
   | o7 | the open question: do they help singers? |
   | o10 | why (the step's heading), then the misconception as a question |
   | o11 | the better idea as her question |
   | o13 | re-explanation: one range, two comfortable middles, two labels? |
   | o13a, o13b | new: the learner's questions in the turn (hit your notes? what if my voice flips?) |
   | o13c | new: "Can I try it, an octave up?", then she sings it |
   | o14 | a guess she commits after the recap's last hold |
   | o15 | why: Lesson 8's hook |

   o9 is cut (6, cut 1).
10. **The misconception is voiced three times and answered twice.** As the page's question in
    the cold open (o1); as the card's belief, put as a question, at the head of chapter 4
    (o10); and as its opposite, reached by Tavi herself (o11), which Merc confirms: "Right."
    The two answers are demonstrations, never a telling-off: a tune's slice of the column, and
    the study. Merc names the mix-up, word for word, only after she has left it, and says why
    it seems right. He never says "wrong", and never that most people think it (FACTS § 5).
    Draft 2: kept, and tightened (45): her guesses at two predicts join it; b22 and b23 are one
    line; the slice is voiced three times; and it is always this song's, never songs in general.
11. **A hold before every reveal, one a chapter at most**: the cold open's predict with pills
    (`predict`, 2.0 s, the page's), chapter 4's (`predict2`, 2.0 s, the film's own, on the
    source's own contrast) and chapter 5's (`predict3`, 2.0 s, the page's); a shorter one in
    chapter 1 (`q-siren`, 1.5 s: a staircase or a smooth hill); the recall's and the recap's
    three (1.8 s). Chapters 2 and 3 have none: chapter 2 names two sounds and ends on a
    question nobody can answer yet, and chapter 3's surprise is Tavi's guess (o9), answered at
    once. `breathe`, `turn`, `feel` and `rest` are the viewer's own, not predicts.
    Draft 2: chapter 1's hold moved to chapter 2 as `q-trill` (44). `rest` is now the 1.0 s
    the doctor lines' type stays after they are said; `turn` is 8.0 s.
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
    Draft 2: kept. Tavi commits "At the bottom?" after the hold, and the kind line under her
    pill says why it was fair (44). The study's design is said without its numbers (47), and it
    has one name for what it measured, "push" (51).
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
    Draft 2: replaced by 43. Tavi tries the siren herself, alone, after Merc: the bible's "Tavi
    tries". Her path is drawn on the guide, which has no chart to sit above.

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
    Draft 2: the director took this (LEAD-ANSWERS 2), then call 15 voiced the doctor lines once
    on the "Uncomfortable" branch, as Lesson 5's film (42). b31 is said as a list (39). The care
    frame shows two lines; the conditions are not set as a block (50).
19. **Both hosts sing the model together, an octave apart**, so a low or a high voice hears its
    own, as Lessons 5 and 6's films did. The page sings one voice, the one chosen.
    Draft 2: replaced by 43: in turn, never together. Two synthesised voices an octave apart,
    with the same partials and vibrato, would fuse.
20. **The turn is the siren's own 6.0 s**, after "Breathe in" and 1.1 s (Q4). The guide is
    the hill alone: no column, no lit band, no note names, a head that sweeps it as a clock.
    Nothing listens, so there is no reading and no band lights afterwards; the Easy and
    Workable line is the page's for a siren that lit none.
    Draft 2: 8.0 s, opened by "And glide." (43; LEAD-ANSWERS 5).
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
    Draft 2: the pad also sounds under `predict`, which now comes before the tune's one
    playing; room tone only in `breathe`, `turn`, `feel` and `rest` (FACTS 103).
25. **No line runs over a sound, and a slide is silent.** The slice's slides in the cold open
    and chapter 3 run under Merc's words; the storyboard may ask for a pause there instead.

## Practice

26. **The Vocal Range Test in two beats**, as Lesson 6's card: one action with its address,
    then the rest card. The page's card is seven sentences. Voiced: what the test asks for,
    that its span is not a score, the address, and the rest card. On screen: what it scores,
    what it names, and the care line. The description carries the card whole.
    Draft 2: the rest card first, then "Felt easy or workable? Practise it." (42); "five notes
    from the middle of your range" is back (41); the card on screen keeps under half its words
    (50).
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

## Draft 2: the director's answers, and the calls on script critic 01

38. **Draft 1's nine questions are answered** (`LEAD-ANSWERS.md` 2 to 10). Q1, the care as
    drafted, with the reason (here the sound goes up the voice as far as the viewer takes it);
    call 15 then voiced the doctor lines (42). Q2, "oo" first. Q3, the climb as drafted, quiet,
    with no host; silent if the coach prefers. Q4, the turn is 8.0 s (43). Q5, the tease stays
    silent. Q6, "ng" is said so that either reading works (51). Q7, the length accepted, then a
    ceiling of 9:00 for draft 2 (49). Q8, the critic decided: the hook changed (47). Q9, the
    page's questions 1, 3 and 4.
39. **Call 12, the director's notes: taken.** b19 and b17 are each a study's gist in short
    spoken sentences (47 took their numbers out too). b31 is the page's six conditions as a
    list: "Choose listening if any of these is true.", then a sentence each; "if" is said once,
    and no condition's words change. Tavi carries the question and Merc answers, in every
    chapter and now in the turn.
40. **Call 13, the lit band is "middle", always: taken.** No line and no label calls the band
    "comfortable middle" or "tessitura". "Comfortable middle = tessitura: where singing feels
    easiest" is a chip of its own by the gauge's "least" mark. The hook's type is set clear of
    the band. o13, "One range, two comfortable middles, two labels?", stays. The voice's own
    uses of "comfortable middle" (b4, b5, b22, b40a) are the term, defined on the chip and, in
    use, by b40a.
41. **Call 14, the promise is kept: taken.** b5 says "start to find your comfortable middle".
    b40a is the noticing line, for "Easy or workable" only, `[coach]`: "Where did the glide
    feel easiest? That's near your comfortable middle." It rests on FACTS 32 and names no note
    and no band. b50 has "five notes from the middle of your range" back (the lesson's FACTS
    65a has it). b29 calls the siren a warm-up.
42. **Call 15, the care order: taken.** b11 says "When it's your turn", and the comfort line
    and Lesson 3's care line show with it, the page's order; the comfort line is still voiced
    before the siren. The rest card (b53) comes before the practise card, and b50 opens "Felt
    easy or workable? Practise it." The doctor lines are a voiced line, b42a, once, after
    "Uncomfortable?", with their type up through it and 1.0 s after (`rest`). "Thanks for
    saying so." is gone.
43. **Call 16, the checkpoint: taken.** Tavi asks "Do I have to hit your notes?" and "What if
    my voice flips on the way up?", and the page's cue and register line are Merc's answers
    ("No. Copy the way my voice slides ..."; "Let it: that's a change of register ..."). The
    model goes in turn: Merc's siren on "ng", then, after "Can I try it, an octave up?", Tavi's
    own. No duo. The labels are "Merc: lower" and "Tavi: an octave up", and the guide has no
    note names. "Now you. Breathe in.", 1.1 s, "And glide.", then 8.0 s: the head sweeps 6.0 s
    and rests 2.0 s.
44. **Call 17, the predicts: taken.** Chapter 1 shows the siren with no predict; chapter 2 asks
    "Through buzzing lips, will the line change?", with pills in words and a 1.5 s hold. The
    cold open is Tavi, "Let's see", the predict, her guess, then the tune drawing as it plays.
    Tavi commits to the tempting wrong answer twice, "Most of it?" and "At the bottom?", and
    the "a fair guess" pill answers her. "Six of its scale's seven notes" is gone. The climb is
    0.25 s a note with 0.5 s more at the curve's lowest point: 7.0 s.
45. **Call 18, the misconception: taken, but for one line the length rule took.** b22 and b23
    are one line, without "a range is one number" (on the card: "easy to count and compare").
    The slice is voiced three times: b4, b22, b47. b18, the slice sliding in chapter 3, is gone.
    The cold open says "This song asks for a slice"; the lesson's FACTS has one tune and no
    fact about songs in general, so the better idea says "a song like this one" and the recap
    "a song like "Twinkle"". The page says "A song asks" in three places: that is the lesson's
    to settle (FACTS § 5). Tavi's reworded o9 was written ("Once it's measured, is that my range
    for good?") and then cut by 49: it was the reserve's first cut.
46. **Call 19, chapter 2's question is answered: taken**, in the critic's words, worded for
    the sound: "Yes. Why those two? Both the lip trill and the "ng" sound partly close the
    sound's way out, and voice teachers and therapists have long used them."
47. **Call 20, the hosts: taken.** Tavi has 19 lines (15 in draft 1) and 161 of 995 words (16 %;
    15 % before), and speaks and sings in the turn. Her longest gap between lines is 93.9 s,
    from her own siren to the recap's last question (147.4 s before); Merc's longest run is 14
    lines (21 before); she has 44 words in the film's last 40 % (21 before). Two of her lines
    open on "So". The hook: Merc, "Put it in your comfortable middle."; Tavi,
    "Why is that worth more than my highest note?"; the title keeps the hook in type. b17 and
    b19 give each study's gist, and neither study's numbers are said or shown. Merc says the
    page's phrases his own way: b2 ("Books often give a voice type two octaves, twenty-four
    semitones: this column."), b8 ("It stretches them smoothly ...") and b27 ("One is most
    comfortable up high, and could be a soprano. The other, lower down, could be a
    mezzo-soprano.").
48. **Call 21, the voice types: taken.** b24 names the six as they land; their spans wait for
    b28. The screen says "could be", as the voice does.
49. **Call 22, pacing and length: taken.** The brief cites MASTER-PLAN D6 (6 to 9 minutes, a cap
    of 20) in place of "the owner allows 10". Draft 2 is 8:57.2, under the 9:00 ceiling, by
    taking DECISIONS 6's cuts in order: 1 (o9 and "It can move.") and 2 (b21). Cut 3, the small
    predict, was not needed. Decision 6 says what is left. The promise keeps its place after
    the title (0:45.5). Card 01 goes before the recall.
50. **Call 23, the sound off: taken.** The care frame shows the comfort line and the stop line;
    the six conditions are voiced and captioned, with six small marks and no words. The
    practise card and the mix-up card keep under half their page's words. Nothing is dead on
    mute: the tune draws as it plays, and the lip trill and the "ng" draw their lines in their
    own textures, each named. The picture and the voice say "twenty-four semitones", never
    "rows" (the column has 25 notes for its 24 semitones).
51. **Call 24, the small ones: taken.** b16: "a guide, not a rule: voices differ". One name,
    "push" ("push of breath" at its first use); "air pressure" is not said. b2 gives both units.
    "the "ng" sound" in b5, b14, b29 and o5, and "the "ng" sound, as in "sing"" in b34; b13
    defines it. Neither study's numbers appear. SCRIPT-DRAFT's times and footer come from the
    scratch clock.
52. **Ids, files, tools and facts for draft 2.** Ids are draft 1's. New lines take a letter:
    o1a, b12a, b12b, o10a, o13a, o13b, o13c, b38a, b40a, b42a. Dropped and not reused: b9 (its
    predict is b12a now), b10 (Tavi says it, in o4), b18, b23 (in b22), o9; b21 was dropped in
    draft 2 and restored by call 25 (53), the same line under its own id. New cues:
    `q-trill`, `model-merc`, `model-tavi`; gone: `twinkle-hid`, `q-siren`, `siren-duo`. New
    sound: `siren-ng-tavi`; `climb` is 7.0 s and `turn` 8.0 s. `review/draft-2/build-script.py`
    built `script.json`; four runs of `cues.py` through the heavy helper (logs beside it).
    `gen-root.py`: `s04-recall` starts on `act1`, `s05-siren` on `o3`, `s11-your-turn` on `b34`.
    `script-draft.py`: draft 2's pictures, and every time from `cues.json`
    (`review/draft-2/pictures.py`). `facts-check.py`: the new sounds, and 79 checks, the
    director's rules among them. FACTS adds no number: 100 to 116 are reworded.

## The director's call on draft 2

53. **Call 25, draft 2 accepted with b21 restored: taken.** b21 is back after b20, worded for
    call 13: "Where singing feels easiest is your comfortable middle. Singers call it your
    tessitura." (the voice spells it "tessitoora"). It defines the term aloud and on its own:
    it points at no band and no place on the chart, and its chip lands with it by the gauge's
    "least" mark, never on the band. Without it the hook, the promise, b22 and the noticing
    line used "comfortable middle" with only a chip to say what it is, and a listener could
    take the lit band for it. It does not bring back Step 4's "a note there may need the least
    push": that would be about 2.5 s more by word rate and past the ceiling, and b20 has just
    said where the push seemed least. The clock is 9:03.6 (543.575 s; 75 lines, 1,008 words: Merc 56 lines and 847
    words, Tavi 19 lines and 161 words), under the locked script's ceiling of 9:04, about 9:31
    voiced at the director's ratio. o9 stays cut: with b22 merged no line calls a range "one
    number", so b17's "And a range can move." is enough. The study designs on screen in words
    with no numbers, and chapter 3's drifting bracket, are accepted (they resolve calls 20 and
    24). The page's "A song asks for a slice" is the lesson's to settle. One run of `cues.py`
    spoke the one line; `facts-check.py` has a check for it (80 in all); `check` passes.

## The last script pass: the director's calls on script critic 02

The second critic's verdict was ONE MORE PASS, with lines and notes only
(`review/script-02/REPORT.md`). The owner allows two review rounds, so there is no third: the
director checks this pass and the script locks for the storyboard. Calls 26 to 39 are in
`LEAD-ANSWERS.md`; where a call differs from the report's fix, the call wins. The script as the
critic read it is kept in `review/draft-2/as-read-by-critic-02/`, and the pass can be run again
from it: `review/draft-3/apply-calls.py`.

54. **Call 26, "comfortable middle" is defined at its first use: taken.** b4 ends "Put it where
    singing feels easiest: your comfortable middle.", and a chip of its own says so, clear of
    the column. b11 opens "On purpose: a siren never asks for your whole range.", so the turn
    inside the band has the siren's reason and the band is not made a mark of ease. In chapter 4
    the chip hangs from the gauge bar's "less" end, off the chart's height axis; the gauge sits
    above the chart for that. The two singers' comfortable spans are outlined brackets: "lit" is
    the drawing's middle only.
55. **Call 27, the viewer's one action: taken.** b29 opens "Next, a warm-up", so the turn is
    announced once, as "Now you". b38 is "Now you. Notice where it feels easiest. Breathe in.",
    marked `[coach]`. The noticing line is b40a, a hold of 1.5 s (`notice`, room tone only) and
    b40b. The counter is gone, and the head fades at the hill's end; the window is still 8.0 s.
    The branches run "Uncomfortable" (b42, b42a, `rest`), "Effortful" (o13d, b41), then "Easy or
    workable" (b40, b40a, `notice`, b40b), which ends the turn. The coach confirms the order.
56. **Call 28, the hook is answered in a sentence: taken.** b21: "That's why your comfortable
    middle is worth more: a note there may need the least push. Singers call it your
    tessitura." It names what is worth more, so the answer does not lean on a question asked 38
    seconds before; the reason is the page's own first sentence of Step 4 (FACTS 30). b4 has
    defined the words, so b21 does not define them again (the call allows that); the chip beside
    it still does. It is now marked `[coach]`. The gold slice comes back on the column before
    o11, with half a second for it.
    - Considered: the critic's wording, "That's why. Where singing feels easiest is your
      comfortable middle: a note there may need the least push. ...". It is two words longer,
      and its bare "That's why." has nothing near it to point at.
57. **Call 29, the whole tune: taken.** b3 is the call's words.
58. **Call 30, "a song like "Twinkle"": taken** in b22, as b47 has it, and the mix-up card's
    miniature slice is named. b22 keeps the mix-up said aloud (call 35).
59. **Call 31, the care loose ends: taken.** The practise card carries the comfort line (picture
    note, FACTS 113, the brief). b31 is the page's one sentence, word for word, with "if" on
    every clause, and is not split: the page's sentence already has one "if" a clause, and a
    split would have made its second half start as a new statement. It runs 17.85 s (18.73 s as
    six sentences).
60. **Call 32, the predict that held its answer: taken.** b19 ends "at the very bottom, or
    higher up?", and b20 opens "Higher up: near a comfortable pitch." Tavi's "At the bottom?"
    stays. The pills are "At the very bottom" and "Higher up".
61. **Call 33, chapter 5 is heard: taken.** `band-notes`, 3.0 s: the six bands' middle notes
    (E3, G3, C4, F4, A4, C5), low to high, half a second each, straight after the six names.
    - **In the page's soft tone, and no host sings them.** The page's band buttons play the
      soft tone, and code beats prose. The six run from E3 to C5, which is wider than the notes
      all of one host's presets share, so a host singing them would break FACTS 115.
    - Marked `[coach]`: the lesson lists "the sounds played only for listening" (FACTS 81 to
      86).
62. **Call 34, the previous items still partly open: taken.**
    - **The "a fair guess" line stands only where Tavi guesses.** At chapter 5's predict the
      line goes: she does not guess there. The other way, a guess of hers ("The same type?"),
      was voiced and measured at 1.4 s, and the ceiling had no room for it (68).
    - Chapter 2's hold is 2.0 s. No picture note or fact calls the trace a "bowl".
    - **Tavi asks the "Effortful" branch**: "What if it felt effortful?". The call's example was
      the "Uncomfortable" one. Hers comes after the doctor lines, where it halves her silence
      (44 s and 46 s, counting her own siren; asked first it would leave about 70 s) and gives
      the frame back to the two of them after the film's heaviest lines. Her longest silence is now 54.6 s, across the care
      lines before the turn.
    - No voice-type band and no singer's bar carries a note name.
    - **Text on screen.** Every picture note now says what leaves as each new thing lands, and
      none leaves more than about 20 words standing outside a card. The studies are labels of
      four and five words. The mix-up card keeps its two key phrases. The gauge's small print
      is the page's in short: "illustration: the shape, not measurements".
63. **Call 35, length: taken, and the ceiling is held by pace** (68). The promise names one
    warm-up, "a gentle siren". The six chapter leads are 2.2 s: 0.5 s to the cut and 1.7 s of
    card before the voice, so the card keeps most of the lead. b31 is one sentence. b22 and b51
    keep their words, and chapter 3 stays.
64. **Call 36, for the storyboard: taken** in the picture notes: a key of three rows in chapter
    2, and three strokes that all show (a thin plain line, dashes over it, a pair of thin lines
    outside); the trace's two axes and what its nearest point means; no note names in chapter
    5; beads on lines, never in cells.
65. **Call 37, the small ones: taken.**
    - Merc says "Yes." (b13a), Tavi asks "Then why those two?" (o6a), and b14 answers, naming
      both.
    - **The recap says "on the chart".** The call offered that, or naming "pitch line" once in
      chapter 1. Naming it there was voiced and measured at 1.5 s; the ceiling had no room
      (68). So no line says "pitch line".
    - b2 has the page's "such as tenor or alto".
    - The recap's three holds are 2.0 s. The recall's hold (`q0`) keeps its 1.8 s: the call
      names the recap.
    - b1 is the call's words: "Let's see how many notes "Twinkle" asks for."
    - The address is said as before.
66. **Call 38, the lit band and the curriculum: taken.** FACTS 35 wins: the band is a drawing,
    labelled "middle". The signature is drawn as CURRICULUM shows it.
67. **Call 39, the practise card: taken.** One small line, "a broad voice-type guide: a label,
    not a box". FACTS 116 records the director's walk on dev. The card has 46 words against the
    page's 131.
68. **Length: 9:09.4 on the scratch clock** (549.435 s; 79 lines, 1,032 words), under the
    ceiling of 9:10 (call 35), about 9:37 voiced at the director's ratio.
    - **The calls cost more than the report counted.** The report put its fixes at about 12 s
      and its cuts at 18 s. On the clock the calls add 23.3 s: b11's reason 3.9, the six middle
      notes 3.3, b38 2.2, b21 2.1, b4 2.0, b3 2.0, the noticing hold and its split 1.7, b2's
      "such as tenor or alto" 1.5, Tavi's branch question 1.3, "Yes." and "Then why those two?"
      1.1, b20 0.9 (less b19's 0.5), b1 0.7, the recap's holds 0.6, chapter 2's hold 0.5. The
      three cuts the director took return 8.0 s: the chapter leads 4.2, the promise 2.7, b31
      0.9, and b29's shorter opening 0.2; the recap's shorter question returns 0.3. That is
      9:18.6, with every call in its shortest form.
    - **So the ceiling is held by pace, and no line is lost to it.** In order of harm, least
      first:
      1. Where a call left a choice, the shorter form: the recap's "on the chart" (65), no
         guess of Tavi's in chapter 5 (62), b21 without a second definition (56).
      2. Two trims of the writer's own: b2 without ": this column" (1.0 s: the column carries
         both units as its label), and b12a as "Will the line change?" (1.0 s: b12 has just
         said "through loose, buzzing lips").
      3. The gaps between lines: 5.3 s over 69 gaps. The hosts answer each other after 0.2 s
         (0.3 before); a host's own next line follows after 0.25 s (0.3); a sound has 0.3 s
         before and after it (0.35); a hold has 0.3 s before it and 0.2 s after. Overall the
         film runs at 113 words a minute; PRODUCTION-PIPELINE § 3 gives 117 for Lesson 1. Two
         gaps grew, for the picture: 0.5 s before o11, for the gold slice (56), and 0.4 s
         before b40, the last branch.
      4. Three holds that no call sets: `break`, between the recap and the cards, 1.0 s (1.9);
         `hook`, before the title, 0.5 s (0.8); `card`, after the address, 1.5 s (2.0); and
         the recap's and the tease's leads, 0.9 s and 0.5 s (1.2 and 0.7). Together 2.2 s.
    - **Not touched for length:** any `[coach]` line; any hold a call or the care sets (the
      predicts, the recap's three, `notice`, `feel`, `rest`, `breathe`, the 8.0 s turn); any
      sound; b15,
      b17, b22 and b51.
    - **What comes back if the ceiling moves**, in the order the writer would restore it: at
      9:12, the three holds and two leads (2.2 s); at 9:17, the gaps as Lessons 5 and 6 had them
      (5.3 s); at 9:19, "pitch line" named in chapter 1 with the recap's question word for
      word (1.8 s); at 9:21, Tavi's guess in chapter 5 with its kind line (1.4 s). 9:31 on the
      scratch clock is about 10:00 voiced.
    - **Considered and not done:** chapter 2's predict, the next cut in decision 6's order
      (6.5 s): call 34 has just set its hold, and it is the chapter's one predict. b15 without
      "and most had no comparison group" (2.6 s): it is the coach's line and the lesson's
      honesty about the evidence.
69. **Ids, files, tools and facts for the last pass.** New ids: b13a, o6a, o13d, b40b, the sound
    `band-notes` and the hold `notice`. No id was dropped. `script.json` is written by
    `review/draft-3/apply-calls.py` from the copy the critic read. Three runs of `cues.py`
    spoke 21 lines in all (`review/draft-3/cues-run-1.log` to `-3.log`): the first with the
    longer forms (9:25.7), the second with the shorter (9:17.6), the third with the pace
    (9:09.4). A take of "The same type?" from the first run was the writer's own and was
    removed. `tools/script-draft.py` has new picture notes, a header that states the text
    rule, and Tavi's longest silence in its footer, from the clock
    (`review/draft-3/pictures.py`). `tools/facts-check.py` holds `band-notes`, reads the soft
    tone and the band buttons in the page's code, checks the last pass's rules and reads the
    picture notes for the words the calls bar: 109 checks. FACTS adds no number; it rewords 1,
    5, 10, 21, 23, 27, 30, 32, 35, 38, 41, 46, 48, 50, 53, 60, 66a, 85, 86 and 100 to 116, and
    its coach's list has 43 events.

## The storyboard, v1 (3 December 2026; the script locked by LEAD-ANSWERS 40)

`STORYBOARD.md` and `HANDOFFS.md` are the board. No word, sound or cue of the script changed.
The board's open questions for the director are in STORYBOARD § Open for the director (1 to 13).

70. **The board clock is frozen**: `tools/board-cues.json`, the scratch clock as locked (114
    events, 549.435 s), written by `tools/board-clock.py --freeze`. The tool was given this
    film's header, chapter names and note first (`tools/CHANGES.md`). Never regenerate it.
71. **Frame 0 is Lesson 6's last tease frame, hosts included.** Merc at (1290, 840) and Tavi at
    (1800, 840), as that frame has them: the column gets the left third and the words the upper
    right, over the hosts, and no word has to stand beside a host. Three differences, each
    listed in HANDOFFS: no hook in type, the kicker, the hosts' idle. Its three chrome beads
    leave on b1 and become the bracket's ticks, 14 s before the predict's hold, so the column is
    bare through the predict (BRIEF, Must never appear).
72. **Every chapter's frame has three parts**: the drawing on top, a shelf under it between the
    hosts (y 670 to 828) for frame-fixed words, and the hosts in the corners. It keeps the chart
    wide (1,340 px) without a word ever standing level with a host.
73. **The column's semitones become lines on "twenty-four"** (12.97): Lesson 6's twelve row
    bands close into one lit band and 25 lines light, so that everything after sits on a line
    (LEAD-ANSWERS 36).
74. **The column's two labels stand left of it, outside it**, and "the ends" stands once, level
    with the top end (the script counts three words). Inside the column they would be crossed by
    the slice, the note and the gold frame; at its right is the bracket or the field. Two labels
    for the two ends were boarded first and dropped: they add two words to every count.
75. **The slice is a gold frame round the tune**, the column's width, not a bracket at its side:
    it slides as one piece, and it is the same object in chapter 4, on the mix-up card and in the
    recap. Gold is on nothing else.
76. **The hook lands top centre, over the column's top, and keeps its pixels through the title.**
    It is then level with nothing on the column (LEAD-ANSWERS 13), and the cut to the title is a
    match on type. On the title it stands over the lesson's name. The second carried object is
    the note.
77. **One bead is "the note" for the whole film**: the tune's first note, the title's bead, the
    promise's glide, the recall's hop, the siren's head, the climbing note, the head on the
    guide. It gives every cut from S1 to S5 something that keeps its identity.
78. **The chart is the column's own two octaves, with no note names**, not the page's window of
    32 semitones with named C and A lines: no line of the film names a note, and the wider
    window makes the hill a quarter smaller.
79. **The camera**: eight pushes, each onto one thing; six return by a pull, two by a matched
    cut (`act4`, `recap`). Every slow push is sized so its slowest frame corner travels more than
    8 px a second (Lesson 6, call 115), which rules out 3 % "settle" pushes: none is planned. The
    viewer's window ends on a slow pull, so its last 2.0 s are not a hold.
80. **Chapter 2**: the key is three entries in one row in the shelf, each stroke at three times
    its size; the lips, the side view, both, then the open question share one workbench panel
    under the hill's falling side, where no siren passes. A loupe that rode the head was
    considered for the strokes' texture and not taken: the key's samples and a 10 % push carry
    it, and a still at a phone's width decides whether the push goes to 12 %.
81. **Chapter 4**: the gauge's bar lies over the space beside the column and the trace is drawn
    under it on the bar's own axis, so one hairline ties the fill's end to the newest dot. The
    tessitura chip stands left of the bar's "less" end, over the column's top: under that end is
    the chart, and a chip hung there would sit at a height on it. The mix-up card holds one
    figure, the chapter's own chart shrunk once.
82. **Chapter 5**: six bars 216 px wide at a pitch of 252 px, because "Mezzo-soprano" measures
    255 px at 36 px and must clear the Soprano bar; the names stand over the bars. The bands and
    the two singers swap places by shrinking to the side, so one subject fills the frame at a
    time. The mix-up card's column becomes the first bar.
83. **The turn**: the guide is 25 plain lines and a hill at three heights (Merc's, Tavi's twelve
    lines up, the viewer's six lines up); the care card is narrow from the start, so it stays
    whole beside the guide at 1.5x; the four answers take three rows with one line slot under
    them; the doctor lines stand at 516 to 816 where the care card stood, and the guide dims
    under them.
84. **The recap and after**: the guide's 25 lines become the recap chart's field by a matched
    cut; card 3 is the bar alone; Merc crosses the floor in the 1.6 s before b53; the rest card
    lands first, top right, then the practise card, left; four of its glyph's five dots carry to
    the tease's claps.
85. **Chapter cards come in from the cut + 0.05 s** (Lesson 6: the mark + 0.22), because the
    leads are 2.2 s (LEAD-ANSWERS 35): each stands whole for about 1.0 s.
86. **The board's checks ran inline**, on `tools/board_lib.py`'s measured type: 61 stills at
    12 px and 133 landings, 0 failures (STORYBOARD § Build checks). `tools/board-geom.py` and
    `tools/board-sweep.py` were not written: the brief for the board names neither. One still
    was taken to place frame 0: `review/storyboard-00/l6-draft03-tease-524.60.jpg`, a frame of
    Lesson 6's draft 03.
87. **`assets/scenes.js` and the root were not regenerated**: the board keeps the script's
    fourteen scenes and their first cues, so `tools/gen-root.py`'s table is unchanged, and
    `check` stands as the last script pass left it (`review/draft-3/check.log`, 0 errors).

## The storyboard, v2 (3 December 2026; critic 01's ONE MORE PASS, LEAD-ANSWERS 56 to 76)

The director's calls are LEAD-ANSWERS 56 to 76 and are not repeated here; STORYBOARD's top table
says where each is met. These are the fix round's own decisions in meeting them. v1 is kept in
`review/storyboard-01/before/`. Where they differ, these replace 79, 80, 82, 83 and 86.

88. **The board is held as data** (LEAD-ANSWERS 46): `tools/board-geom.py` holds every place,
    label and stroke and checks 60 stills, and 67 moves and pulses on every 60 fps frame (7,016
    frames); `tools/board-sweep.py` holds every label and every other event and makes six
    checks, two of them against STORYBOARD's own rows (each landing's time is in its row; each
    word a row keys a time to is that word's time on the board clock). Both pass. A number is
    changed in the tool first, then in the documents.
89. **The essential labels are 48 px by moving the drawings, not by shrinking the room**: F-col
    is 1.3x about (200, 660), which leaves the column's left 200 px for its two words; P1 and PR
    stand 60 px further right and 40 px narrower (the column x 360 to 580, the field x 580 to
    1660); the slow pushes at `siren` and `siren-trill` are about points left of the chart's
    middle, so "the ends" stays inside x 120; "Mezzo-soprano" is set in two lines; the four
    answers stand in one row once the guide is hidden.
90. **The column's zones are a state** (full, dim, plain), so that call 70 is met by the drawing
    and not by placing every term afresh: plain from the title to the chart's opening; dim, with
    the words hidden, from the cold open's pull (call 70's own fallback, since no place by Merc
    is clear of the foot end's height).
91. **Every silence of 0.3 s or more outside a pause has an event, and the idle is not one**
    (LEAD-ANSWERS 59). Most are draws and lights started in the breath before their word. Three
    are object moves no call names: the note's wander in 3b, the head's silent glide in 11a
    (chrome, before either model), and a reading line under the doctor lines. A host's breath in
    before a sung sound counts as a move. The drift in 7d rests 0.25 s a visit, not 0.7 s.
92. **Six pushes** (LEAD-ANSWERS 68), and no label inside any move of 2.2 s or less: 8g pulls on
    "near" and lands its kind line after it; 11g merges the two hills before its push; the cold
    open's beads slide after its push. The three slow pushes carry nothing but their sound's
    own line.
93. **Chapter 2's workbench has two sizes.** Small, it stands at x 1240 to 1700, y 524 to 700,
    clear of the hill at F-listen; it grows about its lower-right corner to x 700 to 1700, y 220
    to 700 while the chart is dim, and its type is 36 to 44 px there.
94. **Chapter 4 holds 20 words** by landing "least" on its own word in `b21` and by bringing the
    slice back without its number, whose nine steps light instead; the number comes back on the
    mix-up card. That card's figure stands 140 px right of v1's, so the tune's label fits left of
    its column at 48 px (right-aligned x 744, not call 69's x 604, which would start outside the
    card). The hairline stops at the field's top line, and a 6 px tick marks the fill's end.
95. **Chapter 5**: six outlines step out of the column and it fades (LEAD-ANSWERS 71); her two
    tags land together once the outlines have passed (261.71); the bands leave while the two
    singers stand, and come back in place; the singers' bars are 260 px wide and their labels
    40 px.
96. **The turn**: six rings of r 18, each drawing round over its own condition; every hill on
    the guide is the "ng" pair (two 2 px lines 8 px off the path, the head of r 7 between them);
    the tag is a world label in the guide's top left corner; F-sing holds to the window's end
    while the head rests and fades; after the pull the guide is hidden and the feel block is
    centred, the doctor lines as four centred lines; the noticing line stands left of the guide
    and is carried across the `recap` cut.
97. **The recap and the cards**: the first answer lands in two parts on its words; card 3's bar
    draws only after the chart has faded; her guess stands under the bar; the two cards get an
    outline that lights once where v2 first had a rule under each eyebrow, since a rule there
    would stand within 12 px of type.
98. **FACTS**: its four picture notes that said "dashed hill" now say the "ng" pair in chrome
    (LEAD-ANSWERS 65); no source fact changed. `KIT-HYGIENE.md` is unchanged: the calls' needs
    are new modules of this film (STORYBOARD § For the kit step). `assets/scenes.js` and the
    root are unchanged, so `check` was not run again.

## The storyboard, v2.1 (3 December 2026; critic 02, the last; LEAD-ANSWERS 82 to 96)

A short pass on rows and numbers, with no restructuring; the calls are not repeated here.
STORYBOARD's top table says where each is met. v2 is kept in `review/storyboard-02/before/`. The
board is final for the build.

99. **The reading line** (call 87) runs linear in time over each doctor line, from its first
    word to its last; between two lines the finished line's reading line fades until the next
    line's first word (0.46 s, 0.73 s, 0.50 s), so nothing stands still there either. Its
    stretch under "see a doctor", and the whole of line 4's, stays as the underline: no second
    stroke shares its row.
100. **Each small cover has a light on a large thing with it** (call 87): the column's 25 lines
    (62.85), the folds' outline (70.85), the column's outline (170.91), the hill between her two
    rings (355.55), the whole hill (374.41), the filled capsule's outline (437.60), the rule
    under the practise card's title (518.05), that card's outline (520.60), and the grid's beat
    columns with each pair of dots (539.39 to 541.54). Two more lights cover the silences the
    calls' own changes opened: the outlines of "Easy" and "Workable", in turn (439.65), since
    "rest before you sing again" now holds to 441.00; and a light along the field's lines as
    they settle (452.60), since the two carried lines now leave by 452.30.
101. **The head has a table of its own** in HANDOFFS (call 89): where it comes up, travels and
    fades on each of the five hills. It is r 5, 2 px clear of each line of the pair.
102. **The one bar is x 700 to 1220** (call 91), the two singers' halves under their own tags;
    the pills move to x 1280 and chapter 5's two labels to x 1260. It fits, so call 91's
    exception clause does not apply as written; but one bar cannot fill 60 % of the width (47 %
    with its pills, 56 % with its labels, 38 % under the recap's question), and the board lists
    those three beats as exceptions all the same.
103. **The fill table is honest about two more beats** (call 94): the grown workbench without the
    key (52 %, 54 %, the panel at call 60's size) and the feel block without the doctor lines
    (62 %, 28 %). With v2's three, that is eight exceptions, in STORYBOARD § Open for the
    director, 1.
104. **The column never moves under card 05** (call 88): it stays at the card's place, its
    outline comes up there, and the six outlines step out from there, 0.4 s each, 0.18 s apart,
    changing shape from the card's 174 by 336 px to a band's 216 by 288 as they go.
105. **BRIEF**: its four stale phrases are changed in the six places they stand, and one line
    under "# Brief" says that the board and LEAD-ANSWERS win on picture details. FACTS is not
    touched in this round.

## The hosts' passes on the scratch clock (3 December 2026; the brief `briefs/l7-film-merc.md`)

The passes, their chunks, their render times and how a scene places them are in `merc/PASSES.md`
(generated); the tools' changes are in `tools/CHANGES.md`. What was decided in making them:

106. **Three performances, as the board has them, at 30 fps on the scratch clock**: the m01 pair
    (frame 0 to the board's 46.00), then m-blue and m-orange from the leaps (`title` + 2.745; on
    the 30 fps grid 49.267, 0.017 s after the board's 49.25) to 0.1 s past the film's end, each in
    thirteen chunks, one a scene from S2 on, at 300 but S14's at 400. **The pin is Lesson 6's,
    unchanged**: Chromium build 1243, Playwright 1.63.0 and the bundle built at `b5ddaf2d7`
    (`assets/merc-lib/BUILD.json` is the same file as Lesson 6's, sha256 and all).
107. **A siren is ridden with the renderer's `ride`** (LEAD-ANSWERS 50), the voice on the siren's
    own path (FACTS 102) in 360 entries of a sixtieth of a second, each a fractional MIDI number,
    so the renderer's glide reading sees the true slope (3.2 semitones a second). What `ride`
    does with it is lean the body: forward up the rise, upright after the turn, back down the
    fall, with one fan of rings from the front of the face. **It does not raise the body with
    the pitch**, which is how STORYBOARD § The hosts' performances words it; the bundle's `reach`
    does. `ride` stands, as the call and the brief name it; the choice is an open question in
    the step's report.
108. **The mouth while riding is one for a render** (the renderer's `glideMouth` is a mount
    option): the hum's closed smile for the "ng" sirens, and the open O for the siren on "oo",
    which is S5's own chunk of m-blue (`tools/merc-pass.mjs` reads a chunk's own mouth). The lip
    trill keeps the closed smile: the renderer's `buzz` mouth would need S6 in two renders, and
    S6 holds the "ng" too. The chunks either side of S5's still join byte for byte
    (`merc/review/joins.md`): nothing but `ride` reads the mouth.
109. **The breath in before a sung sound is the mouth's small o for 0.3 s**, in `sing`, with no
    arcs; the sound's arcs fade in from its first frame. It is Lesson 6's breath at this board's
    length. **The body does not rise** (1 drawn px at most): `sing` lifts the body only with a
    pitch above the note, which also leans it and shuts its eyes.
110. **`breathe` is the idle's own breath, placed.** Merc's `idle` starts on the pause's first
    frame (his line ends there), so his breath rises from it; Tavi's is cued 2.25 s before, so
    hers is at its lowest as the pause starts and near its highest as it ends. Both stay `idle`
    with no arcs, as every pause is. The rise is small (the measured numbers are in the step's
    report).
111. **Where a host is turned is a track of the pose bias**, eased over 0.3 to 0.4 s a turn: the
    subject by default; the viewer (Merc through b31; both through b38 and `breathe`); the guide
    (Tavi from b29's fourth second to the end of S10 and through `model-merc`; Merc through
    `model-tavi`; both from b38a through `turn`); and Tavi's six looks to the care card on the
    rings' fills, 0.2 s to it, 0.5 s on it and 0.2 s back to the guide. The angles are in
    `tools/merc-shots.py` (`VIEWER`, `GUIDE_T`, `GUIDE_M`, `CARD_T`).
112. **In S1 Merc is rendered turned to screen left**, toward the column (the board; a pass of
    his is never mirrored), and turns to Tavi while she talks. Tavi's turn from the column to
    Merc (0.15 to 0.55) is a further turn of the head and the eyes coming down from the column
    (`COLUMN_T` to `MERC_T`); she turns back to the column for `predict` and the tune. Lesson
    6's last tease frame has Merc turned to screen right, so the two films' frames differ by his
    turn; the board's "both turned toward it" stands.
113. **Tavi does not `listen` to b38 or b38a**: she is turned to the viewer and then to the
    guide, with Merc (11g to 11i), and a `listen` leans her to him with one eye shut.
114. **`climb` and `band-notes` have no singer**: both hosts idle through them with no arcs,
    their eyes held on the drawing as beside a host who sings.
115. **The pauses.** Every pause of the script is checked frame by frame: `idle` (or a leap or a
    hop placed in it) and no arcs. A talker's arcs are out by a pause's first frame and do not
    come back before its last (`breathe` and `break` end as a line starts). In `turn` the idle's
    glance away is cancelled, so both stand still, turned to the guide. The hops are in the
    silence before b53 and overlap `break`; the 0.10 s between hop 2's end and b53 joins b53's
    talk, the mouth shut until its first word.
116. **Fix round 01 (LEAD-ANSWERS 101 to 119): frame 0 and the hosts' small ones.** Decision 112's
    frame 0 is replaced: m01-blue starts on Lesson 6's own last turn (its `m-blue-s13` at its last
    frame: yaw 0.32, lookX 0.35, lookY 0), turned to Tavi, and holds on her through `o1`; he turns
    to the column only for his own lines. Tavi is unchanged at frame 0 and turns to her way out
    (screen right) from `o2`'s end over 0.3 s, sliding out facing it. A talker's arcs are out by
    the first frame of the breath before a sung sound (decision 109's breath; 115's rule for a
    pause, now for a breath too). Measured against Lesson 6's draft 03 at 524.60: both hosts'
    boxes within 3 px and their eyes on the same side, within 0.1 px (`lab/kit-frame0/COMPARE.md`).
117. **The lip trill is `buzz`, the "ng" the closed smile, in one S6 chunk rendered in three
    parts** (decision 108's limit lifted): closed to pass frame 2082, `buzz` from 2083, closed
    from 2423, each part its own mount pre-rolled to the frame before it, one WebM. The boundary
    before the trill is byte for byte. The one after it cannot be with the pinned renderer: a
    `buzz` mount runs the body's ripple phase about eight times faster through the trill, and
    the ripple has only his 0.73 s silence after it to settle, so the boundary sits on that
    silence's last frames, where the two mounts differ by 1 level on 1 to 3 px.
118. **The hops are carried on an arc and drawn without the renderer's dotted trail.** The scene
    adds `L.HOSTS.hopLift(size)` (93.7 px at 300) to the renderer's own 26.3 px root lift, an
    apex of 120 px at the feet, both peaking half-way through the 0.41 s in the air; the carry is
    a constant speed easing into the landing over 0.1 s. S12's chunk of m-blue turns the `dots`
    light slot to 0; the echo trail stays (its slot dims it but cannot remove it).
119. **Fix round 02 (LEAD-ANSWERS 128): the floor light under a lifted host is the kit's (way b).**
    The pinned renderer's hop and leap heights are constants (`sim-choreo.ts` at `b5ddaf2d7`:
    gravity 9.6, the hop 0.41 s in the air with a root apex of 0.2017 units, the celebrate 0.43 s
    and 0.22), and no mount option or look changes them, so way (a) needs a renderer change the
    pin forbids. The pass frames a scene's lift shows (m-blue-s02 and m-orange-s02 frames 5 to
    17, m-blue-s12 13203 to 13215 and 13223 to 13234) are rendered with the floor's light slots
    at 0, and the kit draws the renderer's own floor light formula on the room's floor at the
    whole height (the root's and the scene's lift), from the uniforms the pass records
    (`L.HOSTS.floorLight`). Every other pass frame is byte for byte as before; in the air the
    kit's light equals the renderer's within 1 level in linear light. At a hop's top the light
    stays on y 840 at 1.31 times a standing pool's peak, where the raw pass carried it 93.5 px
    up at 2.88 times. The one residue: on the frames within about 45 px of the floor the kit
    lays the pool under the pass's own halo, which adds in sRGB where the renderer adds in linear
    light, so a few pixels by the feet read up to 27 to 37 levels brighter (p99 17); in the
    clips the floor band by the feet moves 5.3 levels for one frame at take-off and 0.8 at the
    landing switch.
120. **The hops' carry ends at touchdown (LEAD-ANSWERS 129).** `L.HOSTS.hops` carries Merc at a
    constant 1439 px/s over the 0.41 s in the air, from 110 to 700 and from 700 to 1290, and
    nothing moves him along the floor after it (decision 118's 0.1 s ease into the landing is
    gone). The leaps keep `L.carry` (a 0.1 s settle after touchdown, 31 px): the call names the
    hops only.
121. **The workbench (LEAD-ANSWERS 130, 131).** The `b13` panel grows with nothing in it: the lips
    and "brrr" leave by 126.75 and the side view draws on at its grown size from 127.50 to
    128.90. The drawings scale about `L.BENCH.PIVOT` (1732, 764), computed from the kit's boxes
    as the point that centres `b14`'s pair in the grown panel (the side view 792 to 1192, the
    lips 1248 to 1608, both y 310 to 610); "partly closed" is centred at 1200 under the two.
122. **Chapter 1's marks leave before "never the whole range" lands (LEAD-ANSWERS 136).** "no
    steps" leaves on "a" (94.95 to 95.25) and "turns round here" on "siren" (95.12 to 95.42),
    each up and fast, before the plate lands on "whole" (96.84). The hatched ends' one light
    moves from "never" (95.69) to "range." (97.195 to 97.945): left on "never", the picture held
    still 0.59 s after the leaves; on "range." the longest hold is 0.49 s, in the pause after it.

## Draft 1's questions for the director (answered: decision 38)

Each had a recommendation, and draft 1 followed it. The answers are `LEAD-ANSWERS.md` 2 to 10.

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
