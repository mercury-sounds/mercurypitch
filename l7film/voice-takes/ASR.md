# Words check: the final takes against the script

Written by `tools/import.py`. Each take was transcribed by the aligner's own model (wav2vec2-base-960h, greedy CTC: the likeliest letter of every 20 ms, with no dictionary and no language model) and set beside its script line as that model spells it (capitals, the apostrophe, a numeral as its word). No other service heard the takes.

**A difference is a prompt for a person to listen, not a verdict.** The model spells by ear ("DIAPHRAM", "TAVY"), so most differences are its spelling. Two things sort them: a stretch counts as spelling when its letters, spaces aside, are 0.6 or more alike (the model also joins and splits words); and "scratch too" marks a stretch the model heard the very same way in the Kokoro take of the line, which speaks the script by construction. "Weakest word" is the script word the forced alignment found least support for (mean log-probability of its letters; nearer 0 is surer).

- Lines checked: 79.
- Words differ, to listen to first: 20 (b2, o1a, o4, b11, o5, b13, b14, o10, b22, o12, o13, b29, b34, o13a, b41, b43, b48, b52, b54, o15).
- Differ in spelling only: 26.
- Heard exactly as written: 33 (b1, b3, o2, b5, b6, o3, b8, b12, b12a, b12b, o6, b13a, o6a, o7, b15, b16, b20, o11, b32, o13b, b36, b37, b38a, b40, b40a, b40b, b44, b45, b46, b47, o14, b49, b55).

## By the alignment's support, least first

The mean log-probability of the script's own letters on the take (nearer 0 is surer). It is a second view, blind to spelling: a line far under its host's others is worth an ear whatever the transcript says. Tavi's voice scores lower than Merc's throughout.

