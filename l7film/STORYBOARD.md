# Storyboard v2.1: Find Your Pitch, Lesson 7, "Slides, sirens and your range"

1920x1080, 60 fps. **Timed on the scratch clock, 9:09.4 (549.435 s)**: `cues.json` as
`tools/cues.py` wrote it from the locked script (LEAD-ANSWERS 40) and the local scratch voices,
the clock `SCRIPT.md` prints. It is frozen as the board's clock in `tools/board-cues.json`
(3 December 2026, DECISIONS 70), and `tools/board-clock.py` maps any time below onto a later
`cues.json`. The owner's voices will move every time here, by tens of seconds by the end (the
script runs about 9:37 voiced). So every time below is an orientation, never a number to type:
scenes key off cue names and words (`L.at(scene, cue)`, `L.word(scene, line, word)`), and each
row names the cue or the word a time belongs to. Exact pixels for every carried object, every
framing and the geometry formulas are in [HANDOFFS.md](HANDOFFS.md); this board names framings
and positions, HANDOFFS fixes them. Line ids are `script.json`'s (b = Merc, o = Tavi); FACTS
numbers are the film's `FACTS.md`. The script, its sounds and its clock are locked: this board
changes no word, no sound and no cue.

**The board's numbers are checked by two scripts** that hold them as data (LEAD-ANSWERS 46):
`tools/board-geom.py` (every still, and every move and pulse on every 60 fps frame: clearances,
plates, margins, type sizes, the frame-fill table) and `tools/board-sweep.py` (the 0.4 s landing
rule, no landing inside a short camera move, the words standing outside the cards, every word a
row keys a time to, and every silence of 0.3 s or more outside the pauses with the event that
covers it). § Build checks says how to run them; both pass on this board. **Type boxes are
measured**, not estimated: the scripts read the film's own four font files in `assets/fonts/` for
each string's advance and ink.

