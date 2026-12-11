# Storyboard v2: Find Your Pitch, Lesson 6, "Intervals: the distance between notes"

1920x1080, 60 fps. **Timed on the scratch clock, 8:50.6 (530.64 s)**: `cues.json` as
`tools/cues.py` wrote it from script draft 3 and the local scratch voices, the clock
`SCRIPT.md` prints. It is frozen as the board's clock in `tools/board-cues.json` (20 November
2026), and `tools/board-clock.py` maps any time below onto a later `cues.json`. **No cue moved
between v1 and v2.** The owner's voices will move every time here, by tens of seconds by the end
(the script runs about 9:37 at Lesson 4's voiced pace). So every time below is an orientation,
never a number to type: scenes key off cue names and words (`L.at(scene, cue)`,
`L.word(scene, line, word)`), and each row names the cue or the word a time belongs to. Exact
pixels for every carried object, every framing and the geometry formulas are in
[HANDOFFS.md](HANDOFFS.md); this board names framings and positions, HANDOFFS fixes them. Line
ids are `script.json`'s (b = Merc, o = Tavi); FACTS numbers are the film's `FACTS.md`.

**The board's numbers are checked by two scripts** that hold them as data: `tools/board-geom.py`
(every still's clearances, type in flight, echo rings, the frame-fill table) and
`tools/board-sweep.py` (the 0.4 s landing rule, and every word a row keys a time to). § Build
checks says how to run them; both pass on this board. Type widths in them are estimates until the
lab measures the real fonts.

**What changed from v1** (storyboard critic 01, `review/storyboard-01/REPORT.md`; v1 is kept in
`review/storyboard-01/before/`). Each item is checkable where it is named:

| Critic item | v2 | Where to check |
| ----------- | -- | -------------- |
| 1, the cold open's answer | The winning pill is checked on "gaps:" (36.98); nothing of the answer leaves before the bead's light takes it (39.90 to 40.20); complete from 37.79, for 2.1 s | 1j, 1k |
| 2, the size of the evidence | Gap numbers, letters, names, counts, ruler labels and the sweep's counter are 48 px; nothing in the film is under 30 px; chapter 3 stands on seventeen rows and 7b's replay is cut. One place is 44 px, and § Type says why | § Type; 6f to 7l, 8b to 8h, 9c to 9l, 12b to 12f; `board-geom.py` fails on any type under 30 px |
| 3, 8i | The chart is on screen once and shrinks once (270.94 to 271.54); the second miniature is built in place (272.22 to 273.40); rows land at 271.54 and 273.52 | 8i; HANDOFFS § Chapter 4 |
| 4, 9b to 9e | The chart lands across the frame's middle at 1.15x with a ruler and a ladder in its left margin (83 % of the width, 39 % of the height); the board opens under it as it rises (315.92) | 9b to 9f; § Camera plan, the fill table |
| 5, 9l to 9m | The second tune clears under the sound's first C (342.60); the fifth's pair lands in the sound's own quiet (344.15); the label stands against its bracket from 345.50 to 347.90, 2.4 s; the octave waits for "octave:" (348.40) | 9l, 9m, 9n |
| 6, type in flight | Each travelling number has a route through an empty lane, checked along its length; "P5 · 7" stays on its ruler, and a short stem ties the ruler to the board | 6g, 6h, 9f; `board-geom.py` (flights) |
| 7, 6i | The ten other numbers land under `semitone`'s second note (155.40, 156.25); under Merc's rule only the letters, three words and the tally land | 6h, 6i |
| 8, 4a | Tavi turns to the voice; the staircase rises on "Lesson 4:" (from 54.20), "D" lands on "D" (55.52), the question on "which" (56.32), the "?" on "mee?" (57.09) | 4a |
| 9, 3a to 3c | The pull starts from 1.5x with all seven places in frame; the three labels hold through "two different notes." and leave 53.20 to 53.50 | 3a, 3c; HANDOFFS § Framings |
| 10, the recap | The question is a line over a chart at 1.12x (68 % by 82 %); "2 intervals changed" lands on "No:" (478.42); the traded numbers keep chapter 4's stacking | 12a to 12f |
| 11, the tease | The column is 360 px wide on the left third with the words beside it; the hook holds to the last 0.3 s before the cut | 13a, 13b |
| 12, frame 0 | Lesson 5's seven beads as filled chrome beads, no line, no arrows; HANDOFFS lists all five differences from Lesson 5's last frame | 1a; HANDOFFS § Carried from Lesson 5 |
| 13, the 12 px rule | Every still is checked by script, type in flight and echo rings included; each failure the critic named is moved; tile outlines and the counter's tab are gone | § Build checks, "Clearances"; `board-geom.py` |
| 14, 7l | All seven letters turn over together in 0.2 s; the line rests 0.5 s on E (217.90 to 218.40) | 7l |
| 15, the practise card | Address, then the range note (496.30), then "then tap Interval Trainer" (497.20), then the care line (497.80); the first-visit line is gone | 12i, 14 |
| 16, the turn's left column | The block closes up before the push (381.20 to 381.95): title, status list, stop line, doctor lines | 10g; HANDOFFS § The guide and the turn |
| 17, 11j's label | It lands in the place "Nothing listens" left, after the status list has gone with the sweep (430.74); HANDOFFS has its entry | 11g, 11j |
| 18, chapter 2's holes | Band 2's rows and the specimen's rows are on screen from 112.50; the specimen stays unlit until the leap is measured (141.66) | 6b, 6c, 6e |
| Small ones | The chip "interval" on its own word (117.30); the counts standing dim from 302.24; lit states for the swap's shared notes; the reading mark built into `rest`; the sweep parked from "Get ready"; echo rings only where nothing stands near; type inside x 120 to 1800; chapter cards at one size; "an octave · 12" on the tease's first octave | 6c, 9c, 8f, 8h, 11e, 11b, § Type, 13a |
| The director's calls 38 to 47 | No first-visit line (38, 43); the card's path kept (39); 48 px and seventeen rows (40); the recall asked from off screen with the critic's keying (41); frame 0's filled beads (42); a second push-and-return at `compare` (44); the tease's hook held through the beat the re-time adds after `o14` (45) | 12i, 14, 4a, 1a, 8f, 8g, 13b |

## The world

Lessons 1 to 5's continuous dark listening room: Obsidian `#0d1117`, three soft radial glows (blue
top-left, violet top-right, aqua low-left), the faint five-line staves at 3.5 % as the far layer,
seeded dust motes as the near layer and the faint chrome bokeh discs in the under layer, which
part from the world on a push or a pull and brighten while they slide (`L.frameRig`, far, mid and
near at 0.25, 1 and 1.6). Nothing in this film pans. The Mercs are placed in screen space, so no
camera move shifts or scales them.

**The floor runs the full width of the frame whenever a host is on screen** (y 840, the room's own
floor with each host's wet reflection at 16 %), in screen space with the hosts. No type stands
within 12 px of it.

**The hosts are on screen from frame 0 to the hook, and from 0:52 to the end; they enter twice.**
Both watch the cold open from the corners at 300 px, slide out at the hook, are absent through the
title and the promise, and come back by two floor-level leaps from opposite edges, Tavi from the
right before the recall's question (52.39) and Merc from the left in its pause (58.65). From then
on they never leave: they stand in their corners and change size in place when a diagram needs
the room (240 px under chapters 2 to 5's dense diagrams, 300 again from the octave they sing, 400
on the end card), and Merc crosses the floor once, in two hops in the recap's silent break (485.70
to 486.88), to stand clear of the end card's left third. No host falls from the top of the frame,
and no entrance repeats.

The film's objects (HANDOFFS § World):

- **The tune chart**, the persistent actor (§ Persistent actors): the first line of "Twinkle,
  Twinkle" as seven beads on faint semitone rows, joined by a line, pitch as height. One drawing
  placed by a scale and an offset, so it can grow, shrink and move without its line ever changing
  shape.
- **The specimen** (chapter 2): two notes of the tune drawn large on ten rows of their own, so a
  gap's rows can be counted. Its rows stand at the right of the frame for the whole chapter.
- **The ruler and its ladder** (chapters 2 and 5): a measure up a gap with the letters it passes
  standing at their own rows, bare type with no tiles.
- **The staircase on D** (the recall): Lesson 4's drawing, on this chart's rows.
- **The anchor board** (chapter 5) and **the mix-up card** (chapter 4): frame-fixed cards that
  grow a row at a time.
- **The guide** (the turn): thirteen rows and an amber path, the app's canvas colours.
- **The column** (the tease): two octaves of rows, with no names on it.

**The bottom 17 % is the caption band**: nothing essential below y 896 in any shot, and no type
below y 828 (the floor's rule is the tighter one). Delivery as Lessons 1 to 5: a clean master plus
SRT and VTT from `cues.json`, never burned in.

**Motion with the sound off.** Every span longer than about 0.5 s has something that moves or
changes: a host who talks or sings, a line drawing on, an object moving, a label landing or
leaving, a counted pulse (§ Type), or a camera move while content travels at least about 8 px a
second. A breathing glow and the near dust do not count. **Every hold of 0.3 s or more falls in a
pause of the script** (`predict`, `q-jumps`, `rest` and the rest), and every pause has the hosts'
idle under it and one thing of its own that moves (a ring timer, the sweep, the reading mark, the
cards' drift). The two spans with no host on screen (S2, S3) carry a lead move under their
events.

## Camera plan

Each move has one job and lands before the change it goes for. Moves in brackets are object
moves: the camera stays still and the object moves (the room does not part). Numbers in HANDOFFS
§ Framings and § Camera moves.

**The rule** (Lesson 5's, from its critics): at most two moves leave a framing and come straight
back to it. This film has two, and they are the same move: a slow push while the viewer listens
and compares, in chapter 2 (`lines-c`) and in chapter 4 (`compare`). Every other move that leaves
F0 either does not return (the cold open's push goes on into the bead; the promise's pull arrives
at F0; the end card) or returns by a **matched cut** (the turn's push, at `recap`). Chapters 1, 3
and 5 are shot from F0 with a still camera on purpose: the film's subject is an object that
slides against rows that stay put, and a moving camera would hide exactly that. Their layout
changes are object moves.

| Time (board)    | Move                                                        | From, to           | For                                                               | How it returns |
| --------------- | ----------------------------------------------------------- | ------------------ | ----------------------------------------------------------------- | -------------- |
| 12.20-14.40     | push in (power2.inOut)                                      | F0 to F-lift       | "Let's change every one and listen": the experiment gets the frame, before its predict | does not: it goes on into the bead |
| 39.90-40.60     | through an object: into the moved line's first bead (log scale) | F-lift to F-bead | into the title, through the note the tune starts on (the film's one signature move) | does not: the bead becomes the title bead |
| 40.70           | cut                                                         | the title's zoom   | series identity                                                   | - |
| 44.60-52.40     | pull out (sine.inOut)                                       | F-start (1.5x) to F0 | from the tune's line, all seven notes in frame, to the whole chart: the promise | does not: F0 is where the film lives |
| (75.40-76.60)   | the chart grows from P0 to P1, 1.2x (object)                | F0                 | "a chart like MercuryPitch's": the line gets the frame            | - |
| (112.50-113.70) | the chart shrinks to band 1, 0.75x (object)                 | F0                 | room for the second line and the specimen                         | - |
| 127.56-135.56   | slow push in, 6 % (`L.steady(8)`)                           | F0 to F-two        | listen and count: attention closes in while the two lines sound   | **push-and-return 1** |
| 137.62-138.82   | pull out (power2.inOut)                                     | F-two to F0        | "One.": the answer, and room for what measures it                 | (the return of 1) |
| (166.85-167.85) | band 1 grows into the tall chart at P7 (object)             | F0                 | seventeen rows: room to slide up four and down seven              | - |
| (180.40-183.97, 198.28-200.08, 217.30-219.00) | **the line slides** up four, down seven, and home by two visits (object) | F0 | signature 2 | - |
| (226.60-227.60) | the chart settles at P8: three rows go, two come, the line slides 90 px down (object) | F0 | the swap needs three strips under it, at the same size | - |
| 246.51-255.11   | slow push in, 6 % (`L.steady(8.6)`)                         | F0 to F-swap       | listen and compare: the tune, then the swap                       | **push-and-return 2** |
| 255.15-255.95   | pull out (power2.inOut)                                     | F-swap to F0       | "It changes:": the answer, and the pills that asked                | (the return of 2) |
| (270.94-271.54) | the chart shrinks into the mix-up card's first miniature (object) | F0           | the evidence takes its place in the argument                      | - |
| (295.20-296.40) | miniature 1 grows back into the chart at P5a, 1.15x (object) | F0                | the tune comes back out of the argument                           | - |
| (315.92-316.72) | the chart rises 80 px to P5b (object)                       | F0                 | the board opens in the room it leaves                             | - |
| (347.90-348.40) | the rows shrink to P5c and gain three below (object)        | F0                 | twelve rows for the octave                                        | - |
| (357.25-358.45) | the chart's rows glide right and shrink into the guide (object) | F0             | the chart becomes the thing the viewer sings with                 | - |
| 382.50-383.70   | push in (power2.inOut)                                      | F0 to F-turn (1.2x) | the viewer's turn gets the frame; landed 0.53 s before `sing-d`  | matched cut at `recap` (442.66): the guide's rows keep their pixels |
| (442.80-444.00) | the rows grow leftward into the recap chart (object)        | F0                 | the chart takes the frame under its question                      | - |
| 524.44-530.64   | slow push in, 3 % (sine.inOut)                              | F0 to F-end        | the end card breathes to the last frame                           | does not: the film ends |

No two neighbouring scenes use the same camera move, and every push goes onto one thing (the
experiment, the first bead, the two lines being counted, the two tunes being compared, the
guide). The longest stretch with a still camera is 127 s (255.95 to 382.50; v1 held F0 for 4 min 43 s
with one push). F0 holds about 76 % of the film's time; it frames nine different subjects (the staircase, the
chart at four sizes, the two bands with the specimen, the mix-up card, the chart over the board,
the care block beside the guide, the recap, the cards, the column).

**The framings** (what each holds is in HANDOFFS § Framings; `x' = s x + ox`, `y' = s y + oy`):

| Framing | s | ox | oy | About | Used |
| ------- | - | -- | -- | ----- | ---- |
| F0 | 1 | 0 | 0 | - | most shots |
| F-lift | 1.2 | -184 | -104 | world (920, 520), the cold open's figure | 14.40 to 39.90 |
| F-bead | 2.4 | -48 | -816 | the first bead, world (420, 565), to the frame's centre | 40.60 |
| F-start | 1.5 | -300 | -215 | the promise's first bead, world (420, 610), to screen (330, 700); the seventh at (1770, 385) | 44.30 to 44.60 |
| F-two | 1.06 | -42.8 | -28.6 | the two bands' middle, world (713, 477) | 135.56 to 137.62 |
| F-swap | 1.06 | -51.6 | -49.2 | world (860, 820): the strips' foot holds and the chart opens upward | 255.11 to 255.15 |
| F-turn | 1.2 | -168 | -90 | world (840, 450): the guide to x 1032 to 1800, y 150 to 524 | 383.70 to 442.66 |
| F-end | 1.03 | -28.8 | -16.2 | the frame's centre | 530.64 |

**The lead subject fills the frame in every feature beat**, measured as its box against the frame's
width and against the 896 px above the caption band (`python3 -I tools/board-geom.py --fill`
prints this table from the boxes the checks use):

| Beat | Subject | Box on screen | Of the width, of the height |
| ---- | ------- | ------------- | --------------------------- |
| 1f, the lift (F-lift) | the two lines on their rows | 1392 x 576 | 72 %, 64 % |
| 4, the recall | the staircase with its question | 952 x 577 | 50 %, 64 % |
| 5e to 5h, the marks and the trace (P1) | the chart and its strip | 1392 x 629 | 72 %, 70 % |
| 6c to 6i, the count and the three gaps | the two bands with the specimen | 1450 x 680 | 76 %, 76 % |
| 7e to 7h, the slides | the tall chart and its strips | 1160 x 661 | 60 %, 74 % |
| 8c to 8h, the swap | the chart and its three strips | 1160 x 645 | 60 %, 72 % |
| 8i to 8k, the mix-up card | five rows and two miniatures | 1340 x 656 | 70 %, 73 % |
| 9c to 9e, the letters counted (P5a) | the band of rows with its ruler, ladder and labels | 1600 x 345 | 83 %, 39 % |
| 9f to 9n, the names | the band of rows over the board | 1600 x 637 | 83 %, 71 % |
| 10b to 10g, the task and the care (F0) | the care block beside the guide | 1380 x 701 | 72 %, 78 % |
| 11a to 11g, the turn (F-turn) | the guide and its lines, beside the block | 905 x 585 | 47 %, 65 % |
| 12a to 12f, the recap | the chart under its question | 1299 x 736 | 68 %, 82 % |
| 12h to 12k, the cards | three cards | 1560 x 652 | 81 %, 73 % |
| 13, the tease | the column with its bracket, beside the hook | 1296 x 556 | 68 %, 62 % |

Three rows are under 60 % one way, each for a reason the board can state. **The recall** is a
staircase eight stairs wide, as Lesson 4 drew it, between two hosts at 300 px. **9c to 9e** is a
band ten rows high because the tune spans ten rows; at 1.15x it is the widest the frame takes
(the rows must hold the second tune's eight notes, and at the critic's 1.25x they would run 99 px
into Tavi's keep-out), and it stands in the frame's middle with its labels inside it, so the dark
is split above and below, not left as one empty half. **The turn's guide** has the right half of
the frame by design: the left half is the care, which must stay readable through both of the
viewer's lines; with the closed block the two halves together fill 1540 x 636 (80 %, 71 %).

## Persistent actors

1. **The tune chart.** One object the whole way. Frame 0 shows it as Lesson 5's film left it:
   seven chrome beads, and a dashed copy six rows up with a "?". In the cold open its line is
   drawn by the tune itself, lifts off its rows, slides into the dashed copy and is sung again;
   the camera passes into its first bead, the note it starts on, which becomes the title's bead
   and lands as the first bead of the promise. In the recall its rows carry Lesson 4's staircase.
   In chapter 1 it grows, its six moves get their marks and one stroke traces its shape. In
   chapter 2 it shrinks to a band, the second line joins it and every gap gets its number, three
   of them measured large beside it. In chapter 3 it stands tall, lifts and slides up four and
   down seven while the numbers under it stay and the letters change. In chapter 4 a dashed copy
   with two gaps traded sits on it, and it shrinks once into the mix-up card's evidence. In
   chapter 5 it comes back out of that card, its leap is measured in letters and in rows on a
   ruler, and the anchor board opens under it. In the turn its rows become the guide. In the
   recap it answers all three questions. Every change happens on screen, never under a chapter
   card; across a cut it keeps its pixels.
2. **The ghost on C.** Wherever the line has been lifted, a faint chrome ghost stays where it
   stood, so "the same shape, somewhere else" is always two things on screen at once: the cold
   open (from 22.72), chapter 3 (180.40 to 219.00), chapter 4's replay (269.27), the recap's
   first card.
3. **The gap numbers.** Landed one at a time in chapter 2, carried under the tall chart in chapter
   3, traded in chapter 4, gold in the recap, 48 px wherever they stand. They are the only thing
   gold ever touches after the cold open.
4. **Tavi's dashes.** Every guess she makes is dashed ink-2 with a "?": the copy in frame 0, "a
   different tune?", her up-or-down arrows, the swapped version, "not a list of notes" until Merc
   says "Right.", "narrower?", "a leap?".

## Signature moments

1. **The lift** (1f, and what it leads to in 1g to 1j). For a second and a half nobody speaks and
   nothing sounds. The tune's line comes off its rows, with a shadow under it, rises six rows
   without bending, and settles exactly into the dashed outline that has been waiting above it
   since the last film; a faint copy stays where it was. Then it is sung from there: each of the
   seven notes is tied to the old one below it and marked as different, and it is still the tune.
2. **The numbers hold** (7e to 7h). The line stands on a tall chart with a letter under every
   note and a number under every gap, both large enough to read on a phone. It lifts and goes up
   four rows; the seven letters turn over and the six numbers light gold, unchanged. It goes down
   seven rows, past where it began; the letters turn over again, and the same six numbers light.
3. **Same shape, another tune** (8c to 8h). A dashed line is laid over the tune: five of its notes
   sit exactly on the tune's, two sit lower, and every up, down and repeat under the two is the
   same word. Only two numbers have changed places. Sung straight after the tune, while the
   camera closes in, it is some other tune.

## Codes

- **Notes** (the series code, MASTER-PLAN § 5; BRIEF § Brand): chrome `#c3ccd6` is a note of the
  tune and every mark; blue `#58a6ff` lights a bead while Merc sings it, orange `#ff7448` while
  Tavi does; ink `#e6edf3` labels; ink-2 `#a8b3bf` secondary labels and lines not yet said; aqua
  `#2dd4bf` only the chapter cards' numerals. Never `#6e7681` for text. A bead is lit only while
  its note sounds, so the same line can be sung again and seen again. **A lit bead is its fill
  in the singer's colour and a soft halo that reaches 12 px past its edge**; nothing else leaves
  it, so 12 px of clearance from a bead clears its light too.
- **The swapped version's notes** (8f, 8h): the five it shares with the tune light as the tune's
  own beads do, blue, and their dashed rings brighten to ink while they sound; its own two fill
  blue inside their dashes.
- **Gold `#ffd84d` marks one thing, the gaps that stay**: the six paired segments in the cold
  open, where the chart has no numbers yet (1j); the six gap numbers at each landing in chapter 3
  and on "every interval" (7e, 7g, 7h); the numbers and segments of recap card 1 (12b). It is
  never on a bead, a letter, a name or the guide.
- **Tavi's guesses and the contrast case** are dashed ink-2 (`L.GUESS`: 3 px, dash 10, gap 8;
  dash 7 6 on a bead) with a "?". Nothing else is dashed, with one exception that belongs to the
  app: on the viewer's turn the guide's path is a dashed chrome outline with no "?", as the app's
  guide draws it (Lesson 2 DECISIONS 68). The recap's third answer is dashed with no "?": by then
  it is an answer.
- **The guide** takes the app's canvas set: target amber `#f59e0b` for the hosts' path, plain
  chrome on the viewer's turn. Violet, the singer's colour there, is never drawn: this film has
  no singer's line. No mint: nothing is ever "in the band" here.
- **Step, leap and same are words**, never a colour: the chips "step" and "leap" (two of the four
  words), and "same".
- **A pitch is never a size.** Notes differ by row; every bead on a chart is the same size as its
  neighbours. When a chart changes size, all of it does, on screen, by an object move.
- **A slide is silent, and rigid**: no bead lights during one, and the line and its beads move as
  one group (HANDOFFS § The tune chart, the lift).
- **No tag is needed**: every line on a chart is drawn from the same numbers its sound is
  synthesised from (FACTS 82), so nothing here is an illustration of a recording. The staircase,
  the keys of the mix-up card and the column are drawings with no claim on them (FACTS § 4).
- Every coloured thing also has a label or a word.

## Type

As Lessons 1 to 5. Kickers JetBrains Mono 500 30 px, uppercase, tracking .18em, ink-2, at
(120, 110), landing with an act's first line after its card and leaving at the end of its second
line. Big ideas Instrument Serif italic, 48 to 170 px. Numbers Outfit 600 tabular. Diagram labels
Outfit 600. On-screen text is a label, a number or a key term, never a narrated sentence, except
the hook, the care lines (the comfort line, the stop line, the doctor lines), the feel lines and
the practise cards' lines, carried word for word (BRIEF).

**Sizes.** The lesson's evidence is **48 px on screen** (MASTER-PLAN § 5): the gap numbers in
chapters 2, 3 and 4 and in the recap; the letters and the do-re-mi names under the tall chart;
the letters and counts of every ladder; the staircase's names and letters; "+4"; "P5 · 7" and
"P4 · 5" on their rulers; the sweep's counter. A number being measured in the specimen is 64 px.
**One place is 44 px, because 48 does not fit**: the guide's six names and the two voices' lines
("do = D3 · Merc", "do = D4 · Tavi") while the guide shares the frame with the care block at F0
(358.45 to 382.50, 24 s). They are world type and grow with the push to 53 px for the whole of
the turn; set to 48 px at F0 they would be 58 px after it, where Tavi's line with "an octave up"
beside it would run under her sound arcs, and the names' two columns could not clear both each
other and the feel block's lines by 12 px. **Nothing in the film is under 30 px.** At 30 px:
kickers, the syllables, legends and definitions, chips, capsules and their lines, the comfort
check's conditions, the three ways, the notes on the cards, and the doctor lines in their small
form (Inter 30); the doctor lines at full size are Inter 40. Everything else is 32 to 44 px.

World labels (anything that names a part of a drawing) ride the camera and every object move and
scale with it; frame-fixed type (kickers, chapter cards, pills, the hook, the cards, the care and
feel blocks) never scales and never rides a move. A world label that changes size (the promise's
three, from 1.5x; the guide's, to 1.2x) is rasterised at its largest size (HANDOFFS § Shared
formulas, Moving type).

**Chapter cards** are Lesson 1's, as Lesson 5's, **all five at one size**: the numeral in aqua
(Instrument Serif italic 250 px) beside the title in chrome serif italic 140 px, the longest
("04 Is it the ups and downs?") about 1,590 px wide, centred on baseline y 480, in from act +
0.22 (0.85 s, expo.out), breathing from scale 1 to 1.03, leaving up fast (0.38 s, power3.in)
0.1 s before the act's first line, over the diagram dimmed to 25 % with its labels hidden. Five
numbered cards ("01 The shape of a tune", "02 How far: intervals", "03 Slide the whole tune",
"04 Is it the ups and downs?", "05 Names for the distances") and "Sing it" with no numeral, at
170 px; the recap and "Next time" are kickers only ("QUICK CHECK", "NEXT TIME"). A diagram never
changes shape under a card: what a chapter replaces stays, dimmed, under its card and gives way
on the chapter's first line, and what was hidden under a card leaves from hidden, never coming
back to full only to go.

**The four words** ("interval", "step", "leap", "transpose") land once, as Merc names them in the
recall (4d), and leave with that scene. Each comes back as the same chip, lit, in its own chapter,
beside the thing it names, on the word itself: "interval" over the specimen on "interval."
(6c, 117.30), "step" and "leap" on a step and on the leap of the two lines (6i, 156.66 and
163.21), "transpose" beside the chart that has just moved twice (7j, 205.69) and again inside the
guide when the viewer has done it (11j, 440.31). Nothing parks at the frame's top edge.

**Staging (the 0.4 s rule).** No two separate labels land within 0.4 s of each other anywhere in
the film. A label that is part of an object landing with it (a pill's text, a chip's word, a
stair's name, a ladder's letters and counts, a bracket's number) counts as that object; a label
switch counts as a landing; a chip, a status line or a count lighting, a pulse or a glow does
not; a number that travels to its place has landed where it started. Leaving is not landing, but
nothing lands where something else is still leaving. `tools/board-sweep.py` holds every landing
(192) and § Build checks lists every pair under 0.6 s, all at 0.40 s or more.

**Lines not yet said.** A block of lines that is on screen before the voice reaches it stands at
ink-2 and lights to ink line by line (or part by part) as each is said, 0.3 s linear, and stays
lit: the board's rows, the ladders' letters and counts, the three ways to sing, the status list,
the Interval Trainer card's sentence, the rest card's two lines. Lines the voice never says (the
comfort check's conditions, the doctor lines small, the cards' notes) stay at ink-2; the doctor
lines at full size are ink.

**Timing of text and marks**: unless a row says otherwise, a label fades in over 0.2 s from its
word and out over 0.2 s, **linear** (every fade under 0.3 s is linear, never eased); "up fast" is
0.3 s, power3.in, rising 16 px. A replacement label slides the old one up 12 px as it fades and
the new one in from 12 px below, 0.25 s. Slow-moving type is drawn in a composited layer at
sub-pixel positions (HANDOFFS § Shared formulas, Moving type).

**Counted pulses** (Lesson 2's, measured): a label of 48 px or more scales 1.2 about its own left
baseline, up over 0.15 s and back over 0.6 s; a pill or chip scales 1.08; a bead scales 1.2;
smaller type lights from ink-2 to ink and back. **An echo ring** (2 px chrome growing from a
bead's edge to twice its radius as it fades over 0.5 s) is used only where nothing stands within
its reach: on the two tunes of the cold open and its two first beads (1a, 1g, 1i), on the bead
that lands in the promise (3a) and on the column's top bead (13b). On a chart with strips or
labels under its beads there are none. Glows are accents and never stand in for motion.

**Clearances.** No type within 12 px of the floor, of any stroke (a line, a bead, a bracket, an
arrow, a capsule, a panel's edge) or of other type, on any frame, moves included; type inside a
capsule, a chip or a panel stands 12 px or more inside it. All type stays inside x 120 to 1800.
The chart's faint rows are ground, not strokes. Several lines of one text (the comfort line, the
stop line, the doctor lines, a card's note) are one object with its own leading. Letters and
counts are bare type: no tile outlines, and no tab on the sweep's counter. A plate, where one is
needed (the seven "≠" on their arrows), is its text box plus 4 px (HANDOFFS § Shared formulas,
Plates). **Contrast**: dim strokes and fills, never labels; every settled label stays at 4.5:1 or
better (ink on the ground 16.0:1, ink-2 8.9:1), and a label whose group dims is hidden while it
is dim.

## Scene table (for `tools/gen-root.py`; its table is unchanged)

| Scene         | First cue | Title                                       | Starts (board) | Length  | Builder |
| ------------- | --------- | ------------------------------------------- | -------------- | ------- | ------- |
| s01-cold-open | (film 0)  | Cold open: one tune, then every note moved  | 0:00.0         | 40.70 s | A       |
| s02-title     | title     | Title                                       | 0:40.7         | 3.60 s  | A       |
| s03-promise   | b4        | The promise                                 | 0:44.3         | 9.47 s  | A       |
| s04-recall    | b4a       | From Lesson 4: the names move with home     | 0:53.8         | 17.21 s | A       |
| s05-shape     | act1      | What shape is a tune?                       | 1:11.0         | 39.15 s | B       |
| s06-far       | act2      | How far apart are the notes?                | 1:50.1         | 54.37 s | B       |
| s07-slide     | act3      | Slide the whole tune                        | 2:44.5         | 59.72 s | B       |
| s08-swap      | act4      | Is it the ups and downs?                    | 3:44.2         | 68.62 s | C       |
| s09-names     | act5      | Names for the distances                     | 4:52.8         | 60.81 s | C       |
| s10-sing      | sing      | Sing it: listen along if you need to        | 5:53.6         | 30.59 s | D       |
| s11-your-turn | sing-d    | Your turn: one line, two starting notes     | 6:24.2         | 58.43 s | D       |
| s12-recap     | recap     | Quick check and practise                    | 7:22.7         | 72.48 s | E       |
| s13-next      | next      | Next time                                   | 8:35.1         | 9.31 s  | E       |
| s14-end       | end       | End card                                    | 8:44.4         | 6.20 s  | E       |

Fourteen compositions, one composition a scene; `assets/scenes.js` and the root already hold this
table (the script's last round left it so), and neither v1 nor v2 changes it. Cuts on `act1` to
`act5`, `sing`, `recap` and `next` land 0.15 s before the mark, as `gen-root.py` does. Groups: A
s01 to s04, B s05 to s07, C s08 and s09, D s10 and s11, E s12 to s14 (HANDOFFS names every
cross-group frame). One cut is a matched cut that ends a push (`recap`). What each cut carries:

| Cut | At | Carries |
| --- | -- | ------- |
| S1 to S2 | 40.70 | the full-frame chrome field the first bead grew into |
| S2 to S3 | 44.30 | the title's bead, in flight to the tune's first place |
| S3 to S4 | 53.77 | the chart's rows with its line; Tavi, landed |
| S4 to S5 | 70.98 | the chart's rows with the staircase on D; the four words |
| S5 to S6 | 110.13 | the chart at 1.2x with its line, its marks and "how far?" |
| S6 to S7 | 164.50 | the two bands, their thirteen numbers, the specimen |
| S7 to S8 | 224.21 | the tall chart, the line home on C, its three strips |
| S8 to S9 | 292.83 | the mix-up card, with the tune in its first miniature |
| S9 to S10 | 353.64 | the chart's thirteen rows with the octave; the board |
| S10 to S11 | 384.23 | the guide and its amber path at F-turn; the closed block on the left |
| S11 to S12 | 442.66 | the guide's empty rows, on F-turn's pixels (matched cut) |
| S12 to S13 | 515.13 | two beads from the Leap card's glyph, in flight to the column |
| S13 to S14 | 524.44 | the column, in flight on its shrink |

YouTube chapters (each over 10 s; board starts): One tune, every note moved (0:00), From Lesson 4
(0:54), The shape of a tune (1:11), How far: intervals (1:50), Slide the whole tune (2:45), Is it
the ups and downs? (3:44), Names for the distances (4:53), Sing it (5:54), Your turn (6:24), Quick
check (7:23), Practise it (8:07), Next time (8:35).

## Shots

Shot line: size · angle · lens · move · light · composition · time · out, in the vocabulary of
the motion-designer skill's `references/shot-grammar.md`. Every shot is eye level, 50 mm
equivalent, real time and lit by the palette unless its line says otherwise ("as above" repeats
the line before). "Out" says how the shot leaves; "Carried" names what the next shot picks up.
Times are the board clock's; the cue in brackets heads each row, and a word in quotation marks
with a time is the word a builder keys to.

### Cold open, title, promise and recall [A]

World positions are F0 pixels; HANDOFFS § Framings maps them to the screen in each framing.

| #   | Time (cues) | Shot line | On screen | For | Out | Carried |
| --- | ----------- | --------- | --------- | --- | --- | ------- |
| 1a  | 0.00-4.60 (`open`, `line-c`) | MWS two-shot · eye level · 50 mm · F0, static · a soft key glow behind each host; blue the only colour on the chart · centre symmetry: the figure x 340 to 1500, y 280 to 760, Merc (110, 840) and Tavi (1800, 840) at 300, both turned toward it · real time · continuous | **Frame 0 is finished, and it is Lesson 5's tease figure on its own pixels**: sixteen faint semitone rows; seven filled chrome beads, the first line of "Twinkle, Twinkle" from C, with no line between them, no arrows, no names and no numbers; six rows up, the same seven as dashed ink-2 outlines, and their "?" right of the last; kicker "FIND YOUR PITCH · LESSON 06" (leaves 4.40 to 4.60). The top band is clear: the hook is Tavi's to ask. From `line-c` (0.60) Merc sings the line (sound arcs on) and the tune draws its own line: each bead lights blue on its note's onset (0.60, 1.10, 1.60, 2.10, 2.60, 3.10, 3.60) with one echo ring, and goes back to chrome when its note ends; a chrome line runs from each bead to the next while the note lasts, arriving on the next onset. At 4.60 the seven beads are one object, joined by a line. Tavi idles, turned to it, no arcs | A sound becomes a line, by 1 s; the last film's picture, picked up where it stopped | continuous | The tune line; the dashed copy and its "?" |
| 1b  | 4.90-8.08 (`b1`) | as above | Merc talks, Tavi listens (turned to him). On "move" (5.53) seven thin chrome arrows rise, one after another (0.08 s apart), from each bead up to its dashed copy, as they rose in Lesson 5's last scene; on "six" (6.83) "+6 semitones" lands right of the last arrow (x 1424, baseline 455) | Every note will move, and by how much | continuous | Arrows, "+6 semitones" |
| 1c  | 8.28-11.82 (`o1`) | as above | Tavi talks, Merc listens. On "every note" (8.59) a light runs along the tune line, left to right (0.6 s). On "different" (10.88) her guess lands in words above the copy's low beads, "a different tune?" (ink-2, over a dashed underline; x 352, baseline 345); on "tune?" (11.30) the copy's "?" scales 1.2 (counted) | The misconception, voiced as a sincere guess (FACTS 84) | continuous | Her guess, beside the copy it is about |
| 1d  | 12.12-20.37 (`b2`) | **push in (12.20 to 14.40, power2.inOut) from F0 to F-lift, 1.2x about the figure's middle**: the rows grow to x 224 to 1616, y 232 to 808, the staves and bokeh parting behind; the hosts hold their corners in screen space · it lands 0.35 s before "What" (14.75) and does not come back | Merc talks. Nothing lands during the push; the arrows, "+6 semitones" and her guess ride it. On "C:" (16.70) a light runs along the line on C. On "some" (17.66) the pill "Some of the notes" lands under the line's high notes (x 680 to 1000, centred y 646) and on "notes," (18.08) the seven beads scale 1.2 once; on "the" before "gaps" (18.95) the pill "The gaps between the notes" lands under it (centred y 716), and on "gaps" (19.13) the six stretches of line between the beads brighten once to ink and back (0.7 s), so a muted viewer sees what a gap is. Each pill scales 1.08 once as it lands | The experiment gets the frame; the page's predict, aloud, by 0:20 | continuous | Two pills |
| 1e  | 20.72-22.72 (`predict`) | MWS · F-lift, static · both hosts idle, turned toward the pills | A ring timer draws round a small dot right of the first pill, (1040, 646), over the 2.0 s; room tone only, no pad (FACTS 83); the "?" breathes (an accent) | The viewer predicts | continuous | Pills, the whole figure at rest |
| 1f  | 22.72-24.12 (`lift`) **signature 1** | as above · nobody speaks, nothing sounds, the hosts idle | Her guess fades (22.72 to 22.92). **The tune line lifts off its rows** (22.72 to 22.97): a soft shadow opens under the line and its seven beads, the rows dim to 55 %, and a faint chrome ghost appears where it stands. **It rises six rows as one rigid thing** (22.97 to 23.77, power2.inOut; 216 px on screen), along the seven arrows. **It settles into the dashed copy** (23.77 to 24.12): the shadow closes, the rows come back, the dashed outlines vanish under the beads that fill them (23.70 to 23.90). The copy's "?" stays where it was. Nothing else on screen moves | The line keeps its shape and leaves its notes: the move the last film left as a "?" | continuous | The moved line; the ghost on C; the "?" |
| 1g  | 24.22-28.22 (`line-fs`) | as above · Merc sings, Tavi idles | Merc sings it from F♯ (arcs on): each bead of the moved line lights blue on its onset (24.22, 24.72, 25.22, 25.72, 26.22, 26.72, 27.22) with an echo ring, and goes back to chrome. The ghost on C does not light | Heard: it is still the tune | continuous | Both lines |
| 1h  | 28.57-30.20 (`b3`) | as above | Merc talks. On "Not" (28.59) a "≠" lands on the middle of each arrow, between a ghost bead and the moved bead above it, left to right (0.06 s apart; each on a plate); on "matches." (29.43) "no note the same" lands where her guess stood (x 238, baseline 310 on screen) | Not one of the seven notes is shared (FACTS 36), and nothing yet says what is | continuous | Seven "≠", "no note the same" |
| 1i  | 30.50-36.44 (`o2`) | as above | Tavi asks; Merc listens. "+6 semitones" leaves up fast (30.50 to 30.80). On "why" (30.79) the copy's "?" scales 1.2 and the hook's first line lands top centre, on the pixels Lesson 5's film ended it on: 'Why can you start "Twinkle, Twinkle" on any note' (serif italic 60, baseline 130); the "?" has become a sentence and leaves (31.11 to 31.41). On "any" (33.51) the ghost's first bead scales 1.2 with an echo ring, and on "note" (33.79) the moved line's first bead: two starting notes. On "and" (34.66) the second line lands, "and it is still the same tune?" (baseline 200) | The hook, asked while the question is still open, by 0:36 | continuous | The hook in type |
| 1j  | 36.79-39.10 (`b3a`) | as above | Merc answers. On "gaps:" (36.98) the second pill gets its ink check (drawn on, 0.3 s) and the first dims its stroke: a muted viewer sees which answer it was before anything else moves. From the same word **the six gaps pair up**: the stretch of line between two beads of the ghost and the same stretch of the moved line light gold together, pair after pair (0.1 s apart), and stay lit: six parallel pairs. On "every" (37.59) "every gap the same" lands under "no note the same" (baseline 370 on screen). From 37.79 the answer is complete, and it stands so for 2.1 s | The answer the film goes on to unpack | continuous | Gold pairs, two statements, the checked pill |
| 1k  | 39.10-40.70 (`hook`) | through an object: into the moved line's first bead, F-lift to F-bead (39.90 to 40.60), the camera closing on the note the tune starts on until its light fills the frame · the hosts slide 360 px outward and out of frame (39.50 to 39.95, power2.in) | The pad swells under `hook`. **Nothing of the answer leaves early**: the pills and their ring, the two statements, the "≠", the gold pairs, the ghost and the arrows all hold to 39.90 and go under the bead's light (39.90 to 40.20, linear); the hook's two lines leave up fast as it crosses them (39.95 to 40.25). From 39.90 the first bead grows toward the lens in its own layer, crisp and then defocusing, round about its own centre; a smooth radial chrome field fills the frame at 40.60 (Lesson 2's level, never a white flash) and breathes 2 % to the cut | Into the title, through the starting note | full-frame field | Full-frame field |
| 2   | 40.70-44.30 (`title`) | full-frame type · centre symmetry · slow zoom out 4 % (Lessons 2, 4 and 5's S2) · no hosts | The series' title composition: the field shrinks back into a chrome bead on the middle line of five living staff lines (40.70 to 41.16), the same bead the camera passed into; five quarter notes hop in with the sting's five chimes (40.75 to 41.11), each sending a ripple; "Intervals" (chrome serif italic 170 px, centred, baseline 330) with "the distance between notes" under it (84 px, baseline 440), kicker "LESSON 06" above and "Find Your Pitch" (Outfit 48) below, from 40.96; the notes bob 8 px on a 1.2 s cycle. From 43.12 the type and notes exit up; from 43.42 the staff fades (0.6 s) while the chart's rows fade up under it, already in F-start, and the bead lifts off its line and flies to the tune's first place (43.42 to 44.42, sine.out) | Series identity | continuous across the cut: the bead in flight | The bead, in flight |
| 3a  | 44.30-47.20 (`b4` to "leap,") | MS on the tune's line, opening out: **pull out (44.60 to 52.40, sine.inOut) from F-start (1.5x, all seven places in frame, the first at (330, 700)) to F0**; far, mid and near part the whole way · thirds: the line climbing from the lower left · no hosts | The bead lands on the first place (44.42), sends one echo ring and is the tune's first note; the other six beads and the joining line draw from it, left to right (44.42 to 45.42), every one inside the frame. On "step" (45.71) "step or leap" lands under the line (world x 760, baseline 540; 59 px on screen as it lands); on "step" the small rise between the fourth and fifth beads lights once, and on "leap," (46.34) the big one between the second and third | The promise, part 1, on the object that will teach it | continuous | The line, label 1 |
| 3b  | 47.23-50.20 ("name" to "know,") | as above (the pull goes on) | On "intervals" (47.94) "intervals by tunes you know" lands over the line's high notes (x 700, baseline 250); on "tunes" (48.74) the first four beads light in turn ("twin-kle, twin-kle", 0.12 s apart) and settle | Part 2 | continuous | Labels 1 and 2 |
| 3c  | 50.23-53.77 ("and sing" to the end) | as above; the pull lands at 52.40 · Tavi leaps in from the right edge to (1800, 840) at 300 (from 52.39; in the air 52.54 to 52.97, settled 53.19) | On "one" (50.86) "one phrase · two starting notes" lands under the first label (x 760, baseline 600); on "two" (51.96) a second starting note appears three rows above the first, a ghost bead with a short arrow up to it, and both scale 1.2 once. All three labels and the second start hold while he says "two different notes." (to 53.17) and leave up fast after it (53.20 to 53.50), before the question | Part 3; the chart, whole, at the size the film lives at | cut on `b4a` (53.77) | The chart with its line; Tavi |
| 4a  | 53.77-57.53 (`b4a`) | WS · F0, static · centre: the staircase x 444 to 1396 over the chart's rows; Tavi in her corner, turned to the frame's left, where the voice comes from, then to the stairs as they rise; Merc asks from off screen | Kicker "FROM LESSON 4" from the cut (53.77; leaves at 65.58). The tune line fades (53.80 to 54.10), its rows staying. As he says "Lesson 4:" Lesson 4's staircase rises out of those rows on D, stair after stair (from 54.20, 0.08 s apart, the last up by 55.16), with its names inside (do re mi fa so la ti do). On "D" (55.52) the home mark lands over do's stair with "D" beside it. On "which" (56.32) the question lands under the stairs, "In D major, which note is mi?". On "mee?" (57.09) a "?" lands over the third stair. Something lands on each phrase, so no stretch of the line is a hold | Retrieve Lesson 4, asked afresh (FACTS 85) | continuous | Staircase, question |
| 4b  | 57.88-59.68 (`q0`) | as above · Merc leaps in from the left edge to (110, 840) at 300 (from 58.65; in the air 58.80 to 59.23, settled 59.45) | A ring timer right of the question, (1284, 676), over the 1.8 s; the pad swells; Tavi idles, turned toward the stairs; the third stair's "?" breathes; Merc's leap lands as the ring closes | The viewer answers in their head | continuous | Staircase, question |
| 4c  | 60.03-65.58 (`b5`) | as above | Merc talks. On "F" (60.05) the "?" over the third stair switches to "F♯" and the stair lights; 0.40 s on (60.45, as "sharp." ends) the question switches to the answer, "mi = F♯" (serif italic 64). On "Doh" (61.14) the first stair lights and its "D" scales 1.2; on "ray" (61.90) the second lights and "E" lands over it; on "mee" (62.70) the third scales 1.05 once. On "names" (64.12) "the names move with home" lands under the answer; on "home." (65.05) the home mark over do lights | The answer, on the object that taught it; the idea this lesson widens | continuous | Three lit stairs |
| 4d  | 66.08-70.98 (`b5a`) | as above | The answer's two lines leave up fast (65.70 to 66.00). On "Four" (66.10) "FOUR WORDS YOU'LL MEET" lands under the stairs, and the four words land under it as chips, each on its word: "interval" (67.84), "step" (68.38), "leap" (68.84), "transpose" (69.28), each scaling 1.08 once | The four words, named as they land; none parks | cut on `act1` (70.98) | The rows, the staircase, the four chips (HANDOFFS § S4 to S5) |

### Chapters 1, 2 and 3 [B]

All three at F0 but for the listen in chapter 2. The chart's places (P0, P1, the bands, P7) and
every label are in HANDOFFS § World.

| #   | Time (cues) | Shot line | On screen | For | Out | Carried |
| --- | ----------- | --------- | --------- | --- | --- | ------- |
| 5a  | 70.98-73.33 (`act1`) | full-frame type over the dimmed staircase · F0, static · hosts at 300 in the corners | The staircase dims to 25 % and its names, letters and the four chips hide (71.13 to 71.33); card "01 The shape of a tune" in from 71.35, out 72.85 to 73.23 | Chapter breath | continuous | Rows, stairs (dim) |
| 5b  | 73.33-74.95 (`o4`) | WS · F0, static · centre: the chart at P0 | Kicker "01 · THE SHAPE OF A TUNE" (73.33; leaves at 83.09). Tavi asks. The stairs sink into the rows and are gone (73.33 to 73.83); the tune line comes back on C, its beads fading in as its line draws left to right (73.60 to 74.40) | The chapter's question; the tune takes the chart back | continuous | The chart with its line |
| 5c  | 75.25-83.09 (`b6`) | WS · F0, static · **the chart grows from P0 to P1, 1.2x (75.40 to 76.60, an object move)**: rows x 264 to 1656, y 150 to 726 | Merc talks. On "each" (79.36) the seven beads scale 1.2 in turn, low to high (0.1 s apart). On "height," (80.45) a chrome arrow draws up the rows' left margin with "higher" at its head; on "one" (81.24) a bracket spans one row at the left and "one row = one semitone" lands beside it | "A chart like MercuryPitch's": pitch is height, a row is a semitone | continuous | Chart at P1, two legends |
| 5d  | 83.39-86.52 (`b7`) | as above, static | On "which" (85.18) a light runs along the line (0.6 s) | Set up the listening | continuous | Chart |
| 5e  | 86.87-90.87 (`shape`) | as above · Merc sings, Tavi idles | Merc sings the line again (arcs on); each bead lights blue on its onset. Under each move, as its second note sounds, a mark lands in the strip under the rows, a word with its glyph: "same" (87.37), "up" (87.87), "same" (88.37), "up" (88.87), "same" (89.37), "down" (89.87) | Which way it goes, heard and marked move by move | continuous | Six marks |
| 5f  | 91.22-98.86 (`b8`) | as above | Merc names them: on each word ("Same," 91.23, "up," 91.79, "same," 92.05, "up," 92.78, "same," 93.06, "down." 93.75) its mark lights to full ink and its stretch of line brightens once. On "contour." (98.20) "contour" lands top left inside the rows (serif italic 64, x 360, baseline 262) | The six directions, then their name | continuous | Marks, "contour" |
| 5g  | 99.16-105.44 (`o5`) | as above | Tavi re-explains. On "ups," (100.48) the two "up" marks scale 1.08; on "downs" (101.31) "down"; on "repeats:" (102.16) the three "same". On "a shape" (103.44) **one stroke traces the line**, the way a finger would: a bright ink stroke with a round dot at its head runs from the first bead to the last (103.44 to 104.86) and fades back (0.6 s) | Her own words: a shape you could draw | continuous | The traced shape |
| 5h  | 105.74-110.13 (`b9`) | as above | On "which" (107.08) the label grows to "contour: which way". On "how" (108.78) "how far?" lands beside the big jump, with a measure up the jump's own height: a thin line from the second bead up to the third's row, with nothing on it yet | Contour is not enough: the next question, left open on the leap | cut on `act2` (110.13) | Chart at P1, "how far?" (HANDOFFS § S5 to S6) |
| 6a  | 110.13-112.48 (`act2`) | full-frame type over the dimmed chart · F0, static | The chart dims and its labels hide (110.28 to 110.48); card "02 How far: intervals" in from 110.50, out 112.00 to 112.38 | Chapter breath | continuous | Chart (dim) |
| 6b  | 112.48-114.81 (`o6`) | WS · F0, static · **the chart shrinks to band 1, 0.75x, upper left (112.50 to 113.70, an object move)**; the hosts shrink in place to 240 at the edges (112.48 to 113.18) | Kicker "02 · HOW FAR: INTERVALS" (112.48; leaves at 122.18). Tavi asks. The chart comes back from dim as it moves, its line with it; its upper six rows fade, leaving ten (do to la). Under it a second band of ten empty rows fades in, and right of both the specimen's ten large rows, dim (112.50 to 113.10): the frame's three places are there from the start, so nothing is a hole. Chapter 1's labels left from hidden | Room for a second line and for a close look | continuous | Band 1, band 2's rows, the specimen's rows |
| 6c  | 115.11-122.18 (`b10`) | WS · F0, static · the bands left (x 230 to 1100), the specimen right (x 1180 to 1680) | Merc talks. The leap's two notes grow out of the band into the specimen (115.11 to 115.71), whose rows come up to full: two beads on ten large rows. On "interval." (117.30), its own word, the chip "interval" comes back, lit, over the specimen, with "the distance between two notes" beside it. On "count" (118.61) a measure draws beside the two beads, from the lower note's row up to the upper one's, a tick at every row line (0.7 s); on "one" (120.84) one row of it lights and goes out (0.6 s): one row, one semitone. The leap's rows are not counted here | The word, beside the thing it names; a row is the unit | continuous | Bands, specimen |
| 6d  | 122.53-127.21 (`b11`) | as above | The chip, its definition and the specimen's pair fade (122.20 to 122.50); its rows stay, dim. On "tune's" (123.07) the syllables land under the first line ("Twin-", "kle,", "twin-", "kle,", "lit-", "tle", "star"); on "two" (123.97) the second line draws along the second band, left to right, with its syllables under it ("How", "I", "won-", "der", "what", "you", "are"). On "How" (125.34) "How many big jumps?" lands over the specimen | Both lines, stacked as the words are written; the question before the sound | continuous | Two bands, fourteen beads |
| 6e  | 127.56-137.26 (`lines-c`, `q-jumps`) | WS, closing: **slow push in, 6 % over the 8 s (`L.steady`), F0 to F-two · push-and-return 1, out** · Merc sings, Tavi idles | Merc sings both lines (arcs on); the fourteen beads light blue as they sound, the first line 127.56 to 131.56, the second 131.56 to 135.56. Nothing is labelled and no row of the specimen is lit: the count is the viewer's. `q-jumps`: a ring timer beside the question, (1640, 108), over the 1.5 s; room tone only; the frame holds at F-two | Listen and count | continuous | Two bands |
| 6f  | 137.61-146.04 (`b12`, `fifth`) | **pull out (137.62 to 138.82) to F0 · push-and-return 1, back** · then static | On "One." (137.62) the question switches to "One big jump" and the leap's two beads scale 1.2 (it leaves 139.90 to 140.20). On "twinkle" (139.09) the first two syllables light, on "second," (139.84) the next two. The leap's two notes grow out into the specimen again (140.41 to 141.01); on "leaps" (141.14) the measure draws; on "seven" (141.66) "+7" lands beside it, large, and the seven rows it spans light one by one; on "C" (143.26) "C up to G: 7 semitones" lands under the specimen. `fifth`: Merc sings C, then G; the two beads light in the band and in the specimen together (144.49, 145.24) | The leap, measured row by row, then heard | continuous | "+7" |
| 6g  | 146.39-151.30 (`b13`, `tone`) | WS · F0, static | "+7" travels to its gap under the first line (146.39 to 146.99) by a route that crosses nothing: left out of the specimen, shrinking to the strip's 48 px, down the empty lane between the specimen and the bands, then along the empty strip. The specimen's label leaves and its pair fades. The notes of "lit-tle star" grow out into the specimen (146.90 to 147.50), the higher one first, as it is sung; on "steps" (147.59) their measure draws, two rows; on "two," (148.31) "-2" lands; on "tone." (148.88) "a tone" lands under the specimen. `tone`: A, then G, lit in both places (149.75, 150.50) | A step of two | continuous | "-2" |
| 6h  | 151.65-156.52 (`b14`, `semitone`) | as above | "-2" travels to its gap by the same lane (151.65 to 152.25). The notes of "I won-der" grow out of the second band (152.06 to 152.66); the measure draws, one row; on "one," (153.00) "-1" lands; on "semitone." (153.53) "a semitone". `semitone`: F, then E (154.62, 155.37). Under the second note the first line's other four numbers land in its strip in one run (155.40): 0, 0, +2, 0. "-1" then travels to its gap along the second line's still-empty strip (155.60 to 156.20), and the other six land behind it (156.25): the move between the lines, -2, at the first strip's end, and 0, 0, -2, 0, -2 under the second line. All thirteen are up before the rule is spoken | A step of one; then every move has its number | continuous | Thirteen numbers, the F to E pair |
| 6i  | 156.52-164.50 (`b15`) | as above | Only the letters, three words and the tally land under this line. On "step" (156.66) the chip "step" comes back, lit, over the F to E gap. "a semitone" leaves (157.30); on "next" (157.50) two letters land in the specimen, "F" and "E", each at its bead's row. On "tone." (160.98) "same" lands over the first repeat; at 161.45 the tally lands under the specimen, "1 leap · 6 steps · 6 repeats". On "Anything" (162.12) the specimen changes to the leap with its ladder of letters: "C" and "G" at the two beads' rows and, between them, "D", "E", "F" at theirs, fainter, the notes the leap passes. On "a" before "leap." (163.21) the chip "leap" comes back, lit, beside the leap in the band | The rule, with the letters it speaks of; thirteen moves counted | cut on `act3` (164.50) | Two bands, thirteen numbers (HANDOFFS § S6 to S7) |
| 7a  | 164.50-166.85 (`act3`) | full-frame type over the dimmed bands · F0, static | The bands and the specimen dim and their labels hide (164.65 to 164.85); card "03 Slide the whole tune" in from 164.87, out 166.37 to 166.75 | Chapter breath | continuous | Bands (dim) |
| 7b  | 166.85-172.19 (`o7`) | WS · F0, static · **band 1 grows into the tall chart (166.85 to 167.85, an object move)**: seventeen rows, x 280 to 1440, y 145 to 655 · hosts at 240 | Kicker "03 · SLIDE THE WHOLE TUNE" (166.85; leaves at 178.01). Tavi asks. The second band, the specimen and their labels leave from hidden; the first line's six numbers ride the move and come back in the strip under the chart as it lands. On "six" (167.90) a letter lands under each bead, C C G G A A G. Letters and numbers are 48 px. On "up" (170.68) a dashed arrow rises four rows from the first bead; on "or" (171.45) another points down, with a "?" | Her what-if, built on what the cold open did | continuous | Tall chart, letters and numbers |
| 7c  | 172.49-178.01 (`b16`) | as above | The dashed arrows leave (172.50 to 172.80). On "Which" (174.13) "Which changes?" lands right of the rows; on "notes:" (175.29) the two strips brighten once; on "the" before "numbers" (176.19) the pill "The numbers" lands at the right end of the numbers' strip, level with it, and on "the" before "letters?" (177.17) the pill "The letters" at the right end of the letters', level with it: each pill sits on its strip's own line, 16 px off the rows' edge, so no leader is needed | The predict, on the one thing new here: two strips | continuous | Two pills, each on its strip |
| 7d  | 178.36-179.86 (`q-slide`) | as above · both hosts idle | A ring timer beside the question, (1740, 628), over the 1.5 s; room tone only | The viewer predicts | continuous | Pills |
| 7e  | 180.21-185.82 (`b16a`) **signature 2** | WS · F0, static · the chart fills the frame's middle; the line is the only thing that moves | Merc talks. On "lift" (180.40) **the line lifts** (to 180.65): shadow, the rows dim, a ghost on C; it hovers while he says "off the chart". On "slide" (182.62) **it rises four rows** (to 183.62) and settles (183.97). As it lands, the seven letters under it turn over, left to right (0.05 s apart), to E E B B C♯ C♯ B, and the six numbers light gold once, unchanged (0.6 s). On "E." (185.42) the first bead and its letter scale 1.2 | Up four: the letters change, the numbers hold | continuous | Line on E, ghost on C |
| 7f  | 186.17-190.17 (`line-e`) | as above · Merc sings | Merc sings it from E (arcs on); the beads light blue as they sound | The tune, heard from its new start | continuous | Line on E |
| 7g  | 190.52-198.20 (`b17` to "the same.") | as above | On "letters." (190.71) the pill "The letters" gets its check, at its left end, and "The numbers" dims its stroke. On "Every" (191.84) seven thin arrows rise from the ghost's beads to the line's (0.05 s apart); on "four" (193.88) "+4" lands beside the last (48 px). On "every" before "interval" (195.77) the six numbers light gold one by one (0.08 s apart) and back. The pills, the question, the arrows and "+4" leave (197.50 to 197.90) | The predict's answer, then why | continuous | Line on E |
| 7h  | 198.28-200.66 (b17 from "Now") **signature 2** | as above | On "Now" (198.28) the line lifts; on "down" (198.63) **it falls seven rows** (to 199.73), through the ghost's level and under it, and settles (200.08): the letters turn over to A A E E F♯ F♯ E and the same six numbers light gold again. On "A." (200.26) the first bead and its letter scale 1.2 | Down seven, past where it began: the numbers hold again | continuous | Line on A |
| 7i  | 201.01-205.01 (`line-a`) | as above · Merc sings | Merc sings it from A (arcs on); the beads light, with no echo rings: on a chart with strips a lit bead is its fill and its halo only, so nothing crosses the letters under it | Heard, low | continuous | Line on A |
| 7j  | 205.36-210.81 (`b18`) | as above | On "transposing:" (205.69) the chip "transpose" comes back, lit, right of the rows, with "every note moved / by the same interval" under it. On "moving" (207.25) the seven beads scale 1.2 in one run (0.06 s apart) | The word, beside the thing it names | continuous | "transpose" |
| 7k  | 211.11-216.47 (`o8`) | as above | Tavi asks. On "letters" (211.29) the seven letters light once. On "doh" (214.24) a switch lands where the pills stood, two chips, "Letters" lit over "Do-re-mi" | Her question, asking Lesson 4's idea back | continuous | The names switch |
| 7l  | 216.82-224.21 (`b19`) | as above | As "No." ends the switch flips (217.00): "Do-re-mi" lights and the names do do so so la la so land in a row of their own, between the letters and the numbers; nothing else moves. From 217.30 the line visits its other starts, silent and quick: up seven rows to E (landed 217.90), half a second's rest there, then down four, home to C (218.40 to 219.00), where its ghost goes out under it. At each landing the seven letters turn over together (0.2 s): E E B B C♯ C♯ B (217.90), then C C G G A A G (219.00), each set standing with its line; the names under them do not change. Then each name lights as he says it ("doh" 219.35, 219.65, "soh" 220.05, 220.35, "lah" 220.60, 220.82, "soh." 221.12). On "Only" (222.03) "the names move with home (Lesson 4)" lands right of the rows, in two lines; on "letters" (222.50) the letters light once | Movable do, shown: three starts, one set of names | cut on `act4` (224.21) | Tall chart, line home on C (HANDOFFS § S7 to S8) |

### Chapters 4 and 5 [C]

Both at F0, the camera still but for the slow push while the tune and the swap are compared
(8f, 8g). The mix-up card and the anchor board are frame-fixed; the chart's places (P8, P5a,
P5b, P5c) and every label are in HANDOFFS § World.

| #   | Time (cues) | Shot line | On screen | For | Out | Carried |
| --- | ----------- | --------- | --------- | --- | --- | ------- |
| 8a  | 224.21-226.56 (`act4`) | full-frame type over the dimmed chart · F0, static · hosts at 240 | The chart dims and its strips and labels hide (224.36 to 224.56); card "04 Is it the ups and downs?" in from 224.58, out 226.08 to 226.46 | Chapter breath | continuous | Chart (dim) |
| 8b  | 226.56-230.56 (`o9`) | WS · F0, static · **the chart settles for chapter 4 (226.60 to 227.60, an object move)**: its three lowest rows fade, two come in at the top, and the line slides 90 px down with its rows, so the C row is the lowest: sixteen rows, x 280 to 1440, y 175 to 655, at the size it had | Kicker "04 · IS IT THE UPS AND DOWNS?" (226.56; leaves at 239.72). Tavi guesses. The chart comes back from dim as it moves; the names, the letters, the switch and chapter 3's labels left from hidden; the six numbers ride the move, still 48 px. On "downs" (228.00) chapter 1's six marks land back under the line, over the numbers: same, up, same, up, same, down. On "contour?" (229.85) the stroke traces the line once more (0.7 s) | Her second guess: the tune is its contour | continuous | Chart with marks and numbers |
| 8c  | 230.86-239.72 (`b20`) **signature 3** | WS · F0, static · the chart fills the middle | Merc talks. On "This" (232.40) **a dashed copy is laid over the line**, drawn left to right (0.8 s): dashed rings round the first, second, fifth, sixth and seventh beads, two dashed beads lower than the third and fourth, a dashed line through them, and a "?" at its end. On "every" (233.57) "every up and down the same" lands top left inside the rows, and the six marks scale 1.08 once; on "five" (235.05) "5 of 7 notes the same" lands under it and the five rings scale 1.2. On "two" (237.47) the copy's two rises brighten; on "swap" (238.45) its two numbers land in a row of their own under the tune's, "+2" under the tune's +7 and "+7" under its +2, in the copy's ink-2, each over a dashed underline | The contrast case: same notes mostly, same shape, two sizes traded | continuous | Line and dashed copy |
| 8d  | 240.02-243.81 (`b21`) | as above | On "tune," (240.54) the tune's line glows once; on "swap." (241.32) the dashed one. On "Is" (242.34) "Is it still "Twinkle"?" lands top right, over the rows' empty corner; the pills land under it, side by side, "Yes: most notes are the same" (242.80) and "No: it changes" (243.25) | The predict, and what will play | continuous | Two pills |
| 8e  | 244.16-246.16 (`predict2`) | as above · both hosts idle | A ring timer beside the second pill, (1656, 258), over the 2.0 s; room tone only | The viewer predicts | continuous | Pills |
| 8f  | 246.51-255.11 (`compare`) | WS, closing: **slow push in, 6 % over the 8.6 s (`L.steady`), F0 to F-swap, the strips' foot held and the chart opening upward · push-and-return 2, out** · Merc sings, Tavi idles | Merc sings the tune (246.51 to 250.51): its beads light blue as they sound, the dashed copy at 40 %. After 0.6 s he sings the swapped version (251.11 to 255.11), the tune's line at 40 %: the five notes it shares with the tune light as the tune's own beads do, their dashed rings brightening to ink, and its own two fill blue inside their dashes. The pills and their question, frame-fixed, do not move | Heard, one after the other; the camera closes in while the viewer compares | continuous | Both |
| 8g  | 255.11-264.28 (`b22`, `b23`) | **pull out (255.15 to 255.95) to F0 · push-and-return 2, back** · then static | Both lines back to full as the pull starts. On "changes:" (255.61) the second pill gets its check, at its left end, between the two pills, and the first dims its stroke; the page's kind line lands under the first, "a fair guess: most notes did match" (256.10). On "first" (256.96) the copy's first rise brightens and on "two" (258.28) its "+2" lights to ink; on "second" (259.86) its second rise, and on "seven." (260.56) its "+7". On "Two" (261.25) "2 intervals changed" lands under the two labels. The predict's question, pills and kind line leave up fast in turn (264.00 to 264.40) | The reveal: no choice is called wrong | continuous | Three labels, two traded numbers |
| 8h  | 264.63-268.63 (`swapped`) | WS · F0, static · Merc sings | The tune's line dims to its ghost and its numbers to ink-2 (264.30 to 264.60). Merc sings the swapped version alone, lit as in `compare`: the five shared beads light blue with their rings, its own two fill blue inside their dashes. As its first rise sounds (265.63) that stretch brightens and "+2" scales 1.08; as its second sounds (266.63), that stretch and "+7" | The swap heard a second time, its two gaps lit as they pass | continuous | The swapped line |
| 8i  | 268.93-276.99 (`o10`) | WS · F0, static · the mix-up card builds, words left, evidence right; **the chart is on screen once and shrinks once** | Tavi puts it together. The dashed copy, its numbers, the marks and the three labels leave (268.93 to 269.25) and the line returns to full. On "changing" (269.27) the line lifts and slides up six rows, quick and silent (landed 270.07), a ghost left on C: the cold open again, large. On "kept" (270.94) the chart shrinks into the card's first miniature, top right (to 271.54), and as it arrives row 1 lands beside it (271.54): "Change every note, keep the intervals: still "Twinkle"". On "and" (272.22) the second miniature is built in place, under the first: a copy of the line on C drops out of miniature 1 (to 272.72) and the dashed copy draws over it there (272.80 to 273.40). On "lost" (273.52) row 2 lands: "Keep five notes, swap two intervals: not "Twinkle"". On "isn't" (275.67) her own words land as row 3, "not a list of notes", dashed under, with a "?" | Her re-explanation of both demonstrations, then her conclusion as a question | continuous | Two rows of evidence, her line |
| 8j  | 277.29-286.06 (`b25`) | as above | On "Right." (277.31) the "?" after her words becomes a check and their dashed underline goes: she is right. On "common" (279.65) row 4 lands, "COMMON MIX-UP" over "a tune is a list of notes" (dashed under, the belief she has left). On "piano," (281.58) "on a piano: a row of keys to press" lands under it and eight keys draw beside it (281.60 to 282.40); on "keys" (284.83) seven presses light along them in the tune's order (0.1 s apart) | "Right.", then the mix-up's name and why it seems right | continuous | Rows 1 to 4 |
| 8k  | 286.41-292.83 (`b26`) | as above | On "idea:" (287.00) "THE BETTER IDEA" lands; on "a" before "tune" (288.18) "a tune is a pattern of intervals" lands under it (serif italic 72). On "start" (290.95) the two first beads in the first miniature scale 1.2, one after the other (0.15 s apart; no echo rings on a chart this small): any note | The better idea, the lesson's sentence | cut on `act5` (292.83) | The card, complete (HANDOFFS § S8 to S9) |
| 9a  | 292.83-295.18 (`act5`) | full-frame type over the dimmed card · F0, static | The card's words hide and its miniatures and keys dim (292.98 to 293.18); card "05 Names for the distances" in from 293.20, out 294.70 to 295.08 | Chapter breath | continuous | Miniatures (dim) |
| 9b  | 295.18-297.17 (`o11`) | WS · F0, static · **miniature 1 grows back into the chart at P5a, 1.15x (295.20 to 296.40, an object move)**: ten rows across the frame's middle, x 258 to 1730, y 230 to 575 | Kicker "05 · NAMES FOR THE DISTANCES" (295.18; leaves at 308.33). Tavi asks. The second miniature and the keys fade; the card's words left from hidden; in the growing chart the moved line fades and the line on C comes up to full chrome | The tune comes back out of the argument, in the middle of the frame | continuous | Chart at P5a |
| 9c  | 297.47-308.33 (`b27`) | WS · F0, static · the band of rows across the middle, a ruler in its left margin | Merc talks. On "counting" (299.25) a ruler draws up the rows' left margin, from the C row to the G row, with a level hairline from its foot to the leap's lower note and from its top to its upper one; on "both" (300.27) its two ends brighten. On "C" (302.24) the ladder lands beside the ruler, dim: the letters C, D, E, F, G, each at its own row with its count beside it, in two columns, so that E and F, one row apart, stand clear at 48 px. Each letter lights with its count as he says it: "C," 1 (303.69), "D," 2 (304.25), "E," 3 (304.78), "F," 4 (305.18), "G." 5 (305.48); all five counts stand, dim, from 302.24. On "Five" (306.38) "5 letters: a fifth" lands right of the leap | Counting letters, both ends included, on the rows the letters sit on | continuous | Ruler, ladder |
| 9d  | 308.68-311.40 (`b28`) | as above | On "Seven" (308.70) "7 semitones: perfect" lands under it and the ruler's seven rows light one by one (0.08 s apart); on "perfect" (310.40) "P5 · 7" lands at the ruler's top, over the ladder | Five letters, seven rows: the two halves of the name | continuous | "P5 · 7" |
| 9e  | 311.70-315.25 (`o12`) | as above | Tavi asks. On "sounds" (314.45) the leap's two beads scale 1.2, one after the other | Her question, to be answered in sound | continuous | Chart |
| 9f  | 315.55-320.01 (`b29`) | WS · F0, static · **the chart rises 80 px (315.92 to 316.72, an object move)** and the board opens under it (y 535 to 787) | On "tune" (315.92) the chart, with its ruler, ladder and labels, rises, and **the anchor board opens in the room it leaves**. Its first row lands as he says "know." (316.40), at ink-2: a two-bead figure, "Perfect fifth", "P5 · 7", ""twin-kle, twin-kle"". Nothing travels: the ruler's "P5 · 7" stays where it is, and a short stem drops from the ruler's foot to the board's top edge, over the row's figure, so the board hangs from the measure. At 316.90 the board's heading lands, "hear a leap: which tune starts that way?". On "perfect" (317.40) the row's name lights; on "Twinkle," (318.80) its tune | By a tune you know: the first anchor | continuous | Board, row 1 |
| 9g  | 320.31-321.86 (`fifth-2`) | as above · Merc sings | Merc sings C, then G: the chart's second and third beads and the row's two beads light together (320.31, 321.06); the row brightens while it sounds | The fifth, heard where it is named | continuous | Row 1 |
| 9h  | 322.21-327.79 (`b30`) | as above | "5 letters: a fifth" and "7 semitones: perfect" leave (322.00 to 322.30). On "tune" (322.50) a second row lands on the board, waiting: an empty two-bead figure and a "?". The line on C, the ruler, its ladder and its label fade (324.30 to 324.90), leaving empty rows. On "wider" (325.35) "wider or narrower than a fifth?" lands in the rows | A second tune, unnamed; the predict | continuous | Empty rows, row 2 waiting |
| 9i  | 328.14-332.14 (`auld`) | as above · Merc sings | Merc sings the other tune's first line (arcs on) and it draws as he sings: eight chrome beads joined by a line, each lit blue on its onset (328.14, 328.64, 329.39, 329.64, 330.14, 330.64, 331.39, 331.64), with no title | A tune the viewer may know, by ear | continuous | The second tune's line |
| 9j  | 332.34-333.84 (`q-auld`) | as above · both hosts idle | A ring timer beside the question, (1570, 406), over the 1.5 s; room tone only (the pad's notes would be the answer, FACTS 83) | The viewer judges by ear | continuous | Line, question |
| 9k  | 334.04-334.89 (`o12a`) | as above | Tavi commits: "narrower?" lands in the waiting row, in the "?"'s place, dashed under (334.06) | Her guess, after the hold | continuous | Her guess on the board |
| 9l  | 335.09-342.30 (`b31`) | as above | On "Yes." (335.11) her word gets a check. The question leaves (335.20 to 335.50); on "Auld" (335.86) the tune's name lands in the rows, ""Auld Lang Syne"". On "C" (337.35) the ruler draws again in the left margin, from the C row to the F row, with its hairlines to the tune's first two notes and its stem to the board; on "F:" (337.92) its ladder lands, C, D, E, F with their counts, and on "four" (338.80) they light, 1 to 4 (0.1 s apart). On "five" (339.76) "4 letters · 5 semitones" lands under the name and the ruler's five rows light; on "perfect" (341.24) the waiting row fills, "Perfect fourth", "P4 · 5", ""Should auld"", and on "fourth." (341.75) "P4 · 5" lands at the ruler's top | The fourth, named the same two ways | continuous | Row 2, the fourth's ruler |
| 9m  | 342.60-346.30 (`fourth-fifth`) | WS · F0, static · two leaps side by side on one band of rows, both from the C row | On the sound's first C (342.60) the second tune's other six beads, its name, its ladder and "4 letters · 5 semitones" fade (to 343.00), leaving its first two notes, the ruler and "P4 · 5". Merc sings C, then F (342.60, 343.35): the pair and row 2 light. In the sound's own 0.6 s of quiet the fifth's two notes land beside them (344.15), two columns to the right, with their measure and "P5 · 7", and a level line runs from the F across to a bracket at that measure. He sings C, then G (344.75, 345.50): the right pair and row 1 light, and on the G the bracket's two rows light, the two the fifth has over the fourth, with "the fifth: a tone wider" against it. The whole comparison then holds to 347.90: 2.4 s | The two anchors from one C: the difference is a length you can see and a tone you can hear | continuous | Two pairs |
| 9n  | 346.60-353.64 (`b32`, `octave`) | WS · F0, static · **the band of rows shrinks to its own size and gains three rows below (347.90 to 348.40, an object move)** · the hosts grow in place to 300 in the corners (348.40 to 349.10) | The comparison holds under "And twelve semitones" and leaves as the rows move (347.90 to 348.10). As he says "octave:" two beads draw, twelve rows apart, with a measure between them whose twelve rows light one by one (348.40 to 349.20). On "Lesson" (349.31) the board's third row lands: "Octave", "P8 · 12", "Lesson 1's two As". On "two" (350.12) "A3 · Merc" lands by the lower bead and "A4 · Tavi" by the upper. `octave`: Merc sings his A (351.34), the lower bead blue, his arcs on; then Tavi sings hers (352.29), the upper bead orange, her arcs on; the row brightens | The octave, the board's third row, sung by the two who are an octave apart | cut on `sing` (353.64) | Thirteen rows, the octave; the board (HANDOFFS § S9 to S10) |

### Sing it and your turn [D]

The care block and the feel block are frame-fixed, left-aligned at x 260, and nothing of them
stands below y 828. The guide and the lines under it are world drawings right of them (x 1000 to
1640 at F0), so the push at 382.50 enlarges them (HANDOFFS § The guide and the turn).

| #   | Time (cues) | Shot line | On screen | For | Out | Carried |
| --- | ----------- | --------- | --------- | --- | --- | ------- |
| 10a | 353.64-355.99 (`sing`) | full-frame type over the dimmed chart and board · F0, static · hosts at 300 in the corners | The chart dims and the board's words hide (353.79 to 353.99); card "Sing it" (no numeral) in from 354.01, out 355.51 to 355.89 | Chapter breath before the voice's turn | continuous | Rows (dim) |
| 10b | 355.99-360.66 (`b33`) | MWS · F0, static · the care block left (x 260 to 832), the guide right (x 1000 to 1640, y 200 to 512) | On "Your" (356.00) "Your turn." (serif italic 110) lands top left; the board left from hidden, the octave's pair and measure fade. On "one" (357.25) **the chart's thirteen rows glide right and shrink into the guide** (to 358.45, an object move), and the tune's first line draws along them as an amber path, seven bars joined by risers (358.00 to 358.80). The six rows from do to la are named at the left, do, re, mi, fa, so, la, in two columns (the line sings three of them: do, so, la); the other seven rows are faint. On "from" (359.21) "Nothing listens" lands under the guide, with room left over it for the two voices' lines, and stays through both of the viewer's lines (FACTS 60) | The task, before any care line; the chart becomes the thing to sing with | continuous | Guide, title |
| 10c | 360.96-364.82 (`b34`) | as above | On "Sore," (360.98) the comfort line lands in bold beside the care icon (the app's own SVG), "Sore, hoarse or unwell today?", and on "Just" (363.50) "Just listen along." under it. As the line ends (364.90) the comfort check's six conditions (FACTS 50) land under it in short, at ink-2, as five phrases in one paragraph of four lines ("hoarse or tired" holds two of the six): "hurts or uncomfortable · / unusually hoarse or tired · / usual notes suddenly gone · ill · / talking or singing is hard work" | Care first (FACTS 50) | continuous | Care block |
| 10d | 365.17-372.29 (`b35`) | as above | At 365.60 the doctor lines land at the block's foot in small type (Inter 30, ink-2, six lines, word for word), where they stay to the end of the turn. On "my" (366.34) "do = D3 · Merc" lands under the guide after a blue dot; on "Tavi's," (367.20) "do = D4 · Tavi" after an orange one, with "an octave up" beside it. On "on" (369.36) "on the words · on do-re-mi · on "ooh"" lands in the block at ink-2 and each part lights as he says it (369.36, 370.17, 371.37); on "doh" (370.37) the guide's six names scale 1.2 once | The voice choice and the three ways to sing it | continuous | Readout, care block |
| 10e | 372.49-374.72 (`b36`) | as above | On "at" (372.98) "at about speaking volume" lands under the three ways | The level (FACTS 53) | continuous | Care block |
| 10f | 374.92-378.44 (`b37`) | as above | On "Stop" (374.94) the stop line lands in the block in bold, carried whole, in two lines: "Stop immediately if anything / feels uncomfortable." | The stop line, before any singing (FACTS 54) | continuous | Care block, complete |
| 10g | 378.79-384.23 (`b38`) | as above, then **push in (382.50 to 383.70, power2.inOut) from F0 to F-turn (1.2x)**: the guide grows to x 1032 to 1800, y 150 to 524, its names and the two voices' lines to 53 px, the staves and bokeh parting behind; it lands 0.53 s before `sing-d`, and ends on the matched cut at `recap` | On "sing" (379.03) the amber path's seven bars light in turn, left to right (0.08 s apart), and ease back: the line the hosts will sing. On "one" (380.70) its first bar and the do row light once: one note. **The block closes up for the turn** while he says "to start you": the comfort line and its icon, the conditions, the three ways and "at about speaking volume" fade (381.20 to 381.50), the stop line and the small doctor lines rise into the room they leave (381.50 to 381.90), and at 381.95 the turn's status list lands between "Your turn." and the stop line, three lines at ink-2: "Listen", "Get ready", "Sing with the line". On "line" (382.31) the path brightens once more. Nothing lands during the push. **On the left, frame-fixed, one closed block: "Your turn.", the status list, the stop line, the doctor lines in small type** | The order of the turn; then the turn gets the frame | cut on `sing-d` (384.23), the same framing both sides | Guide at F-turn; the closed block |
| 11a | 384.23-389.03 (`sing-d`) | MWS · F-turn, static · both hosts sing (arcs on both) | "Listen" lights in the status list. Merc and Tavi sing the line together, an octave apart, from D; each bar of the amber path fills as its note sounds (384.23, 384.83, 385.43, 386.03, 386.63, 387.23, 387.83) and eases back | The model, in both octaves | continuous | Guide |
| 11b | 389.33-390.33 (`count-d`) | as above · both sing do | "Get ready" lights. As do starts (389.33) **the sweep line appears, parked at the guide's left edge, with its counter "1" over its head** (a bare numeral, 48 px, no tab): the viewer sees where the line will start. Do sounds once in both octaves (0.8 s): the do row and the path's first bar light amber. In the 0.2 s after it the amber goes (390.13 to 390.33): the rows turn plain chrome and the path a dashed chrome outline | One note to start from; the clock, waiting | continuous | Guide, plain; the sweep, parked |
| 11c | 390.33-395.13 (`turn-d`) | as above · both hosts idle, turned to the guide, no arcs, never `listen` | "Sing with the line" lights. The sweep leaves its mark and crosses the guide left to right at an even pace for the 4.8 s (160 px a second on screen), the counter riding over its head and counting the notes, each switch on a note's onset: "2" (390.93), "3" (391.53), "4" (392.13), "5" (392.73), "6" (393.33), "7" (393.93). No violet line, no reading, no microphone; room tone only. As it ends (395.13 to 395.43) the sweep, its counter and the status list fade and the amber comes back to rest | The viewer's line; nothing listens (FACTS 60, 91) | continuous | Guide |
| 11d | 395.73-408.49 (`b39`) | as above | On "How" (395.75) "Your turn." switches to "How did that feel?" (serif italic 64); on "feel?" (396.40) the four answers land under it as capsules, "Easy" and "Workable" in one row, "Effortful" and "Uncomfortable" each on its own. The stop line and the small doctor lines stay under them. On "Effortful?" (397.30) its capsule lights, and on "rest" (399.27) "rest before you sing again" lands beside it. On "Uncomfortable?" (401.42) its capsule lights, the other dimming its stroke, and the stop line gives way to **the doctor lines at full size** (a replacement, 401.50 to 402.30: Inter 40, ink, eight lines, re-broken at phrase ends); on "enough" (402.90) "enough singing for today" lands beside the capsule. On "Either" (406.06) a bracket joins the two answers and "either way: just listen to the next one" lands under them | The feeling question after the first version; both who rest are told what to do next (FACTS 59, 91) | continuous | Feel block, doctor lines |
| 11e | 408.79-412.79 (`rest`) | as above · both hosts idle, turned to the block | 4.0 s with no voice and no pad: the doctor lines stand at full size. **A chrome reading mark, 6 px wide and a line high, glides down the left edge of the eight lines over the 4 s** (79 px a second), so no stretch of the pause is a hold. A chrome underline draws under "see a doctor" as the mark passes it (409.60 to 410.20) and under "get help" and "straight away." (411.20 to 411.80) | The doctor lines, read clear of every other line (FACTS 55) | continuous | Doctor lines |
| 11f | 413.09-419.24 (`b40`) | as above | On "Easy" (413.11) the first two capsules light. On "one" (415.31) the guide's path brightens once: one starting note. The feel block and the full-size doctor lines leave up fast (416.00 to 416.30), and at 416.40 the turn's block comes back as one object: "Your turn.", the status list, the stop line and the doctor lines in small type. On "Now" (416.80) "Resting? Just listen" lands under the status list, as large as it. On "the" before "other" (417.25) the two voices' lines change to "do = F3 · Merc" and "do = F4 · Tavi", and on "version," (417.70) "+3 semitones" lands beside Merc's. On "from" (418.31) **the whole path lifts and slides up three rows, its names with it** (landed 419.31), a faint ghost left where it was until the next note sounds | The second version: for those who rest, a line of their own; the path keeps its shape | continuous | Path from F |
| 11g | 419.84-430.74 (`sing-f`, `count-f`, `turn-f`) | as above | As 11a to 11c, from F: "Listen" and the amber bars filling (419.84 to 424.64); "Get ready", do, and the sweep parked at the left edge with its counter "1" (424.94), the amber going (425.74 to 425.94); "Sing with the line" and the sweep (425.94 to 430.74), its counter switching on each onset: "2" (426.54), "3" (427.14), "4" (427.74), "5" (428.34), "6" (428.94), "7" (429.54). "Resting? Just listen" stands under the list throughout. As the sweep ends (430.74 to 431.04) it leaves with its counter, the status list, "Resting? Just listen" and "Nothing listens": the turn is over, and the room under the guide is free | The same line from the other note | continuous | Guide |
| 11h | 431.34-435.81 (`b40a`) | as above | On "How" (431.36) "Your turn." switches to "How did that feel?" again and on "feel?" (432.00) the four answers land. On "Effortful" (432.64) its capsule lights and "rest before you sing again" lands beside it; on "uncomfortable?" (433.55) its capsule lights and "enough singing for today" lands; the stop line gives way to the doctor lines at full size (434.00 to 434.80) | Asked again, as the page asks after each version | continuous | Feel block, doctor lines |
| 11i | 436.11-437.61 (`feel`) | as above · both hosts idle | 1.5 s with no voice and no pad: the four answers with their lines; the underlines draw under "see a doctor" (436.30 to 436.90) and "get help" and "straight away." (437.00 to 437.60), so the pause has no hold over 0.2 s | A beat for the answer | continuous | Feel block |
| 11j | 437.96-442.66 (`b41`) | as above | On "One" (437.98) "one tune · two starting notes" lands under the guide, in the place "Nothing listens" left at 431.04 (the status list went with it, so the label has the line to itself), and the first version's path comes back three rows under the second as a chrome ghost. On "that's" (440.31) the chip "transpose" comes back, lit, inside the guide, in the empty rows under the path's leap. The marks of the turn fade (441.80 to 442.30) but the guide's rows and the doctor lines; **the doctor lines stand at full size to 442.30** and fade over the last 0.35 s into the cut (linear), about 9 s after "uncomfortable" | The task, named for singers and listeners alike | matched cut on `recap` (442.66) | The guide's rows on F-turn's pixels (HANDOFFS § S11 to S12) |

### Recap, practise, next time, end [E]

| #   | Time (cues) | Shot line | On screen | For | Out | Carried |
| --- | ----------- | --------- | --------- | --- | --- | ------- |
| 12a | 442.66-451.36 (`recap`, `b42`, `b43`, `q1`) | MWS · F0 from the cut: the guide's rows keep F-turn's pixels and the faint room crossfades to rest · the question as a line top centre, the chart under it across the middle (x 310 to 1609, y 150 to 688), hosts at 300 in the corners | **The rows move, not the camera**: they keep their top edge and grow leftward into the recap chart (442.80 to 444.00), from 28.8 to 33.6 px a row, and three more rows fade in under them. Kicker "QUICK CHECK" (442.80). On "line" (445.01) the tune's line draws on C (to 445.60); on "then" (446.16) a copy of it lifts and slides up six rows (landed 446.96): the two lines of the cold open, both chrome. On "What" (447.88) the question lands over the chart, "What stayed the same?" (serif italic 56, centred). `q1`: a ring timer beside the question; the pad swells | Recap question 1 (FACTS 92) | continuous | Question, two lines |
| 12b | 451.66-455.22 (`b44`) | as above | On "The" (451.68) the six gap numbers land between the two lines, one for each pair of stretches, gold, 48 px, left to right (0.06 s apart): 0, +7, 0, +2, 0, -2. On "between" (452.41) "the intervals" lands under the chart, centred (serif italic 64). On "every" (453.87) the paired stretches themselves light gold, pair after pair | Answered by the object that taught it | continuous | Gold pairs |
| 12c | 455.57-463.65 (`b45`, `fourth-q`, `q2`) | as above · Merc sings the two notes | The lines, the numbers and the answer leave (455.58 to 456.20), the rows staying. On "a" before "step" (458.37) the question switches to "A step or a leap?". `fourth-q`: two plain beads appear in the chart's middle as Merc sings them, the first on the C row (460.10), the second one column on and five rows up (460.85), each blue while it sounds. `q2`: a ring timer beside the question; room tone only | Question 2, by ear | continuous | Two beads |
| 12d | 463.85-469.29 (`o13a`, `b46`) | as above | Tavi commits: "a leap?" lands right of the upper bead, dashed under (463.87). On "Yes:" (464.90) it gets a check. On "five" (465.50) a measure draws up from the lower bead, with a hairline across to the upper one, and its five rows light one by one; on "perfect" (467.19) "P4 · 5" lands left of the measure (48 px); on "like" (468.15) "like "Should auld"" under it | Her guess, confirmed and named | continuous | The measured pair |
| 12e | 469.64-477.80 (`b46a`, `swapped-q`, `q3`) | as above · Merc sings | The pair, its measure and its labels leave (469.65 to 470.25). On "Is" (470.27) the question switches to "Is this "Twinkle"?". `swapped-q`: seven plain chrome beads appear as Merc sings them (471.80 to 474.80, 0.5 s apart), joined by a plain line: no dashes, no "?", and no line behind it to compare with. `q3`: a ring timer beside the question; room tone only | Question 3, as a sound: judged by ear alone | continuous | Seven plain beads |
| 12f | 478.40-485.10 (`b47`) | as above | On "No:" (478.42) **"2 intervals changed" lands top left inside the rows**, chapter 4's own label, so a muted viewer has the answer on the word; in the same beat the line and its beads turn dashed (0.3 s), with no "?" (this is an answer), and the tune's own third and fourth beads come up behind it as ghosts, higher. On "intervals" (479.04) the two traded numbers land under the chart in chapter 4's stacking: the tune's "+7" and "+2" above, in ink, and under each the swap's, "+2" and "+7", in ink-2 over a dashed underline. On "ups" (480.84) both lines brighten once along their length. On "the" before "sizes" (483.26) "the sizes count too" lands under "2 intervals changed" (serif italic 56) | Answered on "No:", in chapter 4's own code: the swap, named as the contrast case only now | continuous | Recap, complete |
| 12g | 485.10-487.00 (`break`) | WS · F0, static · **Merc hops twice across the empty floor**, (110, 840) to (700, 840) (485.70 to 486.23) and on to (1290, 840) (486.35 to 486.88), in the silent beat, to stand clear of the end card's left third; Tavi idles | **A clean break**: the kicker, the question, the two labels, the numbers and the chart leave up fast in turn (485.30 to 485.80, 0.07 s apart), gone before the first hop's top; the pad swells | Recap over; the floor rearranged for the cards | continuous | Empty room, Merc landing |
| 12h | 487.30-493.93 (`b48`) | MWS · F0, static · the Interval Trainer card left, x 130 to 1010; Merc at (1290, 840), Tavi in her corner | The card builds under its own name, its panel growing down as its rows land: the panel and "Practise it." (487.31); "Interval Trainer" (serif italic 96) with a rule under it (488.60); on "two" (489.91) a two-bead glyph, the second bead higher, and the card's sentence at ink-2, "two notes, the second higher · sing them back", its three parts lighting as he says them (489.91, 491.03, 493.05), the glyph's two beads lighting in turn on the first | Beat 1: one drill, one sentence (FACTS 93) | continuous | Card |
| 12i | 494.23-497.64 (`b49`) | as above | On "Free:" (494.25) "FREE" lands; on "mercurypitch" (494.82) the address, large, "mercurypitch.com/pitch-training", underlined in chrome from "pitch" (496.85). Under it the card's two steps land **in the order a viewer takes them**: on "slash" (496.30) the range note, at ink-2 in two lines, "First set your voice range: / Settings › Singing Voice Range"; at 497.20, as he says "training.", "then tap Interval Trainer"; and as the line ends (497.80) the card's care line at its foot, word for word, in three lines. There is no first-visit line: a typed address opens the room with no intro (FACTS 96) | The address, then the two steps a typed address needs, in order | continuous | Card complete |
| 12j | 498.44-508.29 (`b50`) | as above · the rest card top right, x 1040 to 1690, y 96 to 350 | On "Felt" (498.46) the rest card's panel lands with whom it is for, at ink-2 in two lines, each lighting as he says it: "after "Effortful", "Uncomfortable"" (498.89) and "or listening along" (501.39). On "Rest" (503.36) "Rest today" (serif italic 72); on "Interval" (504.86) its two lines at ink-2, "Interval Trainer will be here when" (lit 504.86) and "your voice feels comfortable" (lit 506.69) | Beat 2: the other ending | continuous | Two cards |
| 12k | 508.64-514.59 (`b51`, `card`) | as above · the Leap card under the rest card, y 364 to 606, 22 px over Merc's keep-out | On "For" (508.65) the Leap card's panel lands with "For your ear · no singing"; on "Ear" (509.88) "Ear Lab's Leap" (serif italic 64); at 510.90 a two-bead glyph and "two notes: name the interval"; at 511.60 its address in two lines, "mercurypitch.com/ear-lab, / then tap Shape, then Leap". `card`: 2 s with no voice, the pad under it; the three cards drift up 14 px (512.79 to 513.99, sine.inOut), the hosts idle. The cards and their lines leave up in turn (514.00 to 514.50); from 514.20 the Leap glyph's two beads, left behind, brighten, grow and glide left toward the tease's column, across the cut (to 515.80) | The ear drill, for everyone and for anyone resting; all three cards read whole | continuous: the two beads in flight | Two beads (HANDOFFS § S12 to S13) |
| 13a | 515.13-519.78 (`next`, `b52`, `b53`) | WS · F0, static · thirds: the column on the left third, 360 px wide (x 300 to 660, y 250 to 778), the words beside it from x 780; Merc at (1290, 840), Tavi in her corner | Kicker "NEXT TIME" (515.44). Twelve rows fade in on the column's lower half (515.20 to 515.90) and the two beads land on their ends with a squash (515.80): this film's octave, stood up. A bracket draws up its right side and "an octave · 12" lands beside it (516.10), the label chapter 5 gave it. On "Books" (516.89) the tease line lands right of the column, "Books often give a voice type two octaves." On "two" (518.77) a second octave rises out of the first and stacks on top of it (to 519.17), twelve more rows and a third bead; the bracket grows to span both, and at 519.57 its label switches to "2 octaves" | The set-up, built from this film's own octave (FACTS 94) | continuous | Column |
| 13b | 520.08-524.44 (`o14`) | as above | The tease line leaves up fast (519.80 to 520.10). Tavi asks; Lesson 7's hook lands in its place beside the column, in two lines, serif italic 60: "Why is your comfortable middle" (520.10) and "worth more than your highest note?" (521.78). On "comfortable" (520.85) the column's middle half lights and its two ends dim (0.4 s); on "highest" (523.01) the top bead scales 1.2 with an echo ring. **The hook holds through "note?" and through the beat that follows it**, and leaves up fast only in the last 0.3 s before the cut (524.14 to 524.44); the column starts its shrink toward the end card's top right with it (524.13 to 525.33), its bracket and label fading, across the cut | Lesson 7's question, on its figure, with no answer on it; read whole after it is said | continuous | The column, in flight |
| 14  | 524.44-530.64 (`end`) | WS · slow push in 3 % (sine.inOut) to the last frame · the hosts right: Merc grows in place to 400 at (1290, 840) and Tavi hops 190 px left to (1610, 840), growing to 400 (524.49 to 525.19) | The column settles small at the top right (525.33). The lockup is revealed top left by a feathered wipe (524.59 to 525.09); "mercurypitch.com/pitch-training" (Outfit 600 72) lands under it (524.99) and "Interval Trainer and Leap are free" under that (525.39); all at rest by 525.60. No first-visit line. The lower-left third carries no type and no drawing, for YouTube's next-video element (only the room's floor line runs through it, as in every frame with a host), with room for Subscribe between it and the hosts; Lesson 1's end chimes. Complete for 5.0 s, the hosts idling past the last frame | The address, again; the series continues | end | none |

## The hosts' performances (`merc/shots/*.json`, from the cues by `tools/merc-shots.py`)

Three performances, as Lesson 5's: a pair for the cold open, then one continuous score for each
host from the leap to past the film's end, rendered in frame-range chunks that join exactly
(MERC-BIBLE § 6), so no pass boundary needs a cut of its own. Size changes and moves are the
scene's, in screen space; each chunk renders at the largest size it is shown at. The scoring is
Lesson 5's: `sing` (arcs on) from 0.15 s before to 0.15 s after a host's own sound, talk on the
host's own lines (mouth from the line's loudness, arcs at half strength), `listen` with no arcs
for the first 3 s of each line the other host speaks and then `idle` turned to the speaker, and
`idle` turned to the subject otherwise. **Only the host making a sound shows arcs** (trap 14).

| Pass | Span | Shown at | View |
| ---- | ---- | -------- | ---- |
| m01-blue, m01-orange | S1, 0.00 to 40.10 (both slide out 39.50 to 39.95) | 300 | front, turned toward the figure; Tavi mirrored |
| m-orange | 52.39 to the film's end, past it (trap 15) | 300 (to 112.48, and from 348.40); 240 (112.48 to 348.40); 400 (S14) | front, mirrored, turned toward the subject |
| m-blue | 58.65 to the film's end, past it | the same | front, turned toward the subject |

| Scene | Merc | Tavi | Sizes and places |
| ----- | ---- | ---- | ---------------- |
| S1 | Sings `line-c` and `line-fs`; talks b1, b2, b3, b3a; listens to o1 and o2; idles through `open`, `predict`, `lift` and `hook` | Talks o1 and o2; listens to his four lines; idles, turned to the figure, through both tunes, `predict` and `lift` | 300 at (110, 840) and (1800, 840); both slide out at the hook |
| S2 | absent | absent | - |
| S3 | absent; his voice says the promise | Leaps in from the right as the promise ends (52.39), settles turned to the chart | 300 at (1800, 840) |
| S4 | His voice asks the question (b4a) from off screen; leaps in from the left in `q0` (58.65), landing as the ring closes; talks b5 and b5a | **Turns to the voice** as it asks: `listen` turned to the frame's left edge (53.77 to 54.20), where he will come from, then `idle` turned to the stairs as they rise; idles through `q0`: she is the one being asked; listens to b5 and b5a | 300 in the corners |
| S5 | Talks b6, b7, b8, b9; sings `shape`; listens to o4, o5 | Talks o4, o5; listens; idles through `shape` | 300 in the corners |
| S6 | Talks b10 to b15; sings `lines-c`, `fifth`, `tone`, `semitone`; listens to o6; idles through `q-jumps` | Talks o6; listens; idles through his sounds and `q-jumps` | both shrink in place to 240 at (100, 840) and (1820, 840), 112.48 to 113.18 |
| S7 | Talks b16, b16a, b17, b18, b19 (he talks while the line slides; nothing sounds); sings `line-e`, `line-a`; listens to o7, o8; idles through `q-slide` | Talks o7, o8; listens; idles | 240 at the edges |
| S8 | Talks b20 to b26; sings `compare`, `swapped`; listens to o9, o10; idles through `predict2` | Talks o9, o10; listens; idles | 240; screen-space, so the push at `compare` does not move them |
| S9 | Talks b27 to b32; sings `fifth-2`, `auld`, `fourth-fifth` and his A in `octave`; listens to o11, o12, o12a; idles through `q-auld` | Talks o11, o12, o12a; listens; sings her A in `octave` (arcs on) | 240; both grow in place to 300 in the corners, 348.40 to 349.10 |
| S10 | Talks b33 to b38 | Listens (3 s of each), then idles turned to the guide | 300 in the corners |
| S11 | Sings `sing-d`, `count-d`, `sing-f`, `count-f`; **`idle` with no arcs through `turn-d`, `turn-f`, `rest` and `feel`, never `listen`**: nobody hears the viewer; talks b39, b40, b40a, b41 | Sings with him, an octave up (arcs on); idles as he does; listens to his lines | 300 in the corners |
| S12 | Talks b42 to b51; sings `fourth-q`, `swapped-q`; listens to o13a; idles through `q1`, `q2`, `q3`, `card`; **two hops right in `break`** (485.70 and 486.35), nobody talking | Talks o13a; listens; idles | 300; Merc at (1290, 840) from 486.88 |
| S13 | Talks b52, b53; listens to o14 | Talks o14; listens | 300; Merc (1290, 840), Tavi (1800, 840) |
| S14 | Grows in place to 400; idles past the last frame | Hops 190 px left to (1610, 840), growing to 400; idles past the last frame | 400 |

Notes for `tools/merc-shots.py`:

- Every sound has a singer in this film (FACTS 81), so no sound is a singerless `idle`: Merc sings
  every tune and pair, Tavi the octave's upper A and the four sounds of the turn.
- In `turn-d` and `turn-f` both are `idle` with no arcs, and the room has only its tone, so a muted
  viewer reads the sweep, not a host, as the clock. The same in `rest` and `feel`.
- Two entrances, both leaps, from opposite edges; one exit pair (the hook's slide); no `drop`
  anywhere; Merc's one pair of hops is in `break`; Tavi's one hop is the end card's.
- 4a is the one place a host listens to a voice with no body: Tavi's `listen` there is turned to
  the left edge, not to the subject.
- Start the two long performances first (trap 9). A chunk shown at 240 renders at 300, as Lesson
  5's did; S14's last chunk at 400.

## Sounds and captions

FACTS 82 holds every sound's notes. `tools/captions.py` describes each sound (`SOUNDS`), never
what it means, so a muted viewer knows what is playing and the predicts give nothing away:

| Cue | Caption |
| --- | ------- |
| `line-c` | [Merc sings the first line of "Twinkle, Twinkle"] |
| `line-fs` | [Merc sings the line again, from another note] |
| `shape` | [Merc sings the first line again] |
| `lines-c` | [Merc sings the first two lines] |
| `fifth`, `fifth-2` | [two notes: C, then G] |
| `tone` | [two notes: A, then G] |
| `semitone` | [two notes: F, then E] |
| `line-e`, `line-a` | [Merc sings the line from E], [Merc sings the line from A] |
| `compare` | [Merc sings the tune, then the swapped version] |
| `swapped` | [Merc sings the swapped version again] |
| `auld` | [Merc sings the first line of another tune] |
| `fourth-fifth` | [two notes, C then F; then C then G] |
| `octave` | [Merc sings an A, 220 Hz; Tavi sings an A, 440 Hz] |
| `sing-d`, `sing-f` | [Merc and Tavi sing the line together, from D], [... from F] |
| `count-d`, `count-f` | [one note to start: D], [one note to start: F] |
| `turn-d`, `turn-f` | [your turn: the line] |
| `fourth-q` | [two notes] |
| `swapped-q` | [Merc sings a line] |
| `predict`, `predict2` | [pause and predict] |
| `q0`, `q1`, `q2`, `q3`, `q-jumps`, `q-slide`, `q-auld` | [think] |
| `title`, `end` | [chime] |

`lift`, `hook`, `rest`, `feel`, `break` and `card` carry no caption: the picture holds them.
`line-fs`'s caption does not say how far the line moved, nor `auld`'s, `fourth-q`'s or
`swapped-q`'s what it is: each is a question's sound. Captions are 42 characters a line, two
lines, at most 20 characters a second, the speaker named only when it changes ("MERC:", "TAVI:"),
written as on screen (do, re, mi; F♯; "two As"; mercurypitch.com/pitch-training; FACTS 80).

The bed, for the sound round (FACTS 83): the open fifth on C only in the eight act transitions and
under `hook`, `q0`, `q1`, `break` and `card`; room tone alone in `predict`, `lift`, `q-jumps`,
`q-slide`, `predict2`, `q-auld`, `turn-d`, `turn-f`, `rest`, `feel`, `q2` and `q3`. The rows
above say "the pad swells" only where it may.

## Build checks (component rounds)

**How to check the board** (run from the project folder; each prints its findings and exits 1 if
anything fails; neither renders anything):

```bash
python3 -I tools/board-geom.py            # every still: floor, margins, hosts, strokes, type; flights; echo rings; type under 30 px
python3 -I tools/board-geom.py --tight    # the same, listing every clearance from 12 to 16 px
python3 -I tools/board-geom.py --fill     # the frame-fill table of § Camera plan
python3 -I tools/board-geom.py --dump 9m  # one still's boxes, in screen px (the start of a still's name)
python3 -I tools/board-sweep.py           # the 0.4 s rule; every landing's time in its row; every word-keyed time; every row's cues
python3 -I tools/board-sweep.py --md      # the closest-pairs table below
```

`tools/board-geom.py` holds this board's and HANDOFFS' numbers as data: 58 stills, each a list of
type boxes and strokes on screen, with the hosts that stand in it. A number changed in HANDOFFS is
changed there first. `tools/board-sweep.py` holds the 192 landings and reads the rows of this
file. After the re-time, map the times with `tools/board-clock.py` and run the sweep again; the
geometry does not depend on the clock. As it stands: 58 stills, 17 echo rings, three routes, the
promise's pull and the column's flight, 0 failures; 192 landings, 202 word-keyed times, 0
failures.

The motion rule is checked on pixels, in the build. These are binding, and each names what
Lesson 5's critics or this board's critic found, so it is designed out here, not found again.

- **Holds.** Each scene's lab clip goes through `measure.py render` before it joins the film: no
  hold over 0.5 s outside the end card, and no more than about 1.8 s of holds per 30 s in a clip
  with no host on screen (S2, S3). Check first: S3 (no host: the pull must move content at 8 px a
  second or more through its middle, 46.0 to 51.0); 1e (the predict: the ring timer and the idles
  only); 1f (the lift: its first 0.25 s, the shadow opening, must register before the travel);
  4a (something lands on each phrase: 54.20 to 55.16 the stairs, 55.52, 56.32, 57.09); 6e
  (`q-jumps`, held at F-two); 7d, 8e and 9j (ring timers and idles); 11c and 11g (the sweep,
  160 px a second, and its counter must each register); **11e (`rest`, 4.0 s: the reading mark
  at 79 px a second, two underlines and the hosts' idle)**; 11i (`feel`, two underlines); 12k's
  `card` (three cards drifting 14 px over 1.2 s, then leaving: if the drift measures as a hold,
  raise it to a counted event); and S14's last 5.0 s.
- **No single-frame pops**: every object fades or draws in over 0.2 s or more, and every fade
  under 0.3 s is linear. A bead's light comes up over 0.2 s linear. In 8i nothing appears large
  that has not been seen to grow: the chart is on screen once.
- **No empty frames at joins**: every cut carries an object across it (§ Scene table; HANDOFFS §
  The cuts). No scene begins on an empty room: S5 opens on the dimmed staircase, S9 on the dimmed
  miniatures, S12 on the guide's rows. **No hole inside a scene**: chapter 2's three places (band
  1, band 2's rows, the specimen's rows) are on screen from 112.50; chapter 5's chart stands in
  the frame's middle until the board opens under it.
- **The matched cut** (442.66): the guide's rows sit on the same pixels, within 2 px, in the last
  frame before the cut and the first after it; the room crossfades over 0.3 s (`L.roomCut`) with
  no one-frame spike from the near layer.
- **Two push-and-returns, no more**: in the camera track of the cut film, only 127.56 to 138.82
  and 246.51 to 255.95 leave a framing and come back to it by a camera move. In the second, the
  pills, their question and the hosts are frame-fixed and do not move; the strips' foot holds
  within 1 px (the push is about world (860, 820)).
- **The line is rigid.** In every slide of HANDOFFS' table, a dense sheet shows the seven bead
  centres keeping their offsets from one another to the pixel in every frame, no bead lit, no
  squash, no scale; the shadow is the only thing that changes shape. And **a slide is silent**:
  each tune starts only after its line has landed (24.22 after 24.12; 186.17 after 183.97; 201.01
  after 200.08; 419.84 after 419.31).
- **The letters keep up with the line** (7l): at each of the two visits all seven letters turn
  over together in 0.2 s as the line lands (217.90, 219.00), and the line rests 0.5 s on E. A
  still at 218.20 shows the line on E over E E B B C♯ C♯ B.
- **A bead is lit only while its note sounds**, in the colour of the host who sings it; no bead is
  lit in `predict`, `lift`, or any pause. A lit bead's halo ends 12 px past its edge. **Echo
  rings** only where § Type lists them, each reaching twice its bead's radius.
- **Gold** only where § Codes lists it; **dashes** only on Tavi's guesses, the contrast case and
  the guide's path on the viewer's turn. A still of 1j shows the six gold pairs told from the blue
  and chrome round them by every viewer the colour gate simulates.
- **Chapter 2's numbers build in the order the voice names them** (BRIEF): "+7" 141.66, "-2"
  148.31, "-1" 153.00, each large in the specimen first, then to its strip along its route; the
  other ten under `semitone`'s second note (four at 155.40, six at 156.25); no number shows
  during `lines-c` or `q-jumps`, and no row of the specimen is lit before 141.66 but the single
  row on "one" (120.84). Under Merc's rule only the letters, the three words and the tally land.
- **Chapter 5's board grows a row at a time**: 316.40, 322.50 (waiting), 341.24 (filled), 349.31.
  "P5 · 7" never travels: it stays on its ruler, and a short stem from the ruler's foot to the
  board's top edge ties the row to the measure.
- **The comparison is set in the quiet** (9m): nothing but a fade happens under "fourth."
  (341.75); the fifth's pair lands at 344.15, between the sound's two pairs; the label stands
  from 345.50 to 347.90.
- **Nothing listens** (S11): no violet line, no microphone, no reading, no host in `listen`
  during `turn-d` or `turn-f`; the sweep moves at an even pace and never pulses with a sound; it
  is parked at the guide's left edge from "Get ready" in both versions (389.33, 424.94).
- **The care** (BRIEF; FACTS 91): no line and no mark beside the guide invites anyone higher
  ("+3 semitones" stands only beside the voices' lines); "Resting? Just listen" stands through
  the whole second version at the status list's size; the doctor lines are never under 30 px,
  stand at full size alone through `rest`, and again from 434.00 to the cut; the stop line is on
  screen before any note is sung (374.94) and through both of the viewer's lines; the left block
  has no hole in it at F-turn.
- **The practise card reads in the order of its steps** (12i): address, range note, "then tap
  Interval Trainer", care line; no first-visit line there or on the end card.
- **Type sizes**: a still of each of 6i, 7g, 7l, 8g, 9d, 9l, 11c and 12f measures the evidence at
  48 px or more (§ Type lists it), and no still anywhere shows type under 30 px.
- **Rasterising**: the promise's three labels (largest at 1.5x) and the guide's names, the
  voices' lines and "Nothing listens" (largest at 1.2x) are rasterised at their largest size, so
  none is scaled up from a smaller bitmap.
- **Label landings, the 0.4 s rule** (§ Type, Staging). Swept by `tools/board-sweep.py` over every
  row of this board (192 landings): no two separate labels land under 0.40 s apart. The closest
  pairs, all kept at 0.40 s or more, are:

  | Pair | Times | Apart | Rows |
  | ---- | ----- | ----- | ---- |
  | kicker "FROM LESSON 4", the staircase with its names | 53.77, 54.20 | 0.43 | 4a |
  | "?" to "F♯", "mi = F♯" | 60.05, 60.45 | 0.40 | 4c |
  | chip "interval", chip "step" | 67.84, 68.38 | 0.54 | 4d |
  | chip "step", chip "leap" | 68.38, 68.84 | 0.46 | 4d |
  | chip "leap", chip "transpose" | 68.84, 69.28 | 0.44 | 4d |
  | mark "same", mark "up" | 87.37, 87.87 | 0.50 | 5e |
  | mark "up", mark "same" | 87.87, 88.37 | 0.50 | 5e |
  | mark "same", mark "up" | 88.37, 88.87 | 0.50 | 5e |
  | mark "up", mark "same" | 88.87, 89.37 | 0.50 | 5e |
  | mark "same", mark "down" | 89.37, 89.87 | 0.50 | 5e |
  | "-2", "a tone" | 148.31, 148.88 | 0.57 | 6g |
  | "-1", "a semitone" | 153.00, 153.53 | 0.53 | 6h |
  | the other six numbers, chip "step" | 156.25, 156.66 | 0.41 | 6h, 6i |
  | "same", the tally | 160.98, 161.45 | 0.47 | 6i |
  | the predict's question, pill "Yes: most notes are the same" | 242.34, 242.80 | 0.46 | 8d |
  | pill "Yes: most notes are the same", pill "No: it changes" | 242.80, 243.25 | 0.45 | 8d |
  | the board's row 1, the board's heading | 316.40, 316.90 | 0.50 | 9f |
  | row 2 filled, "P4 · 5" | 341.24, 341.75 | 0.51 | 9l |
  | the turn's block, back, "Resting? Just listen" | 416.40, 416.80 | 0.40 | 11f |
  | "Resting? Just listen", the readout, "do = F3" and "do = F4" | 416.80, 417.25 | 0.45 | 11f |
  | the readout, "do = F3" and "do = F4", "+3 semitones" | 417.25, 417.70 | 0.45 | 11f |
  | "enough singing for today", the doctor lines, full size | 433.55, 434.00 | 0.45 | 11h |
  | "FREE", the address | 494.25, 494.82 | 0.57 | 12i |
  | "2 octaves", hook line 1 | 519.57, 520.10 | 0.53 | 13a, 13b |
  | the lockup, the address | 524.59, 524.99 | 0.40 | 14 |
  | the address, "Interval Trainer and Leap are free" | 524.99, 525.39 | 0.40 | 14 |

  Every other landing is 0.6 s or more from its neighbours. The sweep's counter switches 0.6 s
  apart (each note of the line) and is counted as a landing each time. None of these pairs passes
  by definition only: in 4a the question (56.32) lands 1.16 s after the last stair is up (55.16);
  "2 octaves" (519.57) lands 0.40 s after the second octave has settled (519.17); the board's
  heading (316.90) follows a row that does not travel. The pairs at 0.45 s or less are the first
  to re-sweep on the voiced clock (4a, 4c, 4d, 6h to 6i, 8d, 11f, 11h, 14).
- **Clearances** (12 px from the floor, from every stroke and from other type; type inside x 120
  to 1800; no type or stroke inside a host's keep-out; 12 px from a singing host's arcs).
  `tools/board-geom.py` checks every still it holds, the three travelling numbers along their
  routes, the column's flight past the end card's type and every echo ring at its full reach.
  Type widths are estimates until the lab measures them, so the tightest are the first to check
  in a still. At 12.0 to 13.0 px by the script:
  - 7i, 7j: the letters "A" 12.4 px under the two lowest beads of the line on A.
  - 8g: the kind line 12.0 px under the two pills.
  - 10b to 10g (F0): the guide's "mi" and "fa" 12.0 px apart in their two columns; "an octave up"
    12.0 px right of Tavi's line; the care block's lines 12.8 to 13.0 px apart.
  - 12k: in the Leap card, the glyph's upper bead 12.0 px from its line, that line 12.0 px over
    the address, the eyebrow 12.2 px over the title.
  - 5c to 5h: "higher" 13.0 px from its arrow. 7j to 7l: the chip's two lines 13.0 px apart.

  What the critic found under 12 px, and where each stands now: 8d's question (7 px from the
  dashed line) is top right, 22 px over its pills and over 120 px from the dashed line; 7l's
  small letters are gone (three strips of 48 px, the nearest 12.4 px under a bead); 6d's
  syllables are 30 px on their own line, 24 px under their beads; 9n's "A3 · Merc" is 24 px left
  of its bead, clear of its halo; the ladders' counts stand 16 px clear of their letters, in two
  columns, all inside the frame; no tile and no tab exists; the feel capsules hold their type
  12.5 px or more inside them; the lines under the guide are 13.2 px apart at F0 and more after
  the push; "Rest today" is 16.6 px over its next line; the mix-up card's underline is 16 px over
  "on a piano".
- **Keep-out**: no label, mark or drawing within 20 px of a host's body box, in every framing,
  the moves included; only the chart's faint rows pass behind a host, masked. Watch: the rows at
  F-lift (x 224 to 1616 between keep-outs ending at 210 and starting at 1700); band 2's strips
  beside Merc at 240 (the first syllable starts at x 268; his keep-out ends at 184); chapter 5's
  ladder (its outer counts start at x 130) and rows (to x 1730; Tavi's keep-out starts at 1736);
  the guide at F-turn (Tavi's line with "an octave up" ends 12.5 px left of her arcs); Merc's
  hops (485.70 to 486.88: the floor empty, nothing drawn below y 300 from x 0 to 1400); the
  cards round Merc at (1290, 840), the Leap card 22 px over his keep-out.
- **Every move reads as itself** (shot grammar § 4): the three pushes, the two slow pushes and
  the pulls show the far, mid and near layers parting; 1k reads as a pass into a round bead's
  light, never a sideways bloom or a dissolve; every object move (the chart's changes of size and
  place, the specimen's pairs, the shrink into the card, the guide) moves with the room still.
  Whether the object moves read as flat zooms beside 1d's push is judged on the component
  rounds' clips (LEAD-ANSWERS 47).
- **Contrast**: every settled label at 4.5:1 or better in the lab clip, above all the ink-2 lines
  (her guesses, the syllables, the conditions, the small doctor lines and the cards' notes, all
  at 30 px), the labels that sit on the rows' 6 % stripes, and the type on the amber bars' row
  (none sits on a bar).
- **Pulses** scale about the label's left baseline and move no type a whole pixel a frame as it
  settles.
- **Captions**: nothing essential below y 896; no type below y 828.
- **Honesty**: nothing on screen that FACTS does not hold. Every letter is spelled as FACTS 82 and
  88 spell it (F♯, C♯, never G♭ or D♭; one letter per degree); the thirteen numbers are FACTS 22
  and 23's, signed; the tally is "1 leap · 6 steps · 6 repeats"; the board has three rows; no
  composer's name; no "unison", "half step" or "whole step"; no note name on the column and
  nothing on it but its rows, three beads, "an octave · 12" and "2 octaves"; the keys of the
  mix-up card carry no names. **Word for word** from `script.json`, FACTS or the page, split only
  at phrase ends: the hook; the recall's question, "mi = F♯" and "the names move with home"; the
  kind line; the comfort line, the comfort check's conditions in short (FACTS 50), the stop line,
  the doctor lines; "How did that feel?", its four answers and the three lines they lead to; the
  cards' lines (FACTS 93); the tease line and Lesson 7's hook. No first-visit line anywhere
  (FACTS 96).

## For the kit step

What the film needs that Lesson 5's kit does not have, each a drawing with a lab page of its own
before any scene uses it:

| Module | What | Used by |
| ------ | ---- | ------- |
| `L.tuneChart` | the chart by `place`, its rows, bead states (chrome, lit with its halo, ghost, dashed ring), lines, the strips under it at 48 px and **the lift** (one function, rigid) | every group |
| `L.gapMeasure` | the measure up a gap, with its row ticks, its counted rows and its hairlines to the two notes | B, C, E |
| `L.ladder` | letters at their rows, bare type at 48 px, in one column (the specimen) or two with counts (chapter 5's ruler) | B, C |
| `L.stairs` | Lesson 4's staircase on this chart's rows, with the home mark | A |
| `L.specimen` | two notes on ten large rows, the pair growing out of a band, the number that travels by a route | B |
| `L.board`, the mix-up card's rows | frame-fixed cards on `L.panel`, growing a row at a time; the miniatures | C |
| `L.guide` | thirteen rows, the path (amber, plain, ghost), the names in two columns that ride it, the sweep (parked, then running) and its bare counter | D |
| `L.readingMark` | a chrome mark that glides down a paragraph's left edge, with the underlines it passes | D |
| `L.column` | two octaves of rows, its beads and bracket | E |

`L.tease`, the care and feel blocks (`L.TURN.CARE`, `.FEEL`), `L.panel`, `L.pill`, `L.chip`,
`L.ringTimer`, `L.guess`, `L.bracket`, `L.arrow`, `L.check`, `L.lockup`, the room, the camera and
the hosts carry over; the band chart, the breath figure, the gauge, the folds and the ring are
Lesson 5's own and are not used.

## Decided (LEAD-ANSWERS 25 to 47), and where the board stands by it

v1's twelve questions are answered; none is open. The board is built on the answers:

| Call | The board |
| ---- | --------- |
| 25, 42 | Frame 0 is Lesson 5's figure on its pixels with filled chrome beads, no line and no arrows (1a) |
| 26 | Both hosts in the corners at frame 0 (1a) |
| 27 | Gold on the gaps that stay, the cold open's pairs included (1j, 7e to 7h, 12b) |
| 28, 44 | A still camera for chapters 1, 3 and 5; a slow push at chapter 4's `compare` (8f, 8g) |
| 29 | Chapter 2's close look is the specimen, an object; the two lines are stacked, at 0.75x (see below) |
| 30 | The letters are a ladder at their rows (6i, 9c, 9l) |
| 31 | The counter counts the line's seven notes, riding the sweep; it has no tab (see below) |
| 32, 41 | The recall is asked from off screen; Tavi turns to the voice (4a) |
| 33 | Three cards share the frame in the practise card's second beat (12j, 12k) |
| 34 | The title in two sizes (2) |
| 35 | Lesson 4's staircase and home mark redrawn (4a to 4d) |
| 36 | "What the picture does not do", below |
| 38, 43 | No first-visit line; the card's notes in the order of its steps (12i, 14) |
| 39 | The card's path as walked: the address, the range note, "then tap Interval Trainer"; Leap's "then tap Shape, then Leap" (12i, 12k) |
| 40 | Evidence at 48 px, nothing under 30 px, seventeen rows in chapter 3 (§ Type) |
| 45 | No cue moved; the tease's hook holds to the last 0.3 s before the cut and through the beat the re-time adds (13b) |
| 46 | FACTS 87, 93, § 4 and 96 corrected |
| 47 | The sight tests are named in § Build checks for the component rounds |

**Three places where v2 stands a step from a call, each forced by another call, for the director
to confirm:**

1. **The guide's names and the voices' lines are 44 px at F0 for 24 s** (358.45 to 382.50), and
   53 px through the turn (call 40 asks for 48). § Type gives the arithmetic. **Recommended**:
   the care block is the subject of those 24 s, and the guide's type is 53 px from the moment it
   is sung with. The other way is a guide that does not scale with the push, which breaks the
   board's rule that a world label rides its drawing.
2. **The two lines of chapter 2 are stacked at 0.75x, not 0.8x** (call 29). At 0.8x each band is
   15 px taller, and two bands, each with a line of 30 px syllables and a line of 48 px numbers
   under it, no longer fit between the kicker and the floor with 12 px between them: at 0.75x the
   lowest numbers end 20 px over the floor. **Recommended.**
3. **The sweep's counter has no tab** (call 31 says "on a tab riding the sweep"). The critic's
   item 13 found the tab's outline 5 to 7 px from its numeral, and asked for the outlines to go.
   A tab that clears a 48 px numeral by 12 px all round is 48 by 58 px, a second object riding
   the line. The counter is a bare numeral over the sweep's head. **Recommended.**

## What the picture does not do as the script notes it

- **"Tavi's hook lands in type in the "?"'s place."** Seventeen words cannot stand where a 64 px
  mark stood, 330 px from Tavi's corner. The hook lands top centre, on Lesson 5's own pixels for
  it, and the "?" gives way as it lands (1i).
- **"The hook stays in type to the cut."** It holds to 39.95 and leaves as the bead's light
  crosses it; the last 0.45 s before the cut are the full-frame field (1k).
- **Frame 0 "joined by a line"**, and "Merc at the left": calls 25, 26 and 42.
- **"The cold open's slide replays small beside it."** Cut (call 40): chapter 3's chart has
  seventeen rows so that its strips can be 48 px, and the cold open's slide is remembered by the
  ghost on C and the arrows (7e, 7g).
- **"Two letter strips ... under "I won-der" ... under the leap."** Nothing fits under the second
  band but its syllables and numbers. The letters stand in the specimen, at their rows (6i).
- **"Last, the tally."** The tally lands at 161.45, before the leap's letters, so that it has
  3.2 s on screen before the chapter card; landed last it would have 1.3 s.
- **"The two brackets stand side by side, from one C."** The two pairs stand two columns apart on
  one band of rows, both from the C row; a level line carries the fourth's F across to a bracket
  on the fifth's measure, and the bracket's two rows are the difference (9m).
- **Recap card 3, "the tune's own line a faint ghost behind it"** while the question is open
  would answer the question for a muted viewer. The ghost comes with the answer (12e, 12f).
- **"The letters."** is said 6.5 s after the letters have turned over on screen (183.97, then
  190.71): the picture answers the predict before the voice does. The slide cannot wait, since
  `line-e` must be sung from E.
- **The second showing of the doctor lines "to the cut"**: they stand at full size to 442.30 and
  fade over the last 0.35 s, so the matched cut carries only the guide's rows.
- **Chapter 5's chart at the critic's 1.25x**: it is 1.15x, the widest that holds the second
  tune's eight notes between the ladder and Tavi's keep-out (§ Camera plan, under the fill
  table).