| Line | Host | Support | Weakest word | Words check |
| --- | --- | --- | --- | --- |
| o1a | Tavi | -1.08 | "Most" (-1.58) | words differ |
| o15 | Tavi | -0.94 | "Why" (-9.07) | words differ |
| o13c | Tavi | -0.60 | "octave" (-2.47) | spelling only |
| o5 | Tavi | -0.58 | ""ng"" (-3.49) | words differ |
| o13 | Tavi | -0.47 | "range," (-2.05) | words differ |
| o13a | Tavi | -0.44 | "notes?" (-2.63) | words differ |
| o10a | Tavi | -0.40 | "bottom?" (-0.87) | spelling only |
| o12 | Tavi | -0.34 | "alto?" (-2.56) | words differ |
| o8 | Tavi | -0.16 | "reach?" (-0.92) | spelling only |
| o4 | Tavi | -0.13 | "purpose?" (-1.23) | words differ |
| o13d | Tavi | -0.11 | "if" (-0.28) | spelling only |
| o10 | Tavi | -0.09 | "is" (-0.95) | words differ |
| o1 | Tavi | -0.07 | "reach" (-0.53) | spelling only |
| o2 | Tavi | -0.05 | "note?" (-0.13) | as written |
| o3 | Tavi | -0.04 | "siren" (-0.10) | as written |
| o11 | Tavi | -0.04 | "Then" (-0.21) | as written |
| o6 | Tavi | -0.02 | "choice?" (-0.11) | as written |
| o6a | Tavi | -0.02 | "two?" (-0.04) | as written |
| o7 | Tavi | -0.02 | "singers?" (-0.06) | as written |
| o13b | Tavi | -0.02 | "voice" (-0.05) | as written |
| o14 | Tavi | -0.02 | "Not" (-0.03) | as written |
| b54 | Merc | -1.25 | "time." (-2.50) | words differ |
| b43 | Merc | -1.21 | "check." (-2.34) | words differ |
| b41 | Merc | -0.41 | "it" (-3.21) | words differ |
| b52 | Merc | -0.39 | "dot" (-2.80) | words differ |
| b38 | Merc | -0.31 | "Breathe" (-1.17) | spelling only |
| b29 | Merc | -0.25 | ""ng"" (-2.23) | words differ |
| b13a | Merc | -0.19 | "Yes." (-0.19) | as written |
| b34 | Merc | -0.18 | ""ng"" (-3.39) | words differ |
| b2 | Merc | -0.17 | "type," (-2.54) | words differ |
| b33 | Merc | -0.17 | "slides," (-1.12) | spelling only |
| b13 | Merc | -0.14 | ""Ng"" (-1.62) | words differ |
| b14 | Merc | -0.13 | ""ng"" (-2.02) | words differ |
| b24 | Merc | -0.12 | "bass," (-0.66) | spelling only |
| b48 | Merc | -0.12 | "type?" (-1.21) | words differ |
| b39 | Merc | -0.11 | "did" (-0.41) | spelling only |
| b21 | Merc | -0.10 | "tessitoora." (-1.13) | spelling only |
| b7 | Merc | -0.08 | "Stretched" (-0.39) | spelling only |
| b40b | Merc | -0.08 | "your" (-0.20) | as written |
| b55 | Merc | -0.08 | "move." (-0.23) | as written |
| b22 | Merc | -0.07 | "sung" (-1.56) | words differ |
| b53 | Merc | -0.07 | "effortful" (-0.98) | spelling only |
| b19 | Merc | -0.06 | "adults" (-0.43) | spelling only |
| b25 | Merc | -0.06 | "type?" (-0.34) | spelling only |
| b42a | Merc | -0.06 | "nose" (-0.67) | spelling only |
| b8 | Merc | -0.05 | "It" (-0.23) | as written |
| b11 | Merc | -0.05 | "at" (-0.82) | words differ |
| b17 | Merc | -0.05 | "adult's" (-0.74) | spelling only |
| b27 | Merc | -0.05 | "metso-soprano." (-0.36) | spelling only |
| b37 | Merc | -0.05 | "first." (-0.05) | as written |
| b42 | Merc | -0.05 | "rest" (-0.14) | spelling only |
| b1 | Merc | -0.04 | "many" (-0.09) | as written |
| b12 | Merc | -0.04 | "lip" (-0.16) | as written |
| b15 | Merc | -0.04 | "That's" (-0.14) | as written |
| b20 | Merc | -0.04 | "a" (-0.31) | as written |
| b30 | Merc | -0.04 | "hoarse" (-0.16) | spelling only |
| b32 | Merc | -0.04 | "Rest" (-0.10) | as written |
| b51 | Merc | -0.04 | "your" (-0.11) | spelling only |
| b3 | Merc | -0.03 | "the" (-0.11) | as written |
| b4 | Merc | -0.03 | "slice" (-0.28) | spelling only |
| b5 | Merc | -0.03 | "and" (-0.17) | as written |
| b6 | Merc | -0.03 | "vocal" (-0.15) | as written |
| b16 | Merc | -0.03 | "note" (-0.11) | as written |
| b28 | Merc | -0.03 | "overlap." (-0.42) | spelling only |
| b31 | Merc | -0.03 | "you're" (-0.16) | spelling only |
| b35 | Merc | -0.03 | "voice's" (-0.30) | spelling only |
| b38a | Merc | -0.03 | "glide." (-0.04) | as written |
| b40a | Merc | -0.03 | "did" (-0.11) | as written |
| b45 | Merc | -0.03 | "no" (-0.15) | as written |
| b46 | Merc | -0.03 | "this" (-0.12) | as written |
| b49 | Merc | -0.03 | "Not" (-0.11) | as written |
| b50 | Merc | -0.03 | "it." (-0.22) | spelling only |
| b12a | Merc | -0.02 | "line" (-0.05) | as written |
| b26 | Merc | -0.02 | "is" (-0.08) | spelling only |
| b36 | Merc | -0.02 | "feels" (-0.06) | as written |
| b40 | Merc | -0.02 | "That's" (-0.05) | as written |
| b44 | Merc | -0.02 | "What" (-0.09) | as written |
| b47 | Merc | -0.02 | "song" (-0.09) | as written |
| b12b | Merc | -0.01 | "same" (-0.01) | as written |

## Listen to these first: a word missing, added or far from the script

A stretch here is missing, added, or under 0.6 alike in its letters, and the scratch take was not heard the same way.

### b2 (Merc)

- Script: Books often give a voice type, such as tenor or alto, two octaves, twenty-four semitones. Will "Twinkle" use most of it, or less than half?
- As the model spells it: `BOOKS OFTEN GIVE A VOICE TYPE SUCH AS TENOR OR ALTO TWO OCTAVES TWENTY FOUR SEMITONES WILL TWINKLE USE MOST OF IT OR LESS THAN HALF`
- Heard: `BOOKS OFTEN GIVE A VOICE TIME SUCH AS TENOR OR ALTO TWO OCTAVES TWENTY FOUR SEMI TON WILL TWINKLE USE MOST OF IT OR LESS THAN HALF`
- Differs: `TYPE` heard as `TIME` (words); `SEMITONES` heard as `SEMI TON` (spelling)
- Weakest word: "type," (-2.54); the line's mean -0.17.

### o1a (Tavi)

