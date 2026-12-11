# Facts: Lesson 7 film, Slides, sirens and your range

`claim | source | how it was verified`, as the series' facts files are kept. This is the film's
facts file, draft 1, 3 December 2026, before the director's read and the script critic. Nothing
goes on screen or in a line that is not here; each line's facts are listed beside it in
`script.json` and `SCRIPT-DRAFT.md`. Line ids run in order, b1 to b55 for Merc and o1 to o15 for
Tavi, renumbered once before anything cited them (`review/draft-1/ids.json` maps the working ids);
from here a new line takes a letter and a dropped id is not reused.

**Which lesson was read.** Lesson 7's facts 1 to 88
(`docs/plans/find-your-pitch/lessons/07-slides-sirens-range/FACTS.md`) bind the film exactly as
they bind the page, by the same numbers, and every scoping note there holds here. They were read
in the director's export of the series documents, `series-main/` in the session scratchpad:
`origin/main` at `d6394254e` (2 December 2026), exported 3 December 2026. The repository's
working tree is an older branch (`3962d2f53`, 19 October 2026) and was not used for any document.
Another lesson's fact is written "L3 FACTS 23"; another film's, "L6 film FACTS 94". The film's
own facts run on from 100 (89 to 99 are left free for the lesson).

**The page's code** was read at the same commit, `d6394254e`, with `git show <commit>:<path>` in
the repository, never from a working tree (code beats prose): `learn/07.html`,
`src/features/lessons/lesson-07/` (`range-data.ts`, `range-toy.ts`, `hold-repeat.ts`,
`cold-open.ts`, `siren-lines.ts`), and in `src/features/lessons/kit/`: `timbre.ts`, `sound.ts`,
`run.ts`, `season.ts` and `lesson-copy.ts`; `src/features/lessons/lesson-03/quiz-questions.ts`;
`src/stores/settings-store.ts`. `python3 -I tools/facts-check.py` (rewritten for this film) holds
every sound below as data, reads the same files at that commit, and checks the tune, the siren,
the column, the push curve, the bands, the singers, the timbres, the presets, the counts the
script says aloud and the lines the film carries word for word: 65 checks, all passing on
3 December 2026. Frequencies are f = 440 × 2^((m − 69) / 12) (`hz`, `kit/notes.ts`; L7 FACTS 81),
to two decimals, as that tool printed them. Lesson 7's FACTS cites the code at earlier commits
(`51f1c53de` and `31b7f53e9`); where a line number has moved since, this file cites `d6394254e`.

No voice, image, video or music service was called. The scratch voices are local Kokoro. No sound
was rendered: every sound below is a specification for the mixer, to be measured from its output
in the sound round, as Lesson 6's were. No web source was fetched: every study is cited as
Lesson 7's FACTS read it.

## 1. The lesson's facts the film uses

By the lesson's number. "Lines" are `script.json` ids (b = Merc, o = Tavi); "s05" is a scene's
picture (`SCRIPT-DRAFT.md`).

