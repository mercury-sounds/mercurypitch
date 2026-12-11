# Facts: Lesson 6 film, Intervals: the distance between notes

`claim | source | how it was verified`, as the series' facts files are kept. This is the film's
facts file, draft 3, 20 November 2026, after script critics 01 and 02 (`review/script-01/` and
`review/script-02/REPORT.md`) and the director's calls on each (`LEAD-ANSWERS.md`). Drafts 1 and 2
are kept in `review/draft-1/` and `review/draft-2/`. Draft 2 added no fact number: it reworded 84
to 94 where a line or a picture changed, and added two sounds and two pauses to 82 and 83. Draft 3
adds none either: it takes the study and three part-lines out of the voice (calls 16, 23), moves
the pad out of every hold where the viewer judges (83, call 18), and rewords 88 to 91 and 93. Nothing goes on screen or in a line that is not here; each line's facts are
listed beside it in `script.json` and `SCRIPT-DRAFT.md`. Line ids are stable from draft 1: a new
line takes a letter (b3a, b40a, o12a), and a dropped id (o3, o13, b24, b29a) is not reused.

**Which lesson was read.** Lesson 6's facts 1 to 72
(`docs/plans/find-your-pitch/lessons/06-intervals/FACTS.md`) bind the film exactly as they bind
the page, by the same numbers, and every scoping note there holds here. They were read on main, in
the read-only main checkout this film's Merc bundle was built from (`.claude/worktrees/fix`, at
`b5ddaf2d7`, 18 November 2026, where the lesson's folder last changed at `4cab3f53d`). `origin/main`
(`2fce8f04a`, 19 November) changes two `file:line` citations in that file (facts 46a and 54) and no
claim (`git diff b5ddaf2d7 origin/main`); the director checked it again at `60a28e807` on 20
November and found the same (LEAD-ANSWERS 1). The checkout at the repository's root is an older branch
(`3962d2f53`, 19 October 2026): its Lesson 6 has the cold open after the recall, an older predict,
a first-visit line on the practice card, "orange Merc" for Tavi and Lesson 7's old hook. Where the
two differ this film follows main, as Lesson 5's film does (its FACTS cite `4cab3f53d`). Another
lesson's fact is written "L4 FACTS 19"; another film's, "L5 film FACTS 90". The film's own facts
run on from 80 (73 to 79 are left free for the lesson).

**The page's code** was read at `b5ddaf2d7` (code beats prose): `learn/06.html` and
`src/features/lessons/lesson-06/` (`melody.ts`, `examples.ts`, `cold-open.ts`, `sing-guide.ts`,
`sing-flow.ts`), and in `src/features/lessons/kit/`: `twinkle.ts`, `pair.ts`, `move-do.ts`,
`tune-line-motion.ts`, `sound.ts`, `notes.ts`, `major-scale.ts`, `season.ts` and `lesson-copy.ts`.
`python3 -I tools/facts-check.py` (new for this film) holds every sound below as data, reads the
same files, and checks the tune, the timings, the counts the script says aloud, the spellings and
the voice presets: 35 checks, all passing on 20 November 2026. Frequencies are
f = 440 × 2^((m − 69) / 12) (`hz`, `kit/notes.ts:43`; L2 FACTS 6), to two decimals, as that tool
printed them.

No voice, image, video or music service was called. The scratch voices are local Kokoro. No sound
was rendered: every sound below is a specification for the mixer, measured from its output in the
sound round, as Lesson 5's were.

## 1. The lesson's facts the film uses

By the lesson's number. "Lines" are `script.json` ids (b = Merc, o = Tavi); "s07" is a scene's
picture (`SCRIPT-DRAFT.md`).