- Script: Most of it?
- As the model spells it: `MOST OF IT`
- Heard: `NOTO ET`
- Differs: `MOST OF IT` heard as `NOTO ET` (words)
- Weakest word: "Most" (-1.58); the line's mean -1.08.

### o4 (Tavi)

- Script: One smooth hill, with no steps. And it turned round inside the lit middle: on purpose?
- As the model spells it: `ONE SMOOTH HILL WITH NO STEPS AND IT TURNED ROUND INSIDE THE LIT MIDDLE ON PURPOSE`
- Heard: `ONE SMOOTH HILL WITH NO STAPS AND IT TURNED ROUND INSIDE THE LIT MIDDLE ON PERPIST`
- Differs: `STEPS` heard as `STAPS` (spelling); `PURPOSE` heard as `PERPIST` (words)
- Weakest word: "purpose?" (-1.23); the line's mean -0.13.

### b11 (Merc)

- Script: On purpose: a siren never asks for your whole range. When it's your turn, keep it gentle, at about speaking volume, and go only as high as is easy.
- As the model spells it: `ON PURPOSE A SIREN NEVER ASKS FOR YOUR WHOLE RANGE WHEN IT'S YOUR TURN KEEP IT GENTLE AT ABOUT SPEAKING VOLUME AND GO ONLY AS HIGH AS IS EASY`
- Heard: `ON PURPOSE A SIREN NEVER ASKS FOR YOUR WHOLE RANGE WHEN IT'S YOUR TURN KEEP IT GENTLE AND ABOUT SPEAKING VOLUME AND GO ONLY AS HIGH AS IS EASY`
- Differs: `AT` heard as `AND` (words)
- Weakest word: "at" (-0.82); the line's mean -0.05.

### o5 (Tavi)

- Script: Why lip trills, and why the "ng" sound?
- As the model spells it: `WHY LIP TRILLS AND WHY THE NG SOUND`
- Heard: `WHY LICTRAILS AND WHY THE MOON SOUND`
- Differs: `LIP TRILLS` heard as `LICTRAILS` (spelling); `NG` heard as `MOON` (words)
- Weakest word: ""ng"" (-3.49); the line's mean -0.58.

### b13 (Merc)

- Script: "Ng" is the sound at the end of "sing": the back of your tongue touches the soft palate, so the sound leaves through your nose.
- As the model spells it: `NG IS THE SOUND AT THE END OF SING THE BACK OF YOUR TONGUE TOUCHES THE SOFT PALATE SO THE SOUND LEAVES THROUGH YOUR NOSE`
- Heard: `MOON IS THE SOUND AT THE END OF SING THE BACK OF YOUR TONGUE TOUCHES THE SOFT PALLET SO THE SOUND LEAVES THROUGH YOUR NOSE`
- Differs: `NG` heard as `MOON` (words); `PALATE` heard as `PALLET` (spelling, scratch too)
- Weakest word: ""Ng"" (-1.62); the line's mean -0.14.

### b14 (Merc)

- Script: Both the lip trill and the "ng" sound partly close the sound's way out, and voice teachers and therapists have long used them.
- As the model spells it: `BOTH THE LIP TRILL AND THE NG SOUND PARTLY CLOSE THE SOUND'S WAY OUT AND VOICE TEACHERS AND THERAPISTS HAVE LONG USED THEM`
- Heard: `BOTH THE LIP TRILL AND THE NON SOUND PARTLY CLOSE THE SOUNDS WAY OUT AND VOICE TEACHERS AND THERAPISTS HAVE LONG USED THEM`
- Differs: `NG` heard as `NON` (words); `SOUND'S` heard as `SOUNDS` (spelling, scratch too)
- Weakest word: ""ng"" (-2.02); the line's mean -0.13.

### o10 (Tavi)

- Script: Why is the middle worth more? Doesn't a good singer have the widest range?
- As the model spells it: `WHY IS THE MIDDLE WORTH MORE DOESN'T A GOOD SINGER HAVE THE WIDEST RANGE`
- Heard: `WHY THE MIDDLE WORTH MORE DOESN'T A GOOD SINGER HAVE THE WIDEST RANGE`
- Differs: `IS` heard as `(nothing)` (words)
- Weakest word: "is" (-0.95); the line's mean -0.09.

### b22 (Merc)

