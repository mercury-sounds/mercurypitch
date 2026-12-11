# Words check: the final takes against the script

Written by `tools/import.py`. Each take was transcribed by the aligner's own model (wav2vec2-base-960h, greedy CTC: the likeliest letter of every 20 ms, with no dictionary and no language model) and set beside its script line as that model spells it (capitals, the apostrophe, a numeral as its word). No other service heard the takes.

**A difference is a prompt for a person to listen, not a verdict.** The model spells by ear ("DIAPHRAM", "TAVY"), so most differences are its spelling. Two things sort them: a stretch counts as spelling when its letters, spaces aside, are 0.6 or more alike (the model also joins and splits words); and "scratch too" marks a stretch the model heard the very same way in the Kokoro take of the line, which speaks the script by construction. "Weakest word" is the script word the forced alignment found least support for (mean log-probability of its letters; nearer 0 is surer).

- Lines checked: 72.
- Words differ, to listen to first: 12 (o1, o2, o4, o5, o7, o9, o10, b35, b42, b43, o13a, b47).
- Differ in spelling only: 33.
- Heard exactly as written: 27 (b3, b3a, b7, b8, b9, o6, b14, b15, b18, b20, b21, b22, b23, b26, o11, b28, b29, b33, b37, b38, b40a, b41, b45, b46a, b48, b52, b53).

## By the alignment's support, least first

The mean log-probability of the script's own letters on the take (nearer 0 is surer). It is a second view, blind to spelling: a line far under its host's others is worth an ear whatever the transcript says. Tavi's voice scores lower than Merc's throughout.

