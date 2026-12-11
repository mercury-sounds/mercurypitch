# One-off for the last round, second part (applied once; not for re-running): BRIEF.md,
# DECISIONS.md and tools/CHANGES.md after the director's calls 13 to 23.
import re

def sub(s, old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:70])
    return s.replace(old, new)

def note(s, marker, text):
    assert s.count(marker) == 1, marker[:60]
    a = s.index(marker)
    return s[:a].rstrip('\n') + '\n' + text.rstrip('\n') + '\n' + ('\n' if marker.startswith('#') else '') + s[a:]

# ------------------------------------------------------------------ BRIEF.md
p = 'BRIEF.md'; s = open(p).read()
m = re.search(r'^length: .*$', s, re.M)
s = s[:m.start()] + "length: about 9 minutes; 8:50.6 on the scratch clock (script draft 3, local Kokoro), 9:36.7 at Lesson 4's voiced pace (Merc 134 and Tavi 143 words a minute) and 9:09.9 at Lesson 2's (Merc 58 lines and 766 words, Tavi 14 lines and 145 words); the series' target is 6 to 9 minutes (MASTER-PLAN D6), Lessons 4 and 5 run 9:11 and 9:09, and the owner allows up to 10" + s[m.end():]
a = s.index('> Draft 2, 20 November 2026'); b = s.index('# Brief')
s = s[:a] + '''> Draft 3, 20 November 2026, after script critics 01 and 02 (`review/script-01/` and
> `review/script-02/REPORT.md`, each ONE MORE PASS) and the director's calls on each
> (`LEAD-ANSWERS.md`); drafts 1 and 2 are kept in `review/draft-1/` and `review/draft-2/`, and
> DECISIONS 38 to 63 say what changed and why. No third critic follows (the owner's two-turn
> rule): the director checks the diff, then the storyboard starts. When the brief is approved it
> moves to `docs/plans/find-your-pitch/lessons/06-intervals/BRIEF.md`, which then becomes the
> source of truth, as Lesson 2's did. Lesson 6 is a theory lesson, so the vocal coach's gates do
> not bind it, but the director has the coach confirm the sing-along's care, and its lines are
> listed for the coach (FACTS § 3), as the page's are. The page itself is built and is a draft
> until the owner and the coach sign it off.

''' + s[b:]
s = sub(s, '''be here when your voice feels comfortable." and "For your ear, Ear Lab's Leap plays two notes,
  going up or down, and you name the interval. It needs no singing." Small on the card: the''',
'''be here when your voice feels comfortable." and "For your ear, try Ear Lab's Leap. It needs no
  singing." Small on the card: the''')
a = s.index('### Length target'); b = s.index('### Misconceptions')
s = s[:a] + '''### Length target

About 9 minutes. Draft 3 runs 8:50.6 on the scratch clock (local Kokoro: Merc at 151 words a
minute, Tavi at 162). The final voices are slower: at Lesson 4's voiced pace, the latest (Merc
134 and Tavi 143 words a minute, measured by script critic 02 from its captions), the script
runs 9:36.7, and the critic's per-line fits give 9:34 to 9:47; at Lesson 2's pace, 9:09.9. The
owner allows 10:00. Draft 2 stood at 10:05 at Lesson 4's pace, so draft 3 takes the critic's
five cuts (the director's call 16): two part-lines of chapter 4, the Leap line's description,
chapter 5's "hear a leap" line and the study. Speech is 5:58; the film's sounds, pauses and
stings are 1:59, because this lesson is heard: eleven tunes, eight bare intervals and two sung
turns. If the first voiced assembly passes 9:55, DECISIONS 6's remaining cuts go in order (call
13).

''' + s[b:]
s = sub(s, '''   sizes, and is not the tune. It is heard three times: after the tune, alone with its two
   traded gaps lit, and as the recap's last question. One study of familiar tunes backs it, as a
   card and one spoken clause (FACTS 34).''',
'''   sizes, and is not the tune. It is heard three times: after the tune, alone with its two
   traded gaps lit, and as the recap's last question. The study behind it (FACTS 34) is in the
   YouTube description since draft 3, not in the film.''')
