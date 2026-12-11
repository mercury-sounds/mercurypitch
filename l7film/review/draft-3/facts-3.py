"""One-off: FACTS.md for the last script pass, part 3: the coach's lines, the illustrations, what is left out."""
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

rep('''lesson that is heard. No host sings them: C5 is above Merc's presets and E3 below
       Tavi's (115).''', '''lesson that is heard. No host sings them: the six run from E3 to C5, wider than the
       notes that all of one host's presets share (115).''')

between('Lesson 7 is a voice lesson, so the coach signs off its script and its film', '## 4. Illustrations without claims',
'''Lesson 7 is a voice lesson, so the coach signs off its script and its film (MASTER-PLAN § 7;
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
| `turn` (changed, last pass: its picture) | (8.0 s of room tone: the viewer's siren; the head sweeps the dashed hill in 6.0 s and fades at its end; the hill stands alone for 2.0 s; no counter; nothing listens) | "The checkpoint": the page's take ends when the singer stops, at most 10 s after it starts. The coach confirms the length (LEAD-ANSWERS 5) |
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

''')

# ---- section 4
rep('''- "Comfortable middle = tessitura: where singing feels easiest" (32) is a chip of its own, by
  the gauge's "least" mark in chapter 4 and by the guide after the turn. It is a definition, not
  a place on the chart.''',
'''- "Comfortable middle: where singing feels easiest" (32) is a chip of its own: by Merc in the
  cold open, clear of the column; with "= tessitura" in chapter 4, hanging from the gauge bar's
  "less" end, off the chart's height axis; and as the noticing line's answer by the guide after
  the turn. It is a definition, not a place on the chart (LEAD-ANSWERS 26).''')
rep('''  Each is drawn in its own texture and named: a plain stroke for "oo", short dashes 22 to the
  second for the lip trill, a soft double stroke for "ng". The textures are in the stroke only:
  pitch is height, so no line's height moves with a buzz.''',
'''  Each is drawn in its own stroke, and a key of three rows names them: a thin plain line for
  "oo", short dashes 22 to the second for the lip trill, and a pair of thin lines just outside
  the dashes for "ng", so all three show on one path and none hides another (LEAD-ANSWERS 36).
  The strokes differ in texture only: pitch is height, so no line's height moves with a buzz.''')
rep('''- The push gauge's curve follows the shape Solomon 2007's abstract describes, with no numbers,
  and says so in its small print for as long as it is on screen (85). "A third of the way up"
  and "at F3" are the drawing's own lowest point, not a finding: no line says either.''',
'''- The push gauge's curve follows the shape Solomon 2007's abstract describes, with no numbers,
  and says so in its small print for as long as it is on screen (85). The trace the climbing
  note leaves has the column's axis for its height (the note) and the gauge's for its distance
  from the column (the push); the point nearest the column is the drawing's own lowest point.
  "A third of the way up" and "at F3" are that point, not a finding: no line says either, and
  no number or note name marks it. The trace's shape has no name in the film.''')
rep('''- Singer A and Singer B illustrate the Vocal range article's example (38); the six bands are
  the app's own, labelled as the Vocal Range Test's broad guide (41).''',
'''- Singer A and Singer B illustrate the Vocal range article's example (38); each singer's
  comfortable span is an outlined bracket on her bar, never a lit fill. The six bands are the
  app's own, labelled "broad bands" (41), with no note names on them; a bead at the middle of
  each band lights as its middle note sounds (86).''')
rep('''  octave up"; the viewer's dashed hill is at neither. Nothing listens, and no line on it is the
  viewer's.''', '''  octave up"; the viewer's dashed hill is at neither. Nothing listens, no line on it is the
  viewer's, and no counter or timer runs in the viewer's window (LEAD-ANSWERS 27).''')
rep('''- "a fair guess", under the pill Tavi chose or the other pill, is the film's kind line, with a
  reason from FACTS where one fits (31, and Step 5's "a range is easy to compare"); the film
  calls no choice wrong.''',
'''- "a fair guess" is the film's kind line, and it stands only where Tavi has guessed: alone in
  the cold open, and with a reason from FACTS in chapter 4 (31). Chapter 5's predict has no
  kind line, since nobody guesses there (LEAD-ANSWERS 34). The film calls no choice wrong.
- Text on screen: outside the cards, at most about 20 words stand at once, and each picture note
  says what leaves as the next thing lands. Each study appears as a short label, not as Merc's
  sentence: "one study · repeated recordings" and "one small study · quietest notes"
  (LEAD-ANSWERS 34).''')

# ---- section 5
rep('''  lesson's facts hold no second song, so the film says "this song", "a song like this one" and
  "a song like "Twinkle"" (LEAD-ANSWERS 18). The page's wording is the lesson's to settle.''',
'''  lesson's facts hold no second song, so the film says "this song" once and "a song like
  "Twinkle"" twice, and its b1 names the tune (LEAD-ANSWERS 18, 30, 37). The page's wording is
  the lesson's to settle.''')
rep('''  little higher (Lesson 5)" (31); "a note there may need the least push" (30: b20 gives the
  study's finding and stops there); "where it changes gear" among''',
'''  little higher (Lesson 5)" (31); the lip trill and "ng" as warm-ups in the promise (the viewer
  does one siren); "pitch line" as a word (the recap says "the chart"); the six bands' spans as
  note names (41: no band carries one on screen); "where it changes gear" among''')

# ---- section 6
rep('''- **What the typed address opens** (116) was not walked in a browser, and production is never
  touched. The director walks it on dev at the storyboard (LEAD-ANSWERS 11).''',
'''- **What the typed address opens** (116): the director walked it on dev on 3 December 2026
  (LEAD-ANSWERS 39). Production is never touched.''')
rep('''  every pronunciation; whether the care frame fits above y 864; and the coach's view of every
  line in § 3.''', '''  every pronunciation; whether a listener follows b31's one long sentence; whether the six
  quick notes of chapter 5 read as six voice types; whether the care card fits above y 864; and
  the coach's view of every line in § 3 and of the branches' order.''')
open(p, 'w').write(s)
print('FACTS part 3 written')