| Line | Host | Support | Weakest word | Words check |
| --- | --- | --- | --- | --- |
| o13a | Tavi | -0.98 | "leap?" (-1.87) | words differ |
| o5 | Tavi | -0.95 | "the" (-5.37) | words differ |
| o4 | Tavi | -0.86 | "a" (-1.90) | words differ |
| o9 | Tavi | -0.40 | "and" (-1.88) | words differ |
| o2 | Tavi | -0.37 | "tune?" (-4.20) | words differ |
| o7 | Tavi | -0.21 | "six" (-1.13) | words differ |
| o8 | Tavi | -0.21 | "doh" (-0.93) | spelling only |
| o12 | Tavi | -0.21 | "fifth" (-1.75) | spelling only |
| o1 | Tavi | -0.13 | "If" (-0.88) | words differ |
| o14 | Tavi | -0.08 | "note?" (-0.71) | spelling only |
| o10 | Tavi | -0.06 | "So" (-0.40) | words differ |
| o12a | Tavi | -0.06 | "Narrower?" (-0.06) | spelling only |
| o11 | Tavi | -0.03 | "distances" (-0.07) | as written |
| o6 | Tavi | -0.02 | "notes?" (-0.11) | as written |
| b42 | Merc | -1.54 | "check." (-3.06) | words differ |
| b19 | Merc | -1.24 | "soh." (-3.77) | spelling only |
| b43 | Merc | -0.63 | "C," (-8.30) | words differ |
| b46 | Merc | -0.45 | "auld"." (-4.19) | spelling only |
| b6 | Merc | -0.40 | "per" (-4.48) | spelling only |
| b49 | Merc | -0.39 | "dot" (-2.21) | spelling only |
| b31 | Merc | -0.36 | ""Auld" (-3.53) | spelling only |
| b35 | Merc | -0.36 | "doh" (-2.09) | words differ |
| b4a | Merc | -0.32 | "mee?" (-2.96) | spelling only |
| b5 | Merc | -0.29 | "Doh" (-2.36) | spelling only |
| b5a | Merc | -0.25 | "Four" (-1.01) | spelling only |
| b2 | Merc | -0.23 | "C:" (-4.60) | spelling only |
| b47 | Merc | -0.20 | "aren't" (-1.18) | words differ |
| b13 | Merc | -0.16 | "two," (-1.11) | spelling only |
| b32 | Merc | -0.15 | "A's." (-0.87) | spelling only |
| b16a | Merc | -0.12 | "it" (-1.21) | spelling only |
| b12 | Merc | -0.09 | "C" (-0.90) | spelling only |
| b36 | Merc | -0.09 | "Sing" (-0.22) | spelling only |
| b51 | Merc | -0.08 | "Ear" (-0.43) | spelling only |
| b52 | Merc | -0.08 | "time." (-0.17) | as written |
| b28 | Merc | -0.07 | "it" (-0.21) | as written |
| b44 | Merc | -0.07 | "stayed" (-0.41) | spelling only |
| b1 | Merc | -0.06 | "up" (-0.22) | spelling only |
| b4 | Merc | -0.06 | "leap," (-1.08) | spelling only |
| b16 | Merc | -0.06 | "or" (-0.17) | spelling only |
| b30 | Merc | -0.06 | "leap." (-0.48) | spelling only |
| b40a | Merc | -0.06 | "did" (-0.24) | as written |
| b46a | Merc | -0.06 | "Is" (-0.13) | as written |
| b3a | Merc | -0.05 | "same." (-0.17) | as written |
| b11 | Merc | -0.05 | "tune's" (-0.34) | spelling only |
| b27 | Merc | -0.05 | "E," (-0.43) | spelling only |
| b38 | Merc | -0.05 | "and" (-0.17) | as written |
| b48 | Merc | -0.05 | "it." (-0.21) | as written |
| b7 | Merc | -0.04 | "Listen" (-0.18) | as written |
| b10 | Merc | -0.04 | "We'll" (-0.18) | spelling only |
| b21 | Merc | -0.04 | "the" (-0.12) | as written |
| b22 | Merc | -0.04 | "is" (-0.28) | as written |
| b23 | Merc | -0.04 | "and" (-0.12) | as written |
| b34 | Merc | -0.04 | "hoarse" (-0.20) | spelling only |
| b39 | Merc | -0.04 | "feel?" (-0.18) | spelling only |
| b40 | Merc | -0.04 | "new" (-0.16) | spelling only |
| b41 | Merc | -0.04 | "tune," (-0.09) | as written |
| b50 | Merc | -0.04 | "Rest" (-0.12) | spelling only |
| b8 | Merc | -0.03 | "up," (-0.12) | as written |
| b15 | Merc | -0.03 | "the" (-0.12) | as written |
| b17 | Merc | -0.03 | "by" (-0.12) | spelling only |
| b20 | Merc | -0.03 | "and" (-0.13) | as written |
| b25 | Merc | -0.03 | "mix-up:" (-0.22) | spelling only |
| b29 | Merc | -0.03 | "Twinkle"." (-0.06) | as written |
| b33 | Merc | -0.03 | "from" (-0.07) | as written |
| b3 | Merc | -0.02 | "matches." (-0.06) | as written |
| b9 | Merc | -0.02 | "say" (-0.12) | as written |
| b18 | Merc | -0.02 | "whole" (-0.07) | as written |
| b37 | Merc | -0.02 | "uncomfortable." (-0.06) | as written |
| b45 | Merc | -0.02 | "second:" (-0.07) | as written |
| b53 | Merc | -0.02 | "give" (-0.06) | as written |
| b26 | Merc | -0.01 | "intervals," (-0.07) | as written |
| b14 | Merc | -0.00 | "semitone." (-0.01) | as written |

## Listen to these first: a word missing, added or far from the script

A stretch here is missing, added, or under 0.6 alike in its letters, and the scratch take was not heard the same way.

### o1 (Tavi)

- Script: If every note changes, isn't it a different tune?
- As the model spells it: `IF EVERY NOTE CHANGES ISN'T IT A DIFFERENT TUNE`
- Heard: `IT EVERY NOTE CHANGES ISN'T IT A DIFFERENT THUNE`
- Differs: `IF` heard as `IT` (words); `TUNE` heard as `THUNE` (spelling)
- Weakest word: "If" (-0.88); the line's mean -0.13.

### o2 (Tavi)

- Script: So why can you start "Twinkle, Twinkle" on any note and it is still the same tune?
- As the model spells it: `SO WHY CAN YOU START TWINKLE TWINKLE ON ANY NOTE AND IT IS STILL THE SAME TUNE`
- Heard: `SHOU WHY CAN YOU START TWINKLE TWINKLE ON ANY NOTE AND IT IS STILL THE THAING TOO`
- Differs: `SO` heard as `SHOU` (spelling); `SAME TUNE` heard as `THAING TOO` (words)
- Weakest word: "tune?" (-4.20); the line's mean -0.37.