| Fact | What the film says or shows | Lines and picture |
| ---- | --------------------------- | ----------------- |
| 1 | The hook: "Why is your comfortable middle worth more than your highest note?" | o2 (with "So" before it, 104); s01's hook in type; asked again as o10's first question; answered by b19 to b23 |
| 3 | The recall is Lesson 3's quick check, asked afresh: its question 1, word for word, with its answer and feedback | b6, `q0`, b7; s04 (105) |
| 5 | The objectives, the misconception, the signature, the checkpoint and the practice drill follow the CURRICULUM card | b5 (the promise); o1, o10, b22 (the misconception); s05 (the signature); s11 (the checkpoint); b50 to b53 |
| 6 | Next lesson: Lesson 8's tease line and its hook | b55, o15; s13 (114) |
| 8 | A siren is one smooth glide from a low note up and back down, sliding rather than stepping | b8, b10, b45; `siren`; s05's chip |
| 9 | For a higher note the vocal folds stretch longer and tighter, and vibrate faster | b7 (Lesson 3's feedback), b8 ("that stretch") |
| 10 | Pitch is height: a glide up and back down draws a hill | b9, b10, b44, b45; every chart |
| 11 | A lip trill is singing through loose lips that buzz, a "brrr" | b12; s06's drawing and the word "brrr", on screen only |
| 12 | "Ng" is the sound at the end of "sing": the back of the tongue at the soft palate, the back of the roof of the mouth, so the sound goes through the nose | b13; s06's side view; the gloss of the soft palate is on screen, not voiced (107) |
| 13 | Both partly close the sound's way out | b14 |
| 14 | Voice teachers and therapists have long used them | b14 ("used", never "hailed as efficacious") |
| 15 | In a computer model, partly closed lips raised the air pressure above the vocal folds | not in the film: cut for length (§ 5); the page keeps it |
| 16 | For singers the evidence is thin: a scoping review found eight studies; most had no comparison group; "few" is about studies of singers | o7, b15; s06's card ("studies that test singers: still few", "most had no comparison group") |
| 17 | In healthy voices many studies look mainly at what changes straight away | behind b15's "still open"; not said |
| 20 | No source read shows that a lip trill, a hum or a warm-up protects the voice | the film claims no benefit for any warm-up: b15 is all it says of their effect |
| 21 | The siren draws the same pitch line on "ng", on a lip trill and on "oo" | o6; `siren`, `siren-trill`, `siren-ng` on one path (102); s06 ("one line · three sounds") |
| 22 | A range is the span from a voice's lowest note to its highest | b16; s07's bracket |
| 23 | Books often give a voice type two octaves, 24 semitones ("often": a second source differs) | b2, b3, b16; s01's column and its label |
| 24 | Some voices reach beyond those spans | b16 |
| 25 | The spans are guides | b16 ("a guide, not a rule") |
| 26 | A measured range can move: adults recorded three times a day on two days a month or two apart; for the average adult the lowest note, the highest note and the range each varied by several semitones | o9 (her guess), b17, b51 ("today's measurement"); s07's six brackets, an illustration with no figures |
| 27 | "Twinkle, Twinkle" spans 9 semitones, do up to la; in E, from E3 to C♯4 | b3 ("nine semitones of the column's twenty-four"), b18, o11, b47; `twinkle-col`; the gold bracket |
| 28 | It uses six of its scale's seven notes, so "most of it" was a fair guess | on screen only, under the first pill (104) |
| 29 | "Twinkle" is in the public domain in the UK and the US; only its bare melody is played, synthesised | `twinkle-hid`, `twinkle-col` (L6 FACTS 28 to 30, through L7 FACTS 29) |
| 30 | In one small, preliminary study, eight adults with untrained voices sang their quietest note at ten pitches; the air pressure a note needed seemed least near a comfortable pitch, and higher towards the top | b19, b20, o11 ("may take the least push"); `climb` and the gauge (109); every word of it hedged: "small", "seem", "seemed", "may" |
| 31 | More push makes a note louder and a little higher, and higher notes need more pressure | on screen only, the kind line under the first pill of `predict2` ("a fair guess: higher notes do need more pressure"); the page's sentence is not voiced (§ 5) |
| 32 | Tessitura: the comfortable middle, where singing feels easiest | b21; s08's label |
| 33 | Teachers place solo singers in a voice type more by where their voices sit comfortably than by range | b26, b49 ("count too"); the mix-up card's third piece of evidence is not said as its own line (109) |
| 35 | The lit band is a middle half: the column's, D♯3 to D♯4. A drawing convention borrowed from the app, never anyone's measured comfort | every chart; o4, b18 ("the lit middle"); § 4 |
| 36 | A voice type is a name for a kind of voice | b24; s09's chip |
| 37 | Teachers consider range, where a voice is most comfortable, its colour (how it sounds) and where it changes | b26 (comfort and colour; the transition points are left to the page) |
| 38 | Two singers who both reach from A3 to C6 could be a soprano, comfortable high, and a mezzo-soprano, comfortable lower | b25, b27, o13, b48, o14, b49; s09's two bars |
| 39 | Labels, not boxes: the types overlap, and range alone does not decide a type | b28 |
| 40 | Books draw the spans differently | on screen only, s09's small print |
| 41 | The app's six bands: Bass E2–E4, Baritone G2–G4, Tenor C3–C5, Alto F3–F5, Mezzo-soprano A3–A5, Soprano C4–C6 | b24 ("Here are six"); s09's bands, named on screen |
| 46 | The siren cue: gentle, at about speaking volume, only as high as is easy; a lesson never asks for the whole range or rewards a wide one | b11, b34 |
| 47 | "Lesson 3's care lines still apply: stop if your voice feels scratchy or hoarse." | on screen only, in s10's care block (111) |
| 48 | "Sore, hoarse or unwell today? Just listen along." before any singing beyond a comfortable hum | b30; the practise card's care line, on screen |
| 50 | The comfort check's six conditions | b31, word for word |
| 51 | "Stop immediately if anything feels uncomfortable." | b36 |
| 52 | "Just listen today": listening along, Merc sings the siren and nothing listens | b32 (Lesson 5's film's line for a listener, with "the line") |
| 53 | The doctor lines | on screen only: small type from b30, full size from b42's "Uncomfortable?" through `rest`; the YouTube description (111) |
| 54 | The two voices: lower with Merc, higher with Tavi, an octave up | b33; `siren-duo`; s11's two labels |
| 56 | Merc's siren runs from E3 up to C♯4 and back (Tavi's from E4 to C♯5), 9 semitones, inside every preset of its group, and turns round inside the lit middle, 2 semitones under its top; the viewer copies the way it slides, not the notes | `siren`, `siren-trill`, `siren-ng`, `siren-duo`; o4, b33 |
| 57 | A jump on the way up is a change of register, and every voice has registers | b35, word for word but for "(Lesson 11)" |
| 58 | The checkpoint's dose: Merc's siren, then one siren of the viewer's | b29, b37, `siren-duo`, b38, `turn`: one siren, no "Again" (111) |
| 59 | The reading describes the take and scores nothing | not in the film: nothing listens, so there is no reading and no lit band after the viewer's turn (111) |
| 60 | "How did that feel?", its four answers and the lines each leads to | b39, `feel`, b40 (the page's line for a siren that lit no band), b41, b42 |
| 62 | Nothing is recorded, kept or sent | by construction in a film: `turn` is room tone; s10 ("Nothing listens") |
| 64, 71, 72a | The Vocal Range Test is its own document at mercurypitch.com/vocal-range-test; a first visit never meets First Light | b52; s12, s14 (116) |
| 65a | The test: two glides, a hold of one comfortable note, then five notes to sing back; it scores the five notes and the hold | b50; the scores, on screen only (113) |
| 66a, 67a | It shows the lowest and highest notes the glides held and the span in semitones, and names the voice type the range overlaps most, "a broad guide, not a verdict" | b51 (the span); the voice type and the famous singer, on screen only (113) |
| 68a | "Free, in your browser." | b52 |
| 81 | The frequencies of every note | every sound (102) |
| 82 | Merc's siren: 6.0 s, 2.8 s up on a path even in semitones, a 0.4 s turn and 2.8 s back; three timbres on the same path | the film's sirens (101, 102) |
| 83 | "Twinkle": 0.5 s a crotchet and 1.0 s a minim, from E3; its notes hidden until the predict's choice | `twinkle-hid`, `twinkle-col` (the first line only, 102, 104) |
| 84 | The slide: from E3 the tune stays in the lit middle for moves of 1 down to 2 up | b18; s07's slide and its readout |
| 85 | The push gauge: the illustrative curve p = ((s − 8) / 16)², lowest a third of the way up, at F3; the note sounds at one fixed, quiet level | `climb`; s08's gauge and its small print (109) |
| 86 | Singer A and Singer B share A3 to C6, comfortable from E4 to E5 and from C4 to C5 | s09's two bars; b27 |
| 87 | The chart's windows and the column, A2 to A4, its middle half D♯3 to D♯4 lit | every chart |

Facts from other lessons and films, beyond those carried above:

| Fact | What the film uses | Lines and picture |
| ---- | ------------------ | ----------------- |
| L3 quick check 1 | "When you sing a higher note, what are your vocal folds doing?", its answer "Vibrating faster" and its feedback, "Stretched longer and tighter, they vibrate faster." (`src/features/lessons/lesson-03/quiz-questions.ts:32-37`) | b6, b7 |
| L6 film FACTS 94 | Lesson 6's film ends on Lesson 7's tease line, "Books often give a voice type two octaves.", on this film's hook, and on a two-octave column with its middle half lit, no tune and no note names (its STORYBOARD 13a, 13b; `assets/lib/column.js`) | frame 0; b2 picks the tease line up; o2 is the hook (104) |
| L5 film (its `SCRIPT.md`) | The care of a voice lesson's film, voiced: the comfort line, the six conditions, "Listening along? Rest your voice and watch the ring.", the stop line, "Breathe in.", "How did that feel? Easy, workable, effortful, or uncomfortable?", and a line for each answer | b30 to b32, b36, b38 to b42 (111) |
| L8 FACTS 1; L7 FACTS 6 | Lesson 8's hook, "Why does the same song feel different when you clap on 2 and 4 instead of 1 and 3?" (`kit/season.ts:322`), and its tease, "Same song, same speed. Only the claps move." (`kit/lesson-copy.ts:113`) | b55, o15; s13 |
| L8's cold open | What a backbeat is, and which beats are strong | never shown or said: it is Lesson 8's reveal (114) |

## 2. The film's own facts

100. **Voice spellings.** The script spells for the voice, and captions and the picture write the
     lesson's own forms (`tools/script-draft.py`, `SAY`): "tessitoora" for tessitura,
     "metso-soprano" for mezzo-soprano, "mercurypitch dot com slash vocal range test" for
     mercurypitch.com/vocal-range-test. Numbers are said as words ("nine semitones", "twenty-four")
     and printed as figures where they count something ("9 of 24 semitones"); Lesson 8's hook keeps
     its figures, "2 and 4 instead of 1 and 3", as the season writes it. No note is named aloud:
     "A three" reads as the article in the scratch voice, so b27 says "the same notes" and the
     picture writes A3 to C6. "ng" is written as the lesson writes it; the scratch voice reads the
     two letters, "en-gee". "brrr" is on screen only: the scratch voice spells it out. The sound
     "oo" is not named aloud either: it is a chip on screen | design | the scratch
     voice's phonemes were read for every spelling (Kokoro's tokenizer, in Lesson 5's
     environment): tessitura reads "tessicher-a" and tessitoora "tessi-tor-a"; mezzo reads with a
     z and metso with "ts"; "bass" reads as the voice, not the fish; the address reads as
     written. Nothing has been checked by ear: no person has listened, and the final voices are
     not cast for these lines. How "ng" is said in the final voices is the director's question 6
