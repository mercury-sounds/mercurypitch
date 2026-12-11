# One-off for the last round, after script critic 02 (applied once; not for re-running): the
# director's calls 16 to 23 in tools/script-draft.py's picture notes, FACTS.md and BRIEF.md.
# Kept beside the reviews as the record of what the round changed in those files.
import re

def load(p):
    return open(p).read()

def sub(s, old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:70])
    return s.replace(old, new)

def fact(s, n, text):
    m = re.search(r'^%d\. \*\*.*?(?=^\d+\. \*\*|^## )' % n, s, re.S | re.M)
    assert m, n
    return s[:m.start()] + text.rstrip('\n') + '\n' + s[m.end():]

def row(s, start, text):
    m = re.search(r'^%s.*\n' % re.escape(start), s, re.M)
    assert m, start
    return s[:m.start()] + text + '\n' + s[m.end():]

# ------------------------------------------------------------------ tools/script-draft.py
p = 'tools/script-draft.py'; s = load(p)
s = sub(s, '''On Merc\\'s rule the letters come up under two moves, the page\\'s own Notice: A to G under "lit-tle star", "next letter: a step", and C (D E F) G under the leap, the three letters it passes ghosted between its two beads, "skips three: a leap". "step" and "leap" come back from the four words here, and under every number its word lands, "leap", "step" or "same". Last, the tallies: "1 leap · 6 steps · 6 repeats".''',
        '''On Merc\\'s rule two letter strips come up: F to E under "I won-der", the step just heard, its two letters side by side, and C (D E F) G under the leap, the three letters it passes ghosted between its two beads (the page\\'s own Notice). Three words land, once each, each on one move of its kind: "step" on F to E, "leap" on C to G, "same" on a repeat; the other ten moves keep their numbers and take no word. Last, the tally: "1 leap · 6 steps · 6 repeats". Nothing else lands in these seven seconds.''')
s = sub(s, '''On Tavi\\'s "That was six up" the cold open\\'s slide replays small beside it, "+6".''',
        '''On Tavi\\'s "You moved the tune six up" the cold open\\'s slide replays small beside it, "+6".''')
s = sub(s, ''' "5 of 7 notes the same", "every up and down the same". The predict:''',
        ''' "5 of 7 notes the same", "every up and down the same": both labels stay up through the reveal, which no longer says them. The predict:''')
s = sub(s, ''' The study is a card, read while Merc says its one clause: "one study · familiar folk tunes · rhythm kept, ups and downs kept · new sizes: recognised less often than with the sizes kept", and small, "Dowling and Fujitani, 1971".''',
        ''' No study card: the study is in the description.''')
s = sub(s, '''and the fifth sounds, its two beads lighting. A second row waits''',
        '''and the fifth sounds, its two beads lighting. Over the board, as its heading, the advice the voice no longer says: "hear a leap: which tune starts that way?". A second row waits''')
s = sub(s, '''"rest before you sing again", "enough singing for today", and for both of those, "just listen to the next one".''',
        '''"rest before you sing again", "enough singing for today", and under both of those, "either way: just listen to the next one".''')
s = sub(s, '''After it "How did that feel?" comes again, the four answers lit with their lines and the doctor lines at full size through a 1.5 s hold (`feel`). Last, "one tune · two starting notes"''',
        '''After it "How did that feel?" comes again, the four answers lit with their lines through a 1.5 s hold (`feel`); the doctor lines grow to full size on "uncomfortable" and hold there to the cut, through the hold and Merc\\'s last line. Last, "one tune · two starting notes"''')
s = sub(s, '''and the address large, "mercurypitch.com/pitch-training"; one short line under it,''',
        '''and the address large, "mercurypitch.com/pitch-training", with "then tap Interval Trainer" under it; one short line,''')
s = sub(s, '''and beside it Leap, "For your ear · no singing", "mercurypitch.com/ear-lab, then tap Shape, then Leap". What else the page\\'s card says (four of its six intervals are this lesson\\'s; it wants each note in the octave it plays) goes in the description.''',
        '''and beside it Leap, "For your ear · no singing", "two notes: name the interval", "mercurypitch.com/ear-lab, then tap Shape, then Leap". What else the page\\'s card says (four of its six intervals are this lesson\\'s; it wants each note in the octave it plays) goes in the description, and so does the study.''')
s = sub(s, "'Draft 2, 20 November 2026, after script critic 01 and the director\\'s calls. Generated from `script.json`',",
        "'Draft 3, 20 November 2026, after script critics 01 and 02 and the director\\'s calls. Generated from `script.json`',")