### o4 (Tavi)

- Script: What shape is a tune?
- As the model spells it: `WHAT SHAPE IS A TUNE`
- Heard: `WHAT SHAPE IS THE TO`
- Differs: `A TUNE` heard as `THE TO` (words)
- Weakest word: "a" (-1.90); the line's mean -0.86.

### o5 (Tavi)

- Script: So the contour is the ups, the downs and the repeats: a shape I could draw with a finger?
- As the model spells it: `SO THE CONTOUR IS THE UPS THE DOWNS AND THE REPEATS A SHAPE I COULD DRAW WITH A FINGER`
- Heard: `THOUGH THE CA TORE ITUP TTHE DOWN AND THE REPEAT A SAFE I CTHE DRAW WITH A FINGER`
- Differs: `SO` heard as `THOUGH` (words); `CONTOUR IS THE UPS THE DOWNS` heard as `CA TORE ITUP TTHE DOWN` (spelling); `REPEATS` heard as `REPEAT` (spelling); `SHAPE` heard as `SAFE` (spelling); `COULD` heard as `CTHE` (words)
- Weakest word: "the" (-5.37); the line's mean -0.95.

### o7 (Tavi)

- Script: You moved the tune six up. Does that work anywhere: up four, or down?
- As the model spells it: `YOU MOVED THE TUNE SIX UP DOES THAT WORK ANYWHERE UP FOUR OR DOWN`
- Heard: `YOU MOVE THE TUNE THICX UP DOES THAT WORK ANYWHERE UP FOR OR DOWN`
- Differs: `MOVED` heard as `MOVE` (spelling, scratch too); `SIX` heard as `THICX` (words); `FOUR` heard as `FOR` (spelling, scratch too)
- Weakest word: "six" (-1.13); the line's mean -0.21.

### o9 (Tavi)

- Script: So is it the ups and downs I remember: the contour?
- As the model spells it: `SO IS IT THE UPS AND DOWNS I REMEMBER THE CONTOUR`
- Heard: `SO WITH IT THE UP THE DOWNS I REMEMBER THE CONTOUR`
- Differs: `IS` heard as `WITH` (words); `UPS AND` heard as `UP THE` (words)
- Weakest word: "and" (-1.88); the line's mean -0.40.

### o10 (Tavi)

- Script: So changing every note kept the tune, and keeping most of them lost it. A tune isn't a list of notes?
- As the model spells it: `SO CHANGING EVERY NOTE KEPT THE TUNE AND KEEPING MOST OF THEM LOST IT A TUNE ISN'T A LIST OF NOTES`
- Heard: `THOUGH CHANGING EVERY NOTEKEPT THE TUNE AND KEEPING MOST OF THEM LOST IT A TUNE ISN'T A LIST OF NOTES`
- Differs: `SO` heard as `THOUGH` (words); `NOTE KEPT` heard as `NOTEKEPT` (spelling)
- Weakest word: "So" (-0.40); the line's mean -0.06.

### b35 (Merc)

- Script: Otherwise, sing with my note, or Tavi's, an octave up: on the words, on doh ray mee, or on ooh.
- As the model spells it: `OTHERWISE SING WITH MY NOTE OR TAVI'S AN OCTAVE UP ON THE WORDS ON DOH RAY MEE OR ON OOH`
- Heard: `OTHERWISE SING WITH MY NOTEOR TAVIES AN OCTIVE UP ON THE WORDS ON DAU REY MI OR ON OO`
- Differs: `NOTE OR TAVI'S` heard as `NOTEOR TAVIES` (spelling); `OCTAVE` heard as `OCTIVE` (spelling); `DOH RAY MEE` heard as `DAU REY MI` (words); `OOH` heard as `OO` (spelling)
- Weakest word: "doh" (-2.09); the line's mean -0.36.

### b42 (Merc)