101. **One voice, three timbres.** Every sound is the synthesised "ooh" of the app's demo voice, as
     the page plays Merc's singing: partials 1, .62, .38, .24, .14, .08, .045, .025 through a
     2,600 Hz lowpass at Q 0.5, with a 5.5 Hz vibrato of ±14 cents grown in over 0.35 s; Tavi's
     is the same timbre an octave up. A glide is one voice on a path that is even in semitones
     (exponential in hertz), the vibrato swinging round the path. Two timbres are made from it,
     the page's own (`kit/timbre.ts`), each an illustration and not a measurement of lips or
     noses:
     - **"ng"**: the same voice with its lowpass at 900 Hz in place of 2,600 Hz, and nothing
       more.
     - **a lip trill**: the same voice (lowpass at 2,600 Hz) with its level wobbling 22 times a
       second, from 100 % down to 30 % and back (a depth of 70 %), over a soft band of breath
       noise: white noise from a fixed seed through a bandpass at 1,800 Hz, Q 0.7, at 0.12 of
       the tone, carried by the same wobble.

     The push note (`climb`) is the "ooh" at half the level, the page's 0.1 against 0.2.
     No Echo samples, no recording of a voice | `MERC_PARTIALS` (`kit/sound.ts:146-148`), the
     lowpass (`:248-249`), `MERC_VIBRATO` (`:48`), `MERC_GAIN` (`:62`), `contourVoice`
     (`:409-423`); `NG_LOWPASS_HZ`, `TRILL_HZ`, `TRILL_DEPTH`, `AIR_HZ`, `AIR_Q`, `AIR_LEVEL`,
     `NG`, `LIP_TRILL` (`kit/timbre.ts:19-26`, `:29-32`, `:53-81`); `PUSH_GAIN`
     (`lesson-07/range-toy.ts:52`); L7 FACTS 82; L6 film FACTS 81 | code, read, and checked by
     `facts-check.py`. How the pipeline makes each is § 2a. Not yet synthesised or measured: the
     sound round does both
102. **The film's sounds, at their exact pitches, contours and lengths.** None belongs to a
     recording; each is drawn on screen from the same numbers it is synthesised from. The tune
     runs at 0.5 s a crotchet and 1.0 s a minim, the page's pace. A siren's path is linear in
     semitones between its points.

     | Sound (cues) | Who sings | Timbre | Notes or path | Length | Lesson's fact |
     | ------------ | --------- | ------ | ------------- | ------ | ------------- |
     | `twinkle` (`twinkle-hid`, `twinkle-col`) | Merc | "ooh", each note its own voice | the first line from E3: E3 E3 B3 B3 C♯4 C♯4, then B3 a minim | 4.0 s | 27, 83 |
     | `siren-oo` (`siren`) | Merc | "ooh" | E3 at 0 s, up to C♯4 at 2.8 s, C♯4 held to 3.2 s, back down to E3 at 6.0 s | 6.0 s | 56, 82 |
     | `siren-trill` | Merc | lip trill | the same path | 6.0 s | 82 |
     | `siren-ng` | Merc | "ng" | the same path | 6.0 s | 82 |
     | `climb` | no host | "ooh" at half level | A2 for 0.3 s; then 24 moves, the first at 0.3 s and one every 0.15 s, each a 0.02 s slide up a semitone; A4 reached at 3.77 s and held to 4.35 s | 4.35 s | 85 |
     | `siren-duo` | Merc and Tavi together | "ng" | Merc's path, and Tavi's an octave up: E4 at 0 s, C♯5 at 2.8 s, held to 3.2 s, E4 at 6.0 s | 6.0 s | 54, 56, 82 |
     | `turn` (a pause) | none | room tone only | the viewer's siren: the guide's head sweeps the dashed hill | 6.0 s | 58, 62 |

     The notes' frequencies:

     | Note | MIDI | Hz | Note | MIDI | Hz | Note | MIDI | Hz |
     | ---- | ---- | ------ | ---- | ---- | ------ | ---- | ---- | ------ |
     | A2 | 45 | 110.00 | F3 | 53 | 174.61 | D♯4 | 63 | 311.13 |
     | D♯3 | 51 | 155.56 | B3 | 59 | 246.94 | E4 | 64 | 329.63 |
     | E3 | 52 | 164.81 | C♯4 | 61 | 277.18 | A4 | 69 | 440.00 |
     |  |  |  |  |  |  | C♯5 | 73 | 554.37 |

     A2 and A4 are the column's ends, D♯3 and D♯4 the lit band's, F3 the push curve's lowest
     point. A siren's rate is 9 semitones in 2.8 s, 3.21 semitones a second. Differences from
     the page, each on purpose:
     - The page plays the tune's first two lines, 8.0 s; the film plays the first line, 4.0 s,
       twice. The first line alone runs from do up to la, so it spans the tune's 9 semitones
       (27; `facts-check.py`).
     - The page's Step 1 siren plays on "ng" (`range-toy.ts:320`); the film's first siren is on
       "oo", the plain voice, so the two new sounds arrive in chapter 2 with their names (106).
     - The page's push note moves once on a press, waits 0.4 s, then repeats every 0.15 s
       (`hold-repeat.ts:18-19`), and sounds for 0.6 s after its last move
       (`range-toy.ts:56`). The film's stands 0.3 s on A2, then moves every 0.15 s, and keeps the
       0.6 s.

     Every onset and length is in `tools/facts-check.py` (`SOUNDS`; `--md` prints them) | the
     page's code: the tune (`lesson-07/range-data.ts:154-164`), the siren (`:63-72`, `:96-103`),
     the column (`:51-58`), the push note (`range-toy.ts:482-494`), the way a path is sung
     (`kit/sound.ts:409-423`; `kit/run.ts:132-151`) | code, read; `facts-check.py` compares its
     data with those files and its lengths with `script.json`. The mixer's pitches are to be
     measured in the sound round