s = sub(s, '''open ("That was six up. Does it hold anywhere: up four, or down?"), and the viewer predicts what''',
        '''open ("You moved the tune six up. Does that work anywhere: up four, or down?"), and the viewer
predicts what''')
s = sub(s, '''page's lines for Effortful and Uncomfortable, ending "and just listen to the next one"; the
doctor lines stand at full size for 4 s with no voice;''',
'''page's lines for Effortful and Uncomfortable, and then, for both, "Either way, just listen to
the next one."; the doctor lines stand at full size for 4 s with no voice;''')
s = sub(s, '''version "How did that feel?" is asked again, and then "One tune, two starting notes: that's
transposing."''',
'''version "How did that feel?" is asked again, the doctor lines at full size from there to the
scene's cut, and then "One tune, two starting notes: that's transposing."''')
s = sub(s, '''beats (the director's call 7). The first holds one action: Interval Trainer's name, one voiced
sentence, the address large, and one short line for the voice range, which the drill needs set
(42).''',
'''beats (the director's call 7). The first holds one action: Interval Trainer's name, one voiced
sentence, the address large with "then tap Interval Trainer" under it (the address opens the
Exercises tab, not the drill), and one short line for the voice range, which the drill needs
set (42).''')
s = sub(s, '''the two sentences of the page's card the film leaves out (four of its six intervals; the octave
it wants).''',
'''the two sentences of the page's card the film leaves out (four of its six intervals; the octave
it wants), and the study, in the page's two sentences.''')
s = sub(s, '''  numbers, signed; "C up to G: 7 semitones"; "a tone", "a semitone"; the letters under two moves,
  A to G "next letter: a step" and C (D E F) G "skips three: a leap"; "step", "leap" or "same"
  under every number; "1 leap · 6 steps · 6 repeats".''',
'''  numbers, signed; "C up to G: 7 semitones"; "a tone", "a semitone"; two letter strips, F to E
  under the step just heard and C (D E F) G under the leap; three words, once each, "step",
  "leap" and "same"; the tally, "1 leap · 6 steps · 6 repeats".''')
s = sub(s, '''"2 intervals changed"; the swapped
  line again with its two traded gaps lighting; the study card; the mix-up card's rows and its
  better idea;''',
'''"2 intervals changed"; the swapped
  line again with its two traded gaps lighting; the mix-up card's rows and its better idea;''')
s = sub(s, '''- Chapter 5: "5 letters: a fifth", "7 semitones: perfect", "P5 · 7"; "wider or narrower than a''',
        '''- Chapter 5: "5 letters: a fifth", "7 semitones: perfect", "P5 · 7"; the board's heading, "hear
  a leap: which tune starts that way?"; "wider or narrower than a''')
s = sub(s, '''answers, each with what it leads to, "just listen to the next one" for the two who rest; the
  doctor lines at full size, alone, for 4 s;''',
'''answers, each with what it leads to, and "either way: just listen to the next one" under the
  two who rest; the doctor lines at full size, alone, for 4 s;''')
s = sub(s, '''"How did that
  feel?" again; "one tune · two starting notes".''',
'''"How did that
  feel?" again, the doctor lines at full size from there to the cut; "one tune · two starting
  notes".''')
s = sub(s, '''  turns dashed on the answer; after a clean break, the practise card in two beats: Interval
  Trainer with its address large, then the rest card and Leap.''',
'''  turns dashed on the answer; after a clean break, the practise card in two beats: Interval
  Trainer with its address large and "then tap Interval Trainer", then the rest card and Leap
  ("two notes: name the interval").''')
a = s.index('- Music: none recorded.'); b = s.index('- Sound effects:')
s = s[:a] + '''- Music: none recorded. A quiet open-fifth pad on C (FACTS 83), only in the act transitions and
  under five pauses where nothing is judged by ear (`hook`, `q0`, `q1`, `break`, `card`). It is
  silent under every line and every sound, and in every hold where the viewer judges
  (`predict`, `q-jumps`, `q-slide`, `predict2`, `q-auld`, `rest`, `feel`, `q2`, `q3`), in `lift`
  and in both turns, which keep only the room tone: the pad's own notes are a fifth and a
  fourth, the two intervals the viewer is asked to tell apart (the director's call 18). The
  title and end stings are Lesson 1's chimes.
''' + s[b:]
s = sub(s, '''- Production state: script draft 2, with scratch voices and a scratch clock (`cues.json`,''',
        '''- Production state: script draft 3, with scratch voices and a scratch clock (`cues.json`,''')
s = sub(s, '''Next: the second script critic, the last before the storyboard.''',
        '''Next: the director checks the diff against draft 2 (`review/draft-2/`), then the storyboard.''')
s = sub(s, '''- For the storyboard: chapter 2 puts thirteen numbers and their words on screen, so build them
  in the order the voice names them (the leap, the two steps, then the rest), never together;''',
'''- For the storyboard: chapter 2 puts thirteen numbers on screen, so build them in the order the
  voice names them (the leap, the two steps, then the rest), never together, and under Merc's
  rule land only the two letter strips, three words and the tally (the director's call 21);''')