- Script: Right. "A good singer has the widest range" is a common mix-up. The better idea: a song like "Twinkle" asks for a slice of your voice, sung with ease, in your comfortable middle.
- As the model spells it: `RIGHT A GOOD SINGER HAS THE WIDEST RANGE IS A COMMON MIX UP THE BETTER IDEA A SONG LIKE TWINKLE ASKS FOR A SLICE OF YOUR VOICE SUNG WITH EASE IN YOUR COMFORTABLE MIDDLE`
- Heard: `RIGHT A GOOD SINGER HAS THE WIDEST RANGE IS A COMMON MIX UP THE BETTER IDEA A SONG LIKE TWINKLE ASKS FOR A SLICE OF YOUR VOICE SOME WITH EASE IN YOUR COMFORTABLE MIDDLE`
- Differs: `SUNG` heard as `SOME` (words)
- Weakest word: "sung" (-1.56); the line's mean -0.07.

### o12 (Tavi)

- Script: So am I a tenor, or an alto?
- As the model spells it: `SO AM I A TENOR OR AN ALTO`
- Heard: `SO AM I A TENOR OR AN OUTONE`
- Differs: `ALTO` heard as `OUTONE` (words)
- Weakest word: "alto?" (-2.56); the line's mean -0.34.

### o13 (Tavi)

- Script: One range, two comfortable middles, two labels?
- As the model spells it: `ONE RANGE TWO COMFORTABLE MIDDLES TWO LABELS`
- Heard: `ONE REIN TWO COMFORTABLE MIDDLE TWO LABEL`
- Differs: `RANGE` heard as `REIN` (words); `MIDDLES` heard as `MIDDLE` (spelling); `LABELS` heard as `LABEL` (spelling)
- Weakest word: "range," (-2.05); the line's mean -0.47.

### b29 (Merc)

- Script: Next, a warm-up: one gentle siren, on the "ng" sound.
- As the model spells it: `NEXT A WARM UP ONE GENTLE SIREN ON THE NG SOUND`
- Heard: `NEXT A WARMUP ONE GENTLE SIREN ON THE NON SOUND`
- Differs: `WARM UP` heard as `WARMUP` (spelling, scratch too); `NG` heard as `NON` (words)
- Weakest word: ""ng"" (-2.23); the line's mean -0.25.

### b34 (Merc)

- Script: Otherwise, hum the "ng" sound, as in "sing". Start on an easy low note, glide up only as far as is easy, and come back down, at about speaking volume.
- As the model spells it: `OTHERWISE HUM THE NG SOUND AS IN SING START ON AN EASY LOW NOTE GLIDE UP ONLY AS FAR AS IS EASY AND COME BACK DOWN AT ABOUT SPEAKING VOLUME`
- Heard: `OTHERWISE HOM THE MOON SOUN AS IN SING START ON AN EASY LOW NOTE GLIDE UP ONLY AS FAR AS IS EASY AND COME BACK DOWN AND ABOUT SPEAKING VOLUME`
- Differs: `HUM` heard as `HOM` (spelling); `NG SOUND` heard as `MOON SOUN` (spelling); `AT` heard as `AND` (words)
- Weakest word: ""ng"" (-3.39); the line's mean -0.18.

### o13a (Tavi)

- Script: Do I have to hit your notes?
- As the model spells it: `DO I HAVE TO HIT YOUR NOTES`
- Heard: `DO I HAVE TO HIT YOUR NO`
- Differs: `NOTES` heard as `NO` (words)
- Weakest word: "notes?" (-2.63); the line's mean -0.44.

### b41 (Merc)

- Script: Keep it gentle: rest before you sing again.
- As the model spells it: `KEEP IT GENTLE REST BEFORE YOU SING AGAIN`
- Heard: `KEEP A GENTLE REST BEFORE YOU SING AGAIN`
- Differs: `IT` heard as `A` (words)
- Weakest word: "it" (-3.21); the line's mean -0.41.

### b43 (Merc)

- Script: Quick check.
- As the model spells it: `QUICK CHECK`
- Heard: `QUICK JACK`
- Differs: `CHECK` heard as `JACK` (words)
- Weakest word: "check." (-2.34); the line's mean -1.21.

### b48 (Merc)

- Script: Two singers have exactly the same range. Are they the same voice type?
- As the model spells it: `TWO SINGERS HAVE EXACTLY THE SAME RANGE ARE THEY THE SAME VOICE TYPE`
- Heard: `TWO SINGERS HAVE EXACTLY THE SAME RANGE ARE THEY THE SAME VOICE TIGHT`
- Differs: `TYPE` heard as `TIGHT` (words)
- Weakest word: "type?" (-1.21); the line's mean -0.12.

### b52 (Merc)