103. **The bed and the silences (a specification for the sound round).** A quiet open fifth on E,
     the film's home note, E3 164.81, B3 246.94 and E4 329.63 Hz: Lesson 2's pad, as Lesson 6's
     film had it on C. It sounds only in the eight act transitions (`act1` to `act5`, `sing`,
     `recap`, `next`) and under ten pauses in which nothing is judged by ear and nobody sings:
     `hook`, `q0`, `q-siren`, `predict2`, `predict3`, `q1`, `q2`, `q3`, `break` and `card`.
     Everywhere else it is silent: under every line and every sound, and in five pauses that
     keep only the room tone.
     - `predict`: the tune is heard on both sides of it, and the viewer judges what was just
       heard; the page plays the two with nothing between them.
     - `breathe` and `turn`: the viewer breathes and sings alone, as the page's take is silent.
     - `feel` and `rest`: care holds, as in Lesson 6's film.

     Room tone runs under the whole film. The title and end stings are Lesson 1's chimes
     | MASTER-PLAN D9; PRODUCTION-PIPELINE § 3; L6 film FACTS 83 and the director's call 18 on
     it (room tone, never the pad, where the viewer judges by ear); L5 film (its pad under the
     predicts and the quiz) | design; arithmetic (B3 is 7 semitones over E3 and E4 is 5 over
     B3). No one has heard it
104. **The cold open and the promise.** Frame 0 is Lesson 6's tease figure (L6 film FACTS 94) as
     its last shot holds it: the two-octave column with its middle half lit, its ends dimmed and
     "2 octaves" beside it, with no tune and no note names. `twinkle-hid` is the page's first
     play, "Play "Twinkle"", which works before a choice and draws no notes (83); it comes first
     in the film so the frame and a sound open it. o1 is LESSON.md's Tavi line, word for word:
     the lesson's misconception as her question (L7 FACTS, Unsupported: the belief has no data
     behind it as a measured belief, so it is voiced only as a question). b1 is LESSON.md's Merc
     line, word for word. b2 is the page's predict asked aloud with its two choices ("The column
     is two octaves, 24 semitones: the span books often give one voice type, such as tenor or
     alto. How much of it does "Twinkle, Twinkle" use?"), without "24 semitones" and the two
     examples, which the picture and b3 carry, over a 2.0 s hold (`predict`; CURIOSITY-MOMENTS
     § 3.2's 2 s). `twinkle-col` is the page's second play, each note lighting on the column.
     The page's reveal is "Less than half. The whole tune spans 9 semitones, from do up to la,
     and the column spans 24. A song asks for a slice of your voice, and you choose where the
     slice sits. This lesson is about where." The film says it in two lines: b3, "Less than
     half: nine semitones of the column's twenty-four."; and b4, its third sentence word for
     word. "From do up to la" is on screen, with the page's kind line for the other choice. o2
     is the hook (1), "So" before it, asked once the slice has been seen to slide up into the
     dimmed top and settle in the lit middle. b5 is the page's promise, word for word
     | LESSON.md, Header and Cold open; `learn/07.html:366`, `:396-400`, `:458`, `:499`;
     `lesson-07/cold-open.ts`; CURIOSITY-MOMENTS § 2 (Lesson 7) and § 3.2 | carried, and read in
     the built page; `facts-check.py` compares o1, b1 and b5 with it
105. **The recall.** b6 is Lesson 3's quick-check question 1, word for word after "From Lesson
     3:", and b7 is its answer and its feedback, word for word. The page asks Lesson 3's
     questions 1 and 4; the film carries one, as Lessons 5 and 6's films did, and takes question
     1: chapter 1's first line builds on it ("that stretch"), and Lesson 5's film already asked
     question 4. Merc asks it, as in Lesson 6's film (its director's call 9). The page's "Four
     words you'll meet" has no line and no strip in the film: each word arrives in its chapter,
     as a chip beside the thing it names (siren in b8, lip trill in b12, range in b16, voice type
     in b24) | LESSON.md, Recall and Four words; `lesson-03/quiz-questions.ts:32-37`
     | carried; `facts-check.py`