open(p, 'w').write(s)

# ------------------------------------------------------------------ DECISIONS.md
p = 'DECISIONS.md'; s = open(p).read()
s = sub(s, '''`review/script-01/REPORT.md`), and the ids, files, tools and facts (51, 52). Draft 1 is kept in
`review/draft-1/`.''',
'''`review/script-01/REPORT.md`), and the ids, files, tools and facts (51, 52). Decisions 53 to 63
are draft 3's: the director's calls on draft 2 (53) and on script critic 02 (54 to 61, one a
call; `review/script-02/REPORT.md`), the length (62), and the ids, files, tools and facts (63).
Drafts 1 and 2 are kept in `review/draft-1/` and `review/draft-2/`.''')
s = note(s, "7. **The page's five steps", '''   Draft 3: 8:50.6 on the scratch clock, and 9:36.7 at Lesson 4's voiced pace (62). The critic's
   five cuts are taken (54); the study was one of them. What is left of this list, in order, if
   the first voiced assembly passes 9:55 (call 13): o5 (7 s on the scratch clock); b32 and
   `octave` (7 s); b7 and `shape` (8 s); o8 and b19 (13 s). About 35 s.''')
s = note(s, '26. **A slide is silent', '''    Draft 3: replaced in part by 56. The pad is out of every hold where the viewer judges; it
    stays in the transitions and under `hook`, `q0`, `q1`, `break` and `card`.''')
s = note(s, '40. **Call 2, Tavi is right', '''    Draft 3: b39's last words are a sentence of their own, "Either way, just listen to the next
    one." (55), and the doctor lines' second showing holds to the cut (60).''')
s = note(s, '42. **Call 4, the swap is heard twice', '''    Draft 3: b29a is cut; its advice is the board's heading (54).''')
s = note(s, '43. **Call 5, the cold open', '''    Draft 3: the study is out of the film, clause and card, and goes in the description (54).
    The swap is still heard three times.''')
s = note(s, '45. **Call 7, the practise card', '''    Draft 3: o7 says what was moved, "You moved the tune six up. Does that work anywhere: up
    four, or down?" (57).''')
s = note(s, '46. **Call 8, step letters', '''    Draft 3: "then tap Interval Trainer" is back under the address (58), and b51 is 11 words
    for 22, with what Leap does in type (54).''')
s = note(s, '47. **Call 9, Tavi guesses', '''    Draft 3: the step's strip is F to E, just heard, and only three words and the tally land
    with it (59).''')