- Script: Free, in your browser: mercurypitch dot com slash vocal range test.
- As the model spells it: `FREE IN YOUR BROWSER MERCURYPITCH DOT COM SLASH VOCAL RANGE TEST`
- Heard: `FREE IN YOUR BROWSER MERCURY PITCH DA COME SLASH VOCAL RANGE TASK`
- Differs: `MERCURYPITCH DOT COM` heard as `MERCURY PITCH DA COME` (spelling); `TEST` heard as `TASK` (words)
- Weakest word: "dot" (-2.80); the line's mean -0.39.

### b54 (Merc)

- Script: Next time.
- As the model spells it: `NEXT TIME`
- Heard: `NEXT DOT`
- Differs: `TIME` heard as `DOT` (words)
- Weakest word: "time." (-2.50); the line's mean -1.25.

### o15 (Tavi)

- Script: Why does the same song feel different when you clap on 2 and 4 instead of 1 and 3?
- As the model spells it: `WHY DOES THE SAME SONG FEEL DIFFERENT WHEN YOU CLAP ON TWO AND FOUR INSTEAD OF ONE AND THREE`
- Heard: `THE SAME SONG FEEL DIFFERENT WHEN YOU CLAP ON TWO AND FOUR INSTEAD OF ONE AND FREE`
- Differs: `WHY DOES` heard as `(nothing)` (words); `THREE` heard as `FREE` (spelling)
- Weakest word: "Why" (-9.07); the line's mean -0.94.

## Differ in spelling only

Every stretch is near the script's letters, or was heard the same way in the scratch take.

### o1 (Tavi)

- Script: If I could reach more notes, would I be a better singer?
- As the model spells it: `IF I COULD REACH MORE NOTES WOULD I BE A BETTER SINGER`
- Heard: `IF I COULD READ MORE NOTES WOULD I BE A BETTER SINGER`
- Differs: `REACH` heard as `READ` (spelling)
- Weakest word: "reach" (-0.53); the line's mean -0.07.

### b4 (Merc)

- Script: This song asks for a slice of your voice, and you choose where the slice sits. Put it where singing feels easiest: your comfortable middle.
- As the model spells it: `THIS SONG ASKS FOR A SLICE OF YOUR VOICE AND YOU CHOOSE WHERE THE SLICE SITS PUT IT WHERE SINGING FEELS EASIEST YOUR COMFORTABLE MIDDLE`
- Heard: `THIS SONG ASKS FOR A SLICE OF YOUR VOICE AND YOU CHOOSE WHERE THE SLIE SITS PUT IT WHERE SINGING FEELS EASIEST YOUR COMFORTABLE MIDDLE`
- Differs: `SLICE` heard as `SLIE` (spelling)
- Weakest word: "slice" (-0.28); the line's mean -0.03.

### b7 (Merc)

- Script: Stretched longer and tighter, they vibrate faster.
- As the model spells it: `STRETCHED LONGER AND TIGHTER THEY VIBRATE FASTER`
- Heard: `STRETCH LONGER AND TIGHTER THEY VIBRATE FASTER`
- Differs: `STRETCHED` heard as `STRETCH` (spelling)
- Weakest word: "Stretched" (-0.39); the line's mean -0.08.

### o8 (Tavi)

- Script: How many notes can my voice reach?
- As the model spells it: `HOW MANY NOTES CAN MY VOICE REACH`
- Heard: `HOW MANY NOTES CAN MY VOICE READ`
- Differs: `REACH` heard as `READ` (spelling)
- Weakest word: "reach?" (-0.92); the line's mean -0.16.

### b17 (Merc)

- Script: And a range can move. Across recordings in one study, the average adult's lowest note, highest note and range each varied by several semitones.
- As the model spells it: `AND A RANGE CAN MOVE ACROSS RECORDINGS IN ONE STUDY THE AVERAGE ADULT'S LOWEST NOTE HIGHEST NOTE AND RANGE EACH VARIED BY SEVERAL SEMITONES`
- Heard: `AND A RANGE CAN MOVE ACROSS RECORDINGS IN ONE STUDY THE AVERAGE ADULTS LOWEST NOTE HIGHEST NOTE AND RANGE EACH VARIED BY SEVERAL SEMITONESS`
- Differs: `ADULT'S` heard as `ADULTS` (spelling); `SEMITONES` heard as `SEMITONESS` (spelling)
- Weakest word: "adult's" (-0.74); the line's mean -0.05.

### b19 (Merc)