106. **Chapter 1, the siren.** o3 is Step 1's heading. b8 is Step 1's second sentence ("A siren
     does that smoothly: one glide up from a low note and back down"), with "that stretch" for
     the recall's "stretched longer and tighter", said ten seconds before. b9 is the film's own
     predict, on what Step 1 states ("On the pitch line it draws a hill") and quiz question 1
     asks: a staircase or one smooth hill, over a 1.5 s hold (`q-siren`). `siren` is Merc's
     siren, the signature: the glowing line sweeping the chart, the middle band lit and the ends
     dimmed. It is on "oo", where the page's Step 1 plays "ng" (102). b10 is Step 1's "sliding,
     never stepping". o4 is Step 1's Notice ("the line ... turns round inside the lit middle,
     well short of the column's ends") as her question, and b11 is Step 1's instruction, word
     for word after "On purpose." | LESSON.md, Step 1 and Quick check 1 | carried
107. **Chapter 2, lip trills and "ng".** o5 is Step 2's heading. b12 is Step 2's first sentence,
     word for word. b13 is its second, without "at the back of the roof of your mouth", the
     plain-language gloss of the soft palate, which is on screen beside the drawing. The siren
     sounds straight after each description, on the path of chapter 1. o6 is Step 2's Notice
     ("one line for all three: the siren is the shape; the sound is your choice") as her
     re-explanation. b14 is Step 2's "Both partly close the sound's way out. Voice teachers and
     therapists have long used them", joined. o7 is the page's "Do they help singers?" as her
     question, and b15 its answer, in the page's words: "Studies that test singers are still
     few" (Step 2), "most had no comparison group" and "still open" (quiz question 2's
     feedback). The film says nothing more of what these exercises do: no benefit, no
     protection, no model (15 is cut, § 5). The page's optional quiet siren along with Merc is
     not in the film: nobody is asked to sing before the comfort check | LESSON.md, Step 2 and
     Quick check 2 | carried
108. **Chapter 3, the range.** o8 is Step 3's heading. b16 is Step 3's first two sentences in
     short: "Those two octaves" are the column's, on screen with its label since b2, and "a
     guide, not a rule: some voices reach further" keeps both of the page's cautions. o9 is her sincere guess, the film's own.
     b17 is Step 3's "a range can move" and its study, word for word after "It can move.",
     with "the" before "highest note" and "range". b18 is Step 3's last sentence and its Notice
     ("it fits in many places, but in the lit middle it has room to spare at both ends"), while
     the slice slides in silence | LESSON.md, Step 3 | carried