| Fact | What the film says or shows | Lines and picture |
| ---- | --------------------------- | ----------------- |
| 1 | The hook: "Why can you start "Twinkle, Twinkle" on any note and it is still the same tune?" | o2 (with "So" before it, 84); s01's hook in type; answered in one line by b3a, and in full by b17, b18 and b26 |
| 4 | The objectives, the misconception, the signature, the checkpoint and the drills follow the CURRICULUM card | b4 (the promise); o1 (the misconception); s07 (the signature); s11 (the checkpoint); b48 to b51 |
| 5 | Next lesson: Lesson 7's tease line and its hook | b53, o14; s13 (94) |
| 7 | The recall is Lesson 4's quick check, asked afresh: its question 4, word for word, with its answer and feedback | b4a, `q0`, b5; s04 (85) |
| 8 | An interval is the distance between two notes | b5a (the word), b10; s06 |
| 9 | The lesson counts an interval in semitones; a tone is two | b10, b12 to b15; every gap number |
| 10 | An interval's number counts letters, both ends included: C up to G is five letters, a fifth | b27, b31 (C up to F: four letters); s09; s06's letters under two moves (87) |
| 11 | Names by semitones: 5 perfect fourth, 7 perfect fifth, 12 octave (1 and 2, the minor and major second, stay on the page) | b28, b31, b32, b46; s09's board |
| 12 | Fourths, fifths and octaves are perfect; seconds are major or minor | background to b28 ("the number of semitones gives the rest of the name"); the film names no other quality |
| 13 | Ear Lab's Leap labels its answers P4, P5 and P8 (and m2 and M2, which the film does not show) | s09's board and brackets ("P5 · 7"), on screen only |
| 14 | A step is a move to the next letter; a leap is anything bigger | b5a (the words), b15, b45, o13a, b46; s06's words under the numbers and its two letter strips |
| 15 | In this tune every step is a semitone or a tone | b15 |
| 16 | Contour: which way a tune moves from each note to the next, up, down or the same, whatever the size | b8, o5, b9, o9; s05's marks |
| 17 | To transpose is to move every note by the same interval, which keeps every interval | b3a, b5a (the word), b16, b17, b18, b26, b41, b44; `lift`; s07 |
| 18 | Movable do: a transposed tune keeps its do-re-mi names; the first line is do do so so la la so from any start | b5, o8, b19; s07's names switch |
| 19 | An octave is the same letter at twice the frequency: Lesson 1's A3 and A4 | b32; `octave` |
| 20 | "Twinkle, Twinkle", first two lines, as the published score has them | every tune sound (82) |
| 22 | The intervals the film names: C4 up to G4, 7; A4 down to G4, 2, a tone; F4 down to E4, 1, a semitone | b12, b13, b14, b29; `fifth`, `tone`, `semitone`, `fifth-2`, `fourth-fifth` |
| 23 | Two lines make thirteen moves: one leap, six steps, six repeats | b11, `q-jumps`, b12 ("One."); s06's tallies, on screen only |
| 25 | "Auld Lang Syne" opens C4 to F4, 5 semitones up, a perfect fourth; its first line's eight notes | b30, o12a, b31, b46; `auld`, `fourth-fifth`, `fourth-q` |
| 26 to 30 | Both tunes and both sets of words are in the public domain in the UK and the US; only the bare melodies are played, synthesised | every tune sound; no recording, no arrangement (82) |
| 31 | Why these anchors: "Twinkle" carries the fifth, "Auld Lang Syne" the fourth, Lesson 1 the octave | b29, b30 to b32; s09's board heading, "hear a leap: which tune starts that way?" |
| 32 | Most adults store a tune mainly by its relative pitch and know it sung high or low | not said as a line; it stands behind b26's "so it can start on any note" (the page's own better idea) |
| 34 | Familiar tunes that kept their rhythm and contour but not their sizes were recognised less often than ones that kept the sizes too | not in the film since draft 3: the study goes to the YouTube description, in the page's words (89). b47's "the sizes count too" rests on the swap the film plays (37) |
| 36 | The cold open moves the first line up 6 semitones: no note shared, every note a black key, every gap the same | b1, b2, b3, b3a, o7, b43, b44; `line-fs`; s01 |
| 37 | The swapped version, C4 C4 D4 D4 A4 A4 G4: five notes kept, every up and down kept, two gaps changed (2 where the tune has 7, 7 where it has 2) | b20 to b23, o10, b46a, b47; `compare`, `swapped`, `swapped-q`; s08 |
| 38 | The tune line: each note at its height, one row per semitone, like MercuryPitch's pitch line; letters spelled as Lesson 4 spells each key | b6, b16, b17; every chart; s07's letters |
| 39 | MercuryPitch and its drills are free | b49 ("Free:"); s12, s14 |
| 40 | Interval Trainer plays two notes, the second always higher, then the viewer sings them back; four of its six intervals are this lesson's | b48; the card, on screen |
| 42 | It starts low in the voice range saved in Settings (Singing Voice Range) | on screen only since draft 2: one short line on the card (93) |
| 43 | It scores each note in the octave it plays, with no octave folding | not in the film since draft 2: the card's octave sentence goes to the description (93) |
| 44, 44a | mercurypitch.com/pitch-training opens the Exercises tab; a link with `?lesson=06` steps First Light aside | b49; s12, s14; the description's links (93, 96) |
| 45, 46, 46a | mercurypitch.com/ear-lab; Leap plays two notes, going up or down, and the viewer names the interval; on the web it is under Shape | b51 (its name, and that it needs no singing); s12's card ("two notes: name the interval", "then tap Shape, then Leap") |
| 50 | "Sore, hoarse or unwell today? Just listen along.", and the comfort check's six conditions | b34; the six conditions in short, on screen only (91); the card's care line, small (93) |
| 52 | The two voices: lower with Merc, higher with Tavi, an octave up | b35; s10's two labels |
| 53 | "Sing at about speaking volume." | b36 |
| 54 | "Stop immediately if anything feels uncomfortable." | b37; s10's care block |
| 55 | The doctor lines | on screen only: small type from b34, full size from b39's "Uncomfortable?" through `rest`, and again from b40a through `feel`; the YouTube description (91) |
| 56 | The sing-along's starts: do on D3, then F3; an octave up, D4, then F4; each inside the app's presets for its voice | `sing-d`, `sing-f`; the readout's "+3 semitones", on screen only; s10, s11 |
| 58 | The exercise's pace, 0.6 s a crotchet; sung on the words, on do-re-mi or on "ooh"; from do up to la, a sixth | b33, b35; `sing-d`, `sing-f`, `turn-d`, `turn-f` (the first line only, 91) |
| 59 | "How did that feel?", its four answers, the lines each leads to, and the rest card | b39, b40, b40a, b41, b50 |
| 60 | Nothing listens, records or scores | `turn-d`, `turn-f`; s10 ("Nothing listens") |
| 62, 62a | The frequencies of every note | every sound (82) |
| 63 to 65, 68 to 70 | The page's sounds: `line-c`, `line-fs`, `lines-c`, a gap's pair, `swapped`, the anchors' snippets and intervals, quiz question 3's pair, the sing-along and its count-in | the film's sounds (82) |

Facts from other lessons, beyond those carried above:

| Fact | What the film uses | Lines and picture |
| ---- | ------------------ | ----------------- |
| L4 quick check 4 | "In D major, which note is mi?", its answer F♯ and its feedback, "Do is D, re is E, mi is F♯. The names move with home." (`src/features/lessons/lesson-04/quiz-questions.ts:107-115`) | b4a, b5 |
| L4 film (its script, `s09-names`) | Lesson 4's film taught the same line: "Slide to D, and doh is D, ray is E, mee is F sharp." / "Home moves, and the names move with it." | b4a, b5: the recall asks back what that film said |
| L5 film FACTS 90, 99 | Lesson 5's film ends on this tune, sung once from C, on "I move every single note of "Twinkle, Twinkle" up.", on this film's hook, and on seven beads with a dashed copy six rows up and a "?" | frame 0; `line-c`; b1 (84) |
| L7 FACTS 1 | Lesson 7's hook, "Why is your comfortable middle worth more than your highest note?" (`kit/season.ts:304`) | o14 |
| L7 FACTS 23 | "Books often give a voice type two octaves" ("often": a second source differs) (`kit/lesson-copy.ts:111`) | b53; s13's column |
| L7 FACTS 27 | "Twinkle" spans 9 of the column's 24 semitones | never shown or said: it is Lesson 7's reveal (94) |

## 2. The film's own facts