- Script: In one small study, adults with untrained voices sang their quietest note at pitches across their range. Where did a note seem to need the least push of breath: at the very bottom, or higher up?
- As the model spells it: `IN ONE SMALL STUDY ADULTS WITH UNTRAINED VOICES SANG THEIR QUIETEST NOTE AT PITCHES ACROSS THEIR RANGE WHERE DID A NOTE SEEM TO NEED THE LEAST PUSH OF BREATH AT THE VERY BOTTOM OR HIGHER UP`
- Heard: `IN ONE SMALL STUDY ADALTS WITH UNTRAINED VOICES SANG THEIR QUIETEST NOTE AT PITCHES ACROSS THEIR RANGE WHERE DID A NOTE SEEM TO NEED THE LEAST PUSH OF BRATH AT THE VERY BOTTOM OR HIGHER UP`
- Differs: `ADULTS` heard as `ADALTS` (spelling); `BREATH` heard as `BRATH` (spelling)
- Weakest word: "adults" (-0.43); the line's mean -0.06.

### o10a (Tavi)

- Script: At the bottom?
- As the model spells it: `AT THE BOTTOM`
- Heard: `AT THE BOTTE`
- Differs: `BOTTOM` heard as `BOTTE` (spelling)
- Weakest word: "bottom?" (-0.87); the line's mean -0.40.

### b21 (Merc)

- Script: That's why your comfortable middle is worth more: a note there may need the least push. Singers call it your tessitoora.
- As the model spells it: `THAT'S WHY YOUR COMFORTABLE MIDDLE IS WORTH MORE A NOTE THERE MAY NEED THE LEAST PUSH SINGERS CALL IT YOUR TESSITOORA`
- Heard: `THAT'S WHY YOUR COMFORTABLE MIDDLE IS WORTH MORE A NOTE THERE MAY NEED THE LEAST PUSH SINGERS CALL IT YOUR TESSY TURA`
- Differs: `TESSITOORA` heard as `TESSY TURA` (spelling)
- Weakest word: "tessitoora." (-1.13); the line's mean -0.10.

### b24 (Merc)

- Script: Voice types are names for kinds of voice: bass, baritone, tenor, alto, metso-soprano, soprano.
- As the model spells it: `VOICE TYPES ARE NAMES FOR KINDS OF VOICE BASS BARITONE TENOR ALTO METSO SOPRANO SOPRANO`
- Heard: `VOICE TYPES ARE NAMES FOR KINDS OF VOICE BASE BERITONE TENNOR ALTO METZO SOPRANO SOPRANO`
- Differs: `BASS BARITONE TENOR` heard as `BASE BERITONE TENNOR` (spelling); `METSO` heard as `METZO` (spelling)
- Weakest word: "bass," (-0.66); the line's mean -0.12.

### b25 (Merc)

- Script: Two singers have the same range. Same voice type?
- As the model spells it: `TWO SINGERS HAVE THE SAME RANGE SAME VOICE TYPE`
- Heard: `TWO SINGERS HAVE THE SAME RANGE SAME VOICE TIPE`
- Differs: `TYPE` heard as `TIPE` (spelling)
- Weakest word: "type?" (-0.34); the line's mean -0.06.

### b26 (Merc)

- Script: Not always. Teachers also listen for where a voice is most comfortable, and for how it sounds.
- As the model spells it: `NOT ALWAYS TEACHERS ALSO LISTEN FOR WHERE A VOICE IS MOST COMFORTABLE AND FOR HOW IT SOUNDS`
- Heard: `NOT ALWAYS TEACHERS ALSO LISTENED FOR WHERE A VOICE IS MOST COMFORTABLE AND FOR HOW IT SOUNDS`
- Differs: `LISTEN` heard as `LISTENED` (spelling)
- Weakest word: "is" (-0.08); the line's mean -0.02.

### b27 (Merc)

- Script: One is most comfortable up high, and could be a soprano. The other, lower down, could be a metso-soprano.
- As the model spells it: `ONE IS MOST COMFORTABLE UP HIGH AND COULD BE A SOPRANO THE OTHER LOWER DOWN COULD BE A METSO SOPRANO`
- Heard: `ONE IS MOST COMFORTABLE UP HIGH AND COULD BE A SOPRANO THE OTHER LOWER DOWN COULD BE A METZO SUPRANO`
- Differs: `METSO SOPRANO` heard as `METZO SUPRANO` (spelling)
- Weakest word: "metso-soprano." (-0.36); the line's mean -0.05.

### b28 (Merc)

- Script: Yes. A voice type is a label, not a box: the spans overlap. A range alone can't name yours.
- As the model spells it: `YES A VOICE TYPE IS A LABEL NOT A BOX THE SPANS OVERLAP A RANGE ALONE CAN'T NAME YOURS`
- Heard: `YES A VOICE TYPE IS A LABEL NOT A BOX THE SPANS OVERLOPPED A RANGE ALONE CAN'T NAME YOURS`
- Differs: `OVERLAP` heard as `OVERLOPPED` (spelling)
- Weakest word: "overlap." (-0.42); the line's mean -0.03.