- Script: Quick check.
- As the model spells it: `QUICK CHECK`
- Heard: `QUICK JACK`
- Differs: `CHECK` heard as `JACK` (words)
- Weakest word: "check." (-3.06); the line's mean -1.54.

### b43 (Merc)

- Script: I sang the line from C, then from F sharp. What stayed the same?
- As the model spells it: `I SANG THE LINE FROM C THEN FROM F SHARP WHAT STAYED THE SAME`
- Heard: `I SANG THE LINE FROM SEAT THEN FROM AF SHARP WHAT STAYED THE SAME`
- Differs: `C` heard as `SEAT` (words); `F` heard as `AF` (spelling)
- Weakest word: "C," (-8.30); the line's mean -0.63.

### o13a (Tavi)

- Script: A leap?
- As the model spells it: `A LEAP`
- Heard: `A LIE`
- Differs: `LEAP` heard as `LIE` (words)
- Weakest word: "leap?" (-1.87); the line's mean -0.98.

### b47 (Merc)

- Script: No: two intervals changed. The ups and downs aren't the whole tune; the sizes count too.
- As the model spells it: `NO TWO INTERVALS CHANGED THE UPS AND DOWNS AREN'T THE WHOLE TUNE THE SIZES COUNT TOO`
- Heard: `NO TWO INTERVALS CHANGED THE UPS AND DOWNS ARE AT THE WHOLE TUMB THE SIZES COUNT TWO`
- Differs: `AREN'T` heard as `ARE AT` (spelling); `TUNE` heard as `TUMB` (words); `TOO` heard as `TWO` (spelling)
- Weakest word: "aren't" (-1.18); the line's mean -0.20.

## Differ in spelling only

Every stretch is near the script's letters, or was heard the same way in the scratch take.

### b1 (Merc)

- Script: Now I'll move the whole tune up six semitones.
- As the model spells it: `NOW I'LL MOVE THE WHOLE TUNE UP SIX SEMITONES`
- Heard: `NOW I'LL MOVE THE WHOLE TUNE UP SIX SEMI TONES`
- Differs: `SEMITONES` heard as `SEMI TONES` (spelling)
- Weakest word: "up" (-0.22); the line's mean -0.06.

### b2 (Merc)

- Script: Let's change every one and listen. What will still match the version from C: some of the notes, or the gaps between them?
- As the model spells it: `LET'S CHANGE EVERY ONE AND LISTEN WHAT WILL STILL MATCH THE VERSION FROM C SOME OF THE NOTES OR THE GAPS BETWEEN THEM`
- Heard: `LET'S CHANGE EVERY ONE AND LISTEN WHAT WILL STILL MATCH THE VERSION FROM SEA SOME OF THE NOTES OR THE GAPS BETWEEN THEM`
- Differs: `C` heard as `SEA` (words, scratch too)
- Weakest word: "C:" (-4.60); the line's mean -0.23.

### b4 (Merc)

- Script: By the end, you'll tell a step from a leap, name a few intervals by tunes you know, and sing one phrase from two different notes.
- As the model spells it: `BY THE END YOU'LL TELL A STEP FROM A LEAP NAME A FEW INTERVALS BY TUNES YOU KNOW AND SING ONE PHRASE FROM TWO DIFFERENT NOTES`
- Heard: `BY THE END YOU'LL TELL A STEP FROM A LEAF NAME A FEW INTERVALS BY TUNES YOU KNOW AND SING ONE PHRASE FROM TWO DIFFERENT NOTES`
- Differs: `LEAP` heard as `LEAF` (spelling)
- Weakest word: "leap," (-1.08); the line's mean -0.06.

### b4a (Merc)

- Script: From Lesson 4: in D major, which note is mee?
- As the model spells it: `FROM LESSON FOUR IN D MAJOR WHICH NOTE IS MEE`
- Heard: `FROM LESSON FOUR IN D MAJOR WHICH NOTE IS ME`
- Differs: `MEE` heard as `ME` (spelling, scratch too)
- Weakest word: "mee?" (-2.96); the line's mean -0.32.

### b5 (Merc)

