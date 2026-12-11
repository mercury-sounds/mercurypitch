# Facts: Lesson 7 film, Slides, sirens and your range

`claim | source | how it was verified`, as the series' facts files are kept. This is the film's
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

**Which lesson was read.** Lesson 7's facts 1 to 88
(`docs/plans/find-your-pitch/lessons/07-slides-sirens-range/FACTS.md`) bind the film exactly as
they bind the page, by the same numbers, and every scoping note there holds here. They were read
in the director's export of the series documents, `series-main/` in the session scratchpad:
`origin/main` at `d6394254e` (2 December 2026), exported 3 December 2026 (LEAD-ANSWERS 1). The
repository's working tree is an older branch and was not used for any document. Another lesson's
fact is written "L3 FACTS 23"; another film's, "L6 film FACTS 94". The film's own facts run on
from 100 (89 to 99 are left free for the lesson).

**The page's code** was read at the same commit, `d6394254e`, with `git show <commit>:<path>` in
the repository, never from a working tree (code beats prose): `learn/07.html`,
`src/features/lessons/lesson-07/` (`range-data.ts`, `range-toy.ts`, `hold-repeat.ts`,
`cold-open.ts`, `siren-lines.ts`), and in `src/features/lessons/kit/`: `timbre.ts`, `sound.ts`,
`run.ts`, `season.ts` and `lesson-copy.ts`; `src/features/lessons/lesson-03/quiz-questions.ts`;
`src/stores/settings-store.ts`. `python3 -I tools/facts-check.py` holds every sound below as
data, reads the same files at that commit, and checks the tune, the sirens, the column, the push
curve, the bands, the singers, the timbres, the presets, the counts the script says aloud, the
lines the film carries from the page and the director's rules (for draft 2: no number from either
study, one name for the push, no "rows", how "ng" is said, Tavi's guesses; for the last pass: the
term defined at its first use, the reason in b11 and in b21, the holds, the chapter leads, the
branches' order, the six middle notes, and the words the picture notes may not use): 109
checks, all passing on 3 December 2026. Frequencies are f = 440 × 2^((m − 69) / 12) (`hz`, `kit/notes.ts`;
L7 FACTS 81), to two decimals, as that tool printed them.

No voice, image, video or music service was called. The scratch voices are local Kokoro. No sound
was rendered: every sound below is a specification for the mixer, to be measured from its output
in the sound round, as Lesson 6's were. No web source was fetched: every study is cited as
Lesson 7's FACTS read it.

## 1. The lesson's facts the film uses

By the lesson's number. "Lines" are `script.json` ids (b = Merc, o = Tavi); "s05" is a scene's
picture (`SCRIPT-DRAFT.md`).