open(p, 'w').write(s)

# ------------------------------------------------------------------ FACTS.md
p = 'FACTS.md'; s = load(p)
s = sub(s, '''facts file, draft 2, 20 November 2026, after script critic 01 (`review/script-01/REPORT.md`) and
the director's calls on it (`LEAD-ANSWERS.md`). Draft 1 is kept in `review/draft-1/`. Draft 2 adds
no fact number: it rewords 84 to 94 where a line or a picture changed, and adds two sounds and two
pauses to 82 and 83.''',
'''facts file, draft 3, 20 November 2026, after script critics 01 and 02 (`review/script-01/` and
`review/script-02/REPORT.md`) and the director's calls on each (`LEAD-ANSWERS.md`). Drafts 1 and 2
are kept in `review/draft-1/` and `review/draft-2/`. Draft 2 added no fact number: it reworded 84
to 94 where a line or a picture changed, and added two sounds and two pauses to 82 and 83. Draft 3
adds none either: it takes the study and three part-lines out of the voice (calls 16, 23), moves
the pad out of every hold where the viewer judges (83, call 18), and rewords 88 to 91 and 93.''')
s = sub(s, '''line takes a letter (b3a, b40a, o12a), and a dropped id (o3, o13) is not reused.''',
        '''line takes a letter (b3a, b40a, o12a), and a dropped id (o3, o13, b24, b29a) is not reused.''')
s = row(s, '| 13 |', '| 13 | Ear Lab\'s Leap labels its answers P4, P5 and P8 (and m2 and M2, which the film does not show) | s09\'s board and brackets ("P5 · 7"), on screen only |')
s = row(s, '| 31 |', '| 31 | Why these anchors: "Twinkle" carries the fifth, "Auld Lang Syne" the fourth, Lesson 1 the octave | b29, b30 to b32; s09\'s board heading, "hear a leap: which tune starts that way?" |')
s = row(s, '| 34 |', '| 34 | Familiar tunes that kept their rhythm and contour but not their sizes were recognised less often than ones that kept the sizes too | not in the film since draft 3: the study goes to the YouTube description, in the page\'s words (89). b47\'s "the sizes count too" rests on the swap the film plays (37) |')
s = row(s, '| 37 |', '| 37 | The swapped version, C4 C4 D4 D4 A4 A4 G4: five notes kept, every up and down kept, two gaps changed (2 where the tune has 7, 7 where it has 2) | b20 to b23, o10, b46a, b47; `compare`, `swapped`, `swapped-q`; s08 |')
s = row(s, '| 45, 46, 46a |', '| 45, 46, 46a | mercurypitch.com/ear-lab; Leap plays two notes, going up or down, and the viewer names the interval; on the web it is under Shape | b51 (its name, and that it needs no singing); s12\'s card ("two notes: name the interval", "then tap Shape, then Leap") |')

s = fact(s, 83, '''83. **The bed and the silences (a specification for the sound round).** A quiet open fifth on C,
    C3 130.81, G3 196.00 and C4 261.63 Hz, Lesson 2's pad on this film's home note, only in the
    eight act transitions (`act1` to `act5`, `sing`, `recap`, `next`) and under five pauses in
    which the viewer judges nothing by ear: `hook`, `q0`, `q1`, `break` and `card`. Everywhere
    else it is silent: under every line and every sound, and in twelve pauses that keep only the
    room tone.
    - Nine are the holds where the viewer judges: `predict`, `q-jumps`, `q-slide`, `predict2`,
      `q-auld`, `rest`, `feel`, `q2` and `q3`. The pad's own notes are a fifth (C3 to G3) and a
      fourth (G3 to C4), so under `q-auld` and `q2` it would sound the very intervals the viewer
      is asked to tell apart, and under the others it would set C as a home to judge against
      (script critic 02, item 3; the director's call 18: room tone, never the pad, in every hold
      where the viewer judges).
    - `lift`, where the line slides between the tune from C and the tune from F♯: the page plays
      the two with nothing between them.
    - `turn-d` and `turn-f`, where the viewer sings alone, as the page's guide sweeps in
      silence.

    Room tone runs under the whole film. The title and end stings are Lesson 1's chimes
    | MASTER-PLAN D9; PRODUCTION-PIPELINE § 3; L5 film FACTS 81; LEAD-ANSWERS 6 and call 18
    | design; arithmetic (G3 is 7 semitones over C3 and C4 is 5 over G3); checked by ear in the
    sound round, since no one has heard it. Draft 2 had the pad under eight of those nine holds
''')
s = sub(s, '''88. **Chapter 3, the slide.** o7 is Tavi's what-if, "That was six up. Does it hold anywhere: up
    four, or down?": it builds on the cold open where draft 1's "Won't the gaps stretch?" asked
    again what Merc had answered there (critic 01, item 6).''',
'''88. **Chapter 3, the slide.** o7 is Tavi's what-if, "You moved the tune six up. Does that work
    anywhere: up four, or down?": it builds on the cold open where draft 1's "Won't the gaps
    stretch?" asked again what Merc had answered there (critic 01, item 6), and since draft 3 it
    says what was moved, because by ear draft 2's "That was six up" pointed at a moment two
    minutes back (critic 02, item 4).''')