- Script: F sharp. Doh is D, ray is E, mee is F sharp. The names move with home.
- As the model spells it: `F SHARP DOH IS D RAY IS E MEE IS F SHARP THE NAMES MOVE WITH HOME`
- Heard: `F SHARP DO IS D RAY IS E ME IS F SHAR THE NAMES MOVE WITH HOME`
- Differs: `DOH` heard as `DO` (spelling); `MEE` heard as `ME` (spelling); `SHARP` heard as `SHAR` (spelling)
- Weakest word: "Doh" (-2.36); the line's mean -0.29.

### b5a (Merc)

- Script: Four words you'll meet: interval, step, leap and transpose.
- As the model spells it: `FOUR WORDS YOU'LL MEET INTERVAL STEP LEAP AND TRANSPOSE`
- Heard: `FOR WORD YOU'L MEET INTERVAL STEP LEAVE AND TRANSPOKED`
- Differs: `FOUR WORDS YOU'LL` heard as `FOR WORD YOU'L` (spelling); `LEAP` heard as `LEAVE` (spelling); `TRANSPOSE` heard as `TRANSPOKED` (spelling)
- Weakest word: "Four" (-1.01); the line's mean -0.25.

### b6 (Merc)

- Script: Here's that first line on a chart like MercuryPitch's: each note at its height, one row per semitone.
- As the model spells it: `HERE'S THAT FIRST LINE ON A CHART LIKE MERCURYPITCH'S EACH NOTE AT ITS HEIGHT ONE ROW PER SEMITONE`
- Heard: `HERE'S THAT FIRST LINE ON A CHART LIKE MERCURY PITCHES EACH NOTE AT ITS HEIGHT ONE ROBE FOR SAMITO`
- Differs: `MERCURYPITCH'S` heard as `MERCURY PITCHES` (spelling); `ROW PER SEMITONE` heard as `ROBE FOR SAMITO` (spelling)
- Weakest word: "per" (-4.48); the line's mean -0.40.

### b10 (Merc)

- Script: The distance between two notes is an interval. We'll count it in semitones: one row each.
- As the model spells it: `THE DISTANCE BETWEEN TWO NOTES IS AN INTERVAL WE'LL COUNT IT IN SEMITONES ONE ROW EACH`
- Heard: `THE DISTANCE BETWEEN TWO NOTES IS AN INTERVALSWE'LL COUNT IT IN SEMITONES ONE ROW EACH`
- Differs: `INTERVAL WE'LL` heard as `INTERVALSWE'LL` (spelling)
- Weakest word: "We'll" (-0.18); the line's mean -0.04.

### b11 (Merc)

- Script: Here are the tune's first two lines. How many big jumps do you hear?
- As the model spells it: `HERE ARE THE TUNE'S FIRST TWO LINES HOW MANY BIG JUMPS DO YOU HEAR`
- Heard: `HERE ARE THE TUNES FIRST TWO LINES HOW MANY BIG JUMPS DO YOU HEAR`
- Differs: `TUNE'S` heard as `TUNES` (spelling)
- Weakest word: "tune's" (-0.34); the line's mean -0.05.

### b12 (Merc)

- Script: One. From the first "twinkle" to the second, the tune leaps up seven semitones, C to G.
- As the model spells it: `ONE FROM THE FIRST TWINKLE TO THE SECOND THE TUNE LEAPS UP SEVEN SEMITONES C TO G`
- Heard: `ONE FROM THE FIRST TWINKLE TO THE SECOND THE TUNE LEAPS UP SEVEN SEMITONS SE TO G`
- Differs: `SEMITONES C` heard as `SEMITONS SE` (spelling)
- Weakest word: "C" (-0.90); the line's mean -0.09.

### b13 (Merc)

- Script: On "little star" it steps down two, a tone.
- As the model spells it: `ON LITTLE STAR IT STEPS DOWN TWO A TONE`
- Heard: `ON LITTLE STAR IT STEPS DOWN TOO ATONE`
- Differs: `TWO A TONE` heard as `TOO ATONE` (spelling)
- Weakest word: "two," (-1.11); the line's mean -0.16.

### b16 (Merc)