| Fact | What the film says or shows | Lines and picture |
| ---- | --------------------------- | ----------------- |
| 1 | The hook: "Why is your comfortable middle worth more than your highest note?" | in type, word for word, in s01 and on the title; Merc's b4 ends "Put it where singing feels easiest: your comfortable middle." and Tavi asks it in her own words, o2 (104); asked again as o10's first question; answered in a sentence by b21, "That's why your comfortable middle is worth more: a note there may need the least push." (109), after b19 and b20; b22 follows |
| 3 | The recall is Lesson 3's quick check, asked afresh: its question 1, word for word, answered by its feedback | b6, `q0`, b7; s04 (105) |
| 5 | The objectives, the misconception, the signature, the checkpoint and the practice drill follow the CURRICULUM card | b5 (the promise, which names one warm-up, a gentle siren: 104); o1, o10, b22 (the misconception); s05 (the signature, drawn as CURRICULUM shows it: LEAD-ANSWERS 38); s11 (the checkpoint); b53, b50 to b52 |
| 6 | Next lesson: Lesson 8's tease line and its hook | b55, o15; s13 (114) |
| 8 | A siren is one smooth glide from a low note up and back down, sliding rather than stepping | b8, o4, b45; `siren`; s05's chip |
| 9 | For a higher note the vocal folds stretch longer and tighter, and vibrate faster | b7 (Lesson 3's feedback), b8 ("It stretches them") |
| 10 | Pitch is height: a glide up and back down draws a hill | o4, b44 ("on the chart": no line says "pitch line", 112), b45; every chart |
| 11 | A lip trill is singing through loose lips that buzz, a "brrr" | b12; s06's drawing and the word "brrr", on screen only |
| 12 | "Ng" is the sound at the end of "sing": the back of the tongue at the soft palate, the back of the roof of the mouth, so the sound goes through the nose | b13; s06's side view; the gloss of the soft palate is on screen, not voiced (107) |
| 13 | Both partly close the sound's way out | b14 |
| 14 | Voice teachers and therapists have long used them | b14 ("used", never "hailed as efficacious") |
| 15 | In a computer model, partly closed lips raised the air pressure above the vocal folds | not in the film (§ 5); the page keeps it |
| 16 | For singers the evidence is thin: a scoping review found eight studies; most had no comparison group; "few" is about studies of singers | o7, b15; s06's card ("studies that test singers: still few") |
| 17 | In healthy voices many studies look mainly at what changes straight away | behind b15's "still open"; not said |
| 20 | No source read shows that a lip trill, a hum or a warm-up protects the voice | the film claims no benefit for any warm-up: b15 is all it says of their effect |
| 21 | The siren draws the same pitch line on "ng", on a lip trill and on "oo" | b12a (the predict), b12b, o6; `siren`, `siren-trill`, `siren-ng` on one path (102), each drawn in its own stroke and named in a key of three rows; s06 ("one line · three sounds") |
| 22 | A range is the span from a voice's lowest note to its highest | b16; s07's bracket |
| 23 | Books often give a voice type two octaves, 24 semitones ("often": a second source's types run from 17 to 31) | b2 (with the page's "such as tenor or alto"), b3, b16; s01's label, "2 octaves · 24 semitones" |
| 24 | Some voices reach beyond those spans | b16 ("voices differ": with 23's second source, whose types are narrower or wider) |
| 25 | The spans are guides | b16 ("a guide, not a rule") |
| 26 | A measured range can move: in one study, for the average adult, the lowest note, the highest note and the range each varied by several semitones across recordings | b17, its gist, with none of the design's numbers (108); b51 ("today's measurement"); s07's drifting bracket, an illustration |
| 27 | "Twinkle, Twinkle" spans 9 semitones, do up to la; in E, from E3 to C♯4 | b1 (it names the tune), b3 ("the whole tune stays inside nine semitones of twenty-four": one line is sung, and the whole tune fits), b4, b22, b47 (the slice); `twinkle-col`; the gold bracket, "the whole tune: 9 of 24 semitones" |
| 28 | It uses six of its scale's seven notes | not in the film since draft 2 (LEAD-ANSWERS 17): the first line lights three semitones, so the reason read wrongly. The pill under Tavi's guess says "a fair guess" alone |
| 29 | "Twinkle" is in the public domain in the UK and the US; only its bare melody is played, synthesised | `twinkle-col` (L6 FACTS 28 to 30, through L7 FACTS 29) |
| 30 | In one small, preliminary study, adults with untrained voices sang their quietest note at pitches across their range; the air pressure a note needed seemed least near a comfortable pitch, and higher towards the top; so "a note there may need the least push" (the page's Step 4, its first sentence) | b19, b20; b21, the reason, in the page's words; `climb` and the gauge (109); hedged: "small", "seem", "seemed", "may". The design's numbers are neither said nor shown |
| 31 | More push makes a note louder and a little higher, and higher notes need more pressure | o10a (her guess, "At the bottom?"), and the kind line under her pill, on screen: "a fair guess: higher notes do need more push" |
| 32 | Tessitura: the comfortable middle, where singing feels easiest | b4, which defines "comfortable middle" at its first use, as where singing feels easiest (LEAD-ANSWERS 26); b21, which names it tessitura; its chip in s01, and in s08 hanging from the gauge's "less" end, never on the band; b38, b40a and b40b, the noticing lines, rest on it |
| 33 | Teachers place solo singers in a voice type more by where their voices sit comfortably than by range | b26, b49 ("count too") |
| 35 | The lit band is a middle half: the column's, D♯3 to D♯4. A drawing convention borrowed from the app, never anyone's measured comfort | every chart; its one word is "middle", and it is never called "comfortable middle" or "tessitura"; o4 ("the lit middle"); nothing else is lit: the two singers' spans are outlined brackets (LEAD-ANSWERS 26). CURRICULUM's signature calls the band "the comfortable band"; this fact calls it a drawing, and this fact wins (LEAD-ANSWERS 38); § 4 |
| 36 | A voice type is a name for a kind of voice | b24; s09's chip |
| 37 | Teachers consider range, where a voice is most comfortable, its colour (how it sounds) and where it changes | b26 (comfort and how it sounds; the transition points are left to the page) |
| 38 | Two singers who both reach from A3 to C6 could be a soprano, comfortable high, and a mezzo-soprano, comfortable lower | b25, b27, o13, b48, o14, b49; s09's two bars, each "could be", each span an outlined bracket |
| 39 | Labels, not boxes: the types overlap, and range alone does not decide a type | b28 |
| 40 | Books draw the spans differently | on screen only, s09's small print |
| 41 | The app's six bands: Bass E2–E4, Baritone G2–G4, Tenor C3–C5, Alto F3–F5, Mezzo-soprano A3–A5, Soprano C4–C6 | b24 names the six as they land; `band-notes` sounds their middle notes (86); no band carries a note name on screen (LEAD-ANSWERS 34): one line at D4 (y 394 on the bands' scale), inside all six, which share C4 to E4, carries "the spans overlap" with the shelf's text (9j; LEAD-ANSWERS 166) |
| 46 | The siren cue: gentle, at about speaking volume, only as high as is easy; a lesson never asks for the whole range or rewards a wide one | b11, whose first sentence is the reason, "a siren never asks for your whole range" (LEAD-ANSWERS 26), then the cue; b34 |
| 47 | "Lesson 3's care lines still apply: stop if your voice feels scratchy or hoarse." | on screen only, with b11, the page's order (106) |
| 48 | "Sore, hoarse or unwell today? Just listen along." before any singing beyond a comfortable hum | on screen with b11; voiced as b30 before the siren; on the practise card, on screen (113) |
| 50 | The comfort check's six conditions | b31: the page's one sentence, word for word, "if" on every clause (111) |
| 51 | "Stop immediately if anything feels uncomfortable." | b36 |
| 52 | "Just listen today": listening along, Merc sings the siren and nothing listens | b32 (Lesson 5's film's line for a listener, with "the line") |
| 53 | The doctor lines | b42a, voiced once, word for word, on the "Uncomfortable" branch, the first of the three; their type is up through the line and `rest`, 1 s after it; the YouTube description (111) |
| 54 | The two voices: lower with Merc, higher with Tavi, an octave up | `model-merc`, o13c, `model-tavi`; s11's two labels, "Merc: lower" and "Tavi: an octave up" |
| 56 | Merc's siren runs from E3 up to C♯4 and back (Tavi's from E4 to C♯5), 9 semitones, inside every preset of its group, and turns round inside the lit middle, 2 semitones under its top; the viewer copies the way it slides, not the notes | every siren; o4, o13a, b33 |
| 57 | A jump on the way up is a change of register, and every voice has registers | o13b (her question, in the page's words), b35 (its answer, word for word from "that's") |
| 58 | The checkpoint's dose: Merc's siren, then one siren of the viewer's | b29, b37, `model-merc`, `model-tavi`, b38, b38a, `turn`: one siren of the viewer's, no "Again" (111) |
| 59 | The reading describes the take and scores nothing | not in the film: nothing listens, so there is no reading and no lit band after the viewer's turn (111) |
| 60 | "How did that feel?", its four answers and the lines each leads to | b39, `feel`; then b42 (without "Thanks for saying so.", LEAD-ANSWERS 15), o13d and b41, and b40 last (LEAD-ANSWERS 27, 34); the rest card, b53 |
| 62 | Nothing is recorded, kept or sent | by construction in a film: `turn` is room tone; s10 ("Nothing listens") |
| 64, 71, 72a | The Vocal Range Test is its own document at mercurypitch.com/vocal-range-test; a first visit never meets First Light | b52; s12, s14 (116) |
| 65a | The test: two glides, a hold of one comfortable note, then five notes from the middle of the range to sing back; it scores the five notes and the hold | b50 ("five notes from the middle of your range"); the scores, on screen only (113) |
| 66a, 67a | It shows the lowest and highest notes the glides held and the span in semitones, and names the voice type the range overlaps most, "a broad guide, not a verdict" | b51 (the span); on the card, small, "a broad voice-type guide: a label, not a box" (LEAD-ANSWERS 39); the famous singer goes to the description (113) |
| 68a | "Free, in your browser." | b52 |
| 81 | The frequencies of every note | every sound (102) |
| 82 | Merc's siren: 6.0 s, 2.8 s up on a path even in semitones, a 0.4 s turn and 2.8 s back; three timbres on the same path | the film's sirens (101, 102) |
| 83 | "Twinkle": 0.5 s a crotchet and 1.0 s a minim, from E3; its notes lit on the column only after the predict's choice | `twinkle-col` (the first line, once, after the hold: 102, 104) |
| 85 | The push gauge: the illustrative curve p = ((s − 8) / 16)², lowest a third of the way up, at F3; the note sounds at one fixed, quiet level | `climb`; s08's gauge, its trace and its small print (109) |
| 86 | Each of the six bands has a button that plays its middle note in the soft tone (E3, G3, C4, F4, A4, C5). Singer A and Singer B share A3 to C6, comfortable from E4 to E5 and from C4 to C5 | `band-notes`: the six middle notes, low to high (102, 110); s09's two bars; b27 |
| 87 | The chart's windows and the column, A2 to A4, its middle half D♯3 to D♯4 lit | every chart |

Facts from other lessons and films, beyond those carried above:

| Fact | What the film uses | Lines and picture |
| ---- | ------------------ | ----------------- |
| L3 quick check 1 | "When you sing a higher note, what are your vocal folds doing?" and its feedback, "Stretched longer and tighter, they vibrate faster.", which holds its answer, "Vibrating faster" (`src/features/lessons/lesson-03/quiz-questions.ts:32-37`) | b6, b7 |
| L6 film FACTS 94 | Lesson 6's film ends on Lesson 7's tease line, "Books often give a voice type two octaves.", on this film's hook, and on a two-octave column with its middle half lit, no tune and no note names (its STORYBOARD 13a, 13b; `assets/lib/column.js`) | frame 0; b2 opens on the tease line's words; the hook is in type (104) |
| L5 film (its `SCRIPT.md`) | The care of a voice lesson's film, voiced: the comfort line, the six conditions, "Listening along? Rest your voice and watch the ring.", the stop line, "Breathe in.", "How did that feel? Easy, workable, effortful, or uncomfortable?", a line for each answer, and the doctor lines | b30 to b32, b36, b38 to b42a (111) |
| L8 FACTS 1; L7 FACTS 6 | Lesson 8's hook, "Why does the same song feel different when you clap on 2 and 4 instead of 1 and 3?" (`kit/season.ts:322`), and its tease, "Same song, same speed. Only the claps move." (`kit/lesson-copy.ts:113`) | b55, o15; s13 |
| L8's cold open | What a backbeat is, and which beats are strong | never shown or said: it is Lesson 8's reveal (114) |

## 2. The film's own facts

100. **Voice spellings, and how "ng" is said.** The script spells for the voice, and captions and
     the picture write the lesson's own forms (`tools/script-draft.py`, `SAY`): "tessitoora" for
     tessitura, "metso-soprano" for mezzo-soprano, "mercurypitch dot com slash vocal range test" for
     mercurypitch.com/vocal-range-test. Numbers are said as words ("nine semitones",
     "twenty-four") and printed as figures where they count something ("9 of 24 semitones");
     Lesson 8's hook keeps its figures, "2 and 4 instead of 1 and 3", as the season writes it. No
     note is named aloud: "A three" reads as the article in the scratch voice. "brrr" is on
     screen only. **"ng"** (LEAD-ANSWERS 7 and 24): the final voices cannot be
     auditioned, so wherever a line asks for "ng" as a sound to make or hear it says "the "ng"
     sound" (b14, b29, o5) or "the "ng" sound, as in "sing"" (b34), which reads as plain
     English whether the voice hums it or names the letters; b13 defines it beside "sing".
     Captions and the picture write "ng" | design; LEAD-ANSWERS 7, 24 | the scratch voice's
     phonemes were read for every spelling (Kokoro's tokenizer, in Lesson 5's environment):
     tessitura reads "tessicher-a" and tessitoora "tessi-tor-a"; mezzo reads with a z and metso
     with "ts"; "bass" reads as the voice; "ng" reads as the two
     letters; the address reads as written. `facts-check.py` checks that no line holds a bare
     "ng". Nothing has been checked by ear: the voice step judges the takes
101. **One voice, three timbres, and one tone that is no voice.** Every sung sound is the synthesised "ooh" of the app's demo voice, as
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

     The push note (`climb`) is the "ooh" at half the level, the page's 0.1 against 0.2. The
     six bands' middle notes (`band-notes`, LEAD-ANSWERS 33) are not sung: they are the page's
     soft tone, as its band buttons play them: partials 1, .3, .11, .05, .024, .012 through a
     3,400 Hz lowpass at Q 0.5, with no vibrato, at 0.13 against the "ooh"'s 0.2. Two
     hosts never sing at once: two voices with the same partials and vibrato an octave apart
     would fuse into one (script critic 01, predicted, not heard; LEAD-ANSWERS 16). No Echo
     samples, no recording of a voice | `MERC_PARTIALS` (`kit/sound.ts:146-148`), the lowpass
     (`:248-249`), `MERC_VIBRATO` (`:48`), `MERC_GAIN` (`:62`), `contourVoice` (`:409-423`);
     `NG_LOWPASS_HZ`, `TRILL_HZ`, `TRILL_DEPTH`, `AIR_HZ`, `AIR_Q`, `AIR_LEVEL`, `NG`,
     `LIP_TRILL` (`kit/timbre.ts:19-26`, `:29-32`, `:53-81`); `PUSH_GAIN`
     (`lesson-07/range-toy.ts:52`); the soft tone (`kit/sound.ts:186`, `NOTE_GAIN` `:54`, its
     lowpass `:248`) and `playBand` (`lesson-07/range-toy.ts:567-571`); L7 FACTS 82; L6 film FACTS 81 | code, read, and checked by
     `facts-check.py`. How the pipeline makes each is § 2a. Not yet synthesised or measured: the
     sound round does both
102. **The film's sounds, at their exact pitches, contours and lengths.** None belongs to a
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
     | `turn` (a pause) | none | room tone only | the viewer's siren: the guide's head sweeps the hill (the "ng" pair, in chrome: LEAD-ANSWERS 65) in 6.0 s, rests at its end and fades over the window's last 2.0 s (LEAD-ANSWERS 63); no counter | 8.0 s | 58, 62 |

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
       lesson that is heard. No host sings them: the six run from E3 to C5, wider than the
       notes that all of one host's presets share (115).

     Every onset and length is in `tools/facts-check.py` (`SOUNDS`; `--md` prints them) | the
     page's code: the tune (`lesson-07/range-data.ts:154-164`), the siren (`:63-72`, `:96-103`),
     the column (`:51-58`), the bands and their middle notes (`:286-297`), the push note
     (`range-toy.ts:482-494`), the way a path is sung (`kit/sound.ts:409-423`;
     `kit/run.ts:132-151`) | code, read; `facts-check.py` compares its data with those files
     and its lengths with `script.json`. The mixer's pitches are to be measured in the sound
     round
103. **The bed and the silences (a specification for the sound round).** A quiet open fifth on E,
     the film's home note, E3 164.81, B3 246.94 and E4 329.63 Hz: Lesson 2's pad, as Lesson 6's
     film had it on C. It sounds only in the eight act transitions (`act1` to `act5`, `sing`,
     `recap`, `next`) and under eleven pauses in which nothing is judged by ear and nobody
     sings: `predict`, `hook`, `q0`, `q-trill`, `predict2`, `predict3`, `q1`, `q2`, `q3`,
     `break` and `card`. Since draft 2 the cold open's predict comes before the tune's one
     playing, so nothing heard is being judged there. Everywhere else it is silent: under every
     line and every sound, and in five pauses that keep only the room tone.
     - `breathe` and `turn`: the viewer breathes and sings alone, as the page's take is silent.
     - `feel`, `rest` and `notice`: care holds, as in Lesson 6's film. `notice` is the 1.5 s
       after "Where did the glide feel easiest?" (LEAD-ANSWERS 27).

     Room tone runs under the whole film. The title and end stings are Lesson 1's chimes
     | MASTER-PLAN D9; PRODUCTION-PIPELINE § 3; L6 film FACTS 83; L5 film (its pad under the
     predicts and the quiz) | design; arithmetic (B3 is 7 semitones over E3 and E4 is 5 over
     B3). No one has heard it
104. **The cold open and the promise** (LEAD-ANSWERS 17, 20, 24, 26, 29, 35, 37). Frame 0 is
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
108. **Chapter 3, the range** (LEAD-ANSWERS 12, 20, 24). o8 is Step 3's heading. b16 is Step 3's
     first sentence, then its two cautions as "Two octaves is a guide, not a rule: voices
     differ." Draft 1's "some voices reach further" read as a floor. b17 is the study's gist in
     two short sentences, with none of its design's numbers, voiced or on screen: "And a range
     can move. Across recordings in one study, the average adult's lowest note, highest note
     and range each varied by several semitones." "Across recordings" and "the average adult"
     are the lesson's own scoping (26). Not in draft 2: Tavi's guess before it (o9, the first
     cut of the length rule, DECISIONS 6), and the slice sliding on the column (b18: the slice
     idea is voiced three times, LEAD-ANSWERS 18) | LESSON.md, Step 3 | carried
109. **Chapter 4, the middle, and the mix-up** (LEAD-ANSWERS 12, 13, 17, 18, 20, 24, 26, 28, 30,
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
       `turn`, 8.0 s: the head sweeps the hill (the "ng" pair, in chrome) at the siren's own 6.0 s, rests at its
       end and fades over the window's last 2.0 s (LEAD-ANSWERS 63), so "How did that feel?" does not land on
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
114. **Next time** (LEAD-ANSWERS 6). b54; b55 is Lesson 8's tease line and o15 its hook, both
     word for word (6). The figure is CURIOSITY-MOMENTS § 2's for Lesson 7: a four-beat grid,
     claps on 1 and 3, and a dashed row on 2 and 4 with a "?". Nothing sounds but the voices:
     hearing the backbeat is Lesson 8's to give. The film never says which beats are strong or
     what a backbeat is | CURIOSITY-MOMENTS § 2, Lessons 7 and 8; LESSON.md, Wrap;
     `kit/season.ts:322`; `kit/lesson-copy.ts:113` | carried; `facts-check.py`
115. **Each sung sound sits inside its voice's presets.** Merc's tune and sirens run from E3 to
     C♯4, inside the bass (E2 to E4), baritone (G2 to G4) and tenor (C3 to C5) presets; Tavi's
     siren from E4 to C♯5, inside the alto (F3 to F5), mezzo-soprano (A3 to A5) and soprano (C4
     to C6). No host sings outside the lit middle of its own column, and none sings `climb`,
     which covers the whole column, or `band-notes`, which run from E3 to C5 | `VOCAL_RANGES` (`src/stores/settings-store.ts:91-152`);
     L7 FACTS 56 | code and arithmetic (`facts-check.py`)
116. **What the address opens.** mercurypitch.com/vocal-range-test is the test's own document,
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

### 2a. How the pipeline makes each of the hosts' own sounds

Every sound in this film, a host's or not, is synthesised in `tools/mix.py`, as Lesson 6's sung cues
were, from the numbers in `tools/facts-check.py`. Nothing is recorded and no service is called.

| Sound | How it is made | What exists already |
| ----- | -------------- | ------------------- |
| Merc's "Twinkle" on "ooh" | one voice a note: the partials through the 2,600 Hz lowpass, the vibrato from each note's start | Lesson 6's `ooh(midi, dur, amp)`, in this project's `tools/mix.py` as copied |
| Merc's siren on "oo" | one voice whose frequency follows the path, sample by sample (the phase is the running sum of the frequency), the vibrato added to the path in cents | Lesson 5's `ooh(base, cents, amp, ...)` (`l5film/tools/mix.py:292-310`), which sang its pushed and eased notes on drawn contours to the cent |
| Merc's siren on "ng" (chapter 2, and the model) | the same, with each partial's level set by a 900 Hz lowpass on its own moving frequency: partial k at 1 / (1 + (k f / 900)²), as the mixer already models the 2,600 Hz one | the same function with the lowpass as a parameter: a few lines |
| Merc's siren on a lip trill | the "oo" siren times a level of 0.65 + 0.35 sin(2π 22 t), plus band-passed noise from a fixed seed at 0.12, under the same wobble | Lesson 5's `page_noise` and its band-pass (`l5film/tools/mix.py:338-372`) made the page's breath puff the same way |
| Tavi's siren on "ng", alone, an octave up | the "ng" siren on the path 12 semitones higher | as Lesson 6's Tavi notes |
| The six bands' middle notes (no host's) | one soft tone a note: six partials (1, .3, .11, .05, .024, .012), each at the level a 3,400 Hz lowpass leaves it, no vibrato, a short attack and release, at 0.65 of the "ooh" | `ooh(midi, dur, amp)` with the soft tone's partials and no vibrato: a few lines |

So every one can be made, and none needs a new kind of tool. The hosts no longer sing together,
so nothing depends on two synthesised voices staying apart by ear. One caution for the sound
round: the "ng" and the lip trill are the page's illustrations, and nobody has judged by ear
whether they read as a hum and as a trill in the film's mix (L7 LESSON.md asks the coach to
listen to them on the page).

## 3. The vocal coach's lines

Lesson 7 is a voice lesson, so the coach signs off its script and its film (MASTER-PLAN § 7;
CURRICULUM, Lesson 7). Every film line or sound that carries a voice line or exercise on
LESSON.md's list for the coach, or that tells the viewer how to use the voice, is marked
`[coach]` in `script.json`: 43 events. Word for word here, as the film says them. "(new)" and
"(changed)" are against draft 1; "last pass" marks what the director's calls 26 to 39 changed,
after the second script critic.

| Line | Word for word | The lesson's item, and what the film changed |
| ---- | ------------- | -------------------------------------------- |
| `twinkle-col` | (Merc sings the tune's first line from E3, 4.0 s, once) | "The sounds played only for listening": the page plays two lines, the film one |
| b4 (changed, last pass) | "This song asks for a slice of your voice, and you choose where the slice sits. Put it where singing feels easiest: your comfortable middle." | The mix-up card's better idea ("Put the slice in your comfortable middle"), in the cold open, with the term defined at its first use in fact 32's words. Not on the lesson's list; marked because it says where to sing |
| `siren` | (Merc's siren on "oo", E3 up to C♯4 and back, 6.0 s) | "Merc's siren, a demonstration": the page's first siren is on "ng" |
| b11 (changed, last pass) | "On purpose: a siren never asks for your whole range. When it's your turn, keep it gentle, at about speaking volume, and go only as high as is easy." | "Step 1's siren instruction", word for word after "When it's your turn" (the page: "When you sing one"), now after its reason, in fact 46's words. The comfort line and Lesson 3's care line are on screen with it, the page's order |
| b12 | "A lip trill sends the siren through loose, buzzing lips." | Step 2, word for word (11) |
| `siren-trill` | (the same siren on a synthesised lip trill) | "The sounds played only for listening": an illustration, to be heard |
| b13 | ""Ng" is the sound at the end of "sing": the back of your tongue touches the soft palate, so the sound leaves through your nose." | "Step 2's "ng"" (reworded in the plain-language review). "at the back of the roof of your mouth" is on screen, not voiced |
| `siren-ng` | (the same siren on a synthesised "ng") | as `siren-trill` |
| b14 (changed, last pass) | "Both the lip trill and the "ng" sound partly close the sound's way out, and voice teachers and therapists have long used them." | Step 2, its two sentences joined, as the answer to Tavi's "Then why those two?" (he no longer quotes the question) |
| b15 | "That's still open. Studies that test singers are few, and most had no comparison group." | "Step 2's question" and quiz question 2's feedback, in the page's words |
| b19 (changed, last pass) | "In one small study, adults with untrained voices sang their quietest note at pitches across their range. Where did a note seem to need the least push of breath: at the very bottom, or higher up?" | "Step 4's study", without "eight" and "ten", and with "push" for "air pressure"; then the film's predict, whose choices no longer hold the answer |
| `climb` (changed) | (the push note climbs the column from A2 to A4 at half level, 7.0 s; no host sings it) | "Step 4's push note ... for listening only". Slower than the page's, with half a second more at its lowest point. Silent if the coach would rather no two-octave climb is heard (LEAD-ANSWERS 4) |
| b20 (changed, last pass) | "Higher up: near a comfortable pitch. The push seemed least there, and greater towards the top." | "Step 4's study", its finding, with "push"; it opens on the predict's own words |
| b21 (new on this list, last pass) | "That's why your comfortable middle is worth more: a note there may need the least push. Singers call it your tessitura." | Step 4's first sentence ("Because a note there may need the least push.") and its last ("Singers call that comfortable middle ... your tessitura."), as the answer to the hook. Marked now because it says what a note in the comfortable middle may need; "may" is the page's own hedge |
| b22 (changed, last pass) | "Right. "A good singer has the widest range" is a common mix-up. The better idea: a song like "Twinkle" asks for a slice of your voice, sung with ease, in your comfortable middle." | The mix-up card's better idea, with "a song like "Twinkle"" for "a song" and "in" for "Put the slice in". Marked because it says where to sing |
| `band-notes` (new, last pass) | (six notes in the soft tone, low to high, half a second each: E3, G3, C4, F4, A4, C5, the six bands' middle notes; no host sings them) | "The sounds played only for listening" (FACTS 81 to 86): the page's band buttons play one middle note a press, for 1 s; the film plays the six in a row |
| b29 (changed, last pass) | "Next, a warm-up: one gentle siren, on the "ng" sound." | "The checkpoint: one siren on "ng"", named a warm-up; "Next", so the turn is announced once |
| b30 | "Sore, hoarse or unwell today? Just listen along." | "The comfort check" (48) |
| b31 (changed, last pass) | "Choose listening if anything hurts or singing has felt uncomfortable, if your voice feels unusually hoarse or tired, if notes you usually reach have suddenly gone, if you're ill, or if talking or singing feels like hard work today." | "The comfort check, Lesson 3's six conditions" (50): the page's one sentence, word for word, "if" on every clause |
| b32 | "Listening along? Rest your voice and watch the line." | ""Just listen today"" (52): Lesson 5's film's line, with "the line" |
| b34 (changed) | "Otherwise, hum the "ng" sound, as in "sing". Start on an easy low note, glide up only as far as is easy, and come back down, at about speaking volume." | "The checkpoint" (58): Your turn, word for word after "as in "sing"" |
| b33 (changed) | "No. Copy the way my voice slides, not the exact notes." | The cue "Copy the way Merc's voice slides, not the exact notes" (56), as the answer to Tavi's "Do I have to hit your notes?" |
| b35 (changed) | "Let it: that's a change of register, a switch between your voice's gears, which every voice has." | "The register line" (57), as the answer to Tavi's "What if my voice flips on the way up?". The lesson asks the coach whether "let it" is the right cue; the film inherits the question |
| b36 | "Stop immediately if anything feels uncomfortable." | "The stop line" (51) |
| b37, `model-merc` (changed) | "Listen first." (Merc sings the siren on "ng", 6.0 s) | "Merc's siren ... on "ng" from E3 up to C♯4 and back (lower voice)" (56) |
| `model-tavi` (new) | (after her "Can I try it, an octave up?", Tavi sings the siren on "ng" from E4 up to C♯5 and back, 6.0 s) | "... or from E4 to C♯5 (higher)" (56): in turn, where draft 1 sang both at once |
| b38, `breathe` (changed, last pass) | "Now you. Notice where it feels easiest. Breathe in." (1.1 s) | Lesson 5's film's cue, with what to notice (32) said before the glide; the page's status line is "Breathe, then hum one siren on "ng", up and back." |
| b38a (new) | "And glide." | The start cue, as the window opens: draft 1 had none |
| `turn` (changed, last pass: its picture) | (8.0 s of room tone: the viewer's siren; the head sweeps the hill, the "ng" pair in chrome, in 6.0 s, rests at its end and fades over the window's last 2.0 s (LEAD-ANSWERS 63); no counter; nothing listens) | "The checkpoint": the page's take ends when the singer stops, at most 10 s after it starts. The coach confirms the length (LEAD-ANSWERS 5) |
| b39, `feel` | "How did that feel? Easy, workable, effortful, or uncomfortable?" (1.8 s) | ""How did that feel?"" (60), as Lesson 5's film asks it |
| b42 (changed, last pass: its place) | "Uncomfortable? That's enough singing for today: rest your voice." | Lesson 3's line (60), without "Thanks for saying so." (LEAD-ANSWERS 15). Now the first of the three branches |
| b42a, `rest` (changed, last pass: its place) | "If hoarseness or discomfort lasts more than a couple of weeks, see a doctor (a GP or an ear, nose and throat specialist). If it's very painful, or breathing or swallowing is hard, get help straight away." (then 1.0 s) | "Lesson 3's doctor lines" (53), word for word, voiced once on the "Uncomfortable" branch, as in Lesson 5's film. They no longer end the turn |
| b41 (changed, last pass) | "Keep it gentle: rest before you sing again." | Lesson 3's line (60), without its cue word "Effortful?": it answers Tavi's "What if it felt effortful?" |
| b40 (changed, last pass: its place) | "Easy or workable? That's it: one gentle siren, done." | "The new Easy and Workable lines": the line for a siren that lit no band. No "Again". Now the last branch, so most viewers leave the turn on their own line |
| b40a, `notice`, b40b (changed, last pass) | "Where did the glide feel easiest?" (1.5 s) "That's near your comfortable middle." | For the coach: a noticing line for the "Easy or workable" answer only, resting on 32 (the comfortable middle is where singing feels easiest), now with a hold for the viewer's own answer. It names no note and no band (LEAD-ANSWERS 14, 27) |
| b53 (changed: its place) | "Felt effortful or uncomfortable, or listened along today? Rest today. The Vocal Range Test will be here when your voice feels comfortable." | "the rest card after "Effortful", "Uncomfortable" or "Just listen today"" (60): before the practise card |
| b50 (changed) | "Felt easy or workable? Practise it. The Vocal Range Test has you glide up and back down, hold one comfortable note, then sing back five notes from the middle of your range." | "The practice card's Vocal Range Test" (65a): who it is for, and "from the middle of your range" back |
| b51 (changed) | "It shows your span in semitones: today's measurement, not a score. Keep the glides comfortable." | The card (26, 66a): "The span is today's measurement, not a score: keep the glides comfortable." |
| b52 | "Free, in your browser: mercurypitch dot com slash vocal range test." | The card (68a) |
| On screen with b11 (changed: its place) | "Sore, hoarse or unwell today? Just listen along." and "Lesson 3's care lines still apply: stop if your voice feels scratchy or hoarse." | The page's order after Step 1's instruction (47, 48) |
| The card's small lines (on screen; changed, last pass) | "it scores the five notes and the hold"; "the span: today's measurement, not a score"; "a broad voice-type guide: a label, not a box"; "Sore, hoarse or unwell today? Just listen along." | The card's other sentences, in short. Two are new: the voice-type guide, which the test's own page leads with (LEAD-ANSWERS 39), and the comfort line, since the card sends the viewer to two glides (LEAD-ANSWERS 31). The famous singer goes to the description |

Tavi's four questions in the turn (o13a, o13b, o13c, o13d) are not marked: they instruct nobody.
For the coach to confirm, beyond the words: the order of the three feeling branches,
"Uncomfortable", then "Effortful", then "Easy or workable" (LEAD-ANSWERS 27); the 8.0 s of the
viewer's turn (LEAD-ANSWERS 5); and whether the quiet climb is heard (LEAD-ANSWERS 4).
Not in the film, so not on this list: Step 2's optional quiet siren along with Merc; the
optional warm-up (three sighs, a lip trill, a hum or a soft "oo"); "Again"; the checkpoint's
reading lines and the lit band; "What this does"; the famous singer; the proposed lip-trill
link; and the proposed plainer answers (Easy, OK, Hard work, Uncomfortable), which the film
takes when Lesson 3 does.

## 4. Illustrations without claims

- The range chart is the film's drawing of the page's own diagram, in the app's pitch-canvas
  colours: pitch as height, one faint line a semitone. It is not a screenshot of the app.
- The column, two octaves, is a common span books give a voice type (23), and its lit middle
  half is the app's own middle half (35): a drawing convention, never anyone's measured comfort.
  Its one word is "middle". It is never labelled "comfortable middle" or "tessitura", and the
  hook's type is not set level with it (LEAD-ANSWERS 13). Lit and dimmed are always a word and a
  pattern as well as brightness: "middle", and "the ends" with a fine hatch.
- "Comfortable middle: where singing feels easiest" (32) is a chip of its own: by Merc in the
  cold open, clear of the column; with "= tessitura" in chapter 4, hanging from the gauge bar's
  "less" end, off the chart's height axis; and as the noticing line's answer by the guide after
  the turn. It is a definition, not a place on the chart (LEAD-ANSWERS 26).
- Merc's siren and its three sounds are synthesised on one path (82, 101); none is a recording.
  Each is drawn in its own stroke, and a key of three rows names them: a thin plain line for
  "oo", short dashes 22 to the second for the lip trill, and a pair of thin lines just outside
  the dashes for "ng", so all three show on one path and none hides another (LEAD-ANSWERS 36).
  The strokes differ in texture only: pitch is height, so no line's height moves with a buzz.
- Gold marks one thing only, the fit: the slice, the tune's span on the column (the bracket in
  the cold open; the same slice on the mix-up card and on recap card 2).
- The drifting ends of the bracket in chapter 3 are a drawing of "varied by several semitones",
  labelled an illustration: the study's abstract gives no figure for any recording (26), and no
  count of recordings is drawn.
- The push gauge's curve follows the shape Solomon 2007's abstract describes, with no numbers,
  and says so in its small print for as long as it is on screen (85). The trace the climbing
  note leaves has the column's axis for its height (the note) and the gauge's for its distance
  from the column (the push); the point nearest the column is the drawing's own lowest point.
  "A third of the way up" and "at F3" are that point, not a finding: no line says either, and
  no number or note name marks it. The trace's shape has no name in the film.
- `climb` is a note on a chart, sung by no host. It runs through the whole column because the
  gauge needs every semitone; it is quiet, it is not a model to copy, no line asks anyone to
  copy it, and the gauge beside it shows its top needing the most push. No host sings above the
  lit middle anywhere in the film.
- The small drawings of the lips and of the tongue at the soft palate picture what b12 and b13
  say (11, 12). They show where the way out narrows; they claim nothing about what that does.
- Singer A and Singer B illustrate the Vocal range article's example (38); each singer's
  comfortable span is an outlined bracket on her bar, never a lit fill. The six bands are the
  app's own, labelled "broad bands" (41), with no note names on them; a bead at the middle of
  each band lights as its middle note sounds (86).
- The guide for the viewer's turn is the siren's hill alone, with no column, no lit band and no
  note names. Merc's path and Tavi's are two heights of one shape, labelled "lower" and "an
  octave up"; the viewer's hill, the "ng" pair in chrome, is at neither (LEAD-ANSWERS 65). Nothing listens, no line on it is the
  viewer's, and no counter or timer runs in the viewer's window (LEAD-ANSWERS 27).
- The break drawn in a small copy of the hill, for the register line, pictures "a flip": a
  jump in the line. It is not a measurement of where anyone's voice changes (57).
- "a fair guess" is the film's kind line, and it stands only where Tavi has guessed: alone in
  the cold open, and with a reason from FACTS in chapter 4 (31). Chapter 5's predict has no
  kind line, since nobody guesses there (LEAD-ANSWERS 34). The film calls no choice wrong.
- Text on screen: outside the cards, at most about 20 words stand at once, and each picture note
  says what leaves as the next thing lands. Each study appears as a short label, not as Merc's
  sentence: "one study · repeated recordings" and "one small study · quietest notes"
  (LEAD-ANSWERS 34).
- Lesson 8's tease figure draws claps as dots on a four-beat grid. It shows a set-up, with a
  "?" on the row that moves.

## 5. Left out: no support found, or not the film's to say

- Any benefit of a warm-up, a siren, a lip trill or "ng": that they protect the voice, help it
  recover, widen a range, or improve singing. No source the lesson read supports one (20), and
  the house rules bar health claims. The film says only that the studies of singers are few.
- "A good singer has the widest range" as what most people believe: no data. It is voiced as
  Tavi's question and named "a common mix-up", the card's own name.
- **What songs in general ask for.** The page says "A song asks for a slice of your voice" (its
  reveal, its mix-up card and quiz question 3's answer), on the strength of one tune (27). The
  lesson's facts hold no second song, so the film says "this song" once and "a song like
  "Twinkle"" twice, and its b1 names the tune (LEAD-ANSWERS 18, 30, 37). The page's wording is
  the lesson's to settle.
- **Either study's numbers.** The pressure study's eight adults and ten pitches, and the range
  study's three recordings a day, two days and month or two apart, are neither said nor shown
  (LEAD-ANSWERS 20, 24); "several semitones" is the range study's own finding, in its words.
- How many notes a whole voice can reach; any figure for anyone's range. The film gives only
  the books' two octaves, as a guide.
- That the middle half of a range, or of a siren, is where anyone is comfortable (35).
- "A third of the way up" as a finding (30, 85).
- "Training extends your range"; "you can learn to sing higher"; any invitation to go higher,
  wider, louder or longer; "as high as you can". The viewer's siren goes "only as far as is
  easy".
- That the film or the app hears, checks or scores the viewer's siren. That the Vocal Range
  Test scores the span.
- Registers as a problem: b35 says every voice has them, and nothing calls a flip a break to
  fix (Lesson 11's subject).
- Which voice type the viewer is: b28 says a range alone cannot name it.
- What a backbeat is, and which beats are strong (Lesson 8's reveal).
- Supported, but not voiced: the computer model (15); "More push also makes a note louder and a
  little higher (Lesson 5)" (31); the lip trill and "ng" as warm-ups in the promise (the viewer
  does one siren); "pitch line" as a word (the recap says "the chart"); the six bands' spans as
  note names (41: no band carries one on screen); "where it changes gear" among
  what teachers listen for (37); "books draw them differently" (40, on screen); "In
  MercuryPitch, the voice type in Settings just picks the notes drills use; change it freely"
  (42, to the description); "it uses six of its scale's seven notes" (28); the tune's second
  line; the siren played slowly; the slice sliding on the column in chapter 3 (84); the page's
  "Four words you'll meet" as a line; quick-check question 2; the Go deeper drawers; the card's
  sentences on the scores, the voice type and the famous singer.

## 6. What could not be sourced, and what was done instead

- **How "ng" is said aloud.** The final voices cannot be auditioned. Done instead: every line
  that asks for it says "the "ng" sound" or sets it beside "sing", so it reads either way (100;
  LEAD-ANSWERS 7); the voice step judges the takes by ear.
- **Whether the synthesised "ng" and lip trill read as what they are named.** No source, and no
  ear has judged them in a film's mix; the lesson itself calls them illustrations and asks the
  coach to listen. Done instead: the film names each before it sounds, draws the lips and the
  tongue beside it, draws each line in its own texture, and leaves the judgement to the sound
  round and the coach.
- **That a beginner can copy a siren on cue.** No source. Done instead: "Breathe in.", 1.1 s,
  "And glide.", then 8.0 s for a 6.0 s shape (LEAD-ANSWERS 5); the coach confirms the length.
- **What the typed address opens** (116): the director walked it on dev on 3 December 2026
  (LEAD-ANSWERS 39). Production is never touched.
- **Lesson 3's film** is not readable from this session, so the care lines are carried from
  Lesson 7's page, which carries Lesson 3's page, and from Lessons 5 and 6's films.
- **The plainer four answers** to "How did that feel?" are a proposal on Lesson 3's list. The
  film uses the page's labels as built today (`learn/07.html`: Easy, Workable, Effortful,
  Uncomfortable).
- **How each special word sounds in the final voices** ("tessitura", "mezzo-soprano", "ng",
  the address):
  only the scratch voice's phonemes were read (100). Done instead: the spellings are listed for
  the voicing round, to be checked by ear there.
- **What only a person can settle** (none of it checked): whether the three sirens sound
  different enough, and alike enough, to carry "the same line"; whether the push note's quiet
  climb helps or distracts; the final voices' pace, which only the first voiced assembly gives;
  every pronunciation; whether a listener follows b31's one long sentence; whether the six
  quick notes of chapter 5 read as six voice types; whether the care card fits above y 864; and
  the coach's view of every line in § 3 and of the branches' order.