### b30 (Merc)

- Script: Sore, hoarse or unwell today? Just listen along.
- As the model spells it: `SORE HOARSE OR UNWELL TODAY JUST LISTEN ALONG`
- Heard: `SORE HORSE OR UNWELL TO DAY JUST LISTEN ALONG`
- Differs: `HOARSE` heard as `HORSE` (spelling, scratch too); `TODAY` heard as `TO DAY` (spelling, scratch too)
- Weakest word: "hoarse" (-0.16); the line's mean -0.04.

### b31 (Merc)

- Script: Choose listening if anything hurts or singing has felt uncomfortable, if your voice feels unusually hoarse or tired, if notes you usually reach have suddenly gone, if you're ill, or if talking or singing feels like hard work today.
- As the model spells it: `CHOOSE LISTENING IF ANYTHING HURTS OR SINGING HAS FELT UNCOMFORTABLE IF YOUR VOICE FEELS UNUSUALLY HOARSE OR TIRED IF NOTES YOU USUALLY REACH HAVE SUDDENLY GONE IF YOU'RE ILL OR IF TALKING OR SINGING FEELS LIKE HARD WORK TODAY`
- Heard: `CHOOSE LISTENING IF ANYTHING HURTS OR SINGING HAS FELT UNCOMFORTABLE IF YOUR VOICE FEELS UNUSUALLY HOARSE OR TIRED IF NOTES YOU USUALLY REACH HAVE SUDDENLY GONE IF YOUARE ILL OR IF TALKING OR SINGING FEELS LIKE HARD WORK TO DAY`
- Differs: `YOU'RE` heard as `YOUARE` (spelling, scratch too); `TODAY` heard as `TO DAY` (spelling, scratch too)
- Weakest word: "you're" (-0.16); the line's mean -0.03.

### b33 (Merc)

- Script: No. Copy the way my voice slides, not the exact notes.
- As the model spells it: `NO COPY THE WAY MY VOICE SLIDES NOT THE EXACT NOTES`
- Heard: `NO COPY THE WAY MY VOICE LIES NOT THE EXACT NOTES`
- Differs: `SLIDES` heard as `LIES` (spelling)
- Weakest word: "slides," (-1.12); the line's mean -0.17.

### b35 (Merc)

- Script: Let it: that's a change of register, a switch between your voice's gears, which every voice has.
- As the model spells it: `LET IT THAT'S A CHANGE OF REGISTER A SWITCH BETWEEN YOUR VOICE'S GEARS WHICH EVERY VOICE HAS`
- Heard: `LET IT THAT'S A CHANGE OF REGISTER A SWITCH BETWEEN YOUR VOICES GEARS WHICH EVERY VOICE HAS`
- Differs: `VOICE'S` heard as `VOICES` (spelling)
- Weakest word: "voice's" (-0.30); the line's mean -0.03.

### o13c (Tavi)

- Script: Can I try it, an octave up?
- As the model spells it: `CAN I TRY IT AN OCTAVE UP`
- Heard: `CAN I TRY IT CANOT GIVE OUT`
- Differs: `AN OCTAVE UP` heard as `CANOT GIVE OUT` (spelling)
- Weakest word: "octave" (-2.47); the line's mean -0.60.

### b38 (Merc)

- Script: Now you. Notice where it feels easiest. Breathe in.
- As the model spells it: `NOW YOU NOTICE WHERE IT FEELS EASIEST BREATHE IN`
- Heard: `NO YOU NOTICE WHERE IT FEELS EASIESTREATHEN`
- Differs: `NOW` heard as `NO` (spelling); `EASIEST BREATHE IN` heard as `EASIESTREATHEN` (spelling)
- Weakest word: "Breathe" (-1.17); the line's mean -0.31.

### b39 (Merc)

- Script: How did that feel? Easy, workable, effortful, or uncomfortable?
- As the model spells it: `HOW DID THAT FEEL EASY WORKABLE EFFORTFUL OR UNCOMFORTABLE`
- Heard: `HOW DI THAT FEEL EASY WORKABLE EFFORTFULE OR UNCOMFORTABE`
- Differs: `DID` heard as `DI` (spelling); `EFFORTFUL` heard as `EFFORTFULE` (spelling); `UNCOMFORTABLE` heard as `UNCOMFORTABE` (spelling)
- Weakest word: "did" (-0.41); the line's mean -0.11.