- Script: Let's try both. Which changes under the notes: the numbers or the letters?
- As the model spells it: `LET'S TRY BOTH WHICH CHANGES UNDER THE NOTES THE NUMBERS OR THE LETTERS`
- Heard: `LET'S TRY BOTHWHICH CHANGES UNDER THE NOTES THE NUMBERS OR THE LETTERS`
- Differs: `BOTH WHICH` heard as `BOTHWHICH` (spelling)
- Weakest word: "or" (-0.17); the line's mean -0.06.

### b16a (Merc)

- Script: I lift the line off the chart, and slide it up four semitones, to start on E.
- As the model spells it: `I LIFT THE LINE OFF THE CHART AND SLIDE IT UP FOUR SEMITONES TO START ON E`
- Heard: `I LIFT THE LINE OFF THE CHART AND SLIDED UP FOUR SEMI TONES TO START ON E`
- Differs: `SLIDE IT` heard as `SLIDED` (spelling); `SEMITONES` heard as `SEMI TONES` (spelling)
- Weakest word: "it" (-1.21); the line's mean -0.12.

### b17 (Merc)

- Script: The letters. Every note moved by the same four semitones, so every interval stayed the same. Now down seven, to start on A.
- As the model spells it: `THE LETTERS EVERY NOTE MOVED BY THE SAME FOUR SEMITONES SO EVERY INTERVAL STAYED THE SAME NOW DOWN SEVEN TO START ON A`
- Heard: `THE LETTERS EVERY NOTE MOVED BY THE SAME FOUR SEMITONES SO EVERY INTERVAL STAYED THE SAMENOW DOWN SEVEN TO START ON A`
- Differs: `SAME NOW` heard as `SAMENOW` (spelling)
- Weakest word: "by" (-0.12); the line's mean -0.03.

### o8 (Tavi)

- Script: The letters changed every time. Do the doh ray mee names change too?
- As the model spells it: `THE LETTERS CHANGED EVERY TIME DO THE DOH RAY MEE NAMES CHANGE TOO`
- Heard: `THE LETTERS CHANGE EVERY TIME DO THE DORAY ME NAMES CHANGE TO`
- Differs: `CHANGED` heard as `CHANGE` (spelling); `DOH RAY MEE` heard as `DORAY ME` (spelling); `TOO` heard as `TO` (spelling)
- Weakest word: "doh" (-0.93); the line's mean -0.21.

### b19 (Merc)

- Script: No. From any start, the first line is doh doh soh soh lah lah soh. Only the letters change.
- As the model spells it: `NO FROM ANY START THE FIRST LINE IS DOH DOH SOH SOH LAH LAH SOH ONLY THE LETTERS CHANGE`
- Heard: `NO FROM ANY START THE FIRST LINE IS DADO SO SO LA LA SO ONLY THE LETTERS CHANGE`
- Differs: `DOH DOH SOH SOH LAH LAH SOH` heard as `DADO SO SO LA LA SO` (spelling)
- Weakest word: "soh." (-3.77); the line's mean -1.24.

### b25 (Merc)

- Script: Right. Thinking of it as a list is a common mix-up: on a piano, a tune is a row of particular keys to press.
- As the model spells it: `RIGHT THINKING OF IT AS A LIST IS A COMMON MIX UP ON A PIANO A TUNE IS A ROW OF PARTICULAR KEYS TO PRESS`
- Heard: `RIGHT THINKING OF IT AS A LIST IS A COMMON MIX UP OMN A PIANO A TUNE IS A ROW OF PARTICULAR KEYS TO PRESS`
- Differs: `ON` heard as `OMN` (spelling)
- Weakest word: "mix-up:" (-0.22); the line's mean -0.03.

### b27 (Merc)

- Script: Musicians name an interval by counting letters, both ends included. C up to G: C, D, E, F, G. Five letters, so it's a fifth.
- As the model spells it: `MUSICIANS NAME AN INTERVAL BY COUNTING LETTERS BOTH ENDS INCLUDED C UP TO G C D E F G FIVE LETTERS SO IT'S A FIFTH`
- Heard: `MUSICIANS NAME AND INTERVAL BY COUNTING LETTERS BOTH ENDS INCLUDED C UP TO G C D E F G FIVE LETTERS SO IT'S A FIFTH`
- Differs: `AN` heard as `AND` (spelling)
- Weakest word: "E," (-0.43); the line's mean -0.05.