80. **Voice spellings.** The script spells for the voice, and captions and the picture write the
    lesson's own forms (`tools/script-draft.py`, `SAY`): "doh, ray, mee, soh, lah" for do, re, mi,
    so, la (Lesson 4's film's spellings); "F sharp" for F♯; "two A's" for "two As"; "on ooh" for
    on "ooh"; "mercurypitch dot com slash pitch training" for mercurypitch.com/pitch-training.
    The syllables of "Twinkle" are said as words ("twinkle", "little star", "I wonder") and
    printed as the page prints them ("twin-kle", "lit-tle star", "I won-der"). Numbers are said as
    words ("seven semitones") and printed as figures where they count something ("7 semitones",
    "5 letters", "2 intervals changed"); a caption keeps a bare count in speech as a word ("down
    seven", "just one"), as subtitles do (LEAD-ANSWERS 139) | design; Lesson 4 film's script | the
    scratch voice's phonemes were read for every spelling (Kokoro's own, through its tokenizer):
    "A's" reads as the letter (plain "As" read as the word "as", which is why the script writes
    the apostrophe), the solfège reads doh, ray, mee, so, lah, and "Auld Lang Syne" reads as
    written. "mercurypitch" reads with an extra vowel in the scratch voice, as it did in Lesson
    5's. Nothing has been checked by ear: no person has listened, and the final voices are not
    cast for these lines
81. **One timbre for every sound.** Every tune and every pair is sung, in the synthesised "ooh" of
    the app's demo voice, as the page plays Merc's singing: partials 1, .62, .38, .24, .14, .08,
    .045, .025 through a 2,600 Hz lowpass, with a 5.5 Hz vibrato of ±14 cents grown in over
    0.35 s; Tavi's is the same timbre an octave up. Each note is its own voice, so the tune's
    repeated notes are heard as two (WEB-SPEC, Audio). The page plays its toys, its bare
    intervals and its count-in in a second, softer tone; the film uses the "ooh" for those too,
    so a host is seen to sing every sound and the film has one timbre, as Lesson 5's has. No Echo
    samples | `MERC_PARTIALS` (`kit/sound.ts:146-148`), the lowpass (`:248`), `MERC_VIBRATO`
    (`:48`); the soft tone the film does not use (`:186`); L5 film FACTS 79 | code, read, and
    checked by `facts-check.py`; measured from the mixer's output in the sound round: vibrato 5.50 Hz, 13.99 cents, grown in
    over 0.35 s (medians of 61 notes; `review/sound-01/SOUND.md`)