s = fact(s, 89, '''89. **Chapter 4, the swap and the mix-up.** o9 is Step 4's heading with chapter 1's word after
    it. b20 is Step 4's predict, shortened: "This version keeps every up and down, and five of
    the seven notes. But its two rises swap sizes." (the page: "keeps five of the first line's
    seven notes and every up and down. But it swaps the sizes of its two rises, the leap and the
    step up."). b21 says what will play and asks the predict, over a 2.0 s hold (`predict2`).
    `compare` plays the tune, then the swapped version, as the page's reveal waits until both
    have been heard. b22 is the reveal without its restatement, "It changes: the first rise is
    now two semitones, and the second is seven." (the page's "Five notes match, and every up and
    down, but" repeats what b20 said 25 s earlier, and both labels are still on screen); b23 is
    the page's next sentence, word for word. Under the Yes pill the picture carries the page's
    kind line ("Most notes did match, so "yes" was a fair guess"). Then `swapped` plays the
    swapped version again, alone, its two traded gaps lighting as they sound. The study (34) is
    not in the film since draft 3: its clause and its card went for length (the director's call
    16), and it goes in the YouTube description in the mix-up card's own two sentences ("In one
    study, people heard familiar folk tunes that kept their rhythm and their ups and downs.
    Versions with new sizes were recognised less often than ones that kept the sizes too."). o10
    is Tavi's re-explanation of the card's evidence ("change every note but keep the intervals,
    and it's still "Twinkle". Keep five notes but swap two intervals, and it isn't.") and her
    conclusion as a question. b25 opens "Right.", because she is right; it then names the mix-up
    as the thing she has just left ("Thinking of it as a list") and gives the card's "Why it
    seems right", word for word; b26 is its better idea, word for word. Merc never says "most
    people think" (the lesson has no data for that) | LESSON.md, Step 4 and Quick check 4;
    LEAD-ANSWERS, calls 2, 4 and 16 | carried
''')
s = fact(s, 90, '''90. **Chapter 5, the names.** o11 is Step 5's heading. b27 is Step 5's first two sentences. b28
    is "Seven semitones make it a perfect fifth." (11, 12): Step 5's "a fifth of seven semitones
    is a perfect fifth" was heard as a fraction (critic 02, item 8), and the quiz's own feedback
    says it this way ("seven semitones make it perfect"). o12 is her question, answered in
    sound: b29 names the fifth's anchor (22, 31) and `fifth-2` sounds it at once. Step 5's
    advice, "hear a leap, and ask which tune starts that way", is the board's heading since
    draft 3, not a line (call 16). b30 turns Step 5's Notice ("both leap up, and the fifth is a
    tone wider") into a question by ear, with `auld` and a 1.5 s hold (`q-auld`), the fifth 6 s
    behind it. o12a is Tavi's guess after the hold, "Narrower?"; b31 confirms it: C, D, E, F are
    four letters (10), five semitones make a perfect fourth (11, 25). `fourth-fifth` then plays
    the two leaps side by side from one C, so the tone between them is heard. b32 is the board's
    octave row (11, 19) and `octave` its two notes, sung by Merc and then Tavi, as in Lesson 1's
    film. The board has three rows in the film; the page's rows for the tone and the semitone
    stay on the page | LESSON.md, Step 5 and Quick check 2; LEAD-ANSWERS, calls 3, 9, 16 and 23
    | carried
''')
s = sub(s, '''    - b39 asks the page's "How did that feel?", says Effortful's line word for word and
      Uncomfortable's without its "Thanks for saying so." (59), and now ends "and just listen to
      the next one", so a viewer who rests is told what to do with the second version. The page
      puts the guide away after either answer (59; REQ-GVC-021); a film cannot, so it says so.''',
'''    - b39 asks the page's "How did that feel?", says Effortful's line word for word and
      Uncomfortable's without its "Thanks for saying so." (59), and ends on a sentence of its
      own, "Either way, just listen to the next one.", so a viewer who gave either answer is
      told what to do with the second version. In draft 2 the words hung on "Uncomfortable?"
      alone, and by ear "Effortful" was not told to listen (critic 02, item 2; call 17). The
      page puts the guide away after either answer (59; REQ-GVC-021); a film cannot, so it says
      so.''')