109. **Chapter 4, the middle, and the mix-up.** o10 is Step 4's heading, then the mix-up card's
     belief as her question. Step 4 opens "Because a note there may need the least push."; in
     the film that sentence would answer the predict that follows, so the study comes first.
     b19 is Step 4's study, word for word, then the film's own predict, "at the bottom, or near
     a comfortable pitch?", which is the source's own contrast ("PTP may be minimal at a
     "comfortable" pitch rather than the lowest pitch tested", 30), over a 2.0 s hold
     (`predict2`). `climb` is the page's push note, as its Try plays it ("press and hold
     Higher: the note climbs the column, bottom to top"), with the gauge beside it. On the
     page the Merc of the chart's voice mouths it (`range-toy.ts:492`); in the film it belongs to
     no host, so that no host is seen to sing through two octaves (the director's question 3).
     b20 is the reveal in Step 4's words ("seemed least near a comfortable pitch, and higher
     towards the top"), "not at the bottom" answering the predict. The gauge's
     small print, "An illustration of what a small study suggests: the shape, not
     measurements.", is on screen for as long as the gauge is. b21 is Step 4's last sentence,
     word for word. o11 is her re-explanation, with Step 4's "may need the least push" as "may
     take the least push", then the better idea as her question, in the words of the page's
     one-sentence challenge ("why the widest range doesn't make the best singer"). b22 answers
     "Right.", then names the mix-up, word for word, and why it seems right, word for word; "a
     common mix-up" is the card's own name, and no line says most people think it. b23 is the
     card's better idea, word for word. Of the card's three pieces of evidence, two are the
     film's two demonstrations (the cold open's slice, this chapter's study) and the third is
     chapter 5 | LESSON.md, Step 4 and its Common mix-up card; Wrap, One-sentence challenge
     | carried
110. **Chapter 5, voice types.** o12 is Step 5's heading. b24 is the four words' "Voice type"
     ("a name for a kind of voice"), and the six are the app's bands, named on screen (41). b25
     is Step 5's predict, word for word, over a 2.0 s hold (`predict3`). b26 is its reveal
     without the third thing teachers listen for, "where it changes gear (Lesson 11)". b27 is
     the reveal's example: "could be a soprano", as the page has it, and no note is named
     aloud (100). o13 is Step 5's Notice as her re-explanation. b28 is Step 5's "A voice type
     is a label, not a box: the spans overlap", then "A range alone can't name yours.", the
     film's answer to o12, which rests on 39 ("Vocal range itself does not determine a singer's
     voice type") | LESSON.md, Step 5 | carried
111. **Sing it, and the viewer's turn.** One gentle siren on "ng", once, the CURRICULUM's
     checkpoint, after the comfort line. The order: b29, the task; b30, the comfort line; b31,
     the comfort check's six conditions, word for word, voiced as Lesson 5's film voiced them;
     b32, Lesson 5's film's line for a listener, "the line" for "the ring"; b33, the voice
     choice in Lesson 5's film's form ("my ..., or Tavi's, an octave up") with the page's cue,
     "Copy the way Merc's voice slides, not the exact notes"; b34, Your turn, word for word
     after "Hum "ng"."; b35, the register line; b36, the stop line; b37 and `siren-duo`, the
     model, both hosts together an octave apart, so a low or a high voice hears its own; b38
     and `breathe`, 1.1 s, as Lesson 5's film; `turn`, 6.0 s, as long as the siren just heard.
     Nothing listens: no microphone, no line for the viewer, no reading, no lit band (59), and
     the hosts stand still with no sound arcs. Then b39 and `feel`, 1.8 s, as Lesson 5's film;
     b40, the page's line after a siren that lit no band, "That's it: one gentle siren, done.",
     since the film lights none; b41 and b42, the page's lines. The doctor lines (53) are on
     screen, not voiced: small from b30, at full size from b42's "Uncomfortable?" and through
     `rest`, 4.0 s with no voice, as Lesson 6's film held them. Lesson 3's care line (47) is in
     the care block on screen. Not in the film: the page's optional warm-up, its "Again", its
     reading lines and "What this does" | LESSON.md, Sing it; `learn/07.html:1268-1275`,
     `:1299`, `:1398-1412`; `lesson-07/siren-lines.ts:11-16`; L5 film `SCRIPT.md` (s11, s12);
     L6 film FACTS 91 | carried; `facts-check.py` compares b30, b31, b35, b40 to b42 and the
     doctor lines with the page. Every line here is on the coach's list (§ 3)
112. **The recap.** Three of the page's four quick-check questions, each word for word and
     each asked by Merc: question 1 (b44, answered by b45, its right answer), question 3 (b46,
     answered by b47, its right answer without the colon's second half) and question 4 (b48;
     Tavi commits "Not always?" after the hold, o14; b49 is its right answer). Question 2, on
     the studies, stays on the page: chapter 2 says it once, and a recap card could only repeat
     the caution. Each answer is shown by the object that taught it: the hill, the slice, the
     two singers | LESSON.md, Quick check | carried
113. **The practise card and the rest card, in two beats.** First the Vocal Range Test: b50 is
     the page's first two sentences in one ("...hold one comfortable note, then sing back five
     notes it plays"); b51 is "the span in semitones" with the page's "The span is today's
     measurement, not a score: keep the glides comfortable."; b52 is "Free, in your browser:"
     and the address. On screen and not voiced: that the test scores the five notes and the
     hold (65a); that it names the voice type the range overlaps most and a famous singer of
     that type, each "a broad guide, not a verdict" (66a, 69a); and the card's care line. Then
     the rest card: b53 is the page's "Rest today" card after a question that says who it is
     for, as Lesson 6's film's is. The page's whole card goes in the YouTube description, with
     the lesson's page first | LESSON.md, Wrap, Practise it; `learn/07.html:1711-1729`
     | carried
114. **Next time.** b54; b55 is Lesson 8's tease line and o15 its hook, both word for word (6).
     The figure is CURIOSITY-MOMENTS § 2's for Lesson 7: a four-beat grid, claps on 1 and 3,
     and a dashed row on 2 and 4 with a "?". Nothing sounds but the voices (the director's
     question 5), and the film never says which beats are strong or what a backbeat is
     | CURIOSITY-MOMENTS § 2, Lessons 7 and 8; LESSON.md, Wrap; `kit/season.ts:322`;
     `kit/lesson-copy.ts:113` | carried; `facts-check.py`
115. **Each sung sound sits inside its voice's presets.** Merc's tune and sirens run from E3 to
     C♯4, inside the bass (E2 to E4), baritone (G2 to G4) and tenor (C3 to C5) presets; Tavi's
     siren from E4 to C♯5, inside the alto (F3 to F5), mezzo-soprano (A3 to A5) and soprano (C4
     to C6). No host sings outside the lit middle of its own column, and none sings `climb`,
     which covers the whole column | `VOCAL_RANGES` (`src/stores/settings-store.ts:91-152`);
     L7 FACTS 56 | code and arithmetic (`facts-check.py`)
116. **What the address opens.** mercurypitch.com/vocal-range-test is the test's own document,
     not the main app, so a first visit meets no First Light; its own one-screen overview and,
     in some regions, a cookie banner are the test's own screens. So neither the card nor the
     end card carries a first-visit line | L7 FACTS 64, 72a (`src/e2e/lesson-marker.spec.ts`)
     | carried from the lesson's reading of the code; not walked in a browser in this step, and
     never on production

### 2a. How the pipeline makes each of the hosts' own sounds

Every sound a host makes in this film is synthesised in `tools/mix.py`, as Lesson 6's sung cues
were, from the numbers in `tools/facts-check.py`. Nothing is recorded and no service is called.

| Sound | How it is made | What exists already |
| ----- | -------------- | ------------------- |
| Merc's "Twinkle" on "ooh" | one voice a note: the partials through the 2,600 Hz lowpass, the vibrato from each note's start | Lesson 6's `ooh(midi, dur, amp)`, in this project's `tools/mix.py` as copied |
| Merc's siren on "oo" | one voice whose frequency follows the path, sample by sample (the phase is the running sum of the frequency), the vibrato added to the path in cents | Lesson 5's `ooh(base, cents, amp, ...)` (`l5film/tools/mix.py:292-310`), which sang its pushed and eased notes on drawn contours to the cent |
| The siren on "ng" | the same, with each partial's level set by a 900 Hz lowpass on its own moving frequency: partial k at 1 / (1 + (k f / 900)²), as the mixer already models the 2,600 Hz one | the same function with the lowpass as a parameter: a few lines |
| The siren on a lip trill | the "oo" siren times a level of 0.65 + 0.35 sin(2π 22 t), plus band-passed noise from a fixed seed at 0.12, under the same wobble | Lesson 5's `page_noise` and its band-pass (`l5film/tools/mix.py:338-372`) made the page's breath puff the same way |
| Tavi's siren, an octave up | the same path 12 semitones higher | as Lesson 6's Tavi notes |

So every one can be made, and none needs a new kind of tool. Two cautions, both for the sound
round. The "ng" and the lip trill are the page's illustrations: nobody has judged by ear whether
they read as a hum and as a trill in the film's mix (L7 LESSON.md asks the coach to listen to
them on the page). And the scratch voice cannot say "ng" as a sound (100), so the spoken name and
the sung sound do not match until the final voices do.

## 3. The vocal coach's lines

Lesson 7 is a voice lesson, so the coach signs off its script and its film (MASTER-PLAN § 7;
CURRICULUM, Lesson 7). Every film line or sound that carries a voice line or exercise on
LESSON.md's list for the coach, or that tells the viewer how to use the voice, is marked
`[coach]` in `script.json`: 35 events. Word for word here, as the film says them.