82. **The film's sounds, at their exact pitches.** None belongs to a recording; each is drawn on
    screen from the same numbers it is synthesised from. A tune runs at 0.5 s a crotchet and
    1.0 s a minim, the page's demonstration pace; a pair is 0.6 s, 0.15 s of quiet, 0.8 s; the
    sing-along runs at 0.6 s a crotchet and 1.2 s a minim.

    | Sound (cues) | Who sings | Notes | Length | Lesson's fact |
    | ------------ | --------- | ----- | ------ | ------------- |
    | `line-c` (`line-c`, `shape`) | Merc | the first line from C: C4 C4 G4 G4 A4 A4, then G4 a minim | 4.0 s | 20, 63 |
    | `line-fs` | Merc | the same from F♯: F♯4 F♯4 C♯5 C♯5 D♯5 D♯5 C♯5 | 4.0 s | 36, 63 |
    | `lines-c` | Merc | both lines from C: C4 C4 G4 G4 A4 A4 G4, F4 F4 E4 E4 D4 D4 C4, a minim at each line's end | 8.0 s | 20, 64 |
    | `fifth` (`fifth`, `fifth-2`) | Merc | C4, then G4: "twin-kle, twin-kle"'s leap | 1.55 s | 22, 64, 68 |
    | `tone` | Merc | A4, then G4: "lit-tle star"'s step | 1.55 s | 22, 64 |
    | `semitone` | Merc | F4, then E4: "I won-der"'s step | 1.55 s | 22, 64 |
    | `line-e` | Merc | the first line from E, four semitones up: E4 E4 B4 B4 C♯5 C♯5 B4 | 4.0 s | 17, 62a (88) |
    | `line-a` | Merc | the first line from A, seven semitones down from E: A3 A3 E4 E4 F♯4 F♯4 E4 | 4.0 s | 17 (88, 95) |
    | `compare` | Merc | `line-c`, 0.6 s of quiet, then the swapped version: C4 C4 D4 D4 A4 A4, then G4 a minim | 8.6 s | 37, 63, 65 |
    | `swapped` (`swapped`, `swapped-q`) | Merc | the swapped version alone: C4 C4 D4 D4 A4 A4, then G4 a minim | 4.0 s | 37, 65 |
    | `auld` | Merc | "Should auld ac-quain-tance be for-got": C4 a crotchet, F4 dotted, F4 a quaver, F4, A4, G4 dotted, F4 a quaver, G4 | 4.0 s | 25, 68 |
    | `fourth-fifth` | Merc | the fourth, 0.6 s of quiet, then the fifth, both from C4: C4, then F4; C4, then G4 | 3.7 s | 22, 25, 68 |
    | `fourth` (`fourth-q`) | Merc | C4, then F4: "Should auld" | 1.55 s | 25, 69 |
    | `octave` | Merc, then Tavi | A3 for 0.8 s, 0.15 s of quiet, A4 for 0.8 s | 1.75 s | 19, 68 |
    | `sing-d` | Merc and Tavi together | the first line from D, an octave apart: D3 D3 A3 A3 B3 B3 A3 and D4 D4 A4 A4 B4 B4 A4 | 4.8 s | 56, 58, 70 |
    | `count-d` | Merc and Tavi together | do, D3 and D4, for 0.8 s, then 0.2 s of quiet | 1.0 s | 70 |
    | `turn-d` (a pause) | none | the viewer's line: room tone only, the guide's sweep over it | 4.8 s | 58, 60 |
    | `sing-f` | Merc and Tavi together | the first line from F, three semitones higher: F3 F3 C4 C4 D4 D4 C4 and F4 F4 C5 C5 D5 D5 C5 | 4.8 s | 56, 58, 70 |
    | `count-f` | Merc and Tavi together | do, F3 and F4, for 0.8 s, then 0.2 s of quiet | 1.0 s | 70 |
    | `turn-f` (a pause) | none | the viewer's line again | 4.8 s | 58, 60 |

    The notes' frequencies:

    | Note | MIDI | Hz | Note | MIDI | Hz | Note | MIDI | Hz | Note | MIDI | Hz |
    | ---- | ---- | ------ | ---- | ---- | ------ | ---- | ---- | ------ | ---- | ---- | ------ |
    | D3 | 50 | 146.83 | C4 | 60 | 261.63 | F♯4 | 66 | 369.99 | C5 | 72 | 523.25 |
    | F3 | 53 | 174.61 | D4 | 62 | 293.66 | G4 | 67 | 392.00 | C♯5 | 73 | 554.37 |
    | A3 | 57 | 220.00 | E4 | 64 | 329.63 | A4 | 69 | 440.00 | D5 | 74 | 587.33 |
    | B3 | 59 | 246.94 | F4 | 65 | 349.23 | B4 | 71 | 493.88 | D♯5 | 75 | 622.25 |

    Draft 2 adds `swapped` (the page's own example, which draft 1 played only inside `compare`)
    and `fourth-fifth` (two of the page's pairs, one after the other, with the 0.6 s of quiet the
    page puts between two lines), and plays `fifth` a second time in chapter 5. Every onset and
    length is in `tools/facts-check.py` (`SOUNDS`; `--md` prints them) | the
    page's code: the tune (`kit/twinkle.ts:47-65`, `lesson-06/melody.ts:30`), "Auld Lang Syne"
    (`melody.ts:135-147`), the swap (`melody.ts:80-93`), the paces (`examples.ts:32-34`), the
    lines (`examples.ts:81-83`), the 0.6 s between two lines (`examples.ts:86-89`), a pair
    (`kit/pair.ts:16`), the octave (`examples.ts:150-157`), the sing-along's starts
    (`sing-guide.ts:30-35`) and its count-in (`kit/move-do.ts:68-70`) | code, read; `facts-check.py`
    compares its data with those files and its lengths with `script.json`; the mixer's pitches
    were measured in the sound round: 133 notes, every centre within 0.16 cents, every onset
    within 0.3 ms, every light within 33 ms of its note (`review/sound-01/SOUND.md`)
83. **The bed and the silences (a specification for the sound round).** A quiet open fifth on C,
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
    | design; arithmetic (G3 is 7 semitones over C3 and C4 is 5 over G3); measured in the sound
    round (a window in all 13 places listed and none elsewhere; room tone alone in the twelve
    pauses; `review/sound-01/SOUND.md`); no one has heard it yet. Draft 2 had the pad under eight of those nine holds
84. **The cold open and the promise.** Frame 0 is Lesson 5's tease figure (L5 film FACTS 90) on
    its own pixels, before it lights: the beads unlit, so that this film's tune lights them, and
    no connectors or hook yet (LEAD-ANSWERS 141). `line-c` is that film's tune again. b1 is the page's predict, its first sentence
    ("Merc moves the whole tune up six semitones.") as "Now I'll move the whole tune up six
    semitones." Draft 1 said "every single note" here, Lesson 5's tease line; with o1 and b2 that
    made three tellings of "every note" before a predict whose other choice is "some of the
    notes", so there was little left to commit to (critic 01, item 5). o1 is LESSON.md's Tavi
    line, word for word: the lesson's misconception as her sincere guess. b2 is LESSON.md's Merc
    line, word for word, then the page's predict asked aloud with its two choices ("the gaps
    between the notes" as "the gaps between them"), over a 2.0 s hold (`predict`;
    CURIOSITY-MOMENTS § 3.2's 2 s). `lift` is the page's slide before Play from F♯ ("The line
    lifts off the rows, slides up six of them and settles before Merc sings"), 1.4 s with no
    voice; the page takes 0.74 s to land and 0.22 s to settle. The page's reveal is "The gaps.
    Not one note matches, but every gap is the same, so it's still "Twinkle, Twinkle"." The film
    says it in three turns, in this order: b3, "Not one note matches."; o2, the hook (1), "So"
    before it, asked while nothing has yet said what did match; then b3a, "The gaps: every gap
    is the same." In draft 1 the gaps came before the hook, so Tavi asked why 0.3 s after Merc
    had said why. The page's kind line for the other choice ("a fair guess") is not voiced: the
    film calls no choice wrong and Tavi's own guess was further off. b4 is the page's promise
    without its first clause ("what keeps a tune the same on any note"), which the cold open has
    by then shown | LESSON.md, Header and Cold open; `learn/06.html:351`, `:380-383`, `:440-458`,
    `:492`; `lesson-06/cold-open.ts`; `kit/tune-line-motion.ts:14-15`, `:31-32`; LEAD-ANSWERS,
    call 5 | carried, and read in the built page
85. **The recall and the four words.** b4a is Lesson 4's quick-check question 4, word for word
    after "From Lesson 4:", and b5 is its answer and its feedback, word for word. Merc asks it
    since draft 2: read out by Tavi it was neither a guess nor a why (critic 01, item 9). The
    page also asks Lesson 4's question 1 (the pattern of steps); the film carries one, as
    Lessons 4 and 5's films did, and takes the one this lesson generalises: the names move with
    home, and so does a tune. b5a names the page's four words as they land ("Four words you'll
    meet": interval, step, leap, transpose); each is defined in its chapter (interval in b10,
    step and leap in b15, transposing in b18), where it comes back on screen. In draft 1 they
    landed with no line and sat at the frame's top edge for six minutes | LESSON.md, Recall and
    Four words; L4 quick check 4; LEAD-ANSWERS, calls 9 and 11 | carried
86. **Chapter 1, the shape.** o4 is Step 1's heading. b6 is Step 1's first sentence. b7 brings in
    `shape`, the first line again, heard while its six marks land. b8 names the six moves'
    directions (22: 0, +7, 0, +2, 0, −2) and gives Step 1's definition of contour. o5 is Step 1's
    Notice as her re-explanation. b9 is Step 2's "Contour says which way." with "An interval
    says how far" turned round, so the next chapter's question is hers | LESSON.md, Steps 1 and 2
    | carried
87. **Chapter 2, how far.** o6 is Step 2's heading, "Then" before it. b10 is the four words'
    "Interval". b11 turns `lines-c` into a count, "How many big jumps do you hear?" (Step 1's
    "a big jump"), with a 1.5 s hold after it (`q-jumps`); b12 answers "One." (23) and is Step
    2's sentence. `fifth`, `tone` and `semitone` are each gap's two notes, as a tap on a gap
    plays them (64), each straight after its sentence. b13 and b14 are Step 2's next two
    sentences. b15 is Step 2's rule, and since draft 2 its letters are on screen while it is
    said. Since draft 3 (LEAD-ANSWERS, call 21) the step's letters are F to E, the step just
    heard ("I won-der"), each at its own row beside the chip "step": the next letter. The leap's
    are C (D E F) G, with D, E and F fainter between its two notes, beside the chip "leap",
    which is Step 2's Notice ("a leap skips notes the tune could have stepped through: C up to G
    passes D, E and F") and prepares chapter 5's count. Draft 2's A to G is not shown. The page's
    count, "one leap and six steps", is on screen only, with the six repeats beside it (23)
    | LESSON.md, Step 2; LEAD-ANSWERS, calls 8 and 21 | carried
88. **Chapter 3, the slide.** o7 is Tavi's what-if, "You moved the tune six up. Does that work
    anywhere: up four, or down?": it builds on the cold open where draft 1's "Won't the gaps
    stretch?" asked again what Merc had answered there (critic 01, item 6), and since draft 3 it
    says what was moved, because by ear draft 2's "That was six up" pointed at a moment two
    minutes back (critic 02, item 4). b16 asks the chapter's predict, on
    what is new here, the two strips under the notes: "Which changes under the notes: the
    numbers or the letters?", over a 1.5 s hold (`q-slide`). b16a and b17 are Step 3's text with
    two slides named: up four semitones to start on E4 (E E B B C♯ C♯ B), then down seven to
    start on A3 (A A E E F♯ F♯ E), each spelled one letter per degree, as Lesson 4 spells the
    key and as WEB-SPEC's table has them; b17 opens on the predict's answer, "The letters." (the
    page's Notice: "the gap numbers and the do-re-mi never change. Only the letters under the
    notes do."). A slide is silent and the tune plays once it has landed, as on the page. b18 is
    the four words' "Transpose"; draft 1's second sentence, "It's why "Twinkle" was still
    "Twinkle" from F♯", went when o7 took over the link to the cold open. o8 and b19 are Step
    3's do-re-mi sentences; draft 1's hold between them (`q-names`) went, so the chapter has one
    hold; "as do moved with home in Lesson 4" is on screen | LESSON.md, Step 3; WEB-SPEC, Toys 1
    (the table of starts); LEAD-ANSWERS, call 6 | carried; arithmetic and spelling by
    `facts-check.py`
89. **Chapter 4, the swap and the mix-up.** o9 is Step 4's heading with chapter 1's word after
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
90. **Chapter 5, the names.** o11 is Step 5's heading. b27 is Step 5's first two sentences. b28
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
91. **The viewer's turn.** The film's exercise is the first line of the tune, seven notes from do
    up to la (a sixth), once from each of two starts three semitones apart: half of the page's
    exercise, which is both lines, 9.6 s, with a breath after "star" (58, 58a). At 0.6 s a
    crotchet the line is 4.8 s and needs no breath mark. The starts are the page's own at Move do
    0: do on D3 for the lower voice or D4 for the higher, then on F3 or F4 (56, 70). Merc and
    Tavi sing each version together, an octave apart, so either voice hears its model, as
    Lesson 5's film sang its model note in both octaves; then do sounds once in both octaves
    (the page's count-in, 70, in the hosts' "ooh"); then the viewer has 4.8 s of room tone with
    the guide's sweep. b33 states the task. b34 is the comfort line (50). b35 is the voice line
    in Lesson 4's film's form ("Start on my note, or an octave up") with the page's three ways to
    sing it (58). b36 and b37 are the page's lines, word for word (53, 54). b38 gives the order:
    the page plays Merc's version first and then counts the viewer in (WEB-SPEC, Toys 6, state
    5).

    Draft 2 changed the care after the first turn, all of it on the director's call 1 (critic
    01, item 1: in draft 1 a viewer told to rest was led into a second turn under "Sing with the
    line"):
    - b39 asks the page's "How did that feel?", says Effortful's line word for word and
      Uncomfortable's without its "Thanks for saying so." (59), and ends on a sentence of its
      own, "Either way, just listen to the next one.", so a viewer who gave either answer is
      told what to do with the second version. In draft 2 the words hung on "Uncomfortable?"
      alone, and by ear "Effortful" was not told to listen (critic 02, item 2; call 17). The
      page puts the guide away after either answer (59; REQ-GVC-021); a film cannot, so it says
      so.
    - `rest`, 4.0 s with no voice: the doctor lines (55), at full size from "Uncomfortable?",
      stand clear before Merc speaks to anyone else. Measured on the scratch clock, b40 starts
      4.6 s after b39 ends.
    - b40 is the page's Easy and Workable line after one version, word for word after its two
      labels: "That's one starting note. Now the other version, from a new note." Draft 1 added
      "three semitones higher"; no line now invites anyone higher, and "+3 semitones" is the
      readout's only (56).
    - "Resting? Just listen" stands beside the guide through the second version, as large as
      "Sing with the line" (on screen only).
    - b40a asks "How did that feel?" again after the second version, as the page asks after
      each (59), with one rest line for both Effortful and Uncomfortable, "Rest your voice.";
      the four answers with their own lines stand through a 1.5 s hold (`feel`), and the
      doctor lines, at full size from "uncomfortable", hold to the scene's cut, about 10 s on
      the scratch clock (critic 02, item 7; call 22: draft 2 gave their second showing 6 s).
    - b41 is "One tune, two starting notes: that's transposing.": the page's "you just
      transposed it" is said to someone who sang both, and the film's line is heard by listeners
      too (critic 01, small).

    The comfort check's six conditions (50) are on screen in short, under the comfort line, not
    voiced; the doctor lines are on screen and in the YouTube description, not voiced
    (LEAD-ANSWERS 3: as Lesson 4's film, the coach to confirm). Nothing listens: no microphone,
    no line for the viewer, no reading (60). Move do and the page's status lines stay on the
    page | LESSON.md, Sing it; L4 film's script (`s13-your-turn`); L5 film FACTS 87; LEAD-ANSWERS
    2, 3 and call 1 | carried; the ranges checked by `facts-check.py` (97)
92. **The recap.** Three of the page's four quick-check questions, asked open (no choices on
    screen), all by Merc since draft 2, each answered with its correct answer: question 1 (b43,
    without its replay; b44); question 3, word for word (b45, `fourth-q`), where Tavi commits
    after the hold (o13a, "A leap?") and b46 confirms with its feedback; and question 4 as a
    sound, "Listen. Is this "Twinkle"?" (b46a, `swapped-q`), answered by b47 (its answer and its
    feedback's first sentence; b47's "two intervals changed" is printed on screen as "2 intervals
    changed" (12f), its number as a figure, as 80 prints numbers: LEAD-ANSWERS 136). In draft 1
    Tavi read question 4 out as 25 words with nothing to hear (critic 01, items 4 and 9). o13a
    is not on the director's list: it is the device of call 9 used once more, because with o13
    gone Tavi would otherwise speak no line from 5:55 to
    the tease (DECISIONS 47). Question 2 (the leap is 7 semitones, a perfect fifth) stays on the
    page: the film says it in chapters 2 and 5 | LESSON.md, Quick check; LEAD-ANSWERS, calls 4
    and 9 | carried
93. **The practise card and the rest card, in two beats.** First, Interval Trainer alone: b48 is
    the card's first sentence after "Practise it."; b49 is "Free:" and the address, which is
    large on screen. "Free:" goes with this address only (39). Under the address the card lists
    its two steps in the order a viewer takes them (LEAD-ANSWERS, call 43): first, on screen
    only, the voice-range step, "First set your voice range: Settings › Singing Voice Range"
    (42); then the page's "then tap Interval Trainer", restored in draft 3 because the address
    opens the Exercises tab, not the drill (44; critic 02, item 5; call 20). Small, at the
    card's foot: the card's care line, word for word ("Sore, hoarse or unwell today? Just listen
    along. Sing at about speaking volume, and stop immediately if anything feels
    uncomfortable."), and nothing else: there is no first-visit line (96). Then
    the second beat: b50, the rest card ("Rest today", "Interval Trainer will be here when your
    voice feels comfortable") after a question that says whom it is for, the page's own
    condition (after "Effortful", "Uncomfortable" or "Just listen today") in Lesson 5's film's
    form; and b51, "For your ear, try Ear Lab's Leap. It needs no singing." (59: Leap needs no
    voice; it has no microphone), shortened in draft 3 (call 16), with what Leap does in type
    ("two notes: name the interval", 46) and its address in type, "mercurypitch.com/ear-lab,
    then tap Shape, then Leap", with no "Free:" before it (the end card says "Interval Trainer
    and Leap are free", 39). The YouTube description carries the lesson's page first
    (LEAD-ANSWERS 4), both
    links with `?lesson=06`, the rest of the page's card ("Four of its six intervals are this
    lesson's: the tone, fourth, fifth and octave."; "It wants each note in the octave it plays,
    not an octave away") and, since draft 3, the study (89). A film cannot know which ending a
    viewer had, so it gives both cards | LESSON.md, Wrap, Practise it; L5 film FACTS 89;
    LEAD-ANSWERS, calls 7, 16 and 20 | carried
94. **Next time.** b52; b53 is Lesson 7's tease line and o14 its hook, both word for word (5):
    the series' text, the owner's to change (LEAD-ANSWERS, call 10). The figure is
    CURIOSITY-MOMENTS § 2's for Lesson 6, a still of Lesson 7's two-octave column, its middle
    half lit, with no tune; since draft 2 the film builds it from its own octave, chapter 5's
    third row stood up and stacked twice (12 semitones and 12 make the column's 24, L7 FACTS
    23), with no note names on it, so it draws a span and nobody's voice. Nothing sounds but the
    voices, and the film never says or shows how much of the column a song takes: that is
    Lesson 7's predict (CURIOSITY-MOMENTS § 1 rule 6) | CURIOSITY-MOMENTS § 2, Lessons 6 and 7;
    LESSON.md, Wrap | carried; arithmetic (12 + 12 = 24)
95. **A start below the page's reach.** The page's Slide runs from C4 to B4. `line-a` starts on
    A3, three semitones under C, so that the line is seen and heard to go down as well as up,
    which the signature asks for. The rule (17), the spelling (38) and the formula (62) are the
    page's; only the start is the film's | `START_LO`, `START_HI` (`lesson-06/melody.ts:36-37`);
    CURRICULUM § 2.1, Lesson 6, Signature ("slid up and down") | by construction; `facts-check.py`
    checks the gaps from every start from A2 to B5
96. **A typed address opens the room, with no intro** (rewritten on 20 November 2026, after
    the director's walk on dev; LEAD-ANSWERS, calls 38 and 39). A first visit to
    mercurypitch.com/pitch-training or mercurypitch.com/ear-lab opens the room itself: since
    6 November 2026 First Light opens by itself only on the home page, and a device's first
    visit to a room's own page gets no takeover. A later visit can meet "Your plan" (four
    questions, with "Not now" and "Skip"), which explains itself; the description's links carry
    `?lesson=06`, which skips every takeover (44a). So the film shows no first-visit line: the
    practise card's foot keeps only its care line, and the end card has the address and
    "Interval Trainer and Leap are free". The rest of the path is as the cards say: the address
    opens the Exercises tab, "Interval Trainer" is on it (on a phone about three screens down)
    and one tap opens the drill; Ear Lab › Shape opens a sheet whose first row is "Leap · Name
    the interval", answered by tapping. Ear Lab also has an ear room named "Leap" that asks the
    viewer to sing, so the Leap card's "then tap Shape, then Leap" stays: it keeps a resting
    viewer off the singing room. Draft 3's entry said a first visit meets First Light and added
    Lesson 4's film's line "First visit? Skip the intro: × › Yes, skip"; that line is out of the
    film | `ROOM_ENTRY_PATHS`, which lists `/pitch-training` and `/ear-lab`
    (`src/lib/first-light-landing.ts:29-42`); the takeover's rule 2
    (`src/features/plan/opening-takeover.ts`); the director's walk on dev.mercurypitch.com
    (v0.9.31) in fresh browsers at 1440x900 and on an iPhone 13, every production address
    blocked (`review/dev-walk-01/`) | code, read at `b5ddaf2d7`; walked on dev by the director
97. **Each sung line sits inside its voice's presets.** The line from D3 runs D3 to B3 and the
    line from F3, F3 to D4, both inside the bass, baritone and tenor presets; an octave up, D4 to
    B4 and F4 to D5, inside the alto, mezzo-soprano and soprano presets. The first line spans the
    same sixth as the page's two lines, so the page's margins hold (56) | `VOCAL_RANGES`
    (`src/stores/settings-store.ts:91-152`) | `facts-check.py`, against that file

## 3. The vocal coach's lines

Lesson 6 is a theory lesson, so the coach's gates do not bind it (LESSON.md, For the vocal coach),
but it asks the viewer to sing a line twice, and the director has the coach confirm the care
(LEAD-ANSWERS 3). Every film line that carries a voice line or exercise on LESSON.md's list for
the coach is marked `[coach]` in `script.json`, word for word here as the film says it. Lines new
or changed in draft 2 are marked "(new)" or "(changed)".

| Line | Word for word | The lesson's item, and what the film changed |
| ---- | ------------- | -------------------------------------------- |
| b33 | "Your turn: one line of "Twinkle, Twinkle", from two different notes." | "The exercise": the page sings the first two lines; the film sings the first line only (91) |
| b34 | "Sore, hoarse or unwell today? Just listen along." | "The comfort check before Sing it" (50); its six conditions are on screen in short, not voiced |
| b35 | "Otherwise, sing with my note, or Tavi's, an octave up: on the words, on doh ray mee, or on ooh." | "The voice choice" (52) and "sung on the words, on do-re-mi or on "ooh"" (58); the film has no Move do |
| b36 | "Sing at about speaking volume." | ""Sing at about speaking volume."" (53) |
| b37 | "Stop immediately if anything feels uncomfortable." | "The stop line" (54) |
| b38 | "We sing it first. Then one note to start you, and the line is yours." | The order: Merc's version first, then the count-in on do, then the viewer (70); the film's wording |
| `sing-d`, `count-d`, `turn-d` | (Merc and Tavi sing the first line from D3 and D4, 4.8 s; do once, 1.0 s; the viewer's 4.8 s) | "The range" and "The exercise" (56, 58, 70): D3 to B3, or D4 to B4 |
| b39 (changed, drafts 2 and 3) | "How did that feel? Effortful? Keep it gentle: rest before you sing again. Uncomfortable? That's enough singing for today: rest your voice. Either way, just listen to the next one." | "How did that feel? and its endings", asked after the first version so discomfort is caught there (59). Changed: its last sentence, "Either way, just listen to the next one.", tells a viewer who gave either answer to listen, since the film cannot put the guide away as the page does. "Thanks for saying so." is dropped |
| `rest` (new) | (4.0 s with no voice: the doctor lines at full size) | "Lesson 3's doctor lines" (55): they stand clear before the next line |
| b40 (changed) | "Easy or workable? That's one starting note. Now the other version, from a new note." | "The two new Easy and Workable lines" (59): the page's line, word for word, after its two labels. Changed: draft 1's "three semitones higher" is gone; no line invites anyone higher |
| "Resting? Just listen" (new, on screen) | (beside the guide through the second version, as large as "Sing with the line") | The page shows no guide after "Effortful" or "Uncomfortable" (59); the film's guide stays, so it says whom it is not for |
| `sing-f`, `count-f`, `turn-f` | (the same from F3 and F4) | As `sing-d`: F3 to D4, or F4 to D5 |
| b40a (new) | "How did that feel? Effortful or uncomfortable? Rest your voice." | "How did that feel?" is asked after each version (59); the film's second asking has one rest line for both answers, and each answer's own line is on screen with the doctor lines |
| `feel` (new) | (1.5 s with no voice: the four answers, their lines and the doctor lines) | As b40a |
| b41 (changed) | "One tune, two starting notes: that's transposing." | The Easy and Workable line after both versions (59), "you just transposed it", reworded so it is true of a viewer who listened |
| The doctor lines (on screen; changed, draft 3) | "If hoarseness or discomfort lasts more than a couple of weeks, see a doctor (a GP or an ear, nose and throat specialist). If it's very painful, or breathing or swallowing is hard, get help straight away." | "Lesson 3's doctor lines" (55): on screen and in the description, not voiced, as in Lesson 4's film (LEAD-ANSWERS 3); full size through `rest`, and again from b40a to the scene's cut (draft 3: to the cut, not only through `feel`) |
| b48 | "Practise it. Interval Trainer plays two notes, the second always higher, then you sing them back." | "The practice card's Interval Trainer" (40) |
| b49 (changed) | "Free: mercurypitch dot com slash pitch training." | As b48. Changed: the address alone. Draft 1's "It wants each note in the octave it plays, so set your voice range in Settings first." is out of the voice: the range step is one short line on screen, and the octave sentence goes to the description (93) |
| The card's care line (on screen, small) | "Sore, hoarse or unwell today? Just listen along. Sing at about speaking volume, and stop immediately if anything feels uncomfortable." | The practice card's care line (50, 53, 54), word for word, small at the card's foot since draft 2 |
| b50 | "Felt effortful or uncomfortable, or listened along today? Rest today. Interval Trainer will be here when your voice feels comfortable." | "To confirm: after "Effortful" the Wrap shows the rest card" (59); the opening question is the film's |
| b51 (changed, draft 3) | "For your ear, try Ear Lab's Leap. It needs no singing." | "Leap has no microphone, so the rest card still offers it" (59). Changed: shortened; what Leap does is in type on the card. "It needs no singing." is the film's |

Not in the film, so not on this list: the second line of the tune as an exercise, the breath
after "star", Move do, the page's status lines, readout and ring labels, the "Just listen today"
card's own line, and the proposed plainer answers (Easy, OK, Hard work, Uncomfortable), which the
film takes when Lesson 3 does.

## 4. Illustrations without claims

- The tune line is the film's drawing of the page's own diagram: one bead a note on faint
  semitone rows, like the app's piano roll (38), not a screenshot of the app. The lift before a
  slide pictures transposing; it is not a claim about how an ear works.
- The gap numbers, the contour marks and the words "step", "leap" and "same" are labels of 22
  and 23. Gold marks one thing only, the fit: the gap numbers that stay the same when the line
  slides (WEB-SPEC, Look).
- The swapped version is the contrast case, dashed ink-2 `#a8b3bf` with a "?", because the guide
  uses the app's canvas set, in which violet is the singer (MASTER-PLAN § 5). The dashed copy in
  frame 0 is the same convention: a question, not a second tune.
- The film shows and says nothing of the study since draft 3. In the description it is the
  page's two sentences, which name what was compared and give no rates: the source's abstract
  gives the order and a chi-square, not percentages (34).
- The guide's rows and amber path are a house-style drawing in the app's canvas colours; on the
  viewer's turn the amber goes and the guide is plain chrome with a sweeping line, a clock and
  nothing more. Nothing listens, and no line on it is the viewer's.
- The two-octave column in the tease is Lesson 7's figure, built from this film's octave stacked
  twice, with no note names: a drawing of a span, not of anyone's voice or of any voice type.
- Merc singing the swapped version is a demonstration of a changed tune, not of a mistake. In
  the recap it is drawn plain while the question is open, and dashed only on the answer.
- The anchor board has three rows in the film, the fifth, the fourth and the octave. The two
  brackets side by side under `fourth-fifth` are drawn from one C, so the tone between them is a
  length on the chart, not a claim about how they sound.
- "a fair guess: most notes did match", under the Yes pill, is the page's kind line (89); the
  film calls no choice wrong.
- The staircase on D in the recall is Lesson 4's drawing, redrawn on this chart's rows: eight
  stairs at the major scale's steps with the home mark over do. It carries the names and letters
  of 85 and makes no claim of its own.
- The eight keys beside the mix-up card's fourth row are a drawing of "a row of keys to press",
  with no note names and no numerals; seven presses light along them in the tune's order. They
  picture the belief the card names (89), not a keyboard's layout.

## 5. Left out: no support found, or not the film's to say

- "Mozart wrote "Twinkle, Twinkle"": he wrote variations on it. The film names no composer.
- Any other anchor tune ("Over the Rainbow", "Happy Birthday", "Here Comes the Bride"): not
  shown to be in the public domain by a plain expiry in both countries (Lesson 6 FACTS,
  Unsupported). The octave is Lesson 1's two As.
- How much less often the contour-only tunes were recognised, and any number from that study.
- "Everyone" hears tunes by their intervals: the source says most adults, mainly (32). The film
  says neither; it says what a tune is.
- "Change one note and it's a different tune": not claimed. The film changes two intervals, the
  kind the study tested.
- "Most people think a tune is a list of notes": no data. Merc says "a common mix-up".
- Relative and absolute pitch, by name: on the page's Go deeper (33); the film has none.
- "Leaps are harder to sing than steps" (Lesson 9's hook); "perfect intervals sound the most
  stable"; why a fifth is called "perfect".
- That the gaps "stretch" in hertz: true of frequencies (C4 to G4 is 130.37 Hz, F♯4 to C♯5 is
  184.38 Hz, both 7 semitones), and a fair reason for Tavi's guess in chapter 3, but the lesson
  does not teach it and the film does not say it.
- That the film or the app hears, checks or scores the viewer's singing in the turn.
- How much of a two-octave column "Twinkle" takes (Lesson 7's reveal).
- Any line that invites the viewer higher: draft 1's "three semitones higher" is gone from b40,
  and the three semitones are the readout's (91).
- Supported, but cut for length: the page's count said aloud ("one leap and six steps", on
  screen instead); the tone's and the semitone's interval names (the page's board has them; the
  film's has three rows since draft 2); Lesson 4's recall question 1; quick-check question 2; the
  second line as a sung exercise; the study, clause and card (in the description instead);
  Step 5's "hear a leap, and ask which tune starts that way" as a line (the board's heading
  instead) and its "The number of semitones gives the rest of the name"; Step 3's
  "it's why "Twinkle" was still "Twinkle" from F♯"; the card's octave and four-of-six sentences
  (in the description instead).

## 6. What could not be sourced, and what was done instead

- **What a typed address opens** (96) was read in code and walked by the director on dev
  (v0.9.31, 20 November 2026), never on production, which this project does not touch. The walk
  found no intro on a first visit, so the first-visit line this entry used to hold for a walk is
  out of the film.
- **How each special word sounds in the final voices** ("doh ray mee", "A's", "Auld Lang Syne",
  the address): only the scratch voice's phonemes were read (80). Done instead: the spellings
  are listed for the voicing round, to be checked by ear there.
- **That a viewer knows "Auld Lang Syne" from its first line sung on "ooh"**: no source. The film
  claims nothing about it; b30 asks only whether its leap is wider or narrower than a fifth,
  which the two notes answer, and b31 names the tune.
- **Lesson 3's film** is not readable from this session, so the care lines are carried from
  Lesson 6's page, which carries Lesson 3's page, and from Lessons 4 and 5's films.
- **The plainer four answers** to "How did that feel?" are a proposal on Lesson 3's list. The
  film uses the page's labels as built today (`lesson-06/sing-flow.ts:132-140`).
- **What only a person can settle** (script critic 01's list, none of it checked): whether the
  swapped version sounds like another tune or like "Twinkle" with a slip, which the film now
  plays three times; whether 4.8 s, entered off one note, is room to sing the line; the final
  voices' pace, which only the first voiced assembly gives (the script is 9:36.7 at Lesson 4's
  pace); every pronunciation; and the coach's view of each changed care line (§ 3).