s = sub(s, '## Open questions: draft 2', '''## Draft 3: the director's calls on draft 2 and on script critic 02

53. **Calls 13 to 15, on draft 2.** No cut then: the owner allows 10:00, and the second critic
    judged the pace (13). o13a, "A leap?", stays (14). Accepted as done: `q-names` and b18's
    second sentence gone, the doctor lines' 4 s clear once, the card's care line small on the
    card, BRIEF.md brought up to date (15).
54. **Call 16, length: all five cuts taken, in the critic's order.** On the scratch clock:
    - b22, "It changes: the first rise is now two semitones, and the second is seven.": the
      restatement of b20 goes (9.2 s to 5.6 s);
    - b20, "Let's test that. This version keeps every up and down, and five of the seven notes.
      But its two rises swap sizes." (11.6 s to 8.9 s);
    - b51, "For your ear, try Ear Lab's Leap. It needs no singing." (7.7 s to 4.0 s); what Leap
      does is in type on the card;
    - b29a, cut (3.5 s with its gap); "hear a leap: which tune starts that way?" is the board's
      heading;
    - b24, cut with its card (7.8 s with its gap); the study goes to the description, in the
      page's two sentences.
    Together 21.6 s on the scratch clock, and 23.7 s at Lesson 4's voiced pace.
55. **Call 17, either way: taken, `[coach]`.** b39 ends "...rest your voice. Either way, just
    listen to the next one.", so "Effortful" is told to listen too.
56. **Call 18, room tone in every hold where the viewer judges: taken.** `predict`, `q-jumps`,
    `q-slide`, `predict2`, `q-auld`, `rest`, `feel`, `q2` and `q3` keep only the room tone
    (FACTS 83). The pad on C is a fifth and a fourth, the two intervals of `q-auld` and `q2`. It
    stays in the eight transitions and under `hook`, `q0`, `q1`, `break` and `card`. Nothing in
    `script.json` changes: the bed's list is FACTS 83's, for the sound round.
57. **Call 19, o7: taken, in the director's words.** "You moved the tune six up. Does that work
    anywhere: up four, or down?"
58. **Call 20, the card: taken.** "then tap Interval Trainer" is back under the address, on
    screen. It is not voiced: b49 stays the address alone, as call 7 set it.
59. **Call 21, the letter strips: taken.** The step's strip is F to E under "I won-der", just
    heard, in place of A to G, which wraps the alphabet; the leap's is C (D E F) G. Three words
    land, once each ("step", "leap", "same"), and the tally; the other ten moves take no word.
60. **Call 22, the doctor lines' second showing: taken.** Full size from b40a's "uncomfortable"
    to the scene's cut, about 10 s on the scratch clock, where draft 2 gave them 6 s.
61. **Call 23, b28: taken, as the whole line.** "Seven semitones make it a perfect fifth." I
    read the call's sentence as the line, not as a clause swapped into Step 5's sentence: the
    line before it ends "Five letters, so it's a fifth", so the two now run as the quiz's own
    feedback does ("Five letters, C to G, make a fifth; seven semitones make it perfect"), and
    it is 11 words shorter. The page's general clause, "The number of semitones gives the rest
    of the name", is no longer said; "7 semitones: perfect" is on screen. If the director meant
    the clause only, b28 becomes "The number of semitones gives the rest of the name: seven
    semitones make it a perfect fifth." at a cost of about 5 s at Lesson 4's pace.
62. **Length.** 8:50.6 on the scratch clock (530.640 s; 72 lines and 911 words: Merc 58 lines
    and 766 words, Tavi 14 lines and 145 words). At Lesson 4's voiced pace, Merc 134 and Tavi
    143 words a minute, 9:36.7 (9:35.5 at the critic's unrounded rates, 134.4 and 143.3); by the
    critic's two per-line fits, 9:34 and 9:47. At Lesson 2's pace, 9:09.9. The critic expected
    9:41 after the five cuts; call 23 as I read it gives the other 5 s. Only the first voiced
    assembly settles it (the critic's "needs a person").
63. **Ids, files, tools and facts for draft 3.** b24 and b29a are dropped and not reused; no id
    is new. Draft 2 is kept in `review/draft-2/`; the two one-offs that applied this round to
    the documents are `review/draft-3-apply.py` and `-2.py`. Tools: `script-draft.py` only (six
    picture notes and the header). Six lines were re-spoken (o7, b20, b22, b28, b39, b51).
    Facts: no new number; 83 is rewritten for call 18, and 88 to 91 and 93 follow the lines.

## Draft 2's open questions (answered: decision 53)''')
open(p, 'w').write(s)

# ------------------------------------------------------------------ tools/CHANGES.md
p = 'tools/CHANGES.md'; s = open(p).read()
a = '## 2026-11-20 (Lesson 6, script draft 2: the fix round after script critic 01)'
assert s.count(a) == 1
s = s.replace(a, '''## 2026-11-20 (Lesson 6, script draft 3: the last round, after script critic 02)

One tool changed, for the director's calls 16 to 23 (`LEAD-ANSWERS.md`; DECISIONS 53 to 63).
Regenerate as at the top of this file.

- **script-draft.py: draft 3's picture notes and header.** `PICTURE` changes in six scenes
  (`s06-far`: the step's strip is F to E, and three words and the tally only; `s07-slide`: o7's
  new words; `s08-swap`: no study card; `s09-names`: the board's heading; `s11-your-turn`:
  "either way", and the doctor lines to the cut; `s12-recap`: "then tap Interval Trainer", and
  what Leap does in type), by a one-off kept as `review/draft-3-apply.py`. Output:
  `SCRIPT-DRAFT.md`.
- **tts.py, cues.py: run unchanged.** Six lines re-spoken (o7, b20, b22, b28, b39, b51) through
  the heavy helper, each with its word times (lag 59 to 116 ms); the takes of the two dropped
  lines (b24, b29a) removed from `assets/voice/` and `assets/voice-kokoro/`. The clock: 121
  events, 530.640 s (8:50.6); `PACING.md`: 153 words a minute while speaking, Merc 151, Tavi 162.
- **gen-root.py, script-md.py, facts-check.py: run unchanged.** The scene table keeps its
  fourteen scenes and first cues; `facts-check.py` still passes its 35 checks (no sound
  changed: the bed's new list is FACTS 83's, a specification `mix.py` takes up in the sound
  round, where its `BED_PAUSES` is still Lesson 5's).

''' + a)
open(p, 'w').write(s)
print('BRIEF.md, DECISIONS.md and tools/CHANGES.md: draft 3 applied')