| Line | Word for word | The lesson's item, and what the film changed |
| ---- | ------------- | -------------------------------------------- |
| `twinkle-hid`, `twinkle-col` | (Merc sings the tune's first line from E3, 4.0 s, twice) | "The sounds played only for listening": the page plays two lines, the film one |
| `siren` | (Merc's siren on "oo", E3 up to C♯4 and back, 6.0 s) | "Merc's siren, a demonstration": the page's first siren is on "ng" |
| b11 | "On purpose. When you sing one, keep it gentle, at about speaking volume, and go only as high as is easy." | "Step 1's siren instruction", word for word after "On purpose." The page follows it with Lesson 3's care line and the comfort line; the film says the comfort line before the singing (b30) and shows the care line there |
| b12 | "A lip trill sends the siren through loose, buzzing lips." | Step 2, word for word (11) |
| `siren-trill` | (the same siren on a synthesised lip trill) | "The sounds played only for listening": an illustration, to be heard |
| b13 | ""Ng" is the sound at the end of "sing": the back of your tongue touches the soft palate, so the sound leaves through your nose." | "Step 2's "ng"" (reworded in the plain-language review). Changed: "at the back of the roof of your mouth" is on screen, not voiced |
| `siren-ng` | (the same siren on a synthesised "ng") | as `siren-trill` |
| b14 | "Yes. Both partly close the sound's way out, and voice teachers and therapists have long used them." | Step 2, its two sentences joined |
| b15 | "That's still open. Studies that test singers are few, and most had no comparison group." | "Step 2's question" and quiz question 2's feedback, in the page's words |
| b19 | "In a small study, eight adults with untrained voices sang their quietest note at ten pitches across their range. Where did a note seem to need the least air pressure: at the bottom, or near a comfortable pitch?" | "Step 4's study", word for word, then the film's predict (new) |
| `climb` | (the push note climbs the column from A2 to A4 at half level, 4.35 s; no host sings it) | "Step 4's push note ... for listening only" |
| b20 | "Near a comfortable pitch, not at the bottom. The pressure seemed least there, and higher towards the top." | "Step 4's study", its finding; "not at the bottom" is the film's |
| b23 | "The better idea: a song asks for a slice of your voice, sung with ease. Put the slice in your comfortable middle." | The mix-up card's better idea, word for word. Not on the lesson's list; marked because it says where to sing |
| b29 | "Your turn: one gentle siren on "ng"." | "The checkpoint: one siren on "ng"" |
| b30 | "Sore, hoarse or unwell today? Just listen along." | "The comfort check" (48) |
| b31 | "Choose listening if anything hurts or singing has felt uncomfortable, if your voice feels unusually hoarse or tired, if notes you usually reach have suddenly gone, if you're ill, or if talking or singing feels like hard work today." | "The comfort check, Lesson 3's six conditions" (50), word for word. Voiced, as in Lesson 5's film; Lesson 6's film showed them (the director's question 1) |
| b32 | "Listening along? Rest your voice and watch the line." | ""Just listen today"" (52): Lesson 5's film's line, with "the line" |
| b33 | "Otherwise, copy my siren, or Tavi's, an octave up: the way it slides, not the exact notes." | "The voice choice" (54) and the cue "Copy the way Merc's voice slides, not the exact notes" (56). The film has no buttons, so both hosts sing |
| b34 | "Hum "ng". Start on an easy low note, glide up only as far as is easy, and come back down, at about speaking volume." | "The checkpoint" (58): Your turn, word for word but for "Then" |
| b35 | "If your voice flips on the way up, let it: that's a change of register, a switch between your voice's gears, which every voice has." | "The register line" (57), word for word but for "(Lesson 11)". The lesson asks the coach whether "let it" is the right cue; the film inherits the question |
| b36 | "Stop immediately if anything feels uncomfortable." | "The stop line" (51) |
| b37, `siren-duo` | "Listen first." (Merc and Tavi sing the siren together on "ng", an octave apart, 6.0 s) | "Merc's siren ... on "ng" from E3 up to C♯4 and back (lower voice) or from E4 to C♯5 (higher), 6 seconds" (56): both at once |
| b38, `breathe` | "Breathe in." (1.1 s) | Lesson 5's film's cue; the page's status line is "Breathe, then hum one siren on "ng", up and back." |
| `turn` | (6.0 s of room tone: the viewer's siren, a head sweeping a dashed hill; nothing listens) | "The checkpoint": the page's take ends when the singer stops, at most 10 s after it starts; the film gives the siren's own 6.0 s (the director's question 4) |
| b39, `feel` | "How did that feel? Easy, workable, effortful, or uncomfortable?" (1.8 s) | ""How did that feel?"" (60), as Lesson 5's film asks it |
| b40 | "Easy or workable? That's it: one gentle siren, done." | "The new Easy and Workable lines": the line for a siren that lit no band, since the film lights none. No "Again" |
| b41 | "Effortful? Keep it gentle: rest before you sing again." | Lesson 3's line (60) |
| b42 | "Uncomfortable? Thanks for saying so. That's enough singing for today: rest your voice." | Lesson 3's line (60) |
| `rest`, the doctor lines (on screen) | "If hoarseness or discomfort lasts more than a couple of weeks, see a doctor (a GP or an ear, nose and throat specialist). If it's very painful, or breathing or swallowing is hard, get help straight away." | "Lesson 3's doctor lines" (53): on screen and in the description, small from b30, full size from b42 through 4.0 s with no voice. Lesson 5's film voiced them (the director's question 1) |
| The care line (on screen) | "Lesson 3's care lines still apply: stop if your voice feels scratchy or hoarse." | "Lesson 5's care line" (47): in the care block, not voiced |
| b50 | "Practise it. The Vocal Range Test has you glide up and back down and hold one comfortable note, then sing back five notes it plays." | "The practice card's Vocal Range Test" (65a), the card's first two sentences in one |
| b51 | "It shows the span your glides held, in semitones: today's measurement, not a score. Keep the glides comfortable." | The card (26, 66a): "The span is today's measurement, not a score: keep the glides comfortable." |
| b52 | "Free, in your browser: mercurypitch dot com slash vocal range test." | The card (68a) |
| The card's small lines (on screen) | "it scores the five notes and the hold"; "the span is today's measurement, not a score"; "it names the voice type your range overlaps most, and a famous singer of that type: a broad guide, not a verdict"; "Sore, hoarse or unwell today? Just listen along. Keep the glides comfortable." | The card's other sentences (65a, 66a, 69a) and its care line, in short |
| b53 | "Felt effortful or uncomfortable, or listened along today? Rest today. The Vocal Range Test will be here when your voice feels comfortable." | "the rest card after "Effortful", "Uncomfortable" or "Just listen today"" (60); the opening question is the film's, as in Lesson 6's |

Not in the film, so not on this list: Step 2's optional quiet siren along with Merc; the
optional warm-up (three sighs, a lip trill, a hum or a soft "oo"); "Again"; the checkpoint's
reading lines and the lit band; "What this does"; the famous singer by name; the proposed
lip-trill link; and the proposed plainer answers (Easy, OK, Hard work, Uncomfortable), which the
film takes when Lesson 3 does.

## 4. Illustrations without claims

- The range chart is the film's drawing of the page's own diagram, in the app's pitch-canvas
  colours: pitch as height, one faint row a semitone. It is not a screenshot of the app.
- The column, two octaves, is a common span books give a voice type (23), and its lit middle
  half is the app's own middle half (35): a drawing convention, never anyone's measured comfort.
  Lit and dimmed are always a word and a pattern as well as brightness: "middle", and "the ends"
  with a fine hatch.
- Merc's siren and its three sounds are synthesised on one path (82, 101); none is a recording,
  and the shimmer of the line's head on the lip trill is its 22 Hz wobble drawn, in brightness
  only: pitch is height, so the line never moves with it.
- Gold marks one thing only, the fit: the slice, the tune's span on the column (the bracket in
  the cold open; the same slice in chapter 3, on the mix-up card and on recap card 2).
- The six small brackets in chapter 3 are a drawing of "varied by several semitones", labelled
  an illustration: the study's abstract gives no figure for any recording (26).
- The push gauge's curve follows the shape Solomon 2007's abstract describes, with no numbers,
  and says so in its small print for as long as it is on screen (85). "A third of the way up"
  and "at F3" are the drawing's own lowest point, not a finding: no line says either.
- `climb` is a note on a chart, sung by no host. It runs through the whole column because the
  gauge needs every row; it is quiet, it is not a model to copy, and the gauge beside it shows
  its top needing the most push. No host sings above the lit middle anywhere in the film.
- The small drawings of the lips and of the tongue at the soft palate picture what b12 and b13
  say (11, 12). They show where the way out narrows; they claim nothing about what that does.
- Singer A and Singer B illustrate the Vocal range article's example (38); the six bands are
  the app's own, labelled as the Vocal Range Test's broad guide (41).
- The guide for the viewer's turn is the siren's hill alone, with no column, no lit band and no
  note names: a shape to copy, and a clock. Nothing listens, and no line on it is the viewer's.
- The break drawn in a small copy of the hill, for the register line, pictures "a flip": a
  jump in the line. It is not a measurement of where anyone's voice changes (57).
- "a fair guess", under each predict's other pill, is the page's kind line or the film's own
  with a reason from FACTS (28, 31, and Step 5's "a range is easy to compare"); the film calls
  no choice wrong.
- Lesson 8's tease figure draws claps as dots on a four-beat grid. It shows a set-up, with a
  "?" on the row that moves.

## 5. Left out: no support found, or not the film's to say

- Any benefit of a warm-up, a siren, a lip trill or "ng": that they protect the voice, help it
  recover, widen a range, or improve singing. No source the lesson read supports one (20), and
  the house rules bar health claims. The film says only that the studies of singers are few.
- "A good singer has the widest range" as what most people believe: no data. It is voiced as
  Tavi's question and named "a common mix-up", the card's own name.
- How many notes a whole voice can reach; any figure for anyone's range. The film gives only
  the books' two octaves, as a guide.
- That the middle half of a range, or of a siren, is where anyone is comfortable (35).
- Any number from the pressure study, and "a third of the way up" as a finding (30, 85).
- "Training extends your range"; "you can learn to sing higher"; any invitation to go higher,
  wider, louder or longer; "as high as you can". The viewer's siren goes "only as far as is
  easy".
- That the film or the app hears, checks or scores the viewer's siren. That the Vocal Range
  Test scores the span.
- Registers as a problem: b35 says every voice has them, and nothing calls a flip a break to
  fix (Lesson 11's subject).
- Which voice type the viewer is: b28 says a range alone cannot name it.
- What a backbeat is, and which beats are strong (Lesson 8's reveal).
- Supported, but cut for length: the computer model (15); "More push also makes a note louder
  and a little higher (Lesson 5)" (31); "where it changes gear" among what teachers listen for
  (37); "books draw them differently" as a line (40, on screen); "In MercuryPitch, the voice type
  in Settings just picks the notes drills use; change it freely" (42, to the description); the
  tune's second line; the siren played slowly; the page's "Four words you'll meet" as a line;
  quick-check question 2; the Go deeper drawers (the review's eight studies, the pull towards
  the middle, the X-rays and the scans); the card's sentences on the scores, the voice type and
  the famous singer as lines (on screen instead).

## 6. What could not be sourced, and what was done instead

- **How "ng" is said aloud.** The scratch voice reads the two letters. Whether the final voices
  say the letters, or hum the sound itself, is not written anywhere in the series' documents.
  Done instead: the script writes "ng", as the lesson does, the pronunciation list names the
  choice (100), and it is the director's question 6.
- **Whether the synthesised "ng" and lip trill read as what they are named.** No source, and no
  ear has judged them in a film's mix; the lesson itself calls them illustrations and asks the
  coach to listen. Done instead: the film names each before it sounds, draws the lips and the
  tongue beside it, and leaves the judgement to the sound round and the coach.
- **That a viewer can copy a 6.0 s siren in a 6.0 s window.** No source. The page lets the
  take run until the singer stops, up to 10 s. Done instead: the film gives the siren's own
  length after "Breathe in" and a 1.1 s breath, and asks the director (question 4).
- **What the typed address opens** (116) was not walked in a browser in this step, and
  production is never touched. Done instead: carried from the lesson's reading of the code and
  its end-to-end test; the director's walk on dev before the card is built, as for Lesson 6.
- **Lesson 3's film** is not readable from this session, so the care lines are carried from
  Lesson 7's page, which carries Lesson 3's page, and from Lessons 5 and 6's films.
- **The plainer four answers** to "How did that feel?" are a proposal on Lesson 3's list. The
  film uses the page's labels as built today (`learn/07.html`: Easy, Workable, Effortful,
  Uncomfortable).
- **How each special word sounds in the final voices** ("tessitura", "mezzo-soprano", "ng",
  the address): only the scratch voice's phonemes were read (100). Done instead: the spellings
  are listed for the voicing round, to be checked by ear there.
- **What only a person can settle** (none of it checked): whether the three sirens sound
  different enough, and alike enough, to carry "same line, three sounds"; whether the push
  note's quiet climb helps or distracts; the final voices' pace, which only the first voiced
  assembly gives; every pronunciation; and the coach's view of every line in § 3.