s = sub(s, '''      the four answers with their own lines and the doctor lines at full size stand through a
      1.5 s hold (`feel`).''',
'''      the four answers with their own lines stand through a 1.5 s hold (`feel`), and the
      doctor lines, at full size from "uncomfortable", hold to the scene's cut, about 10 s on
      the scratch clock (critic 02, item 7; call 22: draft 2 gave their second showing 6 s).''')
s = fact(s, 93, '''93. **The practise card and the rest card, in two beats.** First, Interval Trainer alone: b48 is
    the card's first sentence after "Practise it."; b49 is "Free:" and the address, which is
    large on screen with the page's "then tap Interval Trainer" under it, restored in draft 3
    because the address opens the Exercises tab, not the drill (44; critic 02, item 5; call 20).
    One short line, on screen only, is the voice-range step, "First set your voice range:
    Settings › Singing Voice Range" (42). Small, at the card's foot: the first-visit line (96)
    and the card's care line, word for word ("Sore, hoarse or unwell today? Just listen along.
    Sing at about speaking volume, and stop immediately if anything feels uncomfortable."). Then
    the second beat: b50, the rest card ("Rest today", "Interval Trainer will be here when your
    voice feels comfortable") after a question that says whom it is for, the page's own
    condition (after "Effortful", "Uncomfortable" or "Just listen today") in Lesson 5's film's
    form; and b51, "For your ear, try Ear Lab's Leap. It needs no singing." (59: Leap needs no
    voice; it has no microphone), shortened in draft 3 (call 16), with what Leap does in type
    ("two notes: name the interval", 46) and "Free: mercurypitch.com/ear-lab, then tap Shape,
    then Leap". The YouTube description carries the lesson's page first (LEAD-ANSWERS 4), both
    links with `?lesson=06`, the rest of the page's card ("Four of its six intervals are this
    lesson's: the tone, fourth, fifth and octave."; "It wants each note in the octave it plays,
    not an octave away") and, since draft 3, the study (89). A film cannot know which ending a
    viewer had, so it gives both cards | LESSON.md, Wrap, Practise it; L5 film FACTS 89;
    LEAD-ANSWERS, calls 7, 16 and 20 | carried
''')
s = row(s, '| b39 (changed) |', '| b39 (changed, drafts 2 and 3) | "How did that feel? Effortful? Keep it gentle: rest before you sing again. Uncomfortable? That\'s enough singing for today: rest your voice. Either way, just listen to the next one." | "How did that feel? and its endings", asked after the first version so discomfort is caught there (59). Changed: its last sentence, "Either way, just listen to the next one.", tells a viewer who gave either answer to listen, since the film cannot put the guide away as the page does. "Thanks for saying so." is dropped |')
s = row(s, '| b51 |', '| b51 (changed, draft 3) | "For your ear, try Ear Lab\'s Leap. It needs no singing." | "Leap has no microphone, so the rest card still offers it" (59). Changed: shortened; what Leap does is in type on the card. "It needs no singing." is the film\'s |')
s = sub(s, '''| The doctor lines (on screen) |''', '''| The doctor lines (on screen; changed, draft 3) |''')
s = sub(s, '''not voiced, as in Lesson 4's film (LEAD-ANSWERS 3); full size through `rest` and `feel` |''',
        '''not voiced, as in Lesson 4's film (LEAD-ANSWERS 3); full size through `rest`, and again from b40a to the scene's cut (draft 3: to the cut, not only through `feel`) |''')
s = sub(s, '''- The study card names what was compared and gives no rates: the source's abstract gives the
  order and a chi-square, not percentages (34).''',
'''- The film shows and says nothing of the study since draft 3. In the description it is the
  page's two sentences, which name what was compared and give no rates: the source's abstract
  gives the order and a chi-square, not percentages (34).''')
s = sub(s, '''second line as a sung exercise; the study's full sentence (on its card instead); Step 3's''',
        '''second line as a sung exercise; the study, clause and card (in the description instead);
  Step 5's "hear a leap, and ask which tune starts that way" as a line (the board's heading
  instead) and its "The number of semitones gives the rest of the name"; Step 3's''')
open(p, 'w').write(s)
print('script-draft.py and FACTS.md: draft 3 applied')