### o12 (Tavi)

- Script: How would I remember what a perfect fifth sounds like?
- As the model spells it: `HOW WOULD I REMEMBER WHAT A PERFECT FIFTH SOUNDS LIKE`
- Heard: `HOW WOULD I REMEMBER WHAT A PERFECT FITSOUND LIKE`
- Differs: `FIFTH SOUNDS` heard as `FITSOUND` (spelling)
- Weakest word: "fifth" (-1.75); the line's mean -0.21.

### b30 (Merc)

- Script: This tune opens with a different leap. Is it wider than a fifth, or narrower?
- As the model spells it: `THIS TUNE OPENS WITH A DIFFERENT LEAP IS IT WIDER THAN A FIFTH OR NARROWER`
- Heard: `THIS TUNE OPENS WITH A DIFFERENT LEAF IS IT WIDER THAN A FIFTH OR NARROWER`
- Differs: `LEAP` heard as `LEAF` (spelling)
- Weakest word: "leap." (-0.48); the line's mean -0.06.

### o12a (Tavi)

- Script: Narrower?
- As the model spells it: `NARROWER`
- Heard: `NARROWERS`
- Differs: `NARROWER` heard as `NARROWERS` (spelling)
- Weakest word: "Narrower?" (-0.06); the line's mean -0.06.

### b31 (Merc)

- Script: Yes. "Auld Lang Syne" opens C up to F: four letters, five semitones, a perfect fourth.
- As the model spells it: `YES AULD LANG SYNE OPENS C UP TO F FOUR LETTERS FIVE SEMITONES A PERFECT FOURTH`
- Heard: `YES OLD LANGZIN OPENS C UP TO F FOUR LETTERS FIVE SEMITONES A PERFECT FOURTH`
- Differs: `AULD LANG SYNE` heard as `OLD LANGZIN` (spelling)
- Weakest word: ""Auld" (-3.53); the line's mean -0.36.

### b32 (Merc)

- Script: And twelve semitones is an octave: Lesson 1's two A's.
- As the model spells it: `AND TWELVE SEMITONES IS AN OCTAVE LESSON ONE'S TWO A'S`
- Heard: `AND TWELVE SEMITONES IS AN OCTAVE LESSAN ONE'S TWO AS`
- Differs: `LESSON` heard as `LESSAN` (spelling); `A'S` heard as `AS` (spelling)
- Weakest word: "A's." (-0.87); the line's mean -0.15.

### b34 (Merc)

- Script: Sore, hoarse or unwell today? Just listen along.
- As the model spells it: `SORE HOARSE OR UNWELL TODAY JUST LISTEN ALONG`
- Heard: `SORE HORSE OR UNWELL TO DAY JUST LISTEN ALONG`
- Differs: `HOARSE` heard as `HORSE` (spelling, scratch too); `TODAY` heard as `TO DAY` (spelling, scratch too)
- Weakest word: "hoarse" (-0.20); the line's mean -0.04.

### b36 (Merc)

- Script: Sing at about speaking volume.
- As the model spells it: `SING AT ABOUT SPEAKING VOLUME`
- Heard: `SNG AT ABOUT SPEAKING VOLUME`
- Differs: `SING` heard as `SNG` (spelling)
- Weakest word: "Sing" (-0.22); the line's mean -0.09.

### b39 (Merc)

- Script: How did that feel? Effortful? Keep it gentle: rest before you sing again. Uncomfortable? That's enough singing for today: rest your voice. Either way, just listen to the next one.
- As the model spells it: `HOW DID THAT FEEL EFFORTFUL KEEP IT GENTLE REST BEFORE YOU SING AGAIN UNCOMFORTABLE THAT'S ENOUGH SINGING FOR TODAY REST YOUR VOICE EITHER WAY JUST LISTEN TO THE NEXT ONE`
- Heard: `HOW DID THAT FEEL EFFORTFUL KEEP IT GENTLE REST BEFORE YOU SING AGAIN UNCOMFORTABL THAT'S ENOUGH SINGING FOR TO DAY REST YOUR VOICE EITHER WAY JUST LISTEN TO THE NEXT ONE`
- Differs: `UNCOMFORTABLE` heard as `UNCOMFORTABL` (spelling); `TODAY` heard as `TO DAY` (spelling, scratch too)
- Weakest word: "feel?" (-0.18); the line's mean -0.04.