### b42 (Merc)

- Script: Uncomfortable? That's enough singing for today: rest your voice.
- As the model spells it: `UNCOMFORTABLE THAT'S ENOUGH SINGING FOR TODAY REST YOUR VOICE`
- Heard: `UNCOMFORTABLE THAT'S ENOUGH SINGING FOR TO DAY REST YOUR VOICE`
- Differs: `TODAY` heard as `TO DAY` (spelling)
- Weakest word: "rest" (-0.14); the line's mean -0.05.

### b42a (Merc)

- Script: If hoarseness or discomfort lasts more than a couple of weeks, see a doctor (a GP or an ear, nose and throat specialist). If it's very painful, or breathing or swallowing is hard, get help straight away.
- As the model spells it: `IF HOARSENESS OR DISCOMFORT LASTS MORE THAN A COUPLE OF WEEKS SEE A DOCTOR A GP OR AN EAR NOSE AND THROAT SPECIALIST IF IT'S VERY PAINFUL OR BREATHING OR SWALLOWING IS HARD GET HELP STRAIGHT AWAY`
- Heard: `IF HOARSENESS OR DISCOMFORT LASTS MORE THAN A COUPLE OF WEEKS SEE A DOCTOR A G P OR AN EAR NOWS AND THROAT SPECIALS IF IT'S VERY PAINFUL OR BREATHING OR SWALLOWING IS HARD GET HELP STRAIGHT AWAY`
- Differs: `GP` heard as `G P` (spelling); `NOSE` heard as `NOWS` (spelling); `SPECIALIST` heard as `SPECIALS` (spelling, scratch too)
- Weakest word: "nose" (-0.67); the line's mean -0.06.

### o13d (Tavi)

- Script: What if it felt effortful?
- As the model spells it: `WHAT IF IT FELT EFFORTFUL`
- Heard: `WHAT IF IT FELT AFFORTFUL`
- Differs: `EFFORTFUL` heard as `AFFORTFUL` (spelling)
- Weakest word: "if" (-0.28); the line's mean -0.11.

### b53 (Merc)

- Script: Felt effortful or uncomfortable, or listened along today? Rest today. The Vocal Range Test will be here when your voice feels comfortable.
- As the model spells it: `FELT EFFORTFUL OR UNCOMFORTABLE OR LISTENED ALONG TODAY REST TODAY THE VOCAL RANGE TEST WILL BE HERE WHEN YOUR VOICE FEELS COMFORTABLE`
- Heard: `FELT EFFORTABLE OR UNCOMFORTABLE OR LISTENED ALONG TO DAY REST TO DAY THE VOCAL RANGE TEST WILL BE HERE WHEN YOUR VOICE FEELS COMFORTABLE`
- Differs: `EFFORTFUL` heard as `EFFORTABLE` (spelling); `TODAY` heard as `TO DAY` (spelling, scratch too); `TODAY` heard as `TO DAY` (spelling, scratch too)
- Weakest word: "effortful" (-0.98); the line's mean -0.07.

### b50 (Merc)

- Script: Felt easy or workable? Practise it. The Vocal Range Test has you glide up and back down, hold one comfortable note, then sing back five notes from the middle of your range.
- As the model spells it: `FELT EASY OR WORKABLE PRACTISE IT THE VOCAL RANGE TEST HAS YOU GLIDE UP AND BACK DOWN HOLD ONE COMFORTABLE NOTE THEN SING BACK FIVE NOTES FROM THE MIDDLE OF YOUR RANGE`
- Heard: `FELT EASY OR WORKABLE PRACTISITTHE VOCAL RANGE TEST HAS YOU GLIDE UP AND BACK DOWN HOLD ONE COMFORTABLE NOTE THEN SING BACK FIVE NOTES FROM THE MIDDLE OF YOUR RANGE`
- Differs: `PRACTISE IT THE` heard as `PRACTISITTHE` (spelling)
- Weakest word: "it." (-0.22); the line's mean -0.03.

### b51 (Merc)

- Script: It shows your span in semitones: today's measurement, not a score. Keep the glides comfortable.
- As the model spells it: `IT SHOWS YOUR SPAN IN SEMITONES TODAY'S MEASUREMENT NOT A SCORE KEEP THE GLIDES COMFORTABLE`
- Heard: `IT SHOWS YOUR SPAN IN SEMITONES TO DAY'S MEASUREMENT NOT A SCORE KEEP THE GLIDES COMFORTABLE`
- Differs: `TODAY'S` heard as `TO DAY'S` (spelling)
- Weakest word: "your" (-0.11); the line's mean -0.04.