**What changed in v2.1** (storyboard critic 02, the last: `review/storyboard-02/REPORT.md`; the
director's calls 82 to 96; DECISIONS 99 on; v2 is kept in `review/storyboard-02/before/`). A short
pass on rows and numbers, with no restructuring; the board is final for the build after it:

| Call (critic's item) | v2.1 | Where to check |
| -------------------- | ---- | -------------- |
| 83 (A1) | The gauge's print lands as its bar finishes (201.40); its three words keep 204.03 | 8c |
| 84 (A2) | The grown panel eases back 135.30 to 135.96 and the chart comes up 135.50 to 135.80: the gloss stands 3.4 s and the arrow rests 0.7 s | 6g |
| 85 (A3) | The slice settles in the lit band at full light; the two words hide at 37.60, and the band and the hatch dim 38.95 to 39.25, as the chip lands | 1i; § Codes |
| 86 (A4) | "NOTHING LISTENS" is the section's kicker, Mono 30 at (120, 110), 312.80 to 451.20; the listener's two lines keep their place | 10b, 10e, 11j, 11n |
| 87 (A5) | The reading line runs linear in time from each line's first word to its last and becomes the underline where a phrase has one; Tavi turns to Merc 0.15 to 0.55; each of nine small covers has a light on a large thing with it | 11k; 1a; 4b, 4d, 7b, 11b, 11e, 11l, 12j, 13b |
| 88 (A6) | The column's outline comes up at the card's place (x 760 to 934) and the six step out from there, 0.4 s each; the dim trace fades 259.30 to 259.60 | 9a, 9b |
| 89 (A7) | The head never travels between hills: it fades at a hill's end and comes up at the next start | 10b, 11a, 11e, 11f, 11g |
| 90 (A8) | The gauge's bar is stroked inside y 120 to 144 | HANDOFFS § Chapter 4; § For the kit step |
| 91 (A9) | The two singers' bars stand together as one 520 px bar that parts down its middle, in chapter 5 and in the recap | 9e to 9h, 12e, 12f; § Open, 1 |
| 92 (B1 to B11) | The feel block 100 px lower; 6k's "?" at r 90 and its question at 64 px; the guide's head at r 5; the care card's echo rings stop at r 28; Tavi rests on the guide between her looks; 12a's two lines leave 452.00 to 452.30 and the kicker lands 452.35; a singer's bar lights by its outline; "one gentle siren, done" lands on "That's" and "rest before you sing again" holds to 441.00; card 03 hides the grown panel; F-listen masks the hatch in Tavi's keep-out; the `siren` push's clip is watched first | 11j to 11m, 6k, 10d, 12a, 9g, 9h, 11l, 11m, 7a; HANDOFFS § Framings; § Build checks |
| 93 | The "Effortful" capsule is never dashed: it fills on "Keep" | 11l; § Codes |
| 94 | The text's five errors are corrected (11g's baseline; the 12.5 px pair; the guide's only dashes; the fill table without the key and the doctor lines), and the camera plan says that S5 and S6 share their push on purpose | 11g; § Build checks; § Codes; § Camera plan |

The table below is v2's, kept as the record of that round; where v2.1 changed an item, the
item says so.

**What changed from v1** (storyboard critic 01, `review/storyboard-01/REPORT.md`; the director's
calls 56 to 76 on it; the fix round's own decisions are DECISIONS 88 to 98; v1 is kept in
`review/storyboard-01/before/`). Each item is checkable where it is named:

| Call (critic's problem) | v2 | Where to check |
| ----------------------- | -- | -------------- |
| 56 (1), Sing it | Six rings of r 18 across the care card, 48 px apart: each draws round over its own condition and fills on the next "if", scaling 1.2 with one echo ring, so a ring is always drawing through `b31`; "Nothing listens" lands at 312.80, the hill drawn (v2.1: as the section's kicker); Tavi looks to the card on each fill | 10b to 10d; § The hosts' performances |
| 57 (2), after the turn | The guide leaves with the pull and is hidden from 406.225 to 444.40; the question is centred, the four answers stand in one row at Outfit 48 (1,190 px wide), each branch's line is at 40 px under its lit capsule, and the doctor lines are four centred lines of Inter 40 (v2.1: the block 100 px lower, their ink ending at y 788) | 11j to 11m; the fill table |
| 58 (3), collisions in motion | a: the hairline runs from the dot up to the field's top line only, and a 6 px tick under the bar marks the fill's end. b: "notice where it feels easiest" at world baseline 426. c: plates under "turns round here" and "never the whole range". d: the column comes up 49.23 to 49.53, after the title; the recap's bar draws from 475.15 (v2.2, LEAD-ANSWERS 162, 169). e: no bands stand in 9e to 9i. f: the two labels leave from `b26`'s end. And every move and pulse is sampled at 60 fps (v2.1: 68 of them, 7,992 frames, the least clearance 12.7 px) | 8f, 11g to 11i, 5d, 5e, 2, 12e, 9e, 9g; `board-geom.py --moves` |
| 59 (4), holds outside pauses | Every silence of 0.3 s or more outside the pauses has an event over it: 137 silences, 0 holds left. The events added are draws that start in the breath before their word, lights on large things, and four object moves (the note's wander in 3b, its glide with the folds in 5b, the head's silent glide in 11a, the reading line under the doctor lines) | every row; § Build checks; `board-sweep.py --gaps` |
| 60 (5), chapter 2's anatomy | For `b13`, and for `b14` to `b15`, the chart dims as under a chapter card and the workbench grows about its lower-right corner to x 700 to 1700, y 220 to 700: the drawings at twice their size, type at 36 to 44 px. It eases back for `siren-ng` (v2.1: 135.30 to 135.96) | 6g, 6j, 6k |
| 61 (6), chapter 1's care card | It lands on "On purpose:" (93.56), in the empty shelf, and stands 12.3 s | 5e |
| 62 (7), landings inside short moves | 8g pulls from "near" (226.54) and drops the dot's pulse there; 9i's summary lands at 295.85 at ink-2; 11g merges the two hills at F-turn, pushes 391.85 to 393.05 and lands its label at 393.10; the three beads slide to the bracket on "asks" (6.29), after the push has landed. `board-sweep.py` fails on any landing inside a move of 2.2 s or less | 8g, 9i, 11g, 1b |
| 63 (8), the turn's last 2.0 s | F-sing holds to the window's end (405.025). The head rests on the hill's last point and fades over those 2.0 s. The pull starts after the window, and the title's switch lands after the pull, on "feel?" (406.31) | 11i, 11j; § Camera plan |
| 64 (9), answers that leave unread | 12b: "a smooth hill" lands on "hill," and "· no steps" on "no"; both stand to 462.00. 1h: travels of 0.575 s and a rest of 0.4 s in the hatched end. 11n: the noticing line and its answer are carried across the `recap` cut on their pixels and leave by 452.30 (v2.1): the answer stands 3.0 s | 12b, 1h, 11n, 12a |
| 65 (10), the stroke code | Both models and the viewer's hill are the "ng" pair: amber for the hosts, lit as hummed; chrome for the viewer, the head travelling between the two lines. No hill on the guide is dashed. The "ng" tag stands in the guide's top left corner from 313.25 to 405.60. The key has no tick | 10b, 11e to 11i, 6b; § Codes |
| 66 (11), chapter 1's opening | The band, the hatch and the two words come back as part of the chart's opening (74.49); the folds keep their full size where they stand, right of the opening chart, until 76.60, and the note glides up nine lines and back with their stretch | 5a, 5b |
| 67 (12), the cold open's pacing | The lines and the band on "Books" (7.36), "middle" on "voice" (8.55), the hatch and "the ends" on "such" (9.40); the light up the 25 lines and the longer label on "twenty-four" (12.97) | 1c |
| 68 (13), fewer pushes | Six pushes: the cold open's, `siren`, `siren-trill`, `climb` and the turn's two. 7d and 9h play still; `act4` is a plain cut; 291.55 to 292.30 has Singer B's bar lighting | § Camera plan; 7d, 8a, 9h |
| 69 (14), the mix-up card's label | "“Twinkle”: / 9 of 24 semitones" in two lines left of the small column, right-aligned 16 px from it, with the gold rule; the column's two words are hidden in the card. The figure stands 140 px further right than in v1, so that the label is 48 px inside the card | 8j |
| 70, the term and the column's zones | S3 and S4: the column is plain lines, without band, hatch or words, from the title until the chart opens. 1i: no place by Merc is clear of the foot end's height, so the band and the hatch dim to 25 %, the two words hidden, while the slice keeps its light (v2.1: the words from 37.60, the zones from 38.95). Elsewhere the term stands over the column's top (1j, 8h), under a figure's foot (8j) or on a drawing with no zones (11n) | 1i, 3a to 3c, § Codes |
| 71, chapter 5's six bands | Six outlines step out of the column, low to high (v2.1: from the card's place, 260.20 to 261.50), and the column fades; "tenor?" and "alto?" stand over the third and fourth; each band lights as its name lands; the bands leave for 9e to 9i and come back in 9j | 9b, 9c, 9e, 9j |
| 72, type sizes | 48 px on screen: the column's two words, the key's three names, the six voice types ("Mezzo-soprano" in two lines), the four answers, "9 of 24" in each of its three labels, the two voices' lines. `board-geom.py` fails on any of them under 48 px, and on anything under 30 | § Type |
| 73, the small ones | The note is chrome as it leaves for the title, and the flip's small hill is chrome; ": faster", "quietest notes" and "lowest note to highest" stand at ink-2 until said; the band does not light on Tavi's "middle"; 20 words at most at 228.7 to 232.2 and 240.5 to 245.5 ("least" lands at 236.59; the slice returns without its number); 245.48's starts are staggered from 244.80; the slice's return starts at 237.50, in the breath before "Singers"; the field's lines run out with the move to P4; the guide's lines draw from 309.40; 11n and 12f fill 84 and 61 % of the width; one baseline in 9j's shelf and in 12a's top line; one left edge in the turn's block; the lines under the care card frame-fixed and off the floor; the staff and its notes leave before the column comes up | 1k, 11c, 4d, 8c, 7c, 8b, 11l, 8g, 8h, 8j, 10b, 11n, 12e, 9j, 12a, 10b, 2 |
| 74, frame 0 | As boarded: Lesson 6's last tease frame. Tavi's belief lands at 48 px in the upper right, where that frame's hook stood | 1a |

## The world

Lessons 1 to 6's continuous dark listening room: Obsidian `#0d1117`, three soft radial glows (blue
top-left, violet top-right, aqua low-left), the faint five-line staves at 3.5 % as the far layer,
seeded dust motes as the near layer and the faint chrome bokeh discs in the under layer. On a push
or a pull the layers part at the turn's rates (the far glows k 0.15, the staves 0.5, the bokeh and
the dust 1.6, the floor 1.5 about its horizon: Lesson 6, call 132; KIT-HYGIENE 6). Nothing in this
film pans. The hosts are placed in screen space, so no camera move shifts or scales them.

**The floor runs the full width of the frame whenever a host is on screen** (y 840, the room's own
floor with each host's wet reflection at 16 %), in screen space with the hosts. No type stands
within 12 px of it: nothing of a letter below y 828.

**The frame has three parts in every chapter**: the drawing on top (the chart's foot stands at
y 648 to 758), **the shelf** under it between the hosts (y 670 to 828), where frame-fixed words,
pills and cards stand, and the hosts in the two lower corners. Where a drawing is narrow (the cold
open's column, the turn's care card) the words stand beside it instead.

**The hosts are on screen from frame 0 to the hook, and from 0:49.3 to the end; they enter
twice.** At frame 0 they stand where Lesson 6's last frame left them, both right of the column:
Merc at (1290, 840) and Tavi at (1800, 840), 300 px, Tavi turned toward it and Merc turned to her
(LEAD-ANSWERS 101). They slide out to the right
at the hook, are absent through the title, and leap back in from opposite edges as the title
leaves (49.25, settled 50.05), so Merc is on screen for the promise's first word. From then on
they never leave: they stand in the two corners, change size in place when a diagram needs the
room (240 px under chapters 2 to 5, 300 again from "Sing it", 400 on the end card), and Merc
crosses the floor once, in two hops in the recap's silent break, to stand clear of the end card's
left third. No host falls from the top of the frame, and no entrance repeats.

The film's objects (HANDOFFS § World):

- **The range chart**, the persistent actor (§ Persistent actors): a column two octaves tall on
  25 semitone lines, pitch as height, its middle half lit and its two ends hatched, and, from
  chapter 1, a field to its right where time runs left to right. One drawing placed by its foot,
  its line pitch and its widths, so it can move, narrow and grow without a line on it changing
  shape.
- **The note**: one bead. It is the tune's first note in the cold open, the title's bead, the
  bead that glides in the promise and hops in the recall, the siren's head in chapters 1 and 2,
  the note that climbs in chapter 4 and the head on the guide.
- **The slice** (cold open, chapter 4, the mix-up card, the recap): the tune's seven beads on
  three lines, a thread through them, and a gold frame round them. The only gold in the film.
- **The folds** (the recall, and the start of chapter 1): Lesson 3's vocal folds seen from above,
  as Lesson 5's film drew them.
- **The key and the workbench** (chapter 2): three strokes with their names, and a panel that
  holds the lips, then the side view, then both, then the open question. It is small under the
  hill's falling side while a siren sounds, and grows over the dimmed chart while Merc explains.
- **The gauge and the trace** (chapter 4): a horizontal bar over the chart and the dots a
  climbing note leaves under it.
- **The six bands and the two singers** (chapter 5): chrome bands with soft ends on a wider pitch
  axis; then two bars on a scale of their own, never in one frame with the bands.
- **The guide** (the turn): 25 plain lines and a hill drawn as the "ng" pair, with no column, no
  band and no note names.
- **The grid** (the tease): two bars of four beats.

**The bottom 17 % is the caption band**: nothing essential below y 896 in any shot, and no type
below y 828 (the floor's rule is the tighter one). The care card keeps above y 864, as Lessons 4
to 6's did (it ends at y 676; the listener's line under it ends at y 824; the doctor lines' ink ends at
y 788). Delivery as Lessons 1 to 6: a clean master plus SRT and VTT from `cues.json`, never burned
in.

**Motion with the sound off.** Something moves or changes in every silence: a line drawing on, an
object moving, a label landing or leaving, a counted pulse (§ Type), a light on a large thing, or
a camera move whose slowest frame corner travels more than 8 px a second. **The hosts' idle does
not count**, nor does a breathing glow or the near dust: critic 01 measured the idle as a hold in
Lesson 6's draft 03 (LEAD-ANSWERS 59). A host's breath in before a sung sound is a move (the mouth
opens to a small o; LEAD-ANSWERS 103), and counts. **Every hold of 0.3 s or more falls in a pause of the
script** (`predict`, `q0`, `q-trill`, `predict2`, `predict3`, `breathe`, `turn`, `feel`, `rest`,
`notice`, `q1` to `q3`, `break`, `card`, and the 0.6 s before the film's first word), and every
pause but the window's last 2.0 s and `card` (the cards hold, the hosts idle: v2.2, LEAD-ANSWERS 173)
has one thing of its own that moves (a ring timer, the head, a passing light, an underline). `tools/board-sweep.py` holds every event and
finds 137 silences of 0.3 s or more outside the pauses, each with an event over it: no hold is
left (§ Build checks).

## Camera plan

Each move has one job and lands before the change it goes for. Moves in brackets are object
moves: the camera stays still and the object moves (the room does not part). Numbers in HANDOFFS
§ Framings and § Camera moves.

**The rules** (Lesson 6's, from its critics and its director's calls 115, 124, 132 and 141; this
film's calls 62, 63 and 68):

- Every move is a push or a pull, and the room's layers part at the turn's rates. A move with no
  parallax is named a zoom: there are five, the title's own 4 %, the end card's 3 % and the three
  slow moves over the sounds (5c, 6e and 8f), whose parting kit critic 01 measured too faint to see
  (LEAD-ANSWERS 113). The room's layers still part in those three; nothing is brightened for it.
- **Every push's slowest frame corner travels more than 8 px a second.** The table gives each
  push's figure: the distance from its still point to the nearest frame corner, times its change
  of scale, over its length. This board plans no 3 % "settle" push: none could meet it.
- **Six pushes** (LEAD-ANSWERS 68): the cold open's, the three for the sounds the film is about
  (`siren`, `siren-trill`, `climb`; named slow zooms since LEAD-ANSWERS 113) and the turn's two. Five come back by a pull and one by the
  matched cut at `recap`. Chapters 3 and 5 are shot from F0 with a still camera: the drift and the
  split are the motion there.
- **Nothing lands inside a camera move of 2.2 s or less** (`board-sweep.py` fails on one). Under
  a slow zoom (6 s or more, 10 % or less) nothing lands either on this board: each of the three
  slow zooms runs over a sound, with nothing but the sound's own line moving.
- A cut is a scene change, never a camera move. One cut ends a push: `recap`, a matched cut
  (`L.roomCut`), with the carried drawing on the same pixels both sides.
- **The viewer's window is never pulled out of** (LEAD-ANSWERS 63): F-sing holds to the window's
  last frame, and the pull starts after it.

| Time (board)    | Move | From, to | For | How it returns | Slowest corner |
| --------------- | ---- | -------- | --- | -------------- | -------------- |
| 0.00            | none: frame 0 is Lesson 6's last tease frame, at F0 | F0 | the last film's picture, picked up where it stopped | - | - |
| 4.31-5.61       | push in (power2.inOut) | F0 to F-col (1.3x) | "Let's see": the column gets the frame before its predict; landed 0.14 s before "Twinkle" | 37.60 | 107 px/s |
| 37.60-38.80     | pull out (power2.inOut) | F-col to F0 | the slice has settled: the hosts and the room come back for the definition and the hook | (its return) | - |
| 46.505          | cut | F0 to the title's own zoom | series identity | - | - |
| 46.505-50.105   | slow zoom out, 4 % (the series' title; no parallax) | the title | the series' title composition | - | - |
| (73.59-74.79)   | the column rises 130 px, narrows to 220 px and its lines run out to x 1150, then on to x 1660 (76.90-77.50) (object) | F0 | "What does a siren do?": the chart opens, beside the folds and then past them | - | - |
| 80.445-86.445   | slow zoom in, 6 % about a point left of the chart's middle (`L.steady(6)`) | F0 to F-siren | **signature 2**: attention closes in while the line sweeps | 86.75 | 8.5 px/s |
| 86.75-87.95     | pull out (power2.inOut) | F-siren to F0 | "One smooth hill": room for the marks | (its return) | - |
| 119.035-125.035 | slow zoom in, 10 % about the chart's left middle (`L.steady(6)`) | F0 to F-listen | listen: the dashes are laid over the plain line; held through "ng" and its siren | 142.26 | 11.0 px/s |
| (126.70-127.50), (135.30-135.96), (149.00-149.80) | the workbench grows over the dimmed chart, eases back, and grows again (object) | F-listen, then F0 | the anatomy gets the frame while Merc explains it (LEAD-ANSWERS 60) | - | - |
| 142.26-143.46   | pull out (power2.inOut) | F-listen to F0 | "So the siren is the shape": the whole key and the three strokes | (its return) | - |
| (169.05-170.45) | the field closes and the column grows to P3, 1.15x (object) | F0 | "the column alone, larger": the range | - | - |
| (193.90-195.10) | the column moves to P4 and its lines run out (object) | F0 | room for the gauge above and the trace beside | - | - |
| 218.105-225.105 | slow zoom in, 8 % about the trace's nearest point (`L.steady(7)`) | F0 to F-climb | **signature 3**: the note climbs, the gauge follows; held to "near" | 226.54 | 10.7 px/s |
| 226.54-227.74   | pull out (power2.inOut) | F-climb to F0 | "near a comfortable pitch": the answer, and room for its words | (its return) | - |
| (245.48-246.28) | the chart shrinks once into the mix-up card's middle (object) | F0 | the evidence takes its place in the argument | - | - |
| (260.02-261.70) | the card's column comes back out and six outlines step out of it (object) | F0 | a two-octave span becomes six voice types' bands | - | - |
| (288.30-289.10) | the range bar parts down its middle (object) | F0 | one range, two singers | - | - |
| (309.40-312.59) | the guide's lines draw, then the hill along them (object) | F0 | the chart gives way to the thing the viewer sings with | - | - |
| 340.91-342.31   | push in (power2.inOut) | F0 to F-turn (1.2x) | "Otherwise, hum": the turn gets the frame | matched cut at `recap` (451.36) | 118 px/s |
| 391.85-393.05   | push in (power2.inOut) | F-turn to F-sing (1.5x) | "Now you": the guide fills the frame for the viewer's siren | 405.025 | 51 px/s |
| 405.025-406.225 | pull out (power2.inOut) | F-sing to F-turn | after the window: the frame opens for the question | (its return) | - |
| 451.36          | matched cut | F-turn to F0 | the guide's lines keep their pixels and become the recap's chart | - | - |
| (451.40-452.60) | the lines glide left into the recap chart (object) | F0 | the chart takes the frame under its question | - | - |
| 543.235-549.435 | slow zoom in, 3 % (sine.inOut; at 3 % no layer parts that you can see) | F0 to F-end | the end card breathes to the last frame | does not: the film ends | - |

Every push goes onto one thing: the column, the siren's line, the dashes on that line, the
climbing note, the guide (twice). **S5 and S6 share their push on purpose**: the
same slow move for each sound on the same hill, the first returning at once and the second held
for 23 s over two sounds, so that the three sirens are seen the same way. S7 is still; S8 has
the third slow zoom; S9 and S10 are still. The longest stretch with a still camera is 113.2 s
(227.74 to 340.91: the rest of chapter 4, chapter 5 and "Sing it"), its subjects changing by
seven object moves and three cuts (the turn's push gains from it: LEAD-ANSWERS 95); the next is
91.9 s (451.36 to 543.235). F0 holds about 67 % of
the film's time.

**The framings** (what each holds is in HANDOFFS § Framings; `x' = s x + ox`, `y' = s y + oy`):

| Framing | s | ox | oy | About | Used |
| ------- | - | -- | -- | ----- | ---- |
| F0 | 1 | 0 | 0 | - | most shots |
| F-col | 1.3 | -60 | -198 | world (200, 660): the column to x 330 to 798, y 127 to 813, room at its left for its two words at 48 px | 5.61 to 37.60 |
| F-siren | 1.06 | -45.6 | -23.04 | world (760, 384): left of the chart's middle, so "the ends" stays inside x 120 | 86.445 to 86.75 |
| F-listen | 1.1 | -54 | -38.4 | world (540, 384): the same care for the left margin | 125.035 to 142.26 |
| F-climb | 1.08 | -64 | -39.52 | world (800, 494), by the trace's nearest point | 225.105 to 226.54 |
| F-turn | 1.2 | -240 | -81.6 | world (1200, 408): the guide to x 840 to 1800, y 120 to 638 | 342.31 to 391.85, 406.225 to 451.36 |
| F-sing | 1.5 | -750 | -156 | world (1500, 312): the guide to x 600 to 1800, y 96 to 744 | 393.05 to 405.025 |
| F-end | 1.03 | -28.8 | -16.2 | the frame's centre | 549.435 |

**The lead subject fills the frame in every feature beat**, measured as its box against the frame's
width and against the 896 px above the caption band (`python3 -I tools/board-geom.py --fill`
prints this table from the boxes the checks use):

| Beat | Subject | Box on screen | Of the width, of the height |
| ---- | ------- | ------------- | --------------------------- |
| 1c to 1h, the predict, the tune and the slice (F-col) | the column with its two words, its bracket and label, and the pills | 1509 x 686 | 79 %, 77 % |
| 3, the promise | the column, three labels and six outlines | 1323 x 528 | 69 %, 59 % |
| 4, the recall | the column and the folds under the question | 1250 x 630 | 65 %, 70 % |
| 5c, the siren (F-siren) | the chart with its two words | 1589 x 560 | 83 %, 62 % |
| 6e and 6h, the two sounds (F-listen) | the chart over the key and the workbench | 1649 x 676 | 86 %, 75 % |
| 6g, 6j and 6k, the workbench grown | the panel with its drawings | 1000 x 480 | 52 %, 54 % |
| 7c to 7d, the range | the column with its two words, its bracket and labels | 1189 x 709 | 62 %, 79 % |
| 8f, the climb (F-climb) | the column, the trace and the gauge over them | 1295 x 747 | 67 %, 83 % |
| 8j, the mix-up card | two rows of type round one figure | 1340 x 690 | 70 %, 77 % |
| 9c to 9d, the six bands | six bands with their names | 1476 x 602 | 77 %, 67 % |
| 9e to 9f, one range, two singers | one bar under its two tags, and the pills | 895 x 534 | 47 %, 60 % |
| 9g, what else a teacher hears | the bar and two labels | 1073 x 534 | 56 %, 60 % |
| 9h to 9i, the two singers | two bars with their brackets and labels | 1185 x 598 | 62 %, 67 % |
| 10b to 10e, the care (F0) | the care card beside the guide | 1464 x 726 | 76 %, 81 % |
| 11e to 11f, the two models (F-turn) | the guide beside the care card | 1564 x 694 | 81 %, 77 % |
| 11i, the viewer's siren (F-sing) | the guide beside the care card | 1564 x 718 | 81 %, 80 % |
| 11j, 11l, 11m, after the turn | the question, four answers and their line | 1328 x 262 | 69 %, 29 % |
| 11k, the doctor lines | the question, the answers, the line and four doctor lines | 1328 x 537 | 69 %, 60 % |
| 11n, the noticing line (F-turn) | the two lines beside the guide | 1620 x 518 | 84 %, 58 % |
| 12a to 12d, the recap's chart | the chart under its question, over its answer | 1500 x 683 | 78 %, 76 % |
| 12e, question 3 | one bar under the question | 729 x 568 | 38 %, 63 % |
| 12f, the two bars | two bars under the question, her guess between them | 1174 x 631 | 61 %, 70 % |
| 12h to 12k, the cards | two cards | 1560 x 724 | 81 %, 81 % |
| 13, the tease | the grid beside the hook | 1264 x 365 | 66 %, 41 % |

Eight rows are under 60 % one way or both, each for a reason the board can state; § Open for
the director, 1, lists them. The first three, accepted in v2 (LEAD-ANSWERS 77): **The promise** (59 %
of the height) is the column at Lesson 6's own size for it, on the pixels the cold open left.
**The noticing line** (58 %) is two lines of type beside a guide that keeps F-turn's framing, so
that the matched cut at `recap` carries it. **The tease** (41 %) is a figure two rows high, set on
beat columns 320 px tall so that it is not a thin strip, with the hook's three lines beside it and
the hosts under the hook. The siren's hill itself is 1,145 by 210 px at F-siren, a long low shape
by its nature (9 semitones in 6 s); the chart round it, with its lit band and its two hatched ends
from edge to edge, is the subject, and that is what CURRICULUM's signature shows.

The other five are measured honestly in v2.1 (LEAD-ANSWERS 91, 94). **The grown workbench** (52 %,
54 %) is the panel at the size call 60 gives it, x 700 to 1700, y 220 to 700; the key under it is
no longer counted. **The one bar of chapter 5** (9e to 9f: 47 % of the width; 9g: 56 %) and **of
the recap** (12e: 38 %) is 520 px wide, the two singers' bars together: wider than that, "one
range" would be wider than the two bars it parts into, and each stands 60 % or more of the
height. **The feel block without the doctor lines** (11j, 11l, 11m: 28 % of the height) is a
question, one row of answers and one line, 62 % of the width, set in the middle of the frame.

## Persistent actors

1. **The range chart.** One object the whole way. Frame 0 shows its column as Lesson 6's film
   left it. In the cold open its semitones become lines, its band gets the word "middle" and its
   ends theirs, the tune lights on it and the slice slides on it. From the hook to the end of the
   recall it stands as plain lines, with no band, hatch or words: the promise and the recall use
   it as a pitch axis, and the film's term is never level with a zone (LEAD-ANSWERS 70). In
   chapter 1 it rises and narrows, its lines run out to the right and its band, hatch and words
   come back: the chart opens, and the siren sweeps it. In chapter 2 the same hill is drawn on it
   twice more. In chapter 3 its field closes and the column stands alone, larger, under a bracket
   whose ends drift. In chapter 4 the gauge stands over it, a note climbs it, and it shrinks once
   into the mix-up card. In chapter 5 it comes back out of that card as a bare two-octave
   outline, six outlines step out of it, and it fades: a two-octave span has become six voice
   types' bands. The turn has no chart: the hill leaves it for the guide. In the recap the
   guide's lines become its field, and it answers the first two questions. Every change happens
   on screen, never under a chapter card; across a cut it keeps its pixels.
2. **The note.** One bead keeps one identity: the tune's first note (1f), the bead that flies
   to the title's staff (1k, 2) and back to the column (3a), glides in the promise (3a), hops to
   "a higher note" in the recall (4b), glides with the folds' stretch and becomes the siren's
   head (5b, 5c, 6e, 6h), climbs the column (8f) and sweeps the guide (11a, 11e to 11i); between two hills it never
   travels: it fades at one hill's end and comes up at the next start. It is
   amber while a host sings it and chrome otherwise: chrome from the moment it lifts off for the
   title (1k), chrome as it shows the glide in silence (11a) and through the viewer's siren.
3. **The slice.** The tune's seven beads, their thread and a gold frame, one rigid group: closed
   in 1g, slid in 1h, back on the column in 8h, small in the mix-up card (8j), lit again in the
   recap (12d). Gold touches nothing else.
4. **Tavi's dashes.** Every belief and guess she voices is dashed ink-2 with a "?": "more notes
   = a better singer?" (1a), "most of it?" (1e), "a good singer has the widest range?" (8b), "at
   the bottom?" (8e), "tenor?" and "alto?" (9b), "hit your notes?" and "voice flips?" (11b,
   11c), "not always?" (12f). Her question about "effortful" is voiced, and nothing is dashed for
   it: the capsule is a viewer's own answer (LEAD-ANSWERS 93). The mix-up card's belief and the recap's
   second question keep the dashes.

## Signature moments

1. **The slice** (1f to 1h). A tune plays, and each note lands as a bead on its own line of a
   column two octaves tall, a thread running from bead to bead. A gold frame the height of the
   whole column closes down round the seven beads: less than half. Then the framed tune lifts
   off its lines, slides up into the hatched top without changing shape, rests there, and comes
   back to rest in the lit middle.
2. **The siren** (5c, and its two returns in 6e and 6h). The lit band and the two hatched ends
   run the whole width of the chart. A glowing line leaves the low note and sweeps to the right:
   it rises without a step, turns round two lines under the band's top edge and comes back down
   to where it began, and Merc leans into the rise and back with it (LEAD-ANSWERS 102). Then the same hill is drawn again in
   dashes, and again as a pair of thin lines, and all three show at once on one path.
3. **The climb** (8f). A note steps up the column from its lowest line to its highest. Over the
   chart a bar shrinks as the note leaves the bottom, waits where it is shortest, then grows to
   its full length at the top; under the bar each step leaves a dot, and the dots lean in toward
   the column a third of the way up and swing far out at the top.

## Codes

- **The chart is a pitch canvas**, so it takes the app's canvas set (MASTER-PLAN § 5; BRIEF §
  Brand). **Amber `#f59e0b`** is a host's sung line and the note while a host sings it: the tune's
  beads and thread, the three sirens, the hosts' two models on the guide and the head while a
  host hums. A lit line is 5 px amber with a soft halo that reaches 12 px past it; at rest it is
  4 px at 70 % with no halo. **A bead is lit only while its note sounds**: amber fill and a halo
  12 px past its edge, so 12 px of clearance from a bead clears its light too. Violet, the
  singer's colour on the app's canvas, is never drawn: this film has no singer's line. No mint:
  nothing is ever "in the band".
- **Chrome `#c3ccd6`** is every mark that no host sings: the column's lines and outline, every
  bracket, the range's ends, the note that climbs in chapter 4 and its trace, the six bands and
  their middle beads, the singers' bars and brackets, the flip's small hill, the viewer's hill on
  the guide and its head. Ink `#e6edf3` labels; ink-2 `#a8b3bf` secondary labels and lines not
  yet said; aqua `#2dd4bf` only the chapter cards' numerals. Never `#6e7681` for text. Blue
  `#58a6ff` and orange `#ff7448` appear once each as a small dot (r 6) before "Merc: lower" and
  "Tavi: an octave up".
- **Gold `#ffd84d` marks one thing, the slice**: the frame round the tune (1g, 1h, 8h), its nine
  counted steps (1g, 8h, 8j), the same slice in the mix-up card (8j) and in the recap (12d), and
  a 2 px rule under the words "9 of 24" (8j, 12d). It is never on a bead, the band, a siren or
  the guide.
- **Lit and dimmed are a word, a pattern and a brightness.** The lit band is ink at 14 % between
  two 2 px chrome edges, and its word is "middle", always (LEAD-ANSWERS 13, 38). The two ends are
  the room's dark under a fine chrome hatch (1 px lines at 45 degrees, 8 px apart, 30 %), and their
  word is "the ends". The two words stand **left of the column, outside it, right-aligned 16 px
  from its edge, at 48 px on screen** (LEAD-ANSWERS 72): "middle" level with the band's middle
  line, "the ends" level with the top end. The foot end carries the same hatch and no second
  label (the script counts three words), and the two ends always light, dim and pulse together.
  The words stand wherever the column shows its zones and is not under a card. In the chart the
  band's fill (7 %) and the ends' hatch (20 %) run the field's whole width from the siren on.
- **The column shows its zones only where the film is about them.** The two words hide at 37.60,
  as the cold open's pull starts, and the band and the hatch dim to 25 % as the chip lands (38.95
  to 39.25), so the slice is seen settled in the lit middle first; from the title to the
  end of the recall the column is plain lines; the zones and their words come back with the
  chart's opening (74.49). They are hidden again inside the mix-up card, where the small figure
  carries the tune's label instead (LEAD-ANSWERS 69, 70).
- **"Comfortable middle" is never on the band, and never level with the band or with either
  hatched end** (LEAD-ANSWERS 13, 26, 70). The places the words stand: the chip by Merc, while
  the zones are dimmed and wordless (1i); the hook, over the column's top (1j); the promise's
  second label, beside a column of plain lines (3b); the chip left of the gauge, over the
  column's top (8h); the mix-up card's second row, under its figure (8j); her summary, in the
  shelf under two bars that have no zones (9i); and the noticing line's answer, beside a guide
  with no column (11n).
- **Tavi's beliefs and guesses** are dashed ink-2 (`L.GUESS`: a 3 px underline, dash 10, gap 8)
  with a "?". One other thing is dashed, and has no "?": the lip trill's stroke, whose dashes
  are its sound.
- **The three strokes of chapter 2 are the film's stroke code to its last frame**
  (LEAD-ANSWERS 65). They differ in texture only, never in height: "oo" a plain 4 px line; the
  lip trill 10 px wide dashes, 22 to the second along the path (8.2 px a dash and its gap), laid
  over the plain line with gaps that show it; "ng" two 2.5 px lines 11 px above and below the
  path. The key shows each larger, as a sample 120 px long (a 10 px line; dashes 20 px wide; a pair 24 px across), with its name at 48 px and no tick. **On
  the guide every hill is the "ng" pair**, because every siren hummed there is on "ng": two 2 px
  lines 8 px above and below the path, amber for the hosts' two models (lit behind the head as
  each is hummed), chrome for the viewer's, the head (r 5) travelling between the two lines. The
  "ng" sample and its name stand in the guide's top left corner from "ng" (313.25) until the
  guide leaves for the question (405.60). No hill on the guide is dashed: the only dashes there
  are the underlines of her two questions (11b, 11c).
- **A pitch is never a size.** Notes differ by line; every bead on a drawing is the same size as
  its neighbours. When a drawing changes size, all of it does, on screen, by an object move.
- **A slide is silent, and rigid**: no bead lights while the slice slides or the note hops, and
  the slice moves as one group (Lesson 6's lift: light, never a shadow).
- **Nothing scores, grades or celebrates.** No tick, count or glow answers a glide. The only
  checks in the film stand on a predict's winning pill and on Tavi's "not always?". The mark on
  the open question in chapter 2 is a "?", and stays one. The six rings on the care card count
  the conditions as they are read, and nothing else.
- **Illustrations are tagged**: the drifting ends carry the chip "illustration" (7d); the gauge
  carries "illustration: the shape, not measurements" for as long as it is on screen (from its
  bar's last pixel, 201.40, to 244.80). Every sung line is drawn from the numbers it is synthesised from (FACTS 102), so the
  sirens and the tune need no tag.
- Every coloured thing also has a label or a word.

## Type

As Lessons 1 to 6. Kickers JetBrains Mono 500 30 px, uppercase, tracking .18em, ink-2, at
(120, 110). Big ideas Instrument Serif italic, 48 to 170 px. Numbers Outfit 600 tabular. Diagram
labels Outfit 600. On-screen text is a label, a number or a key term, never a narrated sentence,
except the hook, the care lines (the comfort line, Lesson 3's care line, the stop line, the
doctor lines), the feel lines and the cards' lines, carried word for word (BRIEF).

**Sizes. Nothing in the film is under 30 px, and the labels the film is read by are 48 px on
screen** (LEAD-ANSWERS 72; `board-geom.py` fails on either):

| Essential label | Size on screen | How it reaches 48 |
| --------------- | -------------- | ----------------- |
| "middle", "the ends" | 48 | set at 48 at every place the column takes; in the cold open they are world labels of 36.9 px that F-col brings to 48, and they hide before the pull |
| "oo", "lip trill", "ng" (the key; the guide's tag) | 48 | the key's three entries start at x 240, 500 and 840 in the shelf, each a sample 120 px long and its name; the tag is 48 px in the world, 58 at F-turn, 72 at F-sing |
| "Bass" to "Soprano" | 48 | the six bands stand 252 px apart; "Mezzo-soprano" is 340 px wide at 48 px, over a band 216 px wide, so it is set in two lines, "Mezzo-" over "soprano" |
| "Easy", "Workable", "Effortful", "Uncomfortable" | 48 | one row of four capsules, 1,190 px wide, in the room the hidden guide leaves |
| "9 of 24" | 52, 48, 48 | "the whole tune: 9 of 24 semitones" is 40 px in the world and 52 at F-col, and leaves before the pull; the mix-up card's label and the recap's are 48 |
| "Merc: lower", "Tavi: an octave up" | 58 | 48 px in the world, read at F-turn |

Nothing call 72 names stands under 48 px. What stands under it is secondary by the same call's
measure: the chapter's marks ("no steps", "turns round here", "never the whole range", "least"),
Tavi's dashed beliefs and the chips at 36; the pills, their tags and the study labels at 32;
the stanza under the hill, the gauge's print, the cards' notes and small print at 30 (Inter for
print). The doctor lines at full size are Inter 40; the branch lines under the answers,
the singers' labels and her summary are 40. The tease's beat numbers are 48. A typographic quote
is measured as the film sets it.

World labels (anything that names a part of a drawing) ride the camera and scale with it;
frame-fixed type (kickers, chapter cards, pills and their tags, the hook, the chips that define a
term, the shelf's words, the workbench, the cards, the care card and the lines under it, the
feel block, the recap's questions) never scales and never rides a move. **The column's two words
are world labels that do not scale with an object move**: they keep 48 px at every place the
column takes from the chart's opening on, and follow its left edge (HANDOFFS § The column). World
type that a push enlarges is rasterised at its largest size (HANDOFFS § Shared formulas, Moving
type).

**Chapter cards** are Lesson 1's, as Lesson 6's, **all five at one size**: the numeral in aqua
(Instrument Serif italic 250 px) beside the title in chrome serif italic 140 px (the longest,
"02 Lip trills and “ng”", about 1,140 px wide by measure), centred on baseline y 480. The script's
lead from a chapter's last line to its first is 2.2 s (LEAD-ANSWERS 35, 48), so **each card comes
in from the cut + 0.05 s** (0.85 s, expo.out; its alpha linear over 0.35 s), breathes from scale 1
to 1.03, and leaves up fast (0.38 s, power3.in) 0.1 s before the chapter's first line: it stands
whole for about 1.0 s. **Under every chapter card the drawing's strokes stand at 10 % and its
lines and fills at 25 %, and its labels are hidden**; a stroke that crosses the title's ink, or
stands in a gap of it, stands at 0 under the card (Lesson 6, calls 114, 121 and 123). What a
chapter replaces stays, dimmed, under its card and gives way on the chapter's first line; what
was hidden under a card leaves from hidden. Five numbered cards ("01 What a siren does", "02 Lip
trills and “ng”", "03 How many notes?", "04 Why the middle?", "05 Voice types") and "Sing it"
with no numeral, at 170 px; the recap and "Next time" are kickers only ("QUICK CHECK", "NEXT
TIME"); "Sing it" and the turn carry the kicker "NOTHING LISTENS" (LEAD-ANSWERS 86). Card 01 comes before the recall (LEAD-ANSWERS 22), so S4 opens on it and S5 has none.

**The four words** of the lesson's page have no strip in this film (FACTS 105). Each term comes
as a chip beside the thing it names, on its own word: "siren" (5b), "range" (7d), "comfortable
middle" (1i, and with "= tessitura" in 8h), "voice type" (9c).

**At most 20 words stand at once outside the cards** (LEAD-ANSWERS 34, 73; `board-sweep.py`
counts them at every landing and fails on 21). The cards are the chapter cards, the care card,
the mix-up card, the workbench's open question, the recap's question line, the doctor lines, the
rest and practise cards and the end card. The fullest frames, 20 words each: the promise's third
label (57.13; the kicker has left by 57.10); her tag in chapter 4's predict (216.71); the kind
line (228.66); chapter 5's small print (305.30). To hold the count, the tune's tag leaves as the
slice's label lands (30.10), the slice comes back in chapter 4 without its number (8h: its nine
steps light instead, and the number comes back on the card), and "least" lands on its own word
(236.59), after the kind line has left. Each row says what leaves as the next thing lands.

**Staging (the 0.4 s rule).** No two separate labels land within 0.4 s of each other anywhere in
the film (`board-sweep.py`: 138 landings, the closest 0.40 s apart). A label that is part of an
object landing with it (a pill's text, a chip's word, the gauge's three words and its print, a
card's lines, the column's two words coming back with the chart, the bands' names coming back
with the bands) counts as that object; a label switch counts as a landing; a line lighting from
ink-2, a pulse or a glow does not. Leaving is not landing, but nothing lands where something else
is still leaving. **Nothing lands inside a camera move of 2.2 s or less.** The pairs under 0.6 s:
the title and its series line, and the end card's two lines, 0.40 s each by design; the six
bands back with their names, then "a label, not a box" (301.00, 301.44), 0.44 s; "NEXT TIME",
then the claps and their numbers (530.91, 531.35), 0.44 s; the kicker "NOTHING LISTENS", then the "ng" tag
(312.80, 313.25), 0.45 s; the recap's first question, then the column's two words (452.99,
453.45), 0.46 s; "Tenor", then "Alto" (267.56, 268.14), 0.58 s (§ Build checks).

**Lines not yet said.** A block of lines that is on screen before the voice reaches it stands at
ink-2 and lights to ink line by line (or part by part) as each is said, 0.3 s linear, and stays
lit: the chip's two lines (1i), ": faster" (4d), "lowest note to highest" (7c), "quietest notes"
(8c), the comfort line's third line (10c), the doctor lines at full size (11k), "a change of
register · every voice has them" (11c), Tavi's summary (9i), the mix-up card's second row (8j),
the rest card's lines and the practise card's (12h to 12k). Lines the voice never says in that
scene stay at ink-2: Lesson 3's care line (5e), the side view's gloss (6g), the gauge's print,
the practise card's unvoiced notes.

**Timing of text and marks**: unless a row says otherwise, a label fades in over 0.2 s from its
word and out over 0.2 s, **linear** (every fade under 0.3 s is linear, never eased); "up fast" is
0.3 s: it rises 16 px on power3.in while its alpha falls linearly. A replacement label slides the
old one up 12 px as it fades and the new one in from 12 px below, 0.25 s, the slides eased and
the alphas linear. Slow-moving type is drawn in a composited layer at sub-pixel positions
(HANDOFFS § Shared formulas, Moving type). **A ring timer** (r 24) stands 16 px after the measured
end of its question or its last pill, on the line's middle; it fades in over the 0.2 s before its
pause, draws round over the pause and fades out over the 0.2 s after it, linear. There is **no
ring timer, counter or clock in `breathe`, `turn`, `feel`, `rest` or `notice`** (LEAD-ANSWERS 27).
The six rings on the care card are not timers: each draws round while its own condition is read
and fills when the next begins.

**Counted pulses** (Lesson 2's, measured): a label of 48 px or more scales 1.2 about its own left
baseline, up over 0.15 s and back over 0.6 s; a pill, a chip or a capsule scales 1.08 about its
own centre; a bead scales 1.2 about its centre; smaller type lights from ink-2 to ink and back;
a line or a zone "lights once" (its stroke to ink, or its fill up by half, over 0.15 s and back
over 0.6 s). **A bead or its label pulses, never both at once.** **An echo ring** (2 px chrome
growing from a bead's edge to twice its radius as it fades over 0.5 s) is used only where nothing
stands within its reach: the column's top bead (1a), the bead as it lands on the column (3a), the
bracket's top tick (1j), each band's middle bead (9d), each of the care card's six rings as it
fills (10d; there it stops at r 28, short of the next ring). Glows are accents and never stand in for motion. Every pulse on this board is
sampled on its 60 fps frames with what stands round it (`board-geom.py --moves`).

**Clearances.** No type within 12 px of the floor, of any stroke (a line, a bead, a bracket, a
capsule, a panel's edge, the gold frame, a hill) or of other type, on any 60 fps frame, moves and
pulses included; type inside a capsule, a chip or a panel stands 12 px or more inside it. A type
box is the string's measured advance by its own ink, top to bottom. All type stays inside x 120
to 1800. The chart's faint lines and fills are ground, not strokes; the band's two chrome edges
and the hatch are strokes. Several lines of one text (the comfort line, the stop line, the doctor
lines, a card's note) are one object with its own leading. **A plate is its text box plus 4 px**,
the room's ground at 92 %, and a label stands on one wherever the chart's hatch or the field's
band edge runs under it: "turns round here" and "never the
whole range" (each stands in the top end's hatch; "turns round here" 12 px clear of the band's top edge: LEAD-ANSWERS 116). A pill, a chip and a panel carry their own
ground and are their own plates: the pills that land over the field, and the workbench's type
while the panel is grown over the dimmed chart, need none. **Contrast**: dim strokes and fills, never labels;
every settled label stays at 4.5:1 or better (ink on the ground 16.0:1, ink-2 8.9:1), and a label
whose group dims is hidden while it is dim.

## Scene table (for `tools/gen-root.py`; its table is unchanged)

| Scene         | First cue | Title                                  | Starts (board) | Length   | Builder |
| ------------- | --------- | -------------------------------------- | -------------- | -------- | ------- |
| s01-cold-open | (film 0)  | Cold open: how much of two octaves?    | 0:00.0         | 46.51 s  | A       |
| s02-title     | title     | Title                                  | 0:46.5         | 3.60 s   | A       |
| s03-promise   | b5        | The promise                            | 0:50.1         | 9.64 s   | A       |
| s04-recall    | act1      | Chapter 1 opens: from Lesson 3         | 0:59.7         | 13.43 s  | A       |
| s05-siren     | o3        | What does a siren do?                  | 1:13.2         | 32.69 s  | B       |
| s06-sounds    | act2      | Why lip trills and "ng"?               | 1:45.9         | 61.33 s  | B       |
| s07-range     | act3      | How many notes can my voice reach?     | 2:47.2         | 24.83 s  | B       |
| s08-middle    | act4      | So why is the middle worth more?       | 3:12.0         | 66.25 s  | C       |
| s09-types     | act5      | So am I a tenor, or an alto?           | 4:18.3         | 49.76 s  | C       |
| s10-sing      | sing      | Sing it: listen along if you need to   | 5:08.0         | 32.86 s  | D       |
| s11-your-turn | b34       | Your turn: one gentle siren            | 5:40.9         | 110.47 s | D       |
| s12-recap     | recap     | Quick check and practise               | 7:31.4         | 79.19 s  | E       |
| s13-next      | next      | Next time                              | 8:50.5         | 12.69 s  | E       |
| s14-end       | end       | End card                               | 9:03.2         | 6.20 s   | E       |

Fourteen compositions, one composition a scene; `assets/scenes.js` and the root already hold this
table (the script's last pass left it so), and this board does not change it, so neither was
regenerated. Cuts on `act1` to `act5`, `sing`, `recap` and `next` land 0.15 s before the mark, as
`gen-root.py` does. Groups: A s01 to s04, B s05 to s07, C s08 and s09, D s10 and s11, E s12 to s14
(HANDOFFS names every cross-group frame). One cut is a matched cut that ends a push (`recap`);
every other cut is made from F0 to F0. What each cut carries:

| Cut | At | Carries |
| --- | -- | ------- |
| S1 to S2 | 46.505 | the hook's two lines, on the same pixels; the note, chrome, in flight to the title's staff (at (926, 566) on the cut) |
| S2 to S3 | 50.105 | the note, in flight back to the column (at (490, 613) on the cut); the column's plain lines; both hosts, landed |
| S3 to S4 | 59.74 | the column at C0 as plain lines, the note at rest on it; the hosts at Corners |
| S4 to S5 | 73.17 | the column with the note on its higher line; the folds, at rest, with their label; the answer in type |
| S5 to S6 | 105.865 | the chart at P1 with its plain hill and its two words; the stanza; the care card; "never the whole range" |
| S6 to S7 | 167.195 | the chart with three strokes on one path; the key and its summary; the open question |
| S7 to S8 | 192.025 | the column at P3 under its bracket and its faint ticks, on the same pixels (a plain cut: both sides are F0) |
| S8 to S9 | 258.27 | the mix-up card, with the chart small in its middle |
| S9 to S10 | 308.03 | the six bands with their names (no overlap shading; the D4 line gone by 307.45: LEAD-ANSWERS 166); the shelf's three texts |
| S10 to S11 | 340.89 | the guide with its amber hill and its "ng" tag; the kicker "NOTHING LISTENS"; the care card with six filled rings; the listener's line under it |
| S11 to S12 | 451.36 | the guide's 25 plain lines, on F-turn's pixels (matched cut); the noticing line and its answer, on their pixels |
| S12 to S13 | 530.545 | four dots from the practise card's glyph, in flight to the grid's claps |
| S13 to S14 | 543.235 | the grid, in flight on its shrink |

YouTube chapters (each over 10 s; board starts): How much of two octaves? (0:00), From Lesson 3
(0:59), What a siren does (1:13), Lip trills and "ng" (1:45), How many notes? (2:47), Why the
middle? (3:12), Voice types (4:18), Sing it (5:08), Your turn (5:40), Quick check (7:31), Practise
it (8:10), Next time (8:50).

## Shots

Shot line: size · angle · lens · move · light · composition · time · out, in the vocabulary of
the motion-designer skill's `references/shot-grammar.md`. Every shot is eye level, 50 mm
equivalent, real time and lit by the palette unless its line says otherwise ("as above" repeats
the line before). "Out" says how the shot leaves; "Carried" names what the next shot picks up.
Times are the board clock's; the cue in brackets heads each row, and a word in quotation marks
with a time is the word a builder keys to (`board-sweep.py` checks each against the clock). A
time with no word is a draw or a light that starts in the breath before its word, so that no
silence of 0.3 s or more outside a pause is still: it is keyed as an offset from the word that
follows it.

### Cold open, title, promise and recall [A]

World positions are F0 pixels; HANDOFFS § Framings maps them to the screen in each framing. The
column stands at C0, Lesson 6's own place for it (x 300 to 660, 25 lines from y 778 up to y 250,
22 px apart), from frame 0 to the end of the recall.

| #   | Time (cues) | Shot line | On screen | For | Out | Carried |
| --- | ----------- | --------- | --------- | --- | --- | ------- |
| 1a  | 0.00-4.09 (`open`, `o1`) | WS two-shot beside the column · eye level · 50 mm · F0, static: frame 0 on Lesson 6's last tease frame's pixels · a soft key glow behind each host; no colour on the column · thirds: the column on the left third (x 300 to 660, y 250 to 778), its bracket and label right of it, Merc (1290, 840) and Tavi (1800, 840) at 300 in the lower right, Tavi turned toward it and Merc turned to her (LEAD-ANSWERS 101) · real time · continuous | **Frame 0 is finished, and it is Lesson 6's last tease frame** (its 13b; `review/storyboard-00/l6-draft03-tease-524.60.jpg`; LEAD-ANSWERS 74): the two-octave column, its middle half lit as twelve row bands and its two ends at 60 %, three chrome beads on its centre line (foot, middle, top), the chrome bracket up its right side and "2 octaves" beside it, both hosts where that frame has them. Three things differ, each on purpose (HANDOFFS § Carried from Lesson 6): the hook is not in type (Tavi asks her own question first), the kicker "FIND YOUR PITCH · LESSON 07" stands top left (it leaves 4.10 to 4.30), and the hosts idle. In the script's 0.6 s of lead **Tavi turns from the column to Merc** (0.15 to 0.55), so the film's first frames move (LEAD-ANSWERS 87). From 0.60 she talks, turned to him; he listens. On "more" (1.64) the column's top bead scales 1.2 with one echo ring: the highest note. On "better" (3.17) her belief lands in type in the upper right, **where that last frame held its hook**, dashed under: "more notes = a better singer?" (Outfit 48; x 860 to 1487, baseline 360) | The misconception, as a sincere question, in the film's first seconds (FACTS 104); the last film's picture, picked up where it stopped | continuous | The column, bare of any tune; her belief |
| 1b  | 4.29-7.09 (`b1`) | **push in (4.31 to 5.61, power2.inOut) from F0 to F-col, 1.3x about a point low and left of the column**: the column grows to x 330 to 798, y 127 to 813, 28.6 px a line, with room at its left for its two words; the staves and bokeh part behind; the hosts hold their places in screen space · it lands 0.14 s before "Twinkle" and stays to 37.60 | Merc talks, turned to the column; Tavi listens. **Nothing lands and nothing else moves during the push**; her belief is frame-fixed. On "Twinkle" (5.75), the push landed, a tag names the tune, top right of the column: "“Twinkle, Twinkle”" (Outfit 36; x 890, baseline 180). On "asks" (6.29) the three chrome beads slide off the column onto its bracket and shrink into three ticks, foot, middle and top (6.29 to 7.05: 0.6 s each, 0.08 s apart, the foot first): the column is bare, and it stays bare until the predict's hold has ended. As the line ends (7.09) **the bracket eases to its rest, at 60 %** (to 7.39; the push has landed, and no camera moves): from here it lights to full, with a 4 px halo, only when it is counted (LEAD-ANSWERS 156, 3) | "Let's see": the experiment gets the frame | continuous | The bare column at F-col; the tune's tag |
| 1c  | 7.34-18.47 (`b2`) | MS on the column · F-col, static · the column on the left 40 %, its two words left of it, the tag and the pills right of it over the hosts | Merc talks. On "Books" (7.36) **the column's semitones become lines**: the twelve row bands close into one lit band between two chrome edges, the gaps between them travelling out into the two edges (a close, not a crossfade: LEAD-ANSWERS 150, item 13), while its 25 lines come up at ink 30 % (7.36 to 7.96). Neither zone word lands inside "a voice type, such as tenor or alto," (LEAD-ANSWERS 150, item 11). **On "voice type," the whole bracket and "2 octaves" light once** (LEAD-ANSWERS 152, 1: a voice type is a two-octave span): a light, to full with the bracket's 4 px halo (LEAD-ANSWERS 156, 3), runs up the bracket from its foot, arriving whole on "type," (9.005) from 0.45 s before "voice" (8.105), and "2 octaves" pulses 1.2 on "type,"; on "tenor" (9.98) the light runs back down and is out by 10.83, before the ticks light and long before "middle" lands. From 11.05 the bracket's three ticks light, foot to top (to 11.60); on "two" (11.62) its lower half lights, and on "octaves," (12.01) its upper half (0.75 s each; each from its 60 % rest to full, with its halo): two octaves, counted; and on "octaves," the band gets its word, "middle", left of the column and level with the band's middle (48 px on screen). On "twenty-four" (12.97) the label grows to "2 octaves · 24 semitones" (its second part lands; 52 px on screen) and a light runs up the 25 lines, foot to top (12.97 to 14.97, 0.08 s a line), the lines settling by 15.27: twenty-four steps, counted. On "semitones." (13.71) a fine hatch draws over both ends (0.4 s) and their word lands level with the top end, "the ends". Each word has landed, and been read, before the next thing moves (LEAD-ANSWERS 67). Her belief leaves up fast (15.85 to 16.15). On "most" (16.43) the pill "Most of it" lands right of the column (from x 930, centred y 262), and on "less" (17.50) "Less than half" under it (centred y 336); each scales 1.08 once as it lands | The page's predict, aloud, with both units, by 0:18.5; lit and dimmed get their words, one at a time | continuous | Two pills; the column on its lines, still bare |
| 1d  | 18.77-20.77 (`predict`) | as above · both hosts idle, turned toward the pills | A ring timer draws round a small dot right of the second pill, 16 px clear of it, over the 2.0 s; the pad swells (FACTS 103). **Nothing sits on the column**: no bead, no line, no gold (BRIEF, Must never appear) | The viewer predicts | continuous | Pills |
| 1e  | 20.97-22.06 (`o1a`) | as above | The ring timer fades (20.77 to 20.97, linear). Tavi commits: on "Most" (20.99) her dashed tag lands right of the first pill, on its baseline: "most of it?" (Outfit 32) | Her tempting guess, so the kind line has someone to answer | continuous | Her tag on the first pill |
| 1f  | 22.36-26.36 (`twinkle-col`) **signature 1** | as above · Merc sings (a breath in, 22.06 to 22.36: his mouth opens to a small o; sound arcs on), Tavi idles, turned to the column | **The tune draws as it plays.** On each note's onset (22.36, 22.86, 23.36, 23.86, 24.36, 24.86, 25.36) its line lights across the column (to ink 70 %: LEAD-ANSWERS 150, item 9) and an amber bead lands **on that line**, lit, at its place in a thread that runs left to right across the column (seven places 58.5 px apart on screen, x 389 to 740); a 2.5 px amber thread runs from each bead to the next while the note lasts, arriving on the next onset. A bead rests (amber at 70 %, no halo) when its note ends; its line goes back to rest, the last by 26.96. At 26.36: seven beads on three lines (one, eight and ten steps above the band's foot: E3, B3 and C♯4, never named on screen), joined by one thread, all of it inside the lit band | The tune is heard once and reads with the sound off: each note is a place on the column | continuous | Seven beads and their thread |
| 1g  | 26.66-32.33 (`b3`) | as above | Merc talks. On "Less" (26.68) the second pill gets its ink check (drawn on, 0.3 s) and the first dims its stroke: a muted viewer has the answer before anything else moves. On "half:" (27.23) her tag gives way to the kind line, "a fair guess" (a switch, in place). A light runs the thread, first bead to last (27.60 to 28.20), and as he says "the whole tune" **a gold frame the height of the whole column closes down round the tune** (28.10 to 28.90, power2.inOut): its top edge comes down to the highest bead's line and its foot comes up to the lowest's, and it stands there, 3 px, just outside the column: the slice. Each bead stands whole over the frame on a 2 px keyline in the ground colour (LEAD-ANSWERS 150, item 5). The tune's tag leaves (29.80 to 30.10). On "nine" (30.12) the bracket's label switches to "the whole tune: 9 of 24 semitones" (52 px on screen) and the nine steps inside the frame light gold one by one, foot to top (30.12 to 31.55, 0.16 s apart, each up in 0.15 s, the ninth from 31.40, before "twenty-four.": LEAD-ANSWERS 150, item 10; nine separate cells 2 px apart), then ease back (31.56 to 32.16); on "twenty-four." (31.46) the chrome bracket's two halves light once, from their 60 % rest to full with their halo | The reveal: less than half, counted on the object (FACTS 27, 104) | continuous | The slice: beads, thread, gold frame |
| 1h  | 32.58-37.60 (`b4` to "sits.") | as above | On "slice" (34.19) the gold frame lights once; the pills, the check and the kind line leave up fast (34.25 to 34.55). On "you" (35.59) **the slice lifts off its lines** (35.59 to 35.79: it rises 6 px and brightens 15 %, the column's lines dim to 40 %), on "choose" (35.80) "you choose where" lands right of the bracket (serif italic 48; x 890, baseline 410), and the slice **slides up six lines as one rigid thing** (35.85 to 36.425, power2.inOut; 172 px on screen), its top four steps inside the hatched end. **It rests there for 0.4 s**, long enough to be seen in the hatch (LEAD-ANSWERS 64), and **comes back** (36.825 to 37.40) to the lines it was sung on, sets down and loses its light (37.40 to 37.60): settled in the lit band. No bead lights; nothing sounds but his voice | "You choose where the slice sits", shown by moving it | continuous | The slice, at rest; "you choose where" |
| 1i  | 37.60-42.28 (b4, "Put it" to the end) | **pull out (37.60 to 38.80, power2.inOut) from F-col to F0**: the column back on its frame-0 pixels · WS two-shot beside the column | As the pull starts the slice's label leaves, and "you choose where" with it (37.40 to 37.70, LEAD-ANSWERS 150, item 7) and the column's two words hide (37.60 to 37.90: they cannot ride the pull). **The band and the hatch stay at full through the pull: the slice is seen settled in the lit middle** (LEAD-ANSWERS 85). Nothing lands during the pull. On "singing" (38.95) **the band and the hatch dim to 25 %** (to 39.25), the slice keeping its light, as a chip of its own lands **by Merc, at the floor, left of him** (a panel x 756 to 1156, y 690 to 806): "comfortable middle:" at ink-2 over "where singing feels easiest", which lights as he says it. From here to the title the column's zones are not the subject, and the term is level with no lit zone (LEAD-ANSWERS 70). The gold frame lights once in the breath before "your" (40.70); on "comfortable" (41.37) the chip's first line lights (0.3 s, linear) | The term, defined at its first use, on a mark that is not the band (FACTS 32) | continuous | The chip; the slice |
| 1j  | 42.48-45.205 (`o2`) | as above | Tavi asks, turned to Merc. On "Why" (42.50) the hook's first line lands top centre, over the column's top: "Why is your comfortable middle" (serif italic 60, centred, baseline 130); on "worth" (43.33) its second, "worth more than your highest note?" (baseline 200). On "highest" (44.20) the bracket's top tick scales 1.2 with one echo ring | The hook, in her words and in the title's, by 0:45.2 | continuous | The hook in type |
| 1k  | 45.205-46.505 (`hook`, and the gaps round it) | WS · F0, static · the hosts lean back (45.155 to 45.305) and slide out to the right, leaning into the move: Tavi 360 px (45.305 to 45.755, power2.in), Merc 800 px behind her (45.305 to 45.905) | The pad swells. The chip, the bracket and the column fade (45.50 to 45.90, linear); the gold frame, the thread and six of the beads hold and fade last (46.10 to 46.40), so the note lifts out of something seen (LEAD-ANSWERS 150, item 4). **The tune's first bead stays**: it turns chrome, lifts off its line (46.00) and flies toward the title's staff (46.00 to 46.90, sine.out), across the cut: no host is singing it, so it is not amber (LEAD-ANSWERS 73). From 46.40 the hook stands alone on the room, in ink, on the pixels the title will hold it on | Into the title, on the question and the note the tune starts on | match cut on the hook's type | The hook; the note, in flight |
| 2   | 46.505-50.105 (`title`) | full-frame type · centre symmetry · slow zoom out 4 % (the series' S2; no parallax) · no hosts until 49.25 | The series' title composition under the carried hook: five living staff lines fade in (46.505 to 46.80; y 584 to 696, 28 px apart), five quarter notes hop in after the cut (from 46.555 + 0.09 k, 0.3 s each; none stands before its hop, so S2's first frame is the hook and the note: LEAD-ANSWERS 150, item 1), each sending a ripple as it lands; **each of the sting's five chimes sounds on its note's landing** (46.855 + 0.09 k, 46.855 to 47.215), never at the hop's start: the sting is made to fit the picture (LEAD-ANSWERS 152, 3); and the note lands on the middle line (46.90) as the title's bead. The title lands under the hook (46.76; chrome serif italic 120, centred, baseline 360), "Slides, sirens and your range", and under it "Find Your Pitch · Lesson 07" (Outfit 48, baseline 460; 47.16). The notes bob 8 px on a 1.2 s cycle. From 48.93 the type leaves up fast, the hook with it, and the staff and its five notes fade with the type (to 49.23). **As it leaves the column's lines come up** at C0, as plain lines, foot to top (48.93 to 49.71, 0.02 s a line, to ink 40 %: LEAD-ANSWERS 150, item 4), so the bead is never alone; the lines under the type's ink come up only once it has gone, and the outline after it (49.23 to 49.53): no stroke of the column ever stands under the title's type (LEAD-ANSWERS 58). The bead lifts off and flies back to the column (49.25 to 50.25, sine.out). **Both hosts leap in** from opposite edges, Merc from the left to (110, 840) and Tavi from the right to (1800, 840), at 300 (from 49.25, in the air 49.40 to 49.83, settled 50.05) | Series identity; the hook read whole under the lesson's name (6.7 s in type, 42.50 to 49.23) | continuous across the cut: the bead in flight | The note, in flight; the column; both hosts |
| 3a  | 50.105-53.90 (`b5` to "siren,") | WS · F0, static · thirds: the column on the left third, the three labels right of it from x 760; Merc at (110, 840), Tavi at (1800, 840), 300 | Merc talks from his first word, landed. Kicker "BY THE END" (50.12; x 120, baseline 110), and with it the first two labels land at ink-2 (50.22 and 50.32, under 0.3 s from it: LEAD-ANSWERS 156, 2), "warm up: one gentle siren" (Outfit 44; x 760, baseline 300) and "start to find your comfortable middle" under it (baseline 380); each lights to ink as it is said (0.3 s, linear) and stays lit. The third waits for the kicker to leave, so that at most 20 words stand (§ Type). **The column stands as 25 plain lines in a chrome outline: no band, no hatch, no words** (LEAD-ANSWERS 70); standing alone, its lines are at ink 40 % (LEAD-ANSWERS 150, item 4). The note lands on the column's centre, on the line the tune began on (50.25), with one echo ring. On "warm" (51.51) "warm up: one gentle siren" lights. On "gentle" (52.38) **the note glides** up nine lines and back, without a step (52.38 to 53.78: 0.65 s up, 0.1 s at the top, 0.65 s down, sine.inOut), silent: the siren, promised as a shape | The promise, part 1, on the object that will teach it | continuous | The kicker, label 1, the note at rest |
| 3b  | 54.03-56.30 ("start" to "middle,") | as above | On "start" (54.03) "start to find your comfortable middle" lights, under the first. The column beside it shows no zone, so the term is level with nothing lit or hatched. **The note looks for a place**: it wanders up five lines, comes back two and settles on the line it left (54.50 to 56.40, sine.inOut), silent | Part 2: "start to find", as a search with no answer on it | continuous | Labels 1 and 2 |
| 3c  | 56.41-59.74 ("and know" to the end) | as above | The kicker leaves (56.80 to 57.10). On "voice" (57.13) "voice types: what they can and can’t tell you" lands under the second (baseline 460), lit, and six small two-octave outlines, drawn as chapter 5's bands open (soft ends, no top or foot edge: never boxes, LEAD-ANSWERS 150, item 3; their fill at ink 8 %, LEAD-ANSWERS 156, 4), step out to the right of the column, low to high, each a little higher than the last (57.13 to 57.85, 0.12 s apart; x 820 to 1440, y 520 to 762); on "can't" (58.44) the stretch they share lights once, as a feathered wash with no hard edge (LEAD-ANSWERS 156, 4). The three labels and the six outlines leave up fast after "you." (59.42 to 59.72), before the cut | Part 3; what the cold open has not shown | cut on `act1` - 0.15 (59.74) | The column; the note on its line; both hosts |
| 4a  | 59.74-61.49 (`act1`) | full-frame type over the dimmed column · F0, static · hosts at 300 in the corners | The column dims (its lines to 25 %, its outline to 10 %; what crosses the title's ink to 0); card "01 What a siren does" in from 59.79, out up fast 61.11 to 61.49 | Chapter 1 opens before the recall, so the recall is the chapter's first beat (LEAD-ANSWERS 22) | continuous | The column (dim) |
| 4b  | 61.59-66.995 (`b6`) | WS · F0, static · the column on the left third, still plain lines; the folds right of centre (a 340 px box centred (1380, 440)); the question top centre; hosts at 300 in the corners | Merc talks. Kicker "FROM LESSON 3" (61.61; it leaves 72.60 to 72.90). The column comes back up (61.50 to 61.80), its lines at ink 40 % until the folds grow (LEAD-ANSWERS 150, item 4). On "3:" (62.37) a small ring comes up at ink-2 where the folds will be, and 0.15 s after it (62.52) the question lands top centre at ink-2, "A higher note: what are your vocal folds doing?" (serif italic 56, baseline 190; LEAD-ANSWERS 156, 2). In the breath before "when" the note on it swells once and the column's 25 lines light with it, to ink 70 %, foot to top (62.85 to 63.60). On "sing" (63.65) it lights, and on "higher" (64.02) **it hops up seven lines** (64.02 to 64.42, an arc), landing with a squash: a higher note, as a higher place. On "higher" (64.02) the question starts to light word by word as it is said (0.3 s each, linear, and stays lit), "A higher note:" with "higher", "what" (65.06), to "doing?" (66.50). On "vocal" (65.47) Lesson 3's folds grow out of that ring (65.47 to 66.37; the column's lines back to ink 30 % with them), seen from above, nearly closed and shimmering; on "doing?" (66.50) their label lands under them, "vocal folds, from above" (Outfit 30, ink-2; centred x 1380, baseline 700) | Retrieve Lesson 3, asked afresh (FACTS 105); the note ties the question to the column | continuous | The folds, the question, the note on its higher line |
| 4c  | 67.295-69.095 (`q0`) | as above · both hosts idle, turned toward the folds | A ring timer right of the question, 16 px after its end, over the 1.8 s; the pad swells; the folds shimmer | The viewer answers in their head | continuous | As above |
| 4d  | 69.295-73.17 (`b7`) | as above | Merc talks. On "Stretched" (69.31) **the folds stretch**: a quarter longer, front to back, and thinner (69.31 to 70.61, power2.inOut). On "longer" (69.80) the question switches to the answer, "longer and tighter: faster" (serif italic 64), its last word at ink-2 until he says it. The note on its higher line scales 1.2 once, and the folds' outline lights with it (70.85 to 71.60). On "faster." (71.97) the folds' shimmer quickens by half (6 to 9 a second: LEAD-ANSWERS 150, item 2) and ": faster" lights | The answer, on the object that taught it; "them", for chapter 1's first line | cut on `o3` (73.17), the same framing both sides | The folds, stretched; the answer; the column and the note |

### Chapters 1, 2 and 3 [B]

The chart stands at P1 through chapters 1 and 2: the column x 360 to 580, its 25 lines from y 648
up to y 120 (22 px apart) running on to x 1660, 180 px a second, so the siren's 6.0 s fill the
field; its two words stand left of it at 48 px (x 161 to 344). The shelf under it is y 670 to
828. In chapter 3 the column stands alone at P3 (x 520 to 934, y 120 to 727). All places and
every label are in HANDOFFS § World.

| #   | Time (cues) | Shot line | On screen | For | Out | Carried |
| --- | ----------- | --------- | --------- | --- | --- | ------- |
| 5a  | 73.17-74.625 (`o3`) | WS · F0, static · **the chart opens** (object) · hosts at 300 in the corners | Tavi asks, turned to Merc. The answer in type leaves up fast (73.20 to 73.50) and the folds' label fades (to 73.40). On "siren" (73.59) the column rises 130 px and narrows to 220 px while its 25 lines run out to the right, as far as the folds (73.59 to 74.79, power2.inOut; to x 1150): time now runs left to right beside it. **The folds keep their place and their full size**, right of the opening chart, and ease back from their stretch as it opens; the note rides down to the tune's first line at the column's middle. **The band, the hatch and the two words come back as part of the opening** (74.49, the two words landing together at 48 px): the chart is whole before Merc's next line (LEAD-ANSWERS 66) | The step's question; the column becomes the chart, with its zones and their words | continuous | The chart at P1; the folds, at rest |
| 5b  | 74.825-80.145 (`b8`) | WS · F0, static · the chart across the top (x 161 to 1660, y 120 to 648), the shelf under it | Merc talks. On "stretches" (74.99) **the folds stretch smoothly and ease back, once, and the note glides up nine lines and back with them** (74.99 to 76.59, sine.inOut): the folds and the pitch, moving as one thing. The folds fade (76.60 to 76.90) and the lines run on to the field's end (76.90 to 77.50; x 1660). On "one" (76.92) the chip lands in the shelf: "siren: one smooth glide, up and back down" (Outfit 36, a capsule x 603 to 1317, centred y 730). On "low" (78.47) the note slides out to the field's left edge (78.47 to 79.07): the siren's head, parked on its low note, an amber ring. On "down." (79.64) it dips 22 px and back (to 80.24; LEAD-ANSWERS 158) | What a siren is, in eight words, before it is heard; "stretches them smoothly" seen on the folds and on the chart at once | continuous | The chart; the head, parked; the chip |
| 5c  | 80.445-86.445 (`siren`) **signature 2** | WS on the chart · **slow zoom in, 6 % about a point left of the chart's middle (80.445 to 86.445, `L.steady(6)`), F0 to F-siren**, the room's layers parting at the turn's rates · Merc sings and rides the glide, leaning into the rise and back with the line (LEAD-ANSWERS 102; a breath in, 80.145 to 80.445; arcs on); Tavi idles, turned to the chart | In the 0.2 s before the sound (80.245 to 80.445) the band's fill and the ends' hatch run out across the whole field: lit and dimmed from edge to edge. **The siren's glowing line sweeps the chart**: the head leaves its mark and travels right at 180 px a second, drawing a 5 px amber line with its halo: it rises evenly for 2.8 s to two lines under the band's top edge (83.245), holds level for 0.4 s (83.645), and comes down evenly to the line it left (86.445), at the field's right edge. The whole line glows while it sounds and settles to a plain 4 px line over the 0.6 s after. No step, no label, nothing else moving on the chart | CURRICULUM's signature, as it shows it: the siren's line sweeping the chart, the band lit and the ends dimmed (LEAD-ANSWERS 38) | continuous | The hill, whole |
| 5d  | 86.745-93.34 (`o4`) | **pull out (86.75 to 87.95, power2.inOut) from F-siren to F0** · WS | Tavi talks; the chip leaves up fast (86.75 to 87.05). Nothing lands during the pull. On "no" (88.31) "no steps" lands over the rising line (Outfit 36; x 660, baseline 357) and a light travels the whole hill, up and back down (88.31 to 89.70). On "turned" (89.88) the level top lights once and a small chrome bracket marks the two semitones left above it, up to the band's top edge (89.88 to 90.28; x 1120; 10 px end ticks); on "inside" (90.73) "turns round here" lands **inside the band**, no plate (x 1200, baseline 292: 12 px under the band's top edge, over the falling line; LEAD-ANSWERS 58, 151). On "lit" (91.38) the band's fill lights once across the chart. On "purpose?" (92.63) the bracket and its label scale 1.08 once | What she saw, in her words, then the step's Notice as her question (FACTS 106) | continuous | Two marks on the hill |
| 5e  | 93.54-98.20 (`b11` to "range.") | WS · F0, static · the care card in the shelf (x 440 to 1480, y 690 to 822) | Merc talks. On "On" (93.56) **the care card lands in the empty shelf** (its panel draws 93.36 to 93.56), in the page's order: the app's leaf icon and the comfort line in bold, "Sore, hoarse or unwell today? Just listen along." (Outfit 700 34), and from 94.45 Lesson 3's care line under it at ink-2, "Lesson 3’s care lines still apply: stop if your voice feels scratchy or hoarse." (Outfit 500 30). **It stands 12.3 s, to the cut** (LEAD-ANSWERS 61). On "a" (94.95) "no steps" leaves up fast (to 95.25), and on "siren" (95.12) "turns round here" with its bracket fades in place (to 95.42; inside the band a rise would cross its edge: LEAD-ANSWERS 151, item 4). On "whole" (96.84) "never the whole range" lands in the top end's zone, on a plate (Outfit 36; x 620, baseline 197). On "range." (97.195) **both hatched ends light once, together**, across the chart's whole width (0.75 s, to 97.945): the line touched neither (LEAD-ANSWERS 136, 142) | The reason is the siren's own, not the band's (LEAD-ANSWERS 26; FACTS 46); the care, on screen in the page's place, long enough to read (LEAD-ANSWERS 15) | continuous | One mark, "never the whole range"; the care card |
| 5f  | 98.44-105.865 (b11, "When" to the end) | as above | On "turn," (98.98) a light travels the whole hill, up and back down, at an even pace (to 100.03; LEAD-ANSWERS 158; each of the hill's lights an 8 px core of amber lit toward ink over a 20 px amber halo, the stroke well past its 4 px rest: the kit pass, LEAD-ANSWERS 161). Three short labels land under the hill's arch, one under another, centred on its top (Outfit 30; centred x 1120, baselines 380, 424, 468): "gentle" on "gentle," (100.12), "about speaking volume" on "about" (101.27), "only as high as is easy" on "only" (103.32); the hill's start, its whole length and its top light once with them | The instruction, for later: no line asks anyone to sing here (FACTS 106) | cut on `act2` - 0.15 (105.865) | The chart with its hill; the three labels; "never the whole range"; the care card |
| 6a  | 105.865-107.615 (`act2`) | full-frame type over the dimmed chart · F0, static | From the cut, linearly over 0.1 s, the chart dims (its hill to 0 where it crosses the title, 10 % elsewhere) and every label hides; card "02 Lip trills and “ng”" in from 106.015 (the cut + 0.15: nothing reads through the title; LEAD-ANSWERS 158), out up fast 107.235 to 107.615 | Chapter breath | continuous | The chart (dim) |
| 6b  | 107.715-110.685 (`o5`) | WS · F0, static · both hosts shrink in place to 240 at (100, 840) and (1820, 840) (107.72 to 108.42): the drawings get the room | Tavi asks. The chart comes back with its two words; the stanza, "never the whole range" and the care card leave from hidden. The hill stands as a thin plain amber line: the "oo" siren just heard. On "lip" (108.11) **the key lands in the shelf**, three strokes in a row, each a sample 120 px long with its name after it at 48 px (baseline 757): a plain line, "oo"; a row of short wide dashes, "lip trill"; two thin lines a hair apart, "ng". The second and third stand at ink-2. On "sound?" (110.13) a soft light runs along the plain line (0.8 s; LEAD-ANSWERS 158). No entry carries a tick: nothing in the key is a result (LEAD-ANSWERS 65) | The chapter's question; three sounds get three strokes and three names before any is drawn on the chart (LEAD-ANSWERS 36) | continuous | The key |
| 6c  | 110.885-114.765 (`b12`) | as above · the workbench small at the lower right (a panel x 1240 to 1700, y 542 to 718: 12 px clear of the band's lower edge at F-listen; LEAD-ANSWERS 151), under the hill's falling side | Merc talks. On "lip" (110.98) the key's second entry lights. On "loose," (112.94) the workbench panel lands with a drawing of loose lips, seen from the front (drawn on, 112.94 to 113.74), and "brrr" beside them (Outfit 36); on "buzzing" (113.72) the lips flutter (to 114.92) | What a lip trill is, drawn where it happens (FACTS 107) | continuous | The lips |
| 6d  | 115.015-118.735 (`b12a`, `q-trill`) | as above | On "Will" (115.03) the pill "The line changes" lands under the hill's rising side (from x 660, centred y 580); on "change?" (115.73) "The same line" under it (centred y 652); each scales 1.08 once as it lands. `q-trill`: a ring timer right of the second pill over the 2.0 s; the pad swells; a soft light runs along the plain line once (116.90 to 117.80) | The film's predict, in words (LEAD-ANSWERS 17) | continuous | Pills |
| 6e  | 119.035-125.035 (`siren-trill`) | **slow zoom in, 10 % about the chart's left middle (`L.steady(6)`), F0 to F-listen**, held to 142.26 · Merc trills and rides the glide (a breath in, 118.735 to 119.035; arcs on); Tavi idles | **The same hill, drawn again, in dashes.** The head sweeps the path once more at the siren's own pace, and behind it the lip trill's line is laid along the same path: short dashes, 22 to the second, 10 px wide over the 4 px plain line, with gaps that show it. The buzz is in the stroke: no dash is higher or lower than the path. In the panel the lips flutter for as long as it sounds; the line settles over the 0.6 s after | The answer, seen before it is said: the path does not move | continuous | Two strokes on one path |
| 6f  | 125.335-126.43 (`b12b`) | F-listen, static | On "same" (125.56) the second pill gets its check and the first dims; the pills, "brrr" and the lips leave up fast after the line (126.45 to 126.75; LEAD-ANSWERS 130) | The reveal | continuous | The key; the lips leaving the panel |
| 6g  | 126.68-135.655 (`b13`) | MS on the workbench · F-listen, static · **the chart dims and the workbench grows** (object, 126.70 to 127.50, power2.inOut) to x 700 to 1700, y 220 to 700, the anatomy drawing on in it as it grows, scaling with it to twice its size (LEAD-ANSWERS 151) | Merc talks. On "Ng" (126.70) the key's third entry lights, **the chart dims as it does under a chapter card** (its lines and fills to 25 %, its two words hidden; its strokes to 0, so none shows beside the panel: LEAD-ANSWERS 158) and the panel grows over it (the lips leaving with "brrr", by 126.75); a side view of a head draws on as it grows, **scaling with the panel**, its outline first (126.70 to 127.50, recognisable as it lands) and its inner lines after (127.50 to 128.90, into "as in “sing”": LEAD-ANSWERS 158), large once grown (x 792 to 1192, y 310 to 610: the small one at twice its size about (1732, 764), the point `b14`'s pair is centred on; LEAD-ANSWERS 131, 151): the panel never stands empty. On "sing" (128.96) "as in “sing”" lands in the panel (Outfit 44; x 1204, baseline 350: 12 px right of the side view). The tongue draws (129.40 to 130.10); on "back" (130.19) its back rises to meet the soft palate (0.5 s); on "tongue" (130.76) a light runs along it (0.5 s), and on "touches" (131.24) an amber light where its back meets the soft palate breathes until "soft" (LEAD-ANSWERS 158); on "soft" (131.88) the label lands, "soft palate:" in ink (Outfit 44, baseline 470) over "the back of the roof / of your mouth" at ink-2 (Outfit 36, two lines). On "leaves" (134.01) a chrome arrow draws out through the nose (to 134.61) and **rests at its size for 0.7 s**; on "through" (134.54) a light travels it from the throat to the nose (to 135.64; while each of its lights runs the arrow is at full and 2.2 times its width: the kit pass, LEAD-ANSWERS 161). The gloss stands to 135.30, 3.4 s (LEAD-ANSWERS 84). Only then does the panel ease back to its small size with the side view in it, coming to the small panel's centre (x 1370 to 1570; LEAD-ANSWERS 151), its words leaving (135.30 to 135.96), while the chart comes up with its words (135.50 to 135.80): the head starts left of the panel, so nothing of the sound is covered (LEAD-ANSWERS 60) | What "ng" is, with its one gloss on screen, at a size a viewer can read (FACTS 12, 107) | continuous | The side view, small |
| 6h  | 135.955-141.955 (`siren-ng`) | F-listen, static · Merc hums and rides the glide (a breath in, 135.655 to 135.955; arcs on) | **The same hill a third time**: behind the head the "ng" line is laid as two thin lines, one 11 px above the path and one 11 px below, just outside the dashes. Now three strokes stand on one path and none hides another: the plain line in the middle, the dashes over it, the pair outside. In the panel the arrow through the nose lights for as long as it sounds; the line settles over the 0.6 s after | One path, three sounds, all visible at once (LEAD-ANSWERS 36) | continuous | Three strokes on one path |
| 6i  | 142.255-148.775 (`o6`, `b13a`, `o6a`) | **pull out (142.26 to 143.46, power2.inOut) from F-listen to F0** · WS | Tavi re-explains. Nothing lands during the pull. On "shape," (143.61) a light runs the whole path, all three strokes at once (to 144.41). On "sound" (144.74) the key's three entries light in turn (0.15 s apart) and a light runs all three strokes (0.85 s; LEAD-ANSWERS 158). On "choice?" (145.61) "one line · three sounds" lands over the key (Outfit 36; x 240, baseline 692). On "Yes." (146.50) the three samples in the key light once and the light runs all three strokes again (0.85 s); on "Then" (147.37) a soft light runs along the plain line (0.6 s). On "those" (147.97) the key's second and third entries scale 1.08 once | The step's Notice, in her words; then her own question | continuous | The key; the summary |
| 6j  | 148.975-158.615 (`b14`) | MS on the workbench · F0, static · **the chart dims and the workbench grows again** (object, 149.00 to 149.80), now with both drawings side by side: the side view in its place (x 792 to 1192) and the lips back at its right (x 1248 to 1608), y 310 to 610: the pair centred in the panel (LEAD-ANSWERS 131) | Merc talks. On "Both" (149.00) the panel grows as before, the lips coming back beside the side view. On "lip" (149.53) the lips flutter through "trill" (to 150.52; LEAD-ANSWERS 151, item 3); on "ng" (150.91) the arrow through the nose draws again (to 151.91); on "sound" (151.96) a light travels it (0.5 s), and again over "sound's way out," (153.41 to 154.41; LEAD-ANSWERS 158). On "partly" (152.52) each drawing shows its narrowing: two small chrome arrows close on the opening between the lips, and two on the back of the mouth (to 153.12); on "close" (152.93) "partly closed" lands **under** the two (Outfit 44; centred x 1200, baseline 660; LEAD-ANSWERS 131). As the phrase ends the four arrows close a little more and ease back (154.40 to 155.10). On "teachers" (155.72) the lips' drawing lights once, a light running along its outline, on "therapists" (156.48) the side view, a light along its face (each lit stroke to ink and half again as wide); on "used" (157.98) the key's second and third entries light once and both lights run again (0.55 s; LEAD-ANSWERS 158). Nothing shows what the narrowing does: the drawings stop where the line does | Why those two: the answer names both, and claims nothing more (FACTS 13, 14; BRIEF, Must never appear) | continuous | Two drawings, "partly closed" |
| 6k  | 158.815-167.195 (`o7`, `b15`) | as above · the panel stays grown | The two drawings and "partly closed" leave (158.74 to 158.94, overlapping the question's entry by 0.1 s, so the panel never stands empty: LEAD-ANSWERS 158). On "Do" (158.84) the open question lands in the panel as a card: a chrome "?" in a ring (r 90) and "do they help singers?" (Outfit 64). On "open." (161.09) the "?" scales 1.08 once. On "Studies" (162.12) one line fills the card under the question, "studies that test singers: still few" (Outfit 36); on "singers" (163.37) its ink lifts whole and a soft light passes along it (0.75 s; LEAD-ANSWERS 158). On "no" (165.34) the "?" scales once more: it stays a question mark, neither a tick nor a cross. On "comparison" (165.59) a soft light passes along the studies' line (LEAD-ANSWERS 147) | An open question, honestly left open (FACTS 16, 17) | cut on `act3` - 0.15 (167.195) | The chart (dim) with its three strokes; the key and its summary; the card |
| 7a  | 167.195-168.945 (`act3`) | full-frame type over the dimmed chart · F0, static | From the cut, linearly over 0.1 s, **the grown panel hides whole** (its left edge would cross the title: LEAD-ANSWERS 92) and the key's labels hide; the key dims with the chart; card "03 How many notes?" in from 167.345 (the cut + 0.15: nothing reads through the title; LEAD-ANSWERS 158), out up fast 168.565 to 168.945 | Chapter breath | continuous | The chart (dim) |
| 7b  | 169.045-171.41 (`o8`) | WS · F0, static · **the field closes and the column grows** (object) · hosts at 240 | Tavi asks. The strokes are gone (to 0 under the grown workbench since 149.00: LEAD-ANSWERS 158); the field's lines draw back into the column, right to left (169.05 to 170.05), while the column widens to its first shape and grows to P3, 1.15 times its size (169.25 to 170.45, power2.inOut; x 520 to 934, y 120 to 727), its two words keeping their 48 px and its left edge; the key, the summary and the card leave from hidden. On "voice" (170.49) a light climbs the column's two sides at an even pace, at the top by 171.63 (LEAD-ANSWERS 158); on "reach?" (170.91) the column's top line and its outline light once | "The column alone, larger": the step's question is about the column itself | continuous | The column at P3 |
| 7c  | 171.61-179.86 (`b16`) | MS on the column · F0, static · the column centre left with its two words left of it, its bracket and labels right of it (x 962 to 1509) | Merc talks. On "range" (171.85) "range: lowest note to highest" lands right of the column (Outfit 40; x 990, baseline 380), all but its first word at ink-2. From 172.20, as he says "runs", a light runs down the column's two sides, at its foot as "lowest" lands (LEAD-ANSWERS 158). On "lowest" (173.23) the column's foot line lights, a chrome bead lands at its right end and "lowest note" lights; on "highest." (174.20) its top line and a second bead, "to highest" lights, and a chrome bracket draws up between the two (174.20 to 175.40; x 962). On "Two" (175.47) "2 octaves: a guide, not a rule" lands under the first label (Outfit 36, baseline 440); on "octaves" (175.75) the bracket's two halves light in turn, and on "guide," (176.63) its upper half once more (LEAD-ANSWERS 147); a light climbs the bracket from 175.47 to the top by 176.63, and runs back down it to the foot by 178.29, as "rule:" ends (LEAD-ANSWERS 158). As he says "voices differ" the bracket's two ends each stir once, 6 px (178.52 to 179.40) | The word "range", on the column's two ends; two octaves is a guide | continuous | The bracket and its two labels |
| 7d  | 180.11-192.025 (`b17`) | as above · **the camera is still**: the drift is the motion (LEAD-ANSWERS 68) | The two labels leave up fast (180.13 to 180.43), and at 180.45, as he says "range", the chip "range" lands at the bracket's middle (a capsule from x 990, centred y 424). On "move." (181.19) **the bracket's two ends begin to drift**, the top between two semitones down and two up, the foot the same 0.5 s behind it, each visit 0.95 s of travel and a rest of 0.25 s, leaving a faint chrome tick where it stood: **the range moves** (in five visits both ends go the same way: two lines down and home, then up; then it shrinks and grows; LEAD-ANSWERS 151), home by 190.54, its ticks settling to 191.90, and the chip "illustration" lands under them (from x 990, centred y 594). On "recordings" (182.76) the study's label lands, four words and none of its numbers: "one study · repeated recordings" (Outfit 32; x 990, baseline 330). On "lowest" (185.96) the foot's ticks light once, on "highest" (187.38) the top's. On "varied" (189.46) "varied by several semitones" lands (Outfit 36, baseline 520). As "semitones." ends a light runs down the bracket once (191.44 to 191.99, gone before the cut; LEAD-ANSWERS 158) | A range can move: one study's gist, drawn as a drift and tagged as a drawing (FACTS 26, 108) | cut on `act4` - 0.15 (192.025), F0 both sides | The column at P3 under its bracket and its faint ticks |

### Chapters 4 and 5 [C]

Chapter 4's chart stands at P4: the column x 420 to 700, its lines from y 758 up to y 230, its
two words left of it; the gauge over the space to its right (a bar x 720 to 1420, y 120 to 144);
the trace under the gauge, on the gauge's own axis. Chapter 5's six bands stand on a wider pitch
axis, 12 px a semitone, their feet from y 658 up, 216 px wide and 252 px apart (x 222 to 1698).
Hosts at 240 at the edges throughout. All places in HANDOFFS § World.

| #   | Time (cues) | Shot line | On screen | For | Out | Carried |
| --- | ----------- | --------- | --------- | --- | --- | ------- |
| 8a  | 192.025-193.775 (`act4`) | full-frame type over the dimmed column · F0, static, from a plain cut: the column, its bracket and its ticks stand on the pixels 7d left them | From the cut S7's labels and the column's two words hide, and what crosses the title's ink goes out (the band's fill and the rows' fills included), linearly over 0.12 s (192.025 to 192.145; LEAD-ANSWERS 157, item 2); the drawing dims from 192.175; card "04 Why the middle?" in from 192.175 (the cut + 0.15), out up fast 193.395 to 193.775, nothing crossing its ink while it stands (S4's knockout) | Chapter breath | continuous | The column (dim) |
| 8b  | 193.875-199.01 (`o10`) | WS · F0, static · **the column moves to P4** (object, 193.90 to 195.10, power2.inOut): it narrows to 280 px and settles lower left of centre, its two words with it, and **its 25 lines run out to the right as it arrives** (194.90 to 196.10, faint, to x 1420): the field the gauge will stand over · hosts at 240 | Tavi asks. The bracket, its ticks, the two chips and the study's labels leave from hidden; the column's two words come back with the drawing (193.785). On "middle" (194.68) "middle" scales 1.2 once; she is asking about it, so the band does not light on it (LEAD-ANSWERS 73); on "more?" (195.40) the middle band lights once (its fill at ink 20 %, 0.2 s up and 0.8 s down, linear, as each word light in this scene; 157, item 4). Her belief comes word by word as she says it, from 196.48 to "range?", its dashes drawing under the words: "a good singer has the widest range?" (Outfit 36, ink-2; x 760, baseline 531), inside the field and on its plate, so the field's lines stop behind it and its underline is 12 px clear of the line n 9 (157, item 8). On "widest" (197.80) the column's top and foot lines light once; on "range?" (198.40) the whole column lights once | The step's question, then the mix-up's belief as her own (FACTS 109) | continuous | The column at P4 with its field; her belief |
| 8c  | 199.21-214.185 (`b19`) | as above · the gauge over the chart, clear of the column's height (its bar 86 px over the column's top) | Merc talks. Her belief leaves up fast (199.21 to 199.51). On "small" (199.68) the study's label lands in its place, inside the field on its plate, at 48 px and word by word, "one small" then "study" (200.12), with none of its numbers: "one small study · quietest notes" (Outfit 48; x 740 to 1403; 157, items 4 and 8). The gauge's empty bar draws over the field, left to right (200.60 to 201.40), and **its small print lands under it as the bar finishes** (201.40): "illustration: the shape, not measurements" (Inter 30, ink-2), for as long as the gauge is on screen (LEAD-ANSWERS 83). On "untrained" (201.88), on "voices" (202.70) and on "sang" (203.43) a light runs along the field's lines to their end (0.8 s each); on "sang" the empty bar lights once too. On "quietest" (204.03) "· quietest" lands and **the gauge gets its three words** in turn (204.03 to 204.63) on one row above the bar: "less" at its left end, "push" over its middle (ink-2), "more" at its right end; on "note" (204.80) "notes". On "pitches" (205.38) a row of light runs up the column (to 206.58). In the breath before "Where" the bar's fill runs its length and back, once (207.10 to 207.90): the gauge is seen to move before it measures anything. On "Where" (207.83) a row of light runs up the column again, reaching its top on "least" (209.47), when the bar's left end lights once; on "push" (209.88) the word "push" lights and a light runs along the field's lines. The study's label leaves (210.90 to 211.20). On "at" (211.40) the pill "At the very bottom" lands low right (from x 1080, centred y 560), scaling 1.08 on "very" (211.68) and on "bottom," (212.12); on "or" (212.96) "Higher up" lands under it (centred y 634), scaling 1.08 on "higher" (213.35) | The study's gist; the gauge named before it moves; a predict that does not hold its answer (LEAD-ANSWERS 32) | continuous | Gauge, pills |
| 8d  | 214.485-216.485 (`predict2`) | as above · both hosts idle, turned toward the pills | A ring timer right of the second pill over the 2.0 s; the pad swells. Nothing is on the column or under the gauge | The viewer predicts | continuous | As above |
| 8e  | 216.685-217.805 (`o10a`) | as above | The ring timer fades. Tavi commits: on "At" (216.71) her dashed tag lands right of the first pill: "at the bottom?" (Outfit 32), its dashes drawing under it to 217.51 | Her tempting guess | continuous | Her tag |
| 8f  | 218.105-225.105 (`climb`) **signature 3** | MS on the column and the trace · **slow zoom in, 8 % about a point by the trace's nearest dot (`L.steady(7)`), F0 to F-climb**, the room's layers parting · **neither host sings**: both watch, turned to the chart, with no sound arcs | The note lands on the column's lowest line (218.00) and **climbs to its highest, a line every 0.25 s** as its note sounds, waiting half a second longer a third of the way up (220.105 to 220.855) and holding the top (224.605 to 225.105). At each line the gauge's fill moves to that note's push: it shrinks from a third of the bar to its least, waits, then grows to the whole bar. And at each line the note leaves a chrome dot under the gauge, level with itself and as far from the column as the fill is long, each dot joined to the last by a 3 px line. **A hairline rises from the newest dot to the field's top line and stops there** (y 230), and a 6 px tick under the bar marks the fill's end: neither crosses the gauge's print (LEAD-ANSWERS 58). So the trace has two axes that are already on screen: its height is the note, and its distance to the right of the column is the push. It leans in toward the column a third of the way up and swings out to the gauge's far end at the top | The study, made visible: least near a comfortable pitch, greater towards the top (FACTS 85, 109) | continuous | The trace, whole |
| 8g  | 225.405-231.93 (`b20`) | F-climb, held; then **pull out (226.54 to 227.74, power2.inOut) from F-climb to F0** · WS | On "Higher" (225.43) the second pill gets its check and the first dims, its words to ink-2 with its outline (157, item 6). On "up:" (225.88) a light runs up the trace, foot to top (to 226.58). On "near" (226.54) the pull starts; **nothing lands and nothing pulses inside it** (LEAD-ANSWERS 62). The pills, the check and her tag leave up fast, in turn (227.95 to 228.40). On "push" (228.66) the kind line lands right of the trace, inside the field, in two lines on their plates (Outfit 32; x 940, 22 px over and under the first pill's baseline): "a fair guess:", then on "seemed" (228.99) "higher notes do need more push" (157, item 8). On "least" (229.36) the trace's nearest dot scales 1.2 once and the column's middle band lights; no word lands on it yet, so 20 words stand. On "greater" (230.36) the column's upper end lights, rising to "top." (231.41), when the trace's top dot and the full bar light once. No number and no note name marks any dot, and the trace's shape is given no name | The reveal, opening on the pill's own words; the kind line answers her with a fact (FACTS 31) | continuous | The trace |
| 8h  | 232.18-240.805 (`b21`, and the gap after it) | WS · F0, static | The kind line leaves up fast (232.20 to 232.50). On "your" (232.84) the middle band lights. On "comfortable" (233.06) the chip lands **left of the gauge's "less" end, over the column's top** (a panel x 150 to 690, y 62 to 178): "comfortable middle" in ink and "= tessitura" at ink-2 on its first line, "where singing feels easiest" on its second. It is off the chart's height axis, level with neither the band nor an end (LEAD-ANSWERS 26, 70). On "middle" (233.59) "middle" scales 1.2 once; on "more:" (234.47) and on "note" (235.47) the middle band lights. A short chrome tie draws from the chip to the bar's left end (234.80 to 235.30). On "need" (236.17) a light runs along the field's lines. On "least" (236.59) the nearest dot gets its word, "least" (Outfit 36, right of it), and the gauge's fill goes back to its least (to 237.19). In the breath before "Singers" **the gold slice comes back on the column** (237.50 to 238.44: its frame draws on at the lines the tune was sung on, its seven beads and thread come up inside it), and on "call" (238.69) its nine steps light gold, one by one (to 239.41): the count is seen again, and its number waits for the card, so 20 words stand at most (LEAD-ANSWERS 73). On "tessitoora." (239.42) "= tessitura" lights (0.15 s) and the middle band lights. As the line ends the gold frame and the middle band light once (240.28) | The hook, answered in a sentence; the term named apart from the band; the slice back before her conclusion (LEAD-ANSWERS 28) | continuous | The chip; the slice; the trace and "least" |
| 8i  | 240.805-244.205 (`o11`) | as above | Tavi asks, turned to Merc. On "Then" (240.82) the middle band lights. From "widest" (241.38) a light spreads from the middle band to both ends of the column, reaching them on "range" (242.00), and the column's top and foot lines light once; on "doesn't" (242.75) "the ends" scales 1.2 once; on "best" (243.43) "middle" scales 1.2 once and the middle band and the gold frame light once | The better idea as her question, resting on the slice and the study | continuous | As above |
| 8j  | 244.405-258.27 (`b22`) | full-frame card · F0, static · **the chart shrinks once into the card's middle** (object, 245.48 to 246.28, power2.inOut) | Merc says "Right." **The changes come one after another, never together** (LEAD-ANSWERS 73): the gauge, its print, the chip and its tie leave (244.80 to 245.10); the faint lines leave (245.10 to 245.40); on "good" (245.48) **the mix-up card's panel comes up** (x 290 to 1420, y 100 to 790: it fits what it holds, 40 px past the trace's end; 157, item 8) while the column with its slice and the trace with "least" shrink to 0.64 and settle in the card's middle (to 246.28; the column x 760 to 934, y 268 to 604), the column's two words hidden, and the card's first row comes word by word with the voice (245.48 to 247.06): "a good singer has the widest range" (serif italic 60, no "?"). As the figure settles the trace keeps its axis: a 2 px chrome push axis under it (x 946 to 1380, y 628, an arrowhead at its right end) and "push" (Outfit 30, ink-2, right-aligned at x 1380) come up (246.28 to 246.58). The belief's dashes draw under it from "range" (247.06) to "The" (249.62). The eyebrow lands over it word by word: "COMMON" on "common" (247.92), lit once, "MIX-UP" on "mix-up." (248.38), as the small column lights once. On "better" (249.76) the second row lands under the figure: the eyebrow "BETTER" over "a slice, sung with ease, in your comfortable middle" (serif italic 56) at ink-2. On "idea:" (250.21) the small middle band lights; the small slice's nine steps light, one by one (250.85 to 251.57). On "Twinkle" (252.34) **the tune's label lands left of the small column**, right-aligned 16 px from it, in two lines at 48 px: "“Twinkle”:" over "9 of 24 semitones"; on "asks" (252.87) a 2 px gold rule draws under "9 of 24" (to 253.77; LEAD-ANSWERS 69). The second row lights part by part, each in 0.15 s: "a slice," on "slice" (253.82), with the small middle band; the small column lights on "voice," (254.43), the small gold frame and the band as the word ends (254.95); "sung" on "sung" (255.38); "with ease," on "with" (255.78); the band on "ease," (256.06); "in your" on "in" (256.66); "comfortable middle" on "comfortable" (257.00), with the band, and the band once more on "middle." (257.53), out by 258.13. The small column's lights are shorter (0.15 s up, 0.45 s down, at 25 %). Two key phrases, one figure: the card keeps under half of its page's words | The belief named, word for word, only after she has left it; the better idea; both pieces of evidence small between them (LEAD-ANSWERS 30, 34) | cut on `act5` - 0.15 (258.27) | The mix-up card, complete |
| 9a  | 258.27-260.02 (`act5`) | full-frame type over the dimmed card · F0, static | From the cut the card's words, its panel and the tune's label hide, and what crosses the title's ink goes out (the trace's arc, the band's fill and the rows' fills included), linearly over 0.12 s (258.27 to 258.39; 157, item 2); card "05 Voice types" in from 258.42 (the cut + 0.15), out up fast 259.64 to 260.02, the figure dimming under it from 258.42. Under it the dim trace, its axis and the dim slice fade (259.30 to 259.60); the dim column stays where it is, and comes up bare under the leaving card at the bands' own resting look, a 2 px chrome outline over the 8 % fill (259.85 to 260.03, out of the title's ink while the card is over 40 %; LEAD-ANSWERS 166, item 1) | Chapter breath | continuous | The card's figure (dim) |
| 9b  | 260.12-262.42 (`o12`) | WS · F0, static · **six outlines step out of the card's column** (object, 259.85 to 261.70) | Tavi asks. The card's panel and rows leave from hidden; its small column comes up **where it stands, at the card's place**, as a bare outline two octaves tall at the bands' resting look, a 2 px chrome outline over the 8 % fill (259.85 to 260.03; x 760 to 934, y 268 to 604), under the leaving card, so the frame never empties (157, item 1; 166, item 1): nothing moves under the chapter card (LEAD-ANSWERS 88). **Six outlines step out of it, the farthest first**: Soprano, Bass, Mezzo-soprano, Baritone, Alto, then Tenor (260.20 to 261.50, 0.4 s each, 0.18 s apart, each fading in over its first 0.12 s and opening its soft ends in the first tenth of its way), so a moving outline only crosses places still empty and no side sweeps across a band that has landed (166, item 3); each goes to its own place on a wider pitch axis, each standing higher than the last, and the column gives way to Tenor's outline, the last to leave it (261.10 to 261.22): a two-octave span has become six. On "alto?" (261.71), the outlines landed, her two dashed tags land together over the third and the fourth, their dashes drawing to 262.51: "tenor?" and "alto?" (Outfit 36) | The step's question; the column becomes six voice types' spans (LEAD-ANSWERS 71) | continuous | Six outlines; her two tags |
| 9c  | 262.62-270.89 (`b24`) | WS · F0, static · six bands across the frame (x 222 to 1698), each 216 px wide and two octaves tall, their names over them | Merc talks. The chip lands in the shelf word by word as he says it, "voice type:" on "Voice" (262.64), then "a name", "for", "a kind" and "of voice" on "names" (263.50), "for", "kinds" and "of" (to 264.67): "voice type: a name for a kind of voice" (Outfit 32; x 250, baseline 742). On "Voice" the six bands' fills light in turn, low to high (to 263.99), and on "voice:" (264.62) together. A light runs across the six, low to high (265.20 to 265.80). Then **each band lights its fill as he names it, and its name lands over its top at 48 px** (its fill from 8 % to 20 % for 0.75 s, its sides staying chrome; its two ends soft, never a closed box; 157, items 3 and 6), and none carries a note name: "Bass" on "bass," (265.77), "Baritone" on "baritone," (266.52), "Tenor" on "tenor," (267.56), "Alto" on "alto," (268.14), "Mezzo-" on "metso-soprano," (268.85), its second line "soprano" with the word's second half (269.35), when its fill lights again, and "Soprano" on "soprano." (270.05). "Tenor" and "Alto" take the places of her two dashed tags | Voice types are names; the app's six, with no note names (FACTS 41, 110; LEAD-ANSWERS 34) | continuous | Six named bands |
| 9d  | 271.19-274.19 (`band-notes`) | as above · **no host sings**: both listen, turned to the bands, with no sound arcs | Six chrome beads land at the bands' middles (270.85 to 271.15). The six are heard, low to high, half a second each: each bead lights as its band's middle note sounds in the page's soft tone (271.19, 271.69, 272.19, 272.69, 273.19, 273.69), each with one echo ring, each bead higher than the last | Chapter 5 is heard (LEAD-ANSWERS 33) | continuous | Six bands |
| 9e  | 274.49-278.18 (`b25`) | WS · F0, static · **the two singers' bars together, as one bar 520 px wide** in the frame's middle (x 700 to 1220, y 150 to 636; LEAD-ANSWERS 91) | **The six bands leave** (274.35 to 274.85, linear), their names, beads and the chip first (274.35 to 274.65), as **one range bar draws up from 274.45**, with "Two singers" (to 275.05): the two overlap, so the frame never empties (157, item 1), and no band stands behind the two singers (LEAD-ANSWERS 58, 71). On "singers" (274.81) its two name tags land over its two halves: "Singer A" and "Singer B" (Outfit 36). **A chrome range bracket draws up the bar's left side** from "have" to "range." (275.25 to 275.93; 3 px, 14 px left of the bar, 8 px ticks toward it), and "same range" lands left of it word by word (Outfit 40, ink-2; right-aligned at x 666, baseline 407): "same" on "same" (275.63), "range" on "range." (275.93), when the bracket, the words, the bar's top and foot edges and its rows light once (157, item 5). On "Same" (276.90) the pill "Yes, the same type" lands right of the bar (from x 1280, centred y 330); on "type?" (277.75) "Not always" (centred y 404); each scales 1.08 once as it lands | The page's predict, word for word | continuous | One bar, two tags, two pills |
| 9f  | 278.48-280.48 (`predict3`) | as above · both hosts idle | A ring timer right of the second pill over the 2.0 s; the pad swells. Tavi does not guess here, so no kind line follows | The viewer predicts | continuous | As above |
| 9g  | 280.68-287.925 (`b26`) | as above | On "Not" (280.70) the second pill gets its check and the first dims, its words to ink-2 with its outline (157, item 6); on "always." (281.07) "Not always" scales 1.08 once; both leave up fast (281.90 to 282.20). From "Teachers" (282.39) a row of light runs up the bar's rows, reaching its top on "most" (285.05). "where it is most comfortable" lands right of the bar word by word (Outfit 40; x 1260, baseline 340): "where" on "where" (284.02), "it" on "a" (284.25), "is" on "is" (284.89), "most" on "most" (285.05), "comfortable" on "comfortable," (285.42), when the bar's outline and rows light once. "how it sounds" lands under it word by word (baseline 400): "how" on "how" (286.67), "it" on "it" (287.00), "sounds" on "sounds." (287.19), when the bar's rows light once | The reveal: what else a teacher listens for (FACTS 37) | continuous | Two labels |
| 9h  | 288.175-295.82 (`b27`) | MS on the two bars · F0, **static**: the split is the motion (LEAD-ANSWERS 68) | The two labels, the range bracket and "same range" leave up fast from the last line's end (287.93 to 288.23), before anything moves. **The bar parts down its middle into two with the same ends** (288.30 to 289.10): the halves slide apart to x 440 to 700 and x 1220 to 1480, each under its own tag. On "comfortable" (288.94) Singer A's rows light once. On "up" (289.49) an outlined bracket draws up Singer A's bar, higher up (to 290.09; a 3 px chrome outline, never a lit fill); "could be a soprano" lands under her bar word by word from "could" (290.37) to "soprano." (290.82), when her span lights once (Outfit 40). In the breath before "The other" Singer B's bar lights to A's lit level, its outline to ink and its rows to 50 % (291.55 to 292.85; 157, item 6). On "lower" (292.94) Singer B's bracket draws, lower down (to 293.84); "could be a mezzo-soprano" lands under hers word by word from "could" (294.01) to "metso-soprano." (294.49), when her span lights once | One range, two comfortable spans, two "could be"s, as the voice says it (FACTS 38) | continuous | Two bars, two brackets, two labels |
| 9i  | 295.82-299.505 (`o13`) | as above | In the breath before she speaks her summary lands whole in the shelf at ink-2, centred: "1 range · 2 comfortable middles · 2 labels" (295.85; Outfit 40, baseline 780). Tavi re-explains, and it lights part by part: "1 range" on "One" (296.04), as the two bars' top and foot edges and their rows light together; "2 comfortable middles" on "two" (297.30), with the two brackets and their spans; "2 labels" on "two" (298.64), as the two labels scale 1.08, and again on "labels?" (298.84) with the bars' rows. The summary stands in the shelf, under two bars that have no zones: it is level with nothing lit | The step's Notice, in her words | continuous | The summary |
| 9j  | 299.705-308.03 (`b28`) | WS · F0, static · **the swap** (object, 300.00 to 300.60): the two bars cross-fade out in place as the six bands cross-fade in to their place, never a slide (157, item 1) | Merc says "Yes." On "Yes." (299.73) the tags, the two labels and the summary leave up fast first (to 300.03); then the two bars with their brackets cross-fade out in place as the six bands come in (300.00 to 300.60, linear), and their names come back on "type" (300.85). "a label, not a box" lands in the shelf word by word, from "a" (301.32) to "box:" (302.19) (serif italic 56; x 250, baseline 742). Each band's soft ends stretch 24 px and ease back, in turn (302.55 to 303.55; 157, item 3): not a box. "the spans overlap" lands word by word from "the" (303.19) to "overlap." (303.92) (Outfit 36; x 660). On "overlap." (303.92) **one 2 px chrome line draws across the six at D4's height** (y 394 on the bands' scale, x 222 to 1698, linear, to 304.51): D4 lies inside all six, which share C4 to E4 (FACTS 41), and it carries no note name (LEAD-ANSWERS 34). Each band's fill lights as the line reaches it, 0.1 s apart, low to high (303.92 to 304.42; 166, item 2). No band is shaded inside. On "range" (305.30) the small print lands beside it, "broad bands;" and then "books draw them differently" on "can't" (306.35) (Inter 30, ink-2; x 1020), as the six fills light once. The three stand on one baseline. On "name" (306.69) the six names dim to ink-2 and come back; on "yours." (307.05) the six bands' fills light once and the D4 line leaves, linearly (to 307.45), so the cut carries no line | A label, not a box; a range alone names nobody (FACTS 39, 41) | cut on `sing` - 0.15 (308.03) | Six bands with their names; three texts in the shelf |

### Sing it and your turn [D]

The guide is a world drawing at the right (x 900 to 1700 at F0: 25 plain lines 18 px apart, y 168
to 600, the siren's 6.0 s across them at 133.3 px a second), so the pushes enlarge it. It has no
column, no lit band, no hatch and no note names: nothing on it is anyone's range. Every hill on
it is the "ng" pair (§ Codes). The left block is frame-fixed: the care card (a panel x 236 to
570, y 250 to 676) and two lines under it, nothing below y 828. After the turn the guide is
hidden and the feel block stands centred. Both hosts at 300 in the corners. HANDOFFS § The guide
and the turn.

| #   | Time (cues) | Shot line | On screen | For | Out | Carried |
| --- | ----------- | --------- | --------- | --- | --- | ------- |
| 10a | 308.03-309.78 (`sing`) | full-frame type over the dimmed bands · F0, static · both hosts grow in place to 300 in the corners (308.20 to 308.90) | The six bands (no overlap shading: LEAD-ANSWERS 166) dim from the cut; their names, the shelf's words and whatever crosses the title's ink, fills included, go to 0 linearly (308.03 to 308.13), before the title shows: Tenor and Alto, which frame it, go whole, strokes included, so no bare hairline frames the title (LEAD-ANSWERS 170). Card "Sing it" (no numeral, 170 px) in from 308.18 (the cut + 0.15), out up fast 309.40 to 309.78. **Under the card the guide's 25 lines draw in lit**, left to right (309.00 to 309.78), a line that crosses the title's ink shown only as the title is not (S4's way), so they are whole as it clears; the other four bands leave with the card (309.40 to 309.78). No half-drawn box (LEAD-ANSWERS 164) | Chapter breath before the voice's turn | continuous | The bands (dim), then the guide's lines |
| 10b | 309.88-314.355 (`b29`) | WS · F0, static · the guide right (x 900 to 1700, y 168 to 600), its title over it | Merc talks. **The guide's 25 lines stand whole and lit as the card clears** (309.78). On "Next," (309.90) the title lands over them at ink-2, by parts, and each part lights to ink as it is said: "warm-up:" (in 309.90 to 310.15; ink on "warm-up:", 310.49 to 310.59), " one gentle siren" (in 310.49 to 310.74; ink on "one", 311.59 to 311.69); "warm-up: one gentle siren" (serif italic 56; x 900, baseline 130). The lines go to rest as it lands (310.49 to 311.09). The head comes up at the lines' left, low on the guide (311.09 to 311.39), and **the hill of chapter 1 draws out behind it along them as the "ng" pair, in amber** (311.39 to 312.59): up nine lines, level, and back down, alone; the head fades at the hill's end (312.59 to 312.89). **Between hills the head never travels: it fades at one hill's end (0.3 s, linear) and comes up at the next start** (LEAD-ANSWERS 89). At 312.80 the section's kicker lands top left, "NOTHING LISTENS" (Mono 30 at (120, 110)), and stands through the turn (LEAD-ANSWERS 86). On "ng" (313.25) **the "ng" tag lands in the guide's top left corner**: the key's sample of the pair and its name at 48 px, on a plate (the lines pass behind it). It stands there until the guide leaves (LEAD-ANSWERS 65) | The task, named a warm-up, before any care line; the hill leaves the chart for a shape with no notes on it, in the stroke of the sound it will be hummed on | continuous | The guide, its hill and its tag |
| 10c | 314.605-318.47 (`b30`) | as above · the care card left (a panel x 236 to 570, y 250 to 676) | On "Sore," (314.62) **the care card lands**: the app's leaf icon, and the comfort line in bold in three lines (Outfit 700 36), "Sore, hoarse or / unwell today?" in ink and "Just listen along." at ink-2 until he says it (it lights from 316.95); under it **a row of six empty rings, 18 px in radius and 48 px apart**, large enough to read as a list of six | Care first (FACTS 48) | continuous | Care card |
| 10d | 318.72-336.57 (`b31`) | as above · Merc talks to the viewer; **Tavi rests her look on the guide, and looks to the card each time a ring fills**, and back to the guide (LEAD-ANSWERS 92) | The six conditions are voiced and captioned, **not set as type** (LEAD-ANSWERS 23, 31). **A ring is always drawing** (LEAD-ANSWERS 56): on "if" (319.70) the first ring's outline starts round, clockwise, and takes the length of its condition; it fills as the next condition begins, scaling 1.2 once and sending one echo ring (to r 28), and the next ring starts round at once. The fills: on "or" before "singing" (320.93), on "if" (323.61), on "if" (327.77), on "if" (331.01), on "if" (332.86), and the sixth as the line ends (336.57). No ring has a word, and none is a tick | The page's one sentence, "if" on every clause, heard; six marks that fill as six conditions are read, so a muted viewer sees a list being gone through, never a still frame | continuous | Six filled rings |
| 10e | 336.82-340.89 (`b32`) | as above | On "Listening" (336.84) the listener's line lands under the care card, on its left edge, in two lines: "listening along? / watch the line" (Outfit 36; x 256, baselines 770 and 814). From 338.00 a soft light glides the amber hill once, slowly (to 340.30): the line to watch. The title leaves up fast after the line (340.55 to 340.85), before the push; the tag stays | A line of their own for anyone listening along (FACTS 52) | cut on `b34` (340.89), the same framing both sides | The guide and its tag; the kicker; the care card; the listener's line under it |
| 11a | 340.89-353.915 (`b34`) | MWS · **push in (340.91 to 342.31, power2.inOut) from F0 to F-turn, 1.2x**: the guide grows to x 840 to 1800, y 120 to 638, the room's layers parting; the care card, the lines under it and the hosts hold their places · it stays at F-turn to 391.85 | Merc talks. Nothing lands during the push. On "sound," (342.58) the "ng" tag scales 1.2 once. On "as" (343.51) "as in “sing”" lands beside the tag (Outfit 36 in the world, 43 on screen) and leaves as the sentence ends (to 345.00). The head comes up at the hill's start, chrome (344.50 to 345.10). On "on" (345.73) "easy low note" lands under the hill's start at ink-2, and each word lights to ink as he says it: "easy" (346.17), "low" (346.63), "note," (347.00). **The head shows the glide once, in silence** (347.62 to 352.20): up the rising side as he says "glide up", along the level top, and back down as he says "come back down"; on "only" (348.56) "only as far as is easy" lands over the level top, on "back" (350.95) "back down" over the falling side (Outfit 30 in the world, 36 on screen). On "speaking" (352.65) and "volume." (353.15) the head pulses at the hill's end; it fades 353.55 to 353.75. The labels leave up fast in turn as the glide's last step is said: "easy low note" from "speaking" (352.65 to 352.95), "only as far as is easy" 353.30 to 353.60. No light travels the hill in 11a: amber travels a path only where a host sings (LEAD-ANSWERS 164). No label is a note name, and none is level with a target: they sit off the path | The page's Your turn, as three places on a shape, with the head showing what "glide" means before anyone hums | continuous | Three labels on the hill |
| 11b | 354.115-360.55 (`o13a`, `b33`) | as above | The last label, "back down", leaves up fast (353.92 to 354.22). On "have" (354.49) the guide's 25 lines light once, to ink 36 % and back (354.49 to 355.19): the rows of the notes she asks about (LEAD-ANSWERS 170: without it the frame stands still 0.7 s inside her line). On "hit" (354.91) Tavi's question lands dashed over the hill's rising side, "hit your notes?" (Outfit 36 in the world; x 1100, baseline 290); on "notes?" (355.21) two hollow chrome rings land on the hill's two ends; they scale 1.2 once and the hill between them lights (355.55 to 356.30): the notes she means. On "Copy" (356.70) its answer lands under it, "copy the slide, not the notes" (baseline 352, 62 px under the question's: LEAD-ANSWERS 164). On "slides," (358.00) a light glides the whole hill (to 359.00); on "exact" (359.45) the two rings dim and leave | The learner's first question; the page's cue as its answer (FACTS 56) | continuous | Question and answer |
| 11c | 360.75-370.425 (`o13b`, `b35`) | as above | The question and its answer leave (360.56 to 360.86). On "my" (361.09) her second question lands in the same place at ink-2, "voice flips?"; its dashes draw under it from "voice" (361.39 to 361.87). On "flips" (361.87) it lights to ink (to 362.02), and right of it a small copy of the hill draws **in chrome**, with a break on the way up (to 362.67; world x 1330 to 1560, y 232 to 312): it is nobody's sung line (LEAD-ANSWERS 73). The line jumps a little at its break (363.00 to 363.45). On "change" (364.37) "a change of register · every voice has them" lands under the two (Outfit 30 in the world; baseline 352), its second part at ink-2 until "every" (369.11). The small hill is traced again, straight through its break (365.70 to 366.50). On "gears," (368.02) the break lights once. Nothing marks the break as a fault | The learner's second question; the register line as its answer (FACTS 57) | continuous | The flip, drawn and named |
| 11d | 370.675-374.19 (`b36`) | as above | The flip's question, its small hill and its line leave (370.43 to 370.73). On "Stop" (370.69) **the stop line joins the care card**, in bold, in three lines under the six rings: "Stop immediately / if anything feels / uncomfortable." (Outfit 700 36). The care card now holds its two lines and no more (LEAD-ANSWERS 23) | The stop line, before any singing (FACTS 51) | continuous | Care card, complete |
| 11e | 374.59-382.14 (`b37`, `model-merc`) | as above · Merc hums and rides the glide (a breath in, 375.84 to 376.14; arcs on); Tavi idles, turned to the guide | As he says "Listen" the head comes up amber at the start of the hill and the whole hill lights once (374.41 to 375.16): parked. `model-merc` (376.14): the head sweeps the hill at the siren's pace (160 px a second on screen), **travelling between the pair's two lines, and the pair lights behind it**, left to right, amber with its halo; as it starts "Merc: lower" lands under the hill's arch after a blue dot (Outfit 48; 58 px on screen). When it ends the head fades at the hill's end (382.14 to 382.44) and the pair rests plain and thin (to 382.74) | The model, once, in the lower voice (FACTS 54), in the stroke of "ng" | continuous | Merc's path, at rest |
| 11f | 382.44-390.925 (`o13c`, `model-tavi`) | as above · Tavi hums and rides the glide (a breath in, 384.625 to 384.925; arcs on); Merc idles, turned to the guide | Tavi asks to try. On "try" (382.94) a second pair draws twelve lines higher on the guide (to 383.74); on "octave" (383.79) "Tavi: an octave up" lands under its arch after an orange dot, and on "up?" (384.26) the head comes up at its start (to 384.56). `model-tavi` (384.925): the head sweeps the higher hill and **Tavi's pair lights behind it**; Merc's stays plain and dim; the head fades at her hill's end (390.925 to 391.225), and her pair settles (to 391.525). The two are never lit together, and neither carries a note name | "Tavi tries": the same slide an octave up, on a path of its own (LEAD-ANSWERS 16) | continuous | Two paths, both at rest |
| 11g | 391.225-394.93 (`b38`) | F-turn, then **push in (391.85 to 393.05, power2.inOut) from F-turn to F-sing, 1.5x**: the guide grows to x 600 to 1800, y 96 to 744 · both hosts turn to the viewer | The two labels leave (391.10 to 391.30), before the pairs pass them. On "Now" (391.25), **before the camera moves**, both paths and their dots fade into one chrome pair at neither's height, six lines over Merc's (391.25 to 391.85), and the head comes up chrome at its start (391.55 to 391.85) and parks: the viewer's hill, in the viewer's colour. Then the push; nothing lands inside it (LEAD-ANSWERS 62). The "ng" tag moves down 70 (world) with it, so at F-sing it stands on its own line under "Your siren", never beside it as one line (LEAD-ANSWERS 164). At 393.10, the push landed, one label lands under the arch: "notice where it feels easiest" (Outfit 36 in the world, 54 on screen), its baseline 30 px above the hill's low line, inside its arch, clear of the path at every frame (LEAD-ANSWERS 58). A light runs the hill once (393.55 to 394.30). On "Breathe" (394.11) the window's title lands top left, over the care card: "Your siren" (serif italic 64; x 256, baseline 200) | "Now you": the turn, announced once; what to notice, said before the glide (LEAD-ANSWERS 27) | continuous | The viewer's hill; the head, parked |
| 11h | 394.93-397.025 (`breathe`, `b38a`) | F-sing, static · both hosts idle; each breathes in through `breathe` (the idle's own breath, 3 to 5 px on screen: LEAD-ANSWERS 104) | `breathe`, 1.1 s, room tone only: the parked head swells once and settles (1 to 1.15 to 1, the pause's length), with the hosts' in-breath; "Your siren" stands at ink-2 and lights to ink as he says "And" (395.95 to 396.10). On "glide." (396.25) the head lights (chrome to ink) | The start cue: breathe in, and glide | continuous | The head, ready |
| 11i | 397.025-405.025 (`turn`) | **F-sing, static for all 8.0 s**: the camera does not leave the viewer's window (LEAD-ANSWERS 63) · **both hosts still**, turned to the guide, idle with no arcs and never `listen`: nobody hears the viewer | The viewer's 8.0 s, room tone only. **The head sweeps the chrome pair at the siren's own 6.0 s** (200 px a second on screen), between its two lines. For the last 2.0 s **it rests on the hill's last point and fades, slowly, shrinking from r 7.5 to 4** (403.025 to 405.025): the one thing that changes, and it asks for nothing more. Nothing counts, nothing runs on. No violet line, no reading, no microphone, no counter and no timer (LEAD-ANSWERS 27); no band lights when it ends | The viewer's siren; nothing listens (FACTS 58, 62, 111) | continuous | The viewer's hill |
| 11j | 405.025-412.47 (`b39`, `feel`) | **pull out (405.025 to 406.225, power2.inOut) from F-sing to F-turn, after the window**; then MWS · F-turn, static · the feel block centred | **The guide leaves as the camera pulls back**: its tag (405.30 to 405.60), "notice where it feels easiest" and the listener's line (to 405.64), the care card by lines (405.64 to 406.04), the hill and the 25 lines with the pull (to 406.225); the kicker stays. Nothing lands inside the pull. On "that" (406.01) "Your siren" leaves (to 406.31), and on "feel?" (406.31), the frame clear and never with two serif titles, the question lands, centred, at ink-2 over 0.4 s, and lights to ink as the word ends (406.73 to 406.88): "How did that feel?" (serif italic 64, baseline 300). The four answers land in one row under it as he says them, each a capsule at 56 px, 96 high, whose outline draws in the 0.2 s before its word: "Easy" on "Easy," (407.21), "Workable" on "workable," (407.84), "Effortful" on "effortful," (408.52), "Uncomfortable" on "uncomfortable?" (409.42) (x 296 to 1624, centred y 400; LEAD-ANSWERS 164). The block stands 100 px lower than v2 had it, in the middle of the frame (LEAD-ANSWERS 92). `feel`, 1.8 s, room tone only: a soft light passes over the four, left to right, once (410.10 to 412.47; 640 px wide, 800 px/s, the gaps skipped): each outline lights and its capsule fills to chrome 18 % by the share the light covers, and back | The feeling question, after the one siren (FACTS 60), with the frame to itself (LEAD-ANSWERS 57) | continuous | Four answers |
| 11k | 412.55-434.265 (`b42`, `b42a`, `rest`) | as above · the block centred: the question, the row, one line under the lit capsule, the doctor lines under that | They light in the order he takes them. On "Uncomfortable?" (412.57) its capsule fills. On "That's" (413.71) "enough singing for today" lands under that capsule at ink-2, lit part by part from "enough" (413.92) (Outfit 500 48; baseline 504, 15 px or more under the capsules). At 416.60, in the breath before his next line, **the doctor lines land at full size, centred under the row**: four lines of Inter 40 (baselines 600, 660, 720, 780), at ink-2. **A reading line runs under each line, linear in time from the line's first word to its last, and never stops when he does** (416.86 to 433.25; LEAD-ANSWERS 87): the first from "If" to "weeks,", the second from "see" (421.29), the third from "If" (427.31), the fourth from "get" (431.93); each line lights to ink behind it. Between two lines the finished line's reading line wipes away, left to right, until the next begins. **Where a phrase is underlined the reading line becomes the underline and stays**: under "see a doctor", and under the whole of "get help straight away." `rest`, 1.0 s, room tone only: all four lines stand in ink and the two underlines light once in turn (433.30, 433.75). They fade after it (434.27 to 434.57), with "enough singing for today" | First of three branches; the doctor lines voiced once, in type at full size through the line and 1 s after (LEAD-ANSWERS 15, 27), with a mark that moves through all 17 s | continuous | The four answers |
| 11l | 434.565-439.63 (`o13d`, `b41`) | as above | The "Uncomfortable" capsule goes back to its outline (434.57 to 434.87). Tavi asks her question, turned to Merc; **nothing on the capsule changes on her word**: a viewer who felt "effortful" does not see the answer doubted (LEAD-ANSWERS 93). On "Keep" (436.56) the "Effortful" capsule fills, as the branch is taken; its outline lights once after "gentle:" (437.60 to 438.35). On "rest" (437.91) "rest before you sing again" lands under it (48 px) and **holds to 441.00**. As his line ends the outlines of "Easy" and "Workable" light once, in turn (439.45 to 440.20) | Second branch, asked by Tavi (LEAD-ANSWERS 34) | continuous | As above |
| 11m | 440.03-444.365 (`b40`) | as above | On "Easy" (440.05) "Easy" fills, and on "workable?" (440.80) "Workable"; "Effortful" goes back to its outline as its line leaves (440.70 to 441.00). On "That's" (441.62) "one gentle siren, done" lands under the two (48 px), and stands 3.0 s (LEAD-ANSWERS 92). No tick, no glow, no "again": nothing rewards the glide (BRIEF, Must never appear) | Last branch, the line most viewers are on | continuous | As above |
| 11n | 444.615-451.36 (`b40a`, `notice`, `b40b`) | MWS · F-turn, static · the two lines left (from x 180), the guide right (x 840 to 1800): 84 % of the width | The feel block leaves whole (444.30 to 444.60) as **the guide's lines come back, lit** (444.30 to 444.60, at rest 445.00 to 445.60), and the viewer's chrome hill once it has gone (444.60 to 445.00). On "did" (444.85) the question lands left of it, in the room the care card left: "where did the glide feel easiest?" (serif italic 52; x 180, baseline 380); on "glide" (445.10) a soft light runs the hill once (to 446.00). `notice`, 1.5 s, room tone only: the light passes the hill once more, slowly (the pause's length). On "near" (448.96) its answer lands under it: "near your comfortable middle" (baseline 450). The guide has no column and no band, so the words are level with nothing lit. The hill fades (450.70 to 451.20) while the guide's 25 lines rise to ink 24 %, each on a whole pixel row, and the kicker leaves (450.90 to 451.20); **the two lines of type stay** | The promise kept: where it felt easiest is near your comfortable middle (FACTS 32); for the "Easy or workable" answer only | matched cut on `recap` - 0.15 (451.36) | The guide's 25 lines on F-turn's pixels; the question and its answer |

### Recap, practise, next time, end [E]

The recap's chart stands at PR, P1's shape 20 px lower (the column x 360 to 580, lines from y 668
up to y 140, the field to x 1660), under a question line at baseline 110. HANDOFFS § The recap.

| #   | Time (cues) | Shot line | On screen | For | Out | Carried |
| --- | ----------- | --------- | --------- | --- | --- | ------- |
| 12a | 451.36-457.73 (`recap`, `b43`, `b44`, `q1`) | WS · **F0 from the matched cut**: the guide's 25 lines keep F-turn's pixels and the faint room crossfades to rest (0.3 s, `L.roomCut`) · the question as a line top centre, the chart under it, hosts at 300 in the corners | **The noticing line and its answer are carried across the cut on their pixels** and leave up fast (451.67 to 451.97), before the gliding lines' left ends come within 12 px of their ink (x 762 at 452.01; x 778 at 451.97): the answer has stood 2.7 s (LEAD-ANSWERS 64, 92; group E's build; v2.2, LEAD-ANSWERS 174, item 4). **The lines move, not the camera**: they glide left and settle as the recap chart's field (451.50 to 452.70, power2.inOut), keeping the cut's level (24 %) until the column forms, then taking the field's (12 %) with it (453.45 to 454.05; v2.2, LEAD-ANSWERS 172, item 3), and a light runs them, left to right, as they settle (452.70 to 453.10). The kicker "QUICK CHECK" lands on "Quick" (451.83; in over 0.1 s, sliding 18 px right over 0.45 s) while the noticing line is still leaving, so something outside the hosts reads at luma 95 or more on every frame of the cut's window (v2.2, LEAD-ANSWERS 174, item 4). On "What" (452.99) the question lands over the chart, "What does a siren look like?" (serif italic 56, centred, baseline 110). The column forms at the lines' left (453.45 to 454.05), its band lit, its ends hatched, its two words landing with it (453.45). `q1`: a ring timer right of the question over the 2.0 s; the pad swells. The field is empty: a stretch of chart, waiting | Recap question 1 (FACTS 112) | continuous | Question; the empty chart |
| 12b | 457.93-461.215 (`b45`) | as above | On "smooth" (458.12) **the amber hill draws across the field**, left to right, with no sound (458.12 to 460.10: up by "up", level, down by "down,"). **Each phrase lands on its word**: on "hill," (458.56) "a smooth hill" lands in the shelf (serif italic 56, baseline 750), and on "no" (460.37) "· no steps" joins it on the same line, "steps" at ink-2, lighting to ink on its own word (460.64, 0.15 s). A light runs the hill (460.95 to 461.90). Both stand to 462.00, 3.4 s and 1.6 s (LEAD-ANSWERS 64) | Answered by the object that taught it | continuous | The hill, its two phrases |
| 12c | 461.465-469.545 (`b46`, `q2`) | as above | The question, the answer and the hill leave (462.00 to 462.30), each rising 24 px (power2.in), at full alpha for the first 40 % of its leave and then fading linearly, as every leave that rises in S12 and S13 does. On "best" (462.50) the belief lands dashed in the question's place: "the best singers have the widest range?" (serif italic 52). On "widest" (463.77) the column's top and foot lines light once; a light runs up its lines (464.90 to 465.50). `q2`: a ring timer; the pad swells | Recap question 2, the mix-up itself | continuous | The belief; the bare column |
| 12d | 469.745-474.725 (`b47`) | as above | On "Not" (469.76) **the gold slice lights on the column**: its frame draws on (to 470.36), its beads come up inside it one by one, and their thread (470.40 to 471.10). **The answer stands under its question**, where question 1's stood (serif italic 56, centred, baseline 750; v2.2, LEAD-ANSWERS 172, item 6): "not really" on "Not" (469.76), "· only a slice" on "only" (472.96) at ink-2, "slice" lighting to ink on its own word (473.46); the column's two words leave as it lands whole (472.96 to 473.16), so no more than 20 words stand. On "Twinkle" (471.86) its label lands beside it in the field: "“Twinkle”: 9 of 24 semitones" (Outfit 48; x 620, baseline 432, a gold rule under "9 of 24"). On "slice" (473.46) a chrome light runs round the frame (to 474.16; LEAD-ANSWERS 164: never amber), and on "voice." (474.14) a light runs up the slice | Answered on screen and by the slice | continuous | The slice and its label |
| 12e | 474.975-482.365 (`b48`, `q3`) | WS · F0, static · the chart gives way to chapter 5's one bar, 520 px wide, in the frame's middle (x 700 to 1220, y 150 to 636) | The belief, the slice and its label leave (474.73 to 475.03). The field's strokes inside the bar's box (its lines, its two band edges and its hatch, x 688 to 1232: the box plus 12 px) go first, linearly (474.98 to 475.13), while the rest of the chart fades more slowly (474.98 to 475.73). One range bar draws up in the cleared box (475.15 to 475.75): it never crosses a visible stroke, and the chart's box never dips below about 40 % of the lower of its two levels (LEAD-ANSWERS 58, 157, 162; counted on every frame, 474.9 to 475.9). On "exactly" (475.96) a soft chrome light runs up the bar (to 476.56). On "same" (476.79) the question lands: "Same range: the same voice type?" (serif italic 56). On "range." (477.11) a light runs along the bar's foot edge, then along its top (477.70 to 478.85); on "type?" (479.64) one runs round its outline (to 480.44). `q3`: a ring timer; the pad swells | Recap question 3 | continuous | One bar |
| 12f | 482.565-489.065 (`o14`, `b49`) | as above · the two bars at x 380 to 640 and x 1280 to 1540 once split: with their brackets, 61 % of the width | Tavi commits: on "Not" (482.58) her dashed guess lands under the bar, "not always?" (Outfit 36; centred x 960, baseline 692). On "Not" (483.84) it gets a check (drawn on, 0.3 s), and on "always:" (484.19) a soft chrome light runs down the bar's middle (to 484.99). **The bar parts down its middle** (485.10 to 485.90): two bars with the same ends slide apart, her guess between them; on "voice" (485.80) a soft chrome light runs up both bars (to 486.40); on "comfortable," (486.37) the two outlined brackets draw, one higher up and one lower down (to 486.97); on "how" (487.17) a light runs up both bars again (to 487.77), never down the gap between them (v2.2, LEAD-ANSWERS 172, item 8); on "sounds," (487.64) a light runs up each bracket (to 488.24); on "count" (488.23) one runs up both bars, through "too." (to 489.08). The six chrome runs in 12e to 12h are lights that move on their words, over what would stand still inside speech (v2.2, LEAD-ANSWERS 169, question 10). No type names a singer or a voice type here | Her guess, confirmed; the two singers, without their words | continuous | Two bars |
| 12g | 489.065-490.665 (`break`, with the gap before it) | WS · F0, static · **Merc hops twice across the empty floor**, (110, 840) to (700, 840) and on to (1290, 840) (from 489.25 and 489.90; each 0.12 s of crouch and 0.41 s in the air, carried at a constant speed that ends at touchdown, the landing settling in place: at (1290, 840) from 490.43; LEAD-ANSWERS 129), to stand clear of the end card's left third; Tavi idles | **A clean break**: the kicker, the question, her guess and its check and the two bars leave up fast in turn (489.10 to 489.50, 0.05 s apart), so the floor is empty as he leaves it. The pad swells | Recap over; the floor rearranged for the cards | continuous | Empty room; Merc, landed |
| 12h | 490.665-501.23 (`b53`) | MWS · F0, static · **the rest card is the lead subject**: it lands large in the free frame, left of the hosts (1.5 times: x 110 to 1094, y 228 to 666, 21 % of the frame), Merc at (1290, 840) and Tavi in her corner; on "comfortable." (500.61) it moves to its top-right place (x 1034 to 1690, y 96 to 388) in one eased move (power2.inOut, at rest at 501.25, as the practise card's panel starts to draw: clear of the panel's area before the panel draws where it stood; its type fractional while it moves, on whole pixels at rest; v2.2, LEAD-ANSWERS 172, item 2) | **The rest card lands whole** on "Felt" (490.69), every line at ink-2, each lighting as he says it: whom it is for, in two lines, "after “Effortful”, “Uncomfortable”" on "effortful" (491.11) and "or listening along" on "listened" (493.66), a soft chrome light running round the card on "today?" (494.56 to 495.06), the card's outline lighting once after them (495.05 to 495.50); "Rest today" (serif italic 72) on "Rest" (495.65), a rule drawing under it (496.63 to 497.03); "The Vocal Range Test will be here when" (from 497.06) and "your voice feels comfortable" on "your" (499.61) | The page's order: the rest card first (FACTS 113) | continuous | Rest card |
| 12i | 501.83-515.405 (`b50`) | as above · the practise card left (x 130 to 1010, y 96 to 820), 24 px from the rest card | The practise card's panel draws in the breath before the line (501.25 to 501.85), once the rest card is at rest in its place, and **the card lands whole** on "Felt" (501.85), every line at ink-2, each lighting as he says it: "Felt easy or workable?" (501.85), the card's outline lighting once after it (503.80 to 504.20); "Practise it." on "Practise" (504.32), and on "it." a light runs round the card (504.99 to 505.79); "Vocal Range Test" (serif italic 96) on "Vocal" (505.94), over a rule that draws under it on "Practise" (504.32 to 504.92), a light running along it, slowly, from "Range" to "glide" (506.21 to 507.66); a three-part glyph (a small hill, a level bar, five dots) and the three tasks, "glide · hold · sing back five notes", their parts lighting in turn with the glyph's: on "glide" (507.69), on "hold" (509.61), on "sing" (512.36), the five dots lighting one by one before it (511.56 to 512.36); on "middle" a light runs round the card (514.09 to 514.89), and on "range." along its rule (514.68 to 515.38) | Who it is for; one test, three tasks (FACTS 65a) | continuous | Two cards |
| 12j | 515.655-522.68 (`b51`) | as above | On "It" (515.67) a light runs round the card (to 516.47). All of it on the card since 501.85, at ink-2: the address, "free, in your browser", and four short notes (Outfit 500 30): "it scores the five notes and the hold"; "the span: today’s measurement, not a score"; "a broad voice-type guide: a label, not a box"; and the comfort line, "Sore, hoarse or unwell today? Just listen along." The second note lights part by part: "the span:" on "span" (516.42), "today’s measurement," on "today's" (518.37), a light running along the rule under the card's title from just before it, across "today's measurement," (518.05 to 519.45; the rule's own light, chrome to ink, does not read on a phone: v2.2, LEAD-ANSWERS 172, item 8), "not a score" on "not" (519.70); after it the glyph's hill lights once, and the card's outline with it (520.60 to 521.35). The other three notes are never voiced and stay at ink-2 | The guard against rewarding a span, kept whole (LEAD-ANSWERS 35); the card's notes (LEAD-ANSWERS 31, 39) | continuous | As above |
| 12k | 522.93-530.545 (`b52`, `card`) | as above | On "Free," (522.95) "free, in your browser" lights. A chrome underline runs under the address as he says it (v2.2, LEAD-ANSWERS 172, item 8): from the pause after "browser:" (524.37) to the end of "com" under "mercurypitch.com" (526.32), then under each part as it is said, ending with "test." (528.38); on "mercurypitch" (524.91) the address lights part by part as he says it, large (Outfit 48): "mercurypitch.com" (524.91), "/vocal" on "slash" (526.42), "-range" on "range" (527.37), "-test" on "test." (527.86). No first-visit line: the address opens the test's own page (FACTS 116). `card`, 1.5 s, the pad under it: the two cards stand still, a hold in the pause (the drift is gone: v2.2, LEAD-ANSWERS 173; 174, item 5); they leave up in turn (529.95 to 530.35), each card's lines and its rules fading ahead of its outline, which goes with the last line (LEAD-ANSWERS 164, item 3; 172, item 8); the practise card's type and its glyph go down to 20 % by 530.15 and out by 530.35, its rules ahead of them (LEAD-ANSWERS 174, item 3); from 530.00 four of the glyph's five dots brighten and fly left from their own place (y 380) toward the tease's grid, across the cut (to 531.35), the fifth going with the card; from 530.15, when the practise card's type stands at 20 %, the grid's lines come in under them while the cards leave (0.12 s, power2.out, to 530.27; each card's panel fill going first, so the lines show through under its type; v2.2, LEAD-ANSWERS 172, item 3; 174, item 3), on the same pixels as S13 draws them | The address, read whole through its line and after (LEAD-ANSWERS 40) | continuous: four dots in flight | Four dots |
| 13a | 530.545-535.81 (`next`, `b54`, `b55`) | WS · F0, static · thirds: the grid on the left (x 200 to 760, y 300 to 620), the words beside it from x 840; Merc at (1290, 840), Tavi in her corner | Kicker "NEXT TIME" (530.91). The grid stands whole from the first frame (its lines came in 530.15 to 530.27 under S12's leaving cards, the same film-time curve in both scenes; v2.2, LEAD-ANSWERS 172, item 3; 174, item 3): two bars of four beat columns, a heavier line between the bars. The four dots land on beats 1 and 3 of each bar, each with a squash, and the beats' numbers land over the columns in turn, 1 2 3 4 and 1 2 3 4 (531.35 to 532.11, 0.08 s apart, a count through "time."; Outfit 48): claps. On "Same" (532.21) the tease line lands beside the grid, two lines of one text: "Same song, same speed." in ink over "Only the claps move." at ink-2 until he says it (it lights from 534.15). On "claps" (534.82) the four claps scale 1.2 in turn (0.12 s apart). On "move." (535.29) a dashed row of four dots lands under them on beats 2 and 4, with a "?" after the last | Lesson 8's set-up (FACTS 114), silent but for the voices | continuous | The grid |
| 13b | 536.01-543.235 (`o15`) | as above | The tease line and the kicker leave up fast (535.82 to 536.12). Tavi asks; Lesson 8's hook lands in the tease line's place in three lines (serif italic 60, its figures in Outfit 600, as the grid's numbers are: v2.2, LEAD-ANSWERS 172, item 7; x 840, baselines 300, 380, 460), its words at ink-2, each lighting to ink as she says it (0.15 s; one said before its line lands lights with the line): "Why does the same song" (536.15), "feel different when you clap" on "feel" (537.69), "on 2 and 4 instead of 1 and 3?" on "on" (539.09), the gap before "1" as wide as the line's other word gaps (11 to 15 px of ink; v2.2, LEAD-ANSWERS 174, item 2). On "2" (539.39) and "4" (539.77) the dashed dots on those beats scale 1.2 and their beat columns light with them; on "1" (541.22) and "3?" (541.54) the claps on those, and their columns; then the row's "?" scales 1.2 once (542.20). **The hook stands whole for 1.0 s after "3?"** (541.935 to 542.935) and leaves up fast over the scene's last 0.3 s; the grid starts its shrink toward the end card's top right with it (542.925 to 544.125), across the cut, its numbers fading with the shrink (to 543.535, gone before it brings them within 12 px of its lines), and the end card's lockup begins its feathered wipe top left (542.935 to 543.435), across the cut, where nothing passes: the frame never empties (LEAD-ANSWERS 157, item 1). Nothing sounds; nothing says which beats are strong | Lesson 8's question, on its figure, with no answer on it | continuous | The grid, in flight |
| 14  | 543.235-549.435 (`end`) | WS · slow zoom in 3 % (sine.inOut; no parallax to see) to the last frame · the hosts right: Merc grows in place to 400 at (1290, 840) and Tavi hops 190 px left to (1610, 840), growing to 400 (543.285 to 543.985) | The grid settles small at the top right (544.125). The lockup's feathered wipe, begun in 13b, finishes top left (542.935 to 543.435); "mercurypitch.com/vocal-range-test" (Outfit 600 64) lands under it (543.785) and "The Vocal Range Test is free, in your browser" under that (544.185); all at rest by 544.40. No first-visit line. The lower-left third carries no type and no drawing, for YouTube's next-video element (only the room's floor line runs through it), with room for Subscribe between it and the hosts; Lesson 1's end chimes. Complete for 5.0 s, the hosts idling past the last frame | The address, again; the series continues | end | none |

## The hosts' performances (`merc/shots/*.json`, from the cues by `tools/merc-shots.py`)

Three performances, as Lesson 6's: a pair for the cold open, then one continuous score for each
host from the leap to past the film's end, rendered in frame-range chunks that join exactly
(MERC-BIBLE § 6), so no pass boundary needs a cut of its own. Size changes and moves are the
scene's, in screen space; each chunk renders at the largest size it is shown at. The scoring is
Lesson 6's, with three things this film adds:

- `sing` (arcs on) from 0.15 s before to 0.15 s after a host's own sound; talk on the host's own
  lines (mouth from the line's loudness, arcs at half strength); `listen` with no arcs for the
  first 3 s of each line the other host speaks and then `idle` turned to the speaker; `idle`
  turned to the subject otherwise. **Only the host making a sound shows arcs** (trap 14).
- **A breath in before every sung sound** (the series' rule from Lesson 6's film): for the 0.3 s
  before each of a host's own sounds the host breathes in, the mouth a small open o, no arcs (the
  body does not rise: LEAD-ANSWERS 103). Every
  sound of this film has its 0.3 s gap for it (`twinkle-col`, `siren`, `siren-trill`, `siren-ng`,
  `model-merc`, `model-tavi`: from 22.06, 80.145, 118.735, 135.655, 375.84 and 384.625). The
  breath is a move, and `board-sweep.py` counts it as one; the idle before and after it is not.
- **A siren is ridden**: through a glide the singer's body leans with the path's slope, forward up
  the rise, upright at the turn and back down the fall, with one fan of rings from the face (the
  renderer's `ride`, MERC-BIBLE § 5; it does not raise the body with the pitch: the drawn path
  carries the height, LEAD-ANSWERS 102; `tools/merc-shots.py` gives
  it the siren's own path, FACTS 102). `ride` is in the pinned bundle, with `rideLean`
  (LEAD-ANSWERS 50).
- **Tavi looks to the care card each time a ring fills** (LEAD-ANSWERS 56): six short looks in
  `b31`, at 320.93, 323.61, 327.77, 331.01, 332.86 and 336.57 (a turn of the head to the card
  over 0.2 s, 0.5 s on it, and back to the guide, where her look rests between them: the card is
  only about 11 degrees from Merc as she sees them, so from the guide the look reads), keyed to
  the same words as the rings (LEAD-ANSWERS 92).
- **Tavi turns from the column to Merc in the film's first 0.6 s** (0.15 to 0.55), before her
  first word (LEAD-ANSWERS 87).

| Pass | Span | Shown at | View |
| ---- | ---- | -------- | ---- |
| m01-blue, m01-orange | S1, 0.00 to 46.00 (both slide out 45.305 to 45.905) | 300 | front; at frame 0 as Lesson 6 leaves them, Tavi turned toward the column at her left and Merc turned to her (LEAD-ANSWERS 101); Tavi turns right before she slides out (LEAD-ANSWERS 116); Tavi mirrored |
| m-blue | 49.25 to the film's end, past it (trap 15) | 300 (to 107.72, and from 308.20); 240 (107.72 to 308.20); 400 (S14) | front, turned toward the subject |
| m-orange | 49.25 to the film's end, past it | the same | front, mirrored, turned toward the subject |

| Scene | Merc | Tavi | Sizes and places |
| ----- | ---- | ---- | ---------------- |
| S1 | Turned to Tavi from frame 0, as Lesson 6 leaves him (LEAD-ANSWERS 101); listens to o1; talks b1, b2, b3, b4; breathes in and sings `twinkle-col`; listens to o1a and o2; idles through `open`'s 0.6 s, `predict` and `hook` | Turns from the column to Merc, 0.15 to 0.55; talks o1, o1a, o2 (turned to Merc as she asks); listens to his four lines; idles, turned to the column, through `predict` and the tune | 300 at (1290, 840) and (1800, 840), Lesson 6's last places; both slide out to the right at the hook |
| S2 | absent to 49.25, then leaps in from the left | absent to 49.25, then leaps in from the right | landing at (110, 840) and (1800, 840), 300 |
| S3 | Talks b5 from his first word, landed (50.05) | Listens (3 s), then idles turned to the column | 300 in the corners |
| S4 | Talks b6, b7; idles through `q0`, turned to the folds | Listens; idles through `q0`: she is the one being asked | 300 in the corners |
| S5 | Listens to o3, o4; talks b8, b11; breathes in and **sings `siren`, riding the glide** | Talks o3, o4; listens; idles through `siren`, turned to the chart | 300 in the corners |
| S6 | Talks b12, b12a, b12b, b13, b13a, b14, b15; breathes in and sings `siren-trill` (the `buzz` mouth, LEAD-ANSWERS 105) and `siren-ng`, riding each; listens to o5, o6, o6a, o7; idles through `q-trill` | Talks o5, o6, o6a, o7; listens; idles through his two sirens and `q-trill` | both shrink in place to 240 at (100, 840) and (1820, 840), 107.72 to 108.42 |
| S7 | Talks b16, b17; listens to o8 | Talks o8; listens | 240 at the edges |
| S8 | Talks b19, b20, b21, b22; listens to o10, o10a, o11; idles through `predict2`; **`idle` with no arcs through `climb`**, turned to the chart: no host sings it | Talks o10, o10a, o11; listens; idles through `predict2` and `climb`, no arcs | 240; screen space, so the push at `climb` does not move them |
| S9 | Talks b24 to b28; listens to o12, o13; **`idle` with no arcs through `band-notes`** and `predict3` | Talks o12, o13; listens; idles through `band-notes` and `predict3`, no arcs | 240; both grow in place to 300 in the corners, 308.20 to 308.90 (S10) |
| S10 | Talks b29, b30, b31, b32, turned to the viewer through the care lines | Listens (3 s of each), then idles turned to the guide; through b31 she looks to the care card on each of the six fills. Her longest silence, 54.6 s, across the care lines | 300 in the corners |
| S11 | Talks b34, b33, b35, b36, b37; breathes in and sings `model-merc`, riding; idles through `model-tavi`; talks b38, b38a; **`idle` with no arcs through `breathe` (an in-breath), `turn`, `feel`, `rest` and `notice`, never `listen`**: nobody hears the viewer; talks b39, b42, b42a, b41, b40, b40a, b40b | Talks o13a, o13b, o13c; breathes in and sings `model-tavi`, riding (arcs on); idles as he does through the viewer's turn and the holds; talks o13d; listens to his lines | 300 in the corners; screen space, so neither push and no pull moves them |
| S12 | Talks b43 to b49, then b53, b50, b51, b52; listens to o14; idles through `q1`, `q2`, `q3`, `card`; **two hops right in `break`** (489.25 and 489.90), nobody talking | Talks o14; listens; idles | 300; Merc at (1290, 840) from 490.43 |
| S13 | Talks b54, b55; listens to o15 | Talks o15; listens | 300; Merc (1290, 840), Tavi (1800, 840) |
| S14 | Grows in place to 400; idles past the last frame | Hops 190 px left to (1610, 840), growing to 400; idles past the last frame | 400 |

Notes for `tools/merc-shots.py`:

- Two sounds have no singer (`climb`, `band-notes`): both hosts are `idle` with no arcs through
  them, turned to the chart. A sound with no host is new in this series' films; the tool's
  `NOTES` must allow it.
- In `turn` both are `idle` with no arcs, and the room has only its tone, so a muted viewer reads
  the head, not a host, as the clock. The same in `breathe`, `feel`, `rest` and `notice`.
- Two entrances, both leaps, from opposite edges (49.25); one exit pair, both to the right (the
  hook's slide: Tavi 360 px, Merc 800 px behind her); no `drop` anywhere; Merc's one pair of hops
  is in `break`; Tavi's one hop is the end card's.
- The hosts never sing at once (FACTS 101), and neither sings above the lit middle of its own
  column (FACTS 115).
- Start the two long performances first (trap 9). A chunk shown at 240 renders at 300, as Lesson
  6's did; S14's last chunk at 400.

## Sounds and captions

FACTS 102 holds every sound's pitches, paths and lengths. `tools/captions.py` describes each
sound (`SOUNDS`), never what it means, so a muted viewer knows what is playing and the predicts
give nothing away:

| Cue | Sound | Who | Caption |
| --- | ----- | --- | ------- |
| `twinkle-col` | `twinkle`, 4.0 s | Merc | [Merc sings the first line of "Twinkle, Twinkle"] |
| `siren` | `siren-oo`, 6.0 s | Merc | [Merc sings one long glide, up and back down] |
| `siren-trill` | `siren-trill`, 6.0 s | Merc | [Merc glides again, on a lip trill] |
| `siren-ng` | `siren-ng`, 6.0 s | Merc | [Merc glides again, on "ng"] |
| `climb` | `climb`, 7.0 s | no host | [a quiet note climbs, one step at a time] |
| `band-notes` | `band-notes`, 3.0 s | no host | [six soft notes, low to high] |
| `model-merc` | `siren-ng`, 6.0 s | Merc | [Merc glides up and back down, on "ng"] |
| `model-tavi` | `siren-ng-tavi`, 6.0 s | Tavi | [Tavi glides up and back down, an octave higher] |
| `turn` | a pause, 8.0 s | the viewer | [your turn: one gentle glide] |
| `predict`, `predict2`, `predict3` | pauses, 2.0 s | - | [pause and predict] |
| `q0`, `q-trill`, `q1`, `q2`, `q3` | pauses | - | [think] |
| `breathe` | a pause, 1.1 s | - | [breathe in] |
| `title`, `end` | stings | - | [chime] |

`hook`, `feel`, `rest`, `notice`, `break` and `card` carry no caption: the picture holds them.
`siren-trill`'s caption does not say whether the line changed, and `climb`'s does not say where
the push was least: each is a question's sound. Captions are 42 characters a line, two lines, at
most 20 characters a second, the speaker named only when it changes ("MERC:", "TAVI:"), written
as on screen (tessitura, mezzo-soprano, "ng", mercurypitch.com/vocal-range-test; FACTS 100).

The bed, for the sound round (FACTS 103): the open fifth on E only in the eight act transitions
and under `predict`, `hook`, `q0`, `q-trill`, `predict2`, `predict3`, `q1`, `q2`, `q3`, `break`
and `card`; room tone alone in `breathe`, `turn`, `feel`, `rest` and `notice`. The rows above say
"the pad swells" only where it may.

## Build checks (component rounds)

**What was checked on this board, and how.** Two scripts hold the board as data and are run
with the system `python3 -I` (it has PIL; `tools/board_lib.py` measures every type box from the
film's font files). Nothing was rendered.

```bash
python3 -I tools/board-geom.py            # every still, every move and pulse at 60 fps; exit 1 on a failure
python3 -I tools/board-geom.py --tight    # each still's closest pairs
python3 -I tools/board-geom.py --moves    # each move's and pulse's least clearance
python3 -I tools/board-geom.py --fill     # the frame-fill table of § Camera plan
python3 -I tools/board-geom.py --dump 8h  # one still's boxes, for a builder placing it
python3 -I tools/board-sweep.py           # landings, word keys, short moves, words standing, holds
python3 -I tools/board-sweep.py --gaps    # every silence of 0.3 s or more outside the pauses, and what covers it
python3 -I tools/board-sweep.py --md      # the closest landings and the holds left
python3 -I tools/board-sweep.py --words   # the fullest frames outside the cards
```

| Check | Result |
| ----- | ------ |
| Stills (`board-geom.py`): floor, margins x 120 to 1800, hosts' boxes, strokes, hatch and band edges under type only on a plate, type to type, nothing under 30 px, essential labels at 48 px | 61 stills, 0 failures; least clearance 12.5 px ("middle" to the gold frame, which stands 2 px outside the column: in 8h at 240.0 and again in 12d; the recap's "9 of 24" label is 36 px clear of it) |
| Moves and pulses, every 60 fps frame with what stands round them | 68 moves and pulses, 7,992 frames, 0 failures; least clearance 12.7 px ("push" to the gauge's bar, which is stroked inside its box; held through 8c's pills, the climb and its pull) |
| Landings 0.4 s apart | 138 landings, the closest 0.40 s apart (the title's two lines; the end card's two), 7 pairs under 0.60 s (§ Type, Staging) |
| Every landing's time is in its row; every word a row keys a time to is that word's time on the board clock | 93 rows, 239 word-keyed times, 0 failures |
| No landing inside a camera move of 2.2 s or less | 8 short moves, 0 landings inside one |
| Words standing outside the cards | 20 at most (57.13, 216.71, 228.66, 305.30) |
| Silences of 0.3 s or more outside the pauses, each with an event over it | 137 silences; **0 holds left** (total 0.0 s, longest none) |

The pairs that are tight by design, all 12 px or more (`--tight` prints them per still): a pill's
or a chip's text inside its own capsule, 12.6 to 14.1 px; "push" to the gauge's bar, 12.7 px;
"illustration" and "range" in their chips, 12.9 px; "Mezzo-soprano" to its band's top and each singer's tag to the bar, 14.3 px; the recall's
question to its ring timer, 14.5 px; "least" to the trace's dots, 14.6 to 15.0 px; the column's
two words to its outline, 16.0 px, at every place it takes; the stanza's lines to each other,
15.8 px. The moves that pass type most closely: the pull out of the viewer's window while the
guide leaves (13.2 px), the head resting by "notice where it feels easiest" at F-sing (14.7 px),
the six bands' echo rings under their names (14.3 px), the gold frame closing and the slice
sliding beside "middle" and "the ends" (16.0 and 16.2 px).

**What the silences are covered by** (`--gaps` lists all 137): a label landing (0.2 s) or
leaving (0.3 s); a draw that starts in the breath before its word (the gauge's empty bar, the
tie, the slice's return, the guide's lines, the practise card's panel, the cards' rules); a
light on a large thing (the thread, the bracket's ticks, the gold frame, a band's fill, the six
outlines, the hill); a counted pulse; a host's breath in before a sung sound; four object moves
(the note's wander in 3b, its glide with the folds in 5b, the head's silent glide in 11a, the
reading line under the doctor lines, which runs linear in time and does not stop when the voice
does); Tavi's turn to Merc in the first 0.6 s; and the camera's six pushes and five pulls. A
small mark never covers a silence alone: each has a light on a large thing with it (the column's
lines, the folds' outline, the hill, a card's outline or rule, a capsule's outline, the grid's
beat columns). The first full render's `measure.py` lists anything left, for the component
rounds (LEAD-ANSWERS 87). The script's
pauses each have their own moving thing (§ The world).

**For the build's rounds, what the scripts cannot see:**

- **Geometry**: a builder re-runs `board-geom.py` after any change of a place, and `--dump`s a
  still to place it. After a re-time, `tools/board-clock.py` maps the times and
  `board-sweep.py` runs again.
- **No single-frame pops**: every object fades or draws in over 0.2 s or more, and every fade
  under 0.3 s is linear. A bead's light comes up over 0.2 s linear.
- **Seek order**: any frame of any scene renders the same reached directly or after two earlier
  frames (Lesson 6's kit pass: 0 pixels). Check first the scenes with a push and world type (S1,
  S5, S6, S8, S11), the matched cut's first frame (S12), and every line that fades to nothing
  (the hill under the cards, Merc's pair under Tavi's, the bracket's ghost ticks, the guide under
  the feel block).
- **No empty frames at joins**: every cut carries an object across it (§ Scene table; HANDOFFS §
  The cuts). No scene begins on an empty room. No hole inside a scene: the chart is on screen
  once and changes on screen; the workbench panel never stands empty (its content switches).
- **The matched cut** (451.36): the guide's 25 lines and the two lines of type sit on the same
  pixels, within 2 px, in the last frame before the cut and the first after it; the room
  crossfades over 0.3 s (`L.roomCut`) with no one-frame spike from the near layer. The plain cut
  at 192.025 is F0 on both sides: the column and its bracket keep their pixels.
- **Every slow zoom moves**: on its 60 fps clip its slowest frame corner travels more than 8 px a
  second (§ Camera plan's table). A zoom that falls short goes up by 2 %, if its still at the
  larger framing still clears (`board-geom.py` holds the framings: change one and run it). The
  room's layers part under it at the turn's rates, too faintly to see; no check asks for that,
  and nothing is brightened for it (LEAD-ANSWERS 113). **The `siren` zoom's clip is watched
  first**: at 8.5 px a second it is only 0.5 over the rule (LEAD-ANSWERS 92).
- **The slice is rigid, and a slide is silent** (1h): a dense sheet shows the seven bead centres
  and the frame's four corners keeping their offsets to the pixel in every frame, no bead lit;
  the slice rests 0.4 s in the hatch (36.425 to 36.825).
- **Beads sit on lines, never in cells** (1f, 8f, 8h, 12d): each bead's centre is on a line's
  y to the pixel at every framing. Nothing is on the column before 22.36 (the tune's first
  note): a still at 20.70 shows it bare.
- **The three strokes** (6e, 6h): a still at 141.9 (F-listen) shows all three along one path,
  the plain line visible in the dashes' gaps and the pair outside the dashes; no stroke's
  centre line leaves the path by a pixel. The dashes are 22 to the second of the siren's own
  time, whatever the framing. **On the guide** (10b to 11i) every hill is the pair, and a still
  at 400 shows the chrome head between the pair's two lines; no hill there is dashed.
- **The climb** (8f): at each of its 25 notes the gauge's fill end, its 6 px tick, the hairline
  and the newest dot share one x to the pixel; the hairline ends at the field's top line; the
  fill is least from 220.125 (n 8's arrival, after the facts' 0.02 s slide) to 220.855; no number
  and no note name is on screen.
- **The anatomy at size** (6g, 6j): stills at 133.5 and 156.0 show the panel grown, the chart
  dimmed under it with its words hidden, the drawings twice their small size and all type at
  36 px or more.
- **Amber** only on what a host sings; **gold** only on the slice; **dashes** only where § Codes
  lists them. A still of 8h shows the gold frame told from the amber beads inside it and from
  the chrome trace by every viewer the colour gate simulates. Lit and dimmed are told apart with
  the colour gone: a grey-scale still of 5c shows the band's edges and the ends' hatch.
- **Nothing rewards a glide**: no tick, count, glow or sound answers `turn`; the only checks on
  screen in the film are the four on pills and the one on "not always?". The care card's rings
  are outlines that fill, never ticks, and no answer's capsule is ever dashed.
- **The care**: stills at 318, 374 and 400 show the care card holding the comfort line (and,
  from 370.69, the stop line) and nothing else but its six rings; a still at 330 shows three
  rings filled, the fourth half drawn; a still at 425 shows the doctor lines at Inter 40, in ink
  up to the line being said, with the reading line under it and the underline standing under
  "see a doctor"; a still at 434.0 shows all four,
  0.7 s into `rest`. No note name is on the guide, on a band or on a singer's bar in any frame.
- **Text reads with the sound off**: the sound-off pass reads the film from stills at each row's
  settled moment; `board-sweep.py --words` gives the count of words standing on each.
- **A phone's width** (LEAD-ANSWERS 76): the hairline, the hatch, the pair's two 2 px lines at
  F-turn and the beads in the mix-up card are checked on the component clips at 390 px wide.

## For the kit step

The build's first step is `KIT-HYGIENE.md`. **This board relies on these of its items**:

| Item | The board needs it for |
| ---- | ---------------------- |
| 6, the per-layer push rig in `L.frameRig` | every push and pull (§ Camera plan): the turn's rates, the floor about its horizon |
| 10, `L.typeLayer` laying text out again after a scale change | the world labels under a push: S1 (the column's two words, the bracket's label), S5, S6, S8, S11 (the guide's labels and its tag to 1.5x) |
| 7 and 9, the matched cut's data and its ghost layers in the kit | one matched cut: `recap` (the guide's 25 lines, on F-turn's pixels, with two lines of type carried frame-fixed) |
| 4, a path mapped with gliding rows (`gd.draw({ rect })`) | 12a: the guide's lines gliding into the recap chart |
| 8, parts of one text lit as they are said | Tavi's summary (9i), the mix-up card's second row (8j), the labels with a part at ink-2 (4d, 7c, 8c), the three tasks and the address (12i, 12k), the chips' two lines |
| 1, `data-own` as `L.para`'s default | the comfort line, the stop line, the doctor lines, the stanza, the cards' notes, "Mezzo-soprano" in two lines |
| 11, a faded line out of the paint | the hill under the cards, Merc's pair under Tavi's, the bracket's ghost ticks, the guide under the feel block (seek order) |
| 13, frame 0's column look in `L.column` | frame 0 (1a) and its change to lines on "Books" (1c) |
| 14, `L.folds` with a `stretch` state | the recall (4b, 4d) and the chart's opening (5a, 5b) |

Items 2, 3, 5 and 12 are Lesson 6's own objects (the lit guide row, the voice-line switch, the
anchor board's figures, the ghost line's rings) and this board does not use them. "Also found":
`L.FRAMES` and `L.MOVES` are replaced whole by this film's (HANDOFFS § Framings, § Camera moves).
The fix round's calls add no item to `KIT-HYGIENE.md`: what they need is new to this film and is
in the table below.

What the film needs that the kit does not have, each a drawing with a lab page of its own before
any scene uses it:

| Module | What | Used by |
| ------ | ---- | ------- |
| `L.column` (extended) | the column by its place (left edge, width, foot, line pitch); frame 0's look and the change to lines; **its zones as a state** (full; dimmed to 25 % with the words hidden; plain lines); the two words at 48 px on screen at every place, right-aligned 16 px from its edge; a bead on a line; the three octave beads becoming the bracket's ticks; the bracket and its label switch | every group |
| `L.rangeChart` | the column with its field: lines run out (in two steps in 5a and 5b) and back, the band and hatch across the field, a siren's path by FACTS 102 with its three strokes (plain, dashes at 22 a second, the pair), the head (parked, sweeping), the glow and its settling; its dim state under the grown workbench | B, E |
| `L.plate` | a label's ground: its text box plus 4 px, the room at 92 % | "turns round here", "never the whole range" |
| `L.slice` | the seven beads on their lines, the thread, the gold frame closing and standing; the nine counted steps; the lift and the slide (rigid, Lesson 6's `L.TUNE.lift`); its small form | A, C, E |
| `L.key`, `L.workbench`, `L.lips`, `L.sideView` | the key's three entries, each a sample 120 px long (a 10 px line; dashes 20 px wide; a pair 24 px across) and its name at 48 px; **the panel at two sizes** (small; grown about its lower-right corner), with the grow; the two drawings at both sizes with their states (flutter; tongue up; the arrow through the nose; the closing arrows); the open question's card | B |
| `L.rangeBracket` | the bracket with its two end beads, the drift (0.95 s of travel, 0.25 s of rest) and the ghost ticks | B |
| `L.pushGauge` | the bar (stroked inside y 120 to 144, never outside), its three words and print, the fill by `pushFill`, the 6 px tick under the bar, the hairline from the dot to the field's top line, the dots and the trace on the gauge's axis | C |
| `L.bands`, `L.singers` | six outlines stepping out of a column; six bands with soft ends, names at 48 px, middle beads and shaded overlaps; a 520 px range bar that parts down its middle into two, with outlined brackets, lit by its outline | C, E |
| `L.guide` (re-made) | 25 plain lines; a hill at any height **as the "ng" pair** (amber lit, amber plain, chrome); the head, r 5, between its two lines (coming up at a hill's start, parked, sweeping, fading at a hill's end, resting and fading); the "ng" tag; the small hill with a break | D, E |
| `L.TURN` (re-made) | the care card (comfort line, **six rings that draw round and fill with an echo ring**, stop line); the listener's line under it; the feel block, centred: the question, four capsules at 48 px in one row (outline, filled), one line slot under a capsule, the doctor lines as four centred lines with **a reading line** that runs linear in time and becomes the underline under two phrases | D |
| `L.MIXUP`, `L.RECAP` (re-made), the two cards, `L.grid` | the mix-up card's two rows round one figure, with the tune's label left of its column; the recap's question line and chart; the rest and practise cards with the three-part glyph; the tease's grid, its claps and dashed row, its carry and its shrink | C, E |

The room, the camera, the hosts' gates, the title, the chapter card, `L.panel`, `L.pill`,
`L.chip`, `L.ringTimer`, `L.beliefRow`, `L.bracket`, `L.check`, `L.lockup` and `L.echoRings`
carry over. `L.HOSTS` gains the slide out to the right from Lesson 6's last places (Tavi 360 px,
Merc 800 px). The tune chart, the specimen, the staircase, the gap measure, the anchor board and
Lesson 5's tease are Lesson 6's own and are not used.

## Decided (LEAD-ANSWERS 1 to 96), and where the board stands by it

| Call | The board |
| ---- | --------- |
| 2, 15, 23, 31 | The care card holds the comfort line and the stop line only; the six conditions are voiced, with six wordless rings (10c, 10d); the comfort line and Lesson 3's care line show in chapter 1 (5e); the doctor lines are type at full size through their line and 1 s after (11k) |
| 3 | The first siren is on "oo" (5c); each new sound arrives with its name and its stroke (6b to 6h) |
| 4 | No host sings the climb; both watch with no arcs (8f) |
| 5, 27, 63 | The window is 8.0 s; the head sweeps 6.0 s, then rests on the hill's last point and fades; the camera holds; no counter and no timer (11i) |
| 6 | The tease is silent (13a, 13b) |
| 13, 26, 38, 70 | The band's word is "middle", always; the term stands on a chip of its own, never on the band and never level with a zone (§ Codes; 1i, 1j, 3b, 8h, 8j, 9i, 11n) |
| 14, 27, 64 | The noticing line in two parts with its hold, for the "Easy or workable" answer only, its answer carried across the cut (11n, 12a) |
| 16, 65 | The model goes in turn, each on its own pair, "Merc: lower" and "Tavi: an octave up" (11e, 11f) |
| 17 | Tavi speaks first, by 1 s (1a); she commits after two predicts (1e, 8e); chapter 1 has no predict; the climb waits half a second at the least (8f) |
| 20, 24, 34, 73 | Each study is a label of four or five words with no numbers (7d, 8c); 20 words stand at most (§ Type) |
| 21, 34, 71 | Six outlines step out of the column; each band lights and is named as he names it; no note names on a band or a bar; "could be" on screen as in the voice (9b, 9c, 9h) |
| 22, 35, 47 | Card 01 before the recall (4a); the promise after the title (3a); the chapter leads are 2.2 s, so the cards come in from the cut and stand whole about 1.0 s (§ Type) |
| 28, 30, 69 | The gold slice is back on the column before her conclusion (8h); the mix-up card names the tune, left of its column (8j) |
| 32 | The pills are "At the very bottom" and "Higher up" (8c) |
| 33 | Chapter 5 is heard: six beads, low to high (9d) |
| 36 | A key of three strokes with their names, and three strokes that do not hide each other (6b, 6h); the trace's two axes are the column's and the gauge's (8f); no note names in chapter 5; beads on lines, not in cells (1c, 1f) |
| 39 | The practise card carries "a broad voice-type guide: a label, not a box" and the comfort line (12j) |
| 40 | The script is locked: no word, sound or cue is changed by this board |
| 41, 74 | Frame 0 is Lesson 6's last tease frame; her belief fills the upper right from 3.17 (1a). The build checks it against Lesson 6's final render |
| 42, 43, 44, 45 | The slice is a gold frame; the hook stands over the title; the chart is the column's own two octaves with no note names; one "the ends" label |
| 46 | `tools/board-geom.py` and `tools/board-sweep.py` hold this board (§ Build checks) |
| 48, 68 | Six pushes, each onto one thing (§ Camera plan) |
| 49 | KIT-HYGIENE items 13 and 14 (§ For the kit step) |
| 50 | The singers ride each siren with `ride` (5c, 6e, 6h, 11e, 11f) |
| 51 | The break as boarded: two hops, 0.13 s to spare (12g) |
| 52, 57 | The care card does not come back after the turn; the guide is hidden while the feel block and the doctor lines stand (11j to 11m) |
| 54 | The sixteen places the picture departs from the script's notes, and v2's further ones (the next section) |
| 55 | Every time is keyed to a cue or a word; `tools/board-clock.py` re-times the board |
| 56 to 73 | The table at the top of this board |
| 77 to 81 | v2's five deviations, its three added moves, the drift's rests and the cards' outline lights are accepted; FACTS' `turn` notes follow call 63 |
| 82 to 96 | The v2.1 table at the top of this board; no third critic; the board is final for the build |
| 75, 76 | No word changed. For a person: the coach's sign-off of the turn's hold; card 02 watched at speed; a phone's width on the component clips; the sounds at the sound pass |

## What the picture does not do as the script notes it

`SCRIPT-DRAFT.md`'s picture notes are a starting point (DECISIONS 31). The director accepted
v1's sixteen departures (LEAD-ANSWERS 54); they stand as below, changed where a later call
changed the picture, and v2's own follow them.

- **"A gold bracket joins the line of the lowest bead to the line of the highest"** (s01). The
  slice is a gold frame round the tune, the column's width: its top edge is the highest bead's
  line and its foot the lowest's. A frame can slide as one piece, and it is the same object on
  the mix-up card and in the recap; "9 of 24" is counted inside it and said by the bracket's
  label (1g, 1h).
- **"The hook lands in type over the chip"**, and **"with the hook in type under it"** (s01,
  s02). The hook lands top centre, over the column's top, where it is level with nothing on the
  column (LEAD-ANSWERS 13), and it keeps those pixels through the title: on the title card it
  stands over the lesson's name, not under it (1j, 2).
- **Frame 0's three beads.** Lesson 6's last frame has three chrome beads on the column. They
  stand at frame 0 and leave on Merc's first line, on "asks", 12 s before the predict's hold
  (1a, 1b).
- **"Merc at the left and Tavi at the right"** (s01): as Lesson 6's last frame has them, both
  right of the column, Merc left of Tavi. From the promise on they stand in the two corners.
- **"Three short labels ... beside the column"** (s03): beside a column of plain lines, so that
  "comfortable middle" is level with no zone (3b; LEAD-ANSWERS 70).
- **"The lower voice's window, E2 to C5; the gutter names only the C and A lines"** (s05). The
  chart is the column's own two octaves, and no line is named: no line of the film names a
  note, the guide and the bands may not, and eight more semitones would make the hill a quarter
  smaller (LEAD-ANSWERS 44).
- **"Beside the chart the care card"** (s05): under it, in the shelf, as one wide card of two
  lines, from "On purpose:" (5e; LEAD-ANSWERS 61). The three labels stand under the hill's arch
  (5f).
- **"At the chart's side stands a key of three rows"** (s06): the key is three entries in one
  row, in the shelf under the chart, and the two drawings and the open question share a
  workbench panel at the lower right, which grows over the dimmed chart while Merc explains
  them (6b to 6k; LEAD-ANSWERS 60).
- **"A chip of its own hangs from the gauge bar's "less" end"** (s08): it stands left of that
  end, tied to it by a short line, over the column's top. Under the "less" end is the chart
  itself, and anything hung there would sit at a height on it (8h).
- **"Between them the slice in miniature ... and the trace in miniature"** (s08): one small
  figure holds both, the chapter's own chart shrunk once, with the tune's label left of its
  column (8j; LEAD-ANSWERS 69).
- **"The bands dim to outlines without their names"** (s09): they leave, and come back with
  their names when the two bars have gone (9e, 9j; LEAD-ANSWERS 58, 71).
- **""the spans overlap" on one shaded stretch"** (s09): in the shelf under the bands; no shaded
  stretch is wide enough for it at 36 px. One line at D4 across the six says it instead (9j;
  LEAD-ANSWERS 166).
- **"The care card ... one small mark of six lights beside the comfort line"** (s10): six rings
  stand in a row under the comfort line, each drawing round over its condition and filling as
  the next begins; the card is narrow, so that it stays whole beside the guide at 1.5x (10c,
  10d; LEAD-ANSWERS 56).
- **"The doctor lines come up at full size on the care card"** (s11): centred under the four
  answers, as four lines, with the guide hidden (11k; LEAD-ANSWERS 57).
- **"For the window's last 2.0 s the dashed hill stands alone"** (s11): the hill is the "ng"
  pair in chrome, and for those 2.0 s the head rests on its last point and fades, the camera
  still (11i; LEAD-ANSWERS 63, 65).
- **Recap card 3** (s12): the chart gives way to the bar; the column and a range bar on another
  scale would be two pitch axes in one frame (12e).

v2's own, each by a call:

- **The column in the promise and the recall** is plain lines, without its band and hatch (3a to
  4d; LEAD-ANSWERS 70); its zones dim from the cold open's pull (1i).
- **The band, the hatch and the two words come back with the chart's opening**, not on Merc's
  next line, and the folds keep their size beside it (5a, 5b; LEAD-ANSWERS 66).
- **The column's lines and its two words land one at a time from "Books"**, not together on
  "semitones" (1c; LEAD-ANSWERS 67).
- **The slice comes back in chapter 4 without "9 of 24"** in type: its nine steps light, and the
  number comes back on the mix-up card (8h, 8j; LEAD-ANSWERS 73, to hold 20 words).
- **Chapters 3 and 5 have no push** (7d, 9h; LEAD-ANSWERS 68), and `act4` is a plain cut.
- **No hill on the guide is dashed**: both models and the viewer's hill are the "ng" pair (10b
  to 11i; LEAD-ANSWERS 65). The only dashes there are under her two questions.
- **"Nothing listens" is the section's kicker**, top left, from 312.80 to the turn's end, not a
  label under the guide (10b; LEAD-ANSWERS 86).
- **The two singers start as one bar 520 px wide** that parts down its middle (9e to 9h, 12e;
  LEAD-ANSWERS 91).
- **After the turn the guide is hidden** and the feel block is centred (11j to 11m;
  LEAD-ANSWERS 57); the noticing line stands left of the guide when it comes back (11n).
- **The recap's first answer lands in two parts**, each on its word (12b; LEAD-ANSWERS 64).

## Open for the director

v2's eight items are closed by calls 77 to 81, and critic 02's by calls 82 to 96. Nothing here
needs a call before the build; these are what the director accepts with the board, and what
waits for a person. Nothing changes a word, a sound or a cue.

1. **Frame fill: eight exceptions to "60 to 85 %"**, each measured by `board-geom.py --fill`.
   Three were accepted in v2 (call 77): the promise (59 % of the height), the noticing line
   (58 %) and the tease (41 %). Five are measured honestly in v2.1 (calls 91 and 94):

   | Beat | Fill | Reason |
   | ---- | ---- | ------ |
   | 6g, 6j, 6k, the grown workbench | 52 %, 54 % | the panel at call 60's size (x 700 to 1700, y 220 to 700); the key under it is no longer counted |
   | 9e to 9f, one range, two singers | 47 %, 60 % | the bar is 520 px, the two singers' bars together (call 91); it fits with its tags and its pills, and it is as wide as the two bars it parts into |
   | 9g, the bar and two labels | 56 %, 60 % | the same bar |
   | 12e, the recap's question 3 | 38 %, 63 % | the same bar under its question, before it parts (12f: 61 %) |
   | 11j, 11l, 11m, the feel block | 62 %, 28 % | a question, one row of four answers and one line, in the middle of the frame; with the doctor lines (11k) it is 60 % of the height |

   **Recommended: accept**, as call 91 provides for the two bars. The component round's stills
   settle whether any of them reads as empty.
2. **For a person** (call 95): the coach signs off the turn's hold, 11a's silent glide and the
   reading line under the doctor lines, with the 43 `[coach]` events; a phone's width is judged
   on the component clips; the sounds wait for the sound pass; the first full render's
   `measure.py` lists any hold the ledger cannot see.
3. **The chapter cards** stand whole for about 1.0 s (calls 47, 79): the component round watches
   card 02 at speed, and the time-back of call 47 applies without a new call.