### b40 (Merc)

- Script: Easy or workable? That's one starting note. Now the other version, from a new note.
- As the model spells it: `EASY OR WORKABLE THAT'S ONE STARTING NOTE NOW THE OTHER VERSION FROM A NEW NOTE`
- Heard: `EASY OR WORKABLEE THAT'S ONE STARTING NOTE NOW THE OTHER VERSION FROM A NEW NOTE`
- Differs: `WORKABLE` heard as `WORKABLEE` (spelling)
- Weakest word: "new" (-0.16); the line's mean -0.04.

### b44 (Merc)

- Script: The intervals between the notes: every one stayed put.
- As the model spells it: `THE INTERVALS BETWEEN THE NOTES EVERY ONE STAYED PUT`
- Heard: `THE INTERVALS BETWEEN THE NOTES EVERY ONE STATED PUT`
- Differs: `STAYED` heard as `STATED` (spelling)
- Weakest word: "stayed" (-0.41); the line's mean -0.07.

### b46 (Merc)

- Script: Yes: five semitones up, a perfect fourth, like "Should auld".
- As the model spells it: `YES FIVE SEMITONES UP A PERFECT FOURTH LIKE SHOULD AULD`
- Heard: `YES FIVE SEMITONES UP A PERFECT FOURTH LIKE SHOULD ALL`
- Differs: `AULD` heard as `ALL` (words, scratch too)
- Weakest word: "auld"." (-4.19); the line's mean -0.45.

### b49 (Merc)

- Script: Free: mercurypitch dot com slash pitch training.
- As the model spells it: `FREE MERCURYPITCH DOT COM SLASH PITCH TRAINING`
- Heard: `THREE MERCURY PITCH GOD COME SLASH PITCH TRAINING`
- Differs: `FREE MERCURYPITCH DOT COM` heard as `THREE MERCURY PITCH GOD COME` (spelling)
- Weakest word: "dot" (-2.21); the line's mean -0.39.

### b50 (Merc)

- Script: Felt effortful or uncomfortable, or listened along today? Rest today. Interval Trainer will be here when your voice feels comfortable.
- As the model spells it: `FELT EFFORTFUL OR UNCOMFORTABLE OR LISTENED ALONG TODAY REST TODAY INTERVAL TRAINER WILL BE HERE WHEN YOUR VOICE FEELS COMFORTABLE`
- Heard: `FELT EFFORTFUL OR UNCOMFORTABLE OR LISTENED ALONG TO DAY REST TO DAY INTERVAL TRAINER WILL BE HERE WHEN YOUR VOICE FEELS COMFORTABLE`
- Differs: `TODAY` heard as `TO DAY` (spelling, scratch too); `TODAY` heard as `TO DAY` (spelling, scratch too)
- Weakest word: "Rest" (-0.12); the line's mean -0.04.

### b51 (Merc)

- Script: For your ear, try Ear Lab's Leap. It needs no singing.
- As the model spells it: `FOR YOUR EAR TRY EAR LAB'S LEAP IT NEEDS NO SINGING`
- Heard: `FOR YOUR EAR TRY EUR LABS LEAPP IT NEEDS NO SINGING`
- Differs: `EAR LAB'S LEAP` heard as `EUR LABS LEAPP` (spelling)
- Weakest word: "Ear" (-0.43); the line's mean -0.08.

### o14 (Tavi)

- Script: Why is your comfortable middle worth more than your highest note?
- As the model spells it: `WHY IS YOUR COMFORTABLE MIDDLE WORTH MORE THAN YOUR HIGHEST NOTE`
- Heard: `WHY IS YOUR COMFORTABLE MIDDLE WORTH MORE THAN YOUR HIGHEST NOTH`
- Differs: `NOTE` heard as `NOTH` (spelling)
- Weakest word: "note?" (-0.71); the line's mean -0.08.

