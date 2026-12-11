# Storyboard v1: Find Your Pitch, Lesson 7, "Slides, sirens and your range"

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

**How the board's numbers were checked.** Every type box is measured from the film's own four
font files in `assets/fonts/` (`tools/board_lib.py`'s `measure`, with PIL), as Lesson 6's board
measured its type after its second critic. Every still named in § Build checks was run through
`board_lib.check` at 12 px (type against the floor, the margins, the hosts, every stroke and
every other type), and every landing in the rows through a sweep of the 0.4 s rule. Both ran
inline and all pass; § Build checks lists what was run and the tightest clearances. The checks
are **not yet held as data** in `tools/board-geom.py` and `tools/board-sweep.py`, which still
hold Lesson 6's board: the brief for this step does not name those two files, so they were not
written (§ Open for the director, 6).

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
Merc at (1290, 840) and Tavi at (1800, 840), 300 px, turned toward it. They slide out to the right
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
- **The folds** (the recall): Lesson 3's vocal folds seen from above, as Lesson 5's film drew
  them.
- **The key and the workbench** (chapter 2): three strokes with their names, and a panel at the
  lower right that holds the lips, then the side view, then both, then the open question.
- **The gauge and the trace** (chapter 4): a horizontal bar over the chart and the dots a
  climbing note leaves under it.
- **The six bands and the two singers** (chapter 5): chrome outlines on a wider pitch axis.
- **The guide** (the turn): 25 plain lines and a hill, with no column, no band and no note names.
- **The grid** (the tease): two bars of four beats.

**The bottom 17 % is the caption band**: nothing essential below y 896 in any shot, and no type
below y 828 (the floor's rule is the tighter one). The care card keeps above y 864, as Lessons 4
to 6's did (it ends at y 640; the doctor lines' ink ends at y 824). Delivery as Lessons 1 to 6: a
clean master plus SRT and VTT from `cues.json`, never burned in.

**Motion with the sound off.** Every span longer than about 0.5 s has something that moves or
changes: a host who talks or sings, a line drawing on, an object moving, a label landing or
leaving, a counted pulse (§ Type), or a camera move whose slowest frame corner travels more than
8 px a second. A breathing glow and the near dust do not count. **Every hold of 0.3 s or more
falls in a pause of the script** (`predict`, `q0`, `q-trill`, `predict2`, `predict3`, `breathe`,
`turn`, `feel`, `rest`, `notice`, `q1` to `q3`, `break`, `card`, and the 0.6 s before the film's
first word), and every pause has the hosts' idle under it and one thing of its own that moves (a
ring timer, the head, a passing light, an underline, the cards' drift, a slow pull). The one span
with no host on screen (S2, and S1's last 0.6 s) carries the bead's flight and the title's own
zoom.

## Camera plan

Each move has one job and lands before the change it goes for. Moves in brackets are object
moves: the camera stays still and the object moves (the room does not part). Numbers in HANDOFFS
§ Framings and § Camera moves.

**The rules** (Lesson 6's, from its critics and its director's calls 115, 124, 132 and 141):

- Every move is a push or a pull, and the room's layers part at the turn's rates. A move with no
  parallax is named a zoom: there are two, the title's own 4 % and the end card's 3 %.
- **Every push's slowest frame corner travels more than 8 px a second.** The table gives each
  slow push's figure: the distance from its still point to the nearest frame corner, times its
  change of scale, over its length. This board plans no 3 % "settle" push: none could meet it.
- Nothing lands during a short push or a pull (2.2 s or less). Under a slow push (6 s or more,
  10 % or less) a label may land on its word, as in Lesson 6's final film: a world label rides
  the move, a frame-fixed one does not move with it.
- A cut is a scene change, never a camera move. Two cuts end a push: both are matched cuts
  (`L.roomCut`), with the carried object on the same pixels both sides.
- Lesson 5's limit of two push-and-returns was passed in Lesson 6's final film by its director's
  calls (six such moves). This board has eight pushes: six come back by a pull and two by a
  matched cut, each onto one thing while the viewer listens or watches it happen
  (§ Open for the director, 8).

| Time (board)    | Move | From, to | For | How it returns | Slowest corner |
| --------------- | ---- | -------- | --- | -------------- | -------------- |
| 0.00            | none: frame 0 is Lesson 6's last tease frame, at F0 | F0 | the last film's picture, picked up where it stopped | - | - |
| 4.31-5.61       | push in (power2.inOut) | F0 to F-col (1.3x) | "Let's see": the column gets the frame before its predict; landed 0.14 s before "Twinkle" | 37.60 | 119 px/s |
| 37.60-38.80     | pull out (power2.inOut) | F-col to F0 | the slice has settled: the hosts and the room come back for the definition and the hook | (its return) | - |
| 46.505          | cut | F0 to the title's own zoom | series identity | - | - |
| 46.505-50.105   | slow zoom out, 4 % (the series' title; no parallax) | the title | the series' title composition | - | - |
| (73.59-74.79)   | the column rises 130 px, narrows to 260 and its lines run out to x 1640 (object) | F0 | "What does a siren do?": the chart opens | - | - |
| 80.445-86.445   | slow push in, 6 % about the chart's middle (`L.steady(6)`) | F0 to F-siren | **signature 2**: attention closes in while the line sweeps | 86.75 | 10.2 px/s |
| 86.75-87.95     | pull out (power2.inOut) | F-siren to F0 | "One smooth hill": room for the marks | (its return) | - |
| 119.035-125.035 | slow push in, 10 % about the chart's left middle (`L.steady(6)`) | F0 to F-listen | listen: the dashes are drawn over the plain line; held through "ng" and its siren | 142.26 | 12.4 px/s |
| 142.26-143.46   | pull out (power2.inOut) | F-listen to F0 | "So the siren is the shape": the whole key and the three strokes | (its return) | - |
| (169.05-170.45) | the field closes and the column grows to P3, 1.15x (object) | F0 | "the column alone, larger": the range | - | - |
| 180.13-188.33   | slow push in, 9 % about the bracket's middle (`L.steady(8.2)`) | F0 to F-range | "And a range can move": the drifting ends | matched cut at `act4` (192.025) | 11.5 px/s |
| (193.90-195.10) | the column moves from F-range's pixels to P4 (object) | F0 | room for the gauge above and the trace beside | - | - |
| 218.105-225.105 | slow push in, 8 % about the trace's nearest point (`L.steady(7)`) | F0 to F-climb | **signature 3**: the note climbs, the gauge follows | 225.41 | 10.7 px/s |
| 225.41-226.61   | pull out (power2.inOut) | F-climb to F0 | "Higher up": the answer, and room for its words | (its return) | - |
| (245.48-246.28) | the chart shrinks once into the mix-up card's middle (object) | F0 | the evidence takes its place in the argument | - | - |
| (260.12-261.12) | the card's column comes back out and becomes the first of six bars (object) | F0 | a two-octave span becomes a voice type's band | - | - |
| (274.51-275.31), (300.30-301.00) | the six bands shrink to the side; later the two bars do, and the bands come back (object) | F0 | one subject at a time | - | - |
| 288.20-295.80   | slow push in, 8 % about the two bars (`L.steady(7.6)`) | F0 to F-singers | one range, two comfortable spans | 296.03 | 9.3 px/s |
| 296.03-297.23   | pull out (power2.inOut) | F-singers to F0 | Tavi's summary, in the shelf | (its return) | - |
| (310.49-312.79) | the guide's lines draw, then the hill along them (object) | F0 | the chart gives way to the thing the viewer sings with | - | - |
| 340.91-342.31   | push in (power2.inOut) | F0 to F-turn (1.2x) | "Otherwise, hum": the turn gets the frame | matched cut at `recap` (451.36) | 118 px/s |
| 391.25-392.45   | push in (power2.inOut) | F-turn to F-sing (1.5x) | "Now you": the guide fills the frame for the viewer's siren | 403.025 | 51 px/s |
| 403.025-405.025 | slow pull out (sine.inOut) | F-sing to F-turn | the window's last 2.0 s: the dashed hill alone, the frame opening for the question | (its return) | 31 px/s |
| 451.36          | matched cut | F-turn to F0 | the guide's lines keep their pixels and become the recap's chart | - | - |
| (451.50-452.70) | the lines glide left into the recap chart (object) | F0 | the chart takes the frame under its question | - | - |
| 543.235-549.435 | slow zoom in, 3 % (sine.inOut; at 3 % no layer parts that you can see) | F0 to F-end | the end card breathes to the last frame | does not: the film ends | - |

No two neighbouring scenes use the same camera move. Every push goes onto one thing: the column,
the siren's line, the three strokes, the drifting ends, the climbing note, the two singers, the
guide. The longest stretch with a still camera is 91.9 s (451.36 to 543.235: the recap, the cards
and the tease, their subjects changing by object moves and cuts; Lesson 6's was 93.5 s). F0 holds
about 61 % of the film's time and frames more than ten different subjects.

**The framings** (what each holds is in HANDOFFS § Framings; `x' = s x + ox`, `y' = s y + oy`):

| Framing | s | ox | oy | About | Used |
| ------- | - | -- | -- | ----- | ---- |
| F0 | 1 | 0 | 0 | - | most shots |
| F-col | 1.3 | -90 | -198 | world (300, 660): the column's left edge holds, its foot rises to y 813 | 5.61 to 37.60 |
| F-siren | 1.06 | -58.2 | -23.04 | world (970, 384), the chart's middle | 86.445 to 86.75 |
| F-listen | 1.1 | -64 | -38.4 | world (640, 384): the column's words stay inside the left margin | 125.035 to 142.26 |
| F-range | 1.09 | -86.4 | -38.16 | world (960, 424), the bracket's middle | 188.33 to 192.025 |
| F-climb | 1.08 | -64 | -39.52 | world (800, 494), by the trace's nearest point | 225.105 to 225.41 |
| F-singers | 1.08 | -90.4 | -31.44 | world (1130, 393), between the two bars | 295.80 to 296.03 |
| F-turn | 1.2 | -240 | -81.6 | world (1200, 408): the guide to x 840 to 1800, y 120 to 638 | 342.31 to 391.25, 405.025 to 451.36 |
| F-sing | 1.5 | -750 | -156 | world (1500, 312): the guide to x 600 to 1800, y 96 to 744 | 392.45 to 403.025 |
| F-end | 1.03 | -28.8 | -16.2 | the frame's centre | 549.435 |

**The lead subject fills the frame in every feature beat**, measured as its box against the frame's
width and against the 896 px above the caption band:

| Beat | Subject | Box on screen | Of the width, of the height |
| ---- | ------- | ------------- | --------------------------- |
| 1c to 1h, the predict, the tune and the slice (F-col) | the column with its words, its bracket and label, and the pills | 1475 x 686 | 77 %, 77 % |
| 4, the recall | the folds and the column under the question | 1168 x 630 | 61 %, 70 % |
| 5c, the siren (F-siren) | the chart with its words | 1559 x 560 | 81 %, 63 % |
| 6e to 6h, the two sounds (F-listen) | the chart over the key and the workbench | 1618 x 726 | 84 %, 81 % |
| 7c to 7d, the range (F-range) | the column with its bracket and labels | 1221 x 773 | 64 %, 86 % |
| 8f, the climb (F-climb) | the column, the trace and the gauge over them | 1221 x 739 | 64 %, 82 % |
| 8j, the mix-up card | two rows of type round one figure | 1340 x 690 | 70 %, 77 % |
| 9c to 9d, the six bands | six bars with their names | 1476 x 576 | 77 %, 64 % |
| 9h, the two singers (F-singers) | the two bars with their labels, beside the small bands | 1504 x 643 | 78 %, 72 % |
| 10b to 10e, the care (F0) | the care card beside the guide | 1464 x 552 | 76 %, 62 % |
| 11i, the viewer's siren (F-sing) | the guide beside the care card | 1564 x 648 | 81 %, 72 % |
| 12a to 12f, the recap | the chart under its question, over its answer | 1471 x 699 | 77 %, 78 % |
| 12h to 12k, the cards | two cards | 1560 x 724 | 81 %, 81 % |
| 13, the tease | the grid beside the hook | 1264 x 385 | 66 %, 43 % |

One row is under 60 % one way: **the tease** is a figure two rows high (claps on 1 and 3, a dashed
row on 2 and 4), set on beat columns 320 px tall so that it is not a thin strip, with the hook's
three lines beside it and the hosts under the hook. The siren's hill itself is 1145 x 210 px at
F-siren, a long low shape by its nature (9 semitones in 6 s); the chart round it, with its lit
band and its two hatched ends from edge to edge, is the subject, and that is what CURRICULUM's
signature shows.

## Persistent actors

1. **The range chart.** One object the whole way. Frame 0 shows its column as Lesson 6's film
   left it. In the cold open its semitones become lines, its band gets the word "middle" and its
   ends theirs, the tune lights on it and the slice slides on it. It stands without its words
   through the promise and carries the note through the recall. In chapter 1 it rises and narrows
   and its lines run out to the right: the chart opens, and the siren sweeps it. In chapter 2 the
   same hill is drawn on it twice more. In chapter 3 its field closes and the column stands
   alone, larger, under a bracket whose ends drift. In chapter 4 the gauge stands over it, a note
   climbs it, and it shrinks once into the mix-up card. In chapter 5 it comes back out of that
   card as a bare two-octave outline, the first of six bands. The turn has no chart: the hill
   leaves it for the guide. In the recap the guide's lines become its field, and it answers the
   first two questions. Every change happens on screen, never under a chapter card; across a cut
   it keeps its pixels.
2. **The note.** One bead keeps one identity: the tune's first note (1f), the bead that flies
   to the title's staff (1k, 2) and back to the column (3a), glides in the promise (3a), hops to
   "a higher note" in the recall (4b), drops to the siren's low note and becomes its head (5b,
   5c, 6e, 6h), climbs the column (8f) and sweeps the guide (11e to 11i). It is amber while a
   host sings it, chrome otherwise.
3. **The slice.** The tune's seven beads, their thread and a gold frame, one rigid group: closed
   in 1g, slid in 1h, back on the column in 8h, small in the mix-up card (8j), lit again in the
   recap (12d). Gold touches nothing else.
4. **Tavi's dashes.** Every belief and guess she voices is dashed ink-2 with a "?": "more notes
   = a better singer?" (1a), "most of it?" (1e), "a good singer has the widest range?" (8b), "at
   the bottom?" (8e), "tenor?" and "alto?" (9b), "hit your notes?" and "voice flips?" (11b,
   11c), "effortful?" (11l), "not always?" (12f). The mix-up card's belief and the recap's second
   question keep the dashes.

## Signature moments

1. **The slice** (1f to 1h). A tune plays, and each note lands as a bead on its own line of a
   column two octaves tall, a thread running from bead to bead. A gold frame the height of the
   whole column closes down round the seven beads: less than half. Then the framed tune lifts
   off its lines, slides up into the hatched top without changing shape, and comes back to rest
   in the lit middle.
2. **The siren** (5c, and its two returns in 6e and 6h). The lit band and the two hatched ends
   run the whole width of the chart. A glowing line leaves the low note and sweeps to the right:
   it rises without a step, turns round two lines under the band's top edge and comes back down
   to where it began, and Merc rises and settles with it. Then the same hill is drawn again in
   dashes, and again as a pair of thin lines, and all three show at once on one path.
3. **The climb** (8f). A note steps up the column from its lowest line to its highest. Over the
   chart a bar shrinks as the note leaves the bottom, waits where it is shortest, then grows to
   its full length at the top; under the bar each step leaves a dot, and the dots lean in toward
   the column a third of the way up and swing far out at the top.

## Codes

- **The chart is a pitch canvas**, so it takes the app's canvas set (MASTER-PLAN § 5; BRIEF §
  Brand). **Amber `#f59e0b`** is a host's sung line and the note while a host sings it: the tune's
  beads and thread, the three sirens, the hosts' paths and the head on the guide. A lit line is
  5 px amber with a soft halo that reaches 12 px past it; at rest it is 4 px at 70 % with no halo.
  **A bead is lit only while its note sounds**: amber fill and a halo 12 px past its edge, so
  12 px of clearance from a bead clears its light too. Violet, the singer's colour on the app's
  canvas, is never drawn: this film has no singer's line. No mint: nothing is ever "in the band".
- **Chrome `#c3ccd6`** is every mark that no host sings: the column's lines and outline, every
  bracket, the range's ends, the note that climbs in chapter 4 and its trace, the six bands and
  their middle beads, the singers' bars and brackets, the viewer's dashed hill and its head.
  Ink `#e6edf3` labels; ink-2 `#a8b3bf` secondary labels and lines not yet said; aqua `#2dd4bf`
  only the chapter cards' numerals. Never `#6e7681` for text. Blue `#58a6ff` and orange
  `#ff7448` appear once each as a small dot (r 6) before "Merc: lower" and "Tavi: an octave up".
- **Gold `#ffd84d` marks one thing, the slice**: the frame round the tune (1g, 1h, 8h), its nine
  counted steps (1g), the same slice in the mix-up card (8j) and in the recap (12d), and a 2 px
  rule under the words "9 of 24". It is never on a bead, the band, a siren or the guide.
- **Lit and dimmed are a word, a pattern and a brightness.** The lit band is ink at 14 % between
  two 2 px chrome edges, and its word is "middle", always (LEAD-ANSWERS 13, 38). The two ends are
  the room's dark under a fine chrome hatch (1 px lines at 45 degrees, 8 px apart, 30 %), and their
  word is "the ends". The two labels stand **left of the column, outside it**: "middle" level
  with the band's middle, "the ends" level with the top end. The foot end carries the same hatch
  and no second label (the script counts three words), and the two ends always light, dim and
  pulse together. The labels stand wherever the column is on screen and not under a card; S3 and
  S4 show it without them, as the script notes. In the chart the band's fill (7 %) and the ends' hatch (20 %) run the
  field's whole width.
- **"Comfortable middle" is never on the band and never level with it** (LEAD-ANSWERS 13, 26).
  The places the words stand: the chip by Merc, under the band's foot (1i); the hook, over
  the column's top (1j); the promise's second label, level with the top end (3b); the chip left
  of the gauge, over the column's top (8h); the mix-up card's second row, under its figure (8j);
  and the noticing line's answer, on a guide with no column (11n).
- **Tavi's beliefs and guesses** are dashed ink-2 (`L.GUESS`: a 3 px underline, dash 10, gap 8)
  with a "?". Two other things are dashed, and neither has a "?": the lip trill's stroke (its
  dashes are its sound) and the viewer's hill on the guide, as the app's guide draws it.
- **The three strokes of chapter 2** differ in texture only, never in height: "oo" a plain 4 px
  line; the lip trill 10 px wide dashes, 22 to the second along the path (8.2 px a dash and its
  gap), laid over the plain line with gaps that show it; "ng" two 2.5 px lines 11 px above and
  below the path. The key shows each at three times the size.
- **A pitch is never a size.** Notes differ by line; every bead on a drawing is the same size as
  its neighbours. When a drawing changes size, all of it does, on screen, by an object move.
- **A slide is silent, and rigid**: no bead lights while the slice slides or the note hops, and
  the slice moves as one group (Lesson 6's lift: light, never a shadow).
- **Nothing scores, grades or celebrates.** No tick, count or glow answers a glide. The only
  checks in the film stand on a predict's winning pill and on Tavi's "not always?". The mark on
  the open question in chapter 2 is a "?", and stays one.
- **Illustrations are tagged**: the drifting ends carry the chip "illustration" (7d); the gauge
  carries "illustration: the shape, not measurements" for as long as it is on screen (8c to 8j's
  shrink). Every sung line is drawn from the numbers it is synthesised from (FACTS 102), so the
  sirens and the tune need no tag.
- Every coloured thing also has a label or a word.

## Type

As Lessons 1 to 6. Kickers JetBrains Mono 500 30 px, uppercase, tracking .18em, ink-2, at
(120, 110). Big ideas Instrument Serif italic, 48 to 170 px. Numbers Outfit 600 tabular. Diagram
labels Outfit 600. On-screen text is a label, a number or a key term, never a narrated sentence,
except the hook, the care lines (the comfort line, Lesson 3's care line, the stop line, the
doctor lines), the feel lines and the cards' lines, carried word for word (BRIEF).

**Sizes. Nothing in the film is under 30 px.** The evidence is 48 px or more on screen where it
is counted: "the whole tune: 9 of 24 semitones" (40 px in the world, 52 at F-col, where it lands
and is read), "9 of 24" (48), "“Twinkle”: 9 of 24 semitones" (48 in the recap), "Merc: lower" and
"Tavi: an octave up" (48 in the world, 58 at F-turn), the tease's beat numbers (48). The column's
words are 36 px ("middle") and 30 px ("the ends") wherever the column stands at its own size or
smaller, and grow only with the camera (47 and 39 px at F-col). At 36 px: the six bands' names,
the key's names, the chapter's marks ("no steps", "turns round here", "never the whole range",
"least"), Tavi's dashed beliefs. At 32 px: pills and their tags, the study labels. At 30 px:
chips, the stanza under the hill, the labels along the guide's hill, small print (Inter), the
cards' notes. The doctor lines at full size are Inter 40. A typographic quote is measured as the
film sets it.

World labels (anything that names a part of a drawing) ride the camera and scale with it;
frame-fixed type (kickers, chapter cards, pills and their tags, the hook, the chips that define a
term, the shelf's words, the workbench, the cards, the care card and the feel block, the recap's
questions) never scales and never rides a move. **The column's two labels are world labels that
do not scale with an object move**: they keep 36 and 30 px at every place the column takes, and
follow its left edge (HANDOFFS § The column). World type that a push enlarges is rasterised at
its largest size (HANDOFFS § Shared formulas, Moving type).

**Chapter cards** are Lesson 1's, as Lesson 6's, **all five at one size**: the numeral in aqua
(Instrument Serif italic 250 px) beside the title in chrome serif italic 140 px (the longest,
"02 Lip trills and “ng”", about 1,140 px wide by measure), centred on baseline y 480. The script's
lead from a chapter's last line to its first is 2.2 s (LEAD-ANSWERS 35; Lesson 6's was 2.9 s), so
**each card comes in from the cut + 0.05 s** (0.85 s, expo.out; its alpha linear over 0.35 s),
breathes from scale 1 to 1.03, and leaves up fast (0.38 s, power3.in) 0.1 s before the chapter's
first line: it stands whole for about 1.0 s (§ Open for the director, 7). **Under every chapter
card the drawing's strokes stand at 10 % and its lines and fills at 25 %, and its labels are
hidden**; a stroke that crosses the title's ink, or stands in a gap of it, stands at 0 under the
card (Lesson 6, calls 114, 121 and 123). What a chapter replaces stays, dimmed, under its card and
gives way on the chapter's first line; what was hidden under a card leaves from hidden. Five
numbered cards ("01 What a siren does", "02 Lip trills and “ng”", "03 How many notes?", "04 Why
the middle?", "05 Voice types") and "Sing it" with no numeral, at 170 px; the recap and "Next
time" are kickers only ("QUICK CHECK", "NEXT TIME"). Card 01 comes before the recall (LEAD-ANSWERS
22), so S4 opens on it and S5 has none.

**The four words** of the lesson's page have no strip in this film (FACTS 105). Each term comes
as a chip beside the thing it names, on its own word: "siren" (5b), "range" (7d), "comfortable
middle" (1i, and with "= tessitura" in 8h), "voice type" (9c).

**At most about 20 words stand at once outside the cards** (LEAD-ANSWERS 34). The cards are the
chapter cards, the care card, the mix-up card, the workbench's open question, the recap's
question line, the rest and practise cards and the end card. The fullest frames: the hook's frame
(20 words: the hook's eleven, the chip's six, "middle" and "the ends"); chapter 2's side view
(19: the key's four, the side view's twelve, the column's three); chapter 4's reveal (22: the
kind line's nine, "least", the column's three, the gauge's three and its small print's six).
Each row says what leaves as the next thing lands.

**Staging (the 0.4 s rule).** No two separate labels land within 0.4 s of each other anywhere in
the film. A label that is part of an object landing with it (a pill's text, a chip's word, the
gauge's three words and its print, a card's lines, the bands' names coming back with the bands)
counts as that object; a label switch counts as a landing; a line lighting from ink-2, a pulse or
a glow does not. Leaving is not landing, but nothing lands where something else is still leaving.
The closest pairs on this board: the title and its series line, and the end card's two lines,
0.40 s each by design; 301.00 and 301.44 (the bands back with their names; "a label, not a
box"), 0.44 s; 267.56 and 268.14 ("Tenor"; "Alto"), 0.58 s; 13.71 and 14.30 ("middle"; "the
ends"), 0.59 s (§ Build checks).

**Lines not yet said.** A block of lines that is on screen before the voice reaches it stands at
ink-2 and lights to ink line by line (or part by part) as each is said, 0.3 s linear, and stays
lit: the chip's two lines (1i), the comfort line's third line (10c), the doctor lines at full
size (11k), "a change of register · every voice has them" (11c), Tavi's summary (9i), the mix-up
card's second row (8j), the rest card's lines and the practise card's (12h to 12k). Lines the
voice never says in that scene stay at ink-2: Lesson 3's care line (5f), the side view's gloss
(6g), the gauge's print, the practise card's unvoiced notes.

**Timing of text and marks**: unless a row says otherwise, a label fades in over 0.2 s from its
word and out over 0.2 s, **linear** (every fade under 0.3 s is linear, never eased); "up fast" is
0.3 s: it rises 16 px on power3.in while its alpha falls linearly. A replacement label slides the
old one up 12 px as it fades and the new one in from 12 px below, 0.25 s, the slides eased and
the alphas linear. Slow-moving type is drawn in a composited layer at sub-pixel positions
(HANDOFFS § Shared formulas, Moving type). **A ring timer** (r 24) stands 16 px after the measured
end of its question or its last pill, on the line's middle; it draws round over its pause and
fades out over the 0.2 s after it, linear. There is **no ring timer, counter or clock in
`breathe`, `turn`, `feel`, `rest` or `notice`** (LEAD-ANSWERS 27).

**Counted pulses** (Lesson 2's, measured): a label of 48 px or more scales 1.2 about its own left
baseline, up over 0.15 s and back over 0.6 s; a pill, a chip or a capsule scales 1.08 about its
own centre; a bead scales 1.2 about its centre; smaller type lights from ink-2 to ink and back;
a line or a zone "lights once" (its stroke to ink, or its fill up by half, over 0.15 s and back
over 0.6 s). **A bead or its label pulses, never both at once.** **An echo ring** (2 px chrome
growing from a bead's edge to twice its radius as it fades over 0.5 s) is used only where nothing
stands within its reach: the column's top bead (1a), the bead as it lands on the column (3a), the
bracket's top tick (1j), each band's middle bead (9d). Glows are accents and never stand in for
motion.

**Clearances.** No type within 12 px of the floor, of any stroke (a line, a bead, a bracket, a
capsule, a panel's edge, the gold frame, a hill) or of other type, on any 60 fps frame, moves and
pulses included; type inside a capsule, a chip or a panel stands 12 px or more inside it. A type
box is the string's measured advance by its own ink, top to bottom. All type stays inside x 120
to 1800. The chart's faint lines and fills are ground, not strokes; the band's two chrome edges
and the hatch are strokes. Several lines of one text (the comfort line, the stop line, the doctor
lines, a card's note) are one object with its own leading. A plate, where one is needed, is its
text box plus 4 px; this board needs none: every label stands 12 px or more from every stroke
instead. **Contrast**: dim strokes and fills, never labels; every settled label stays at 4.5:1 or
better (ink on the ground 16.0:1, ink-2 8.9:1), and a label whose group dims is hidden while it
is dim.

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
(HANDOFFS names every cross-group frame). Two cuts are matched cuts that end a push (`act4`,
`recap`). What each cut carries:

| Cut | At | Carries |
| --- | -- | ------- |
| S1 to S2 | 46.505 | the hook's two lines, on the same pixels; the note, in flight to the title's staff |
| S2 to S3 | 50.105 | the note, in flight back to the column; the column's lines; both hosts, landed |
| S3 to S4 | 59.74 | the column at C0 with the note at rest on it; the hosts at Corners |
| S4 to S5 | 73.17 | the column with the note on its higher line; the folds; the answer in type |
| S5 to S6 | 105.865 | the chart at P1 with its plain hill and its words; the stanza; the care card |
| S6 to S7 | 167.195 | the chart with three strokes on one path; the key; the open question |
| S7 to S8 | 192.025 | the column at P3 under its bracket, on F-range's pixels (matched cut) |
| S8 to S9 | 258.27 | the mix-up card, with the chart small in its middle |
| S9 to S10 | 308.03 | the six bands with their names and shaded overlaps; the shelf's three texts |
| S10 to S11 | 340.89 | the guide with its amber hill; the care card; "Nothing listens" |
| S11 to S12 | 451.36 | the guide's 25 plain lines, on F-turn's pixels (matched cut) |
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
with a time is the word a builder keys to.

### Cold open, title, promise and recall [A]

World positions are F0 pixels; HANDOFFS § Framings maps them to the screen in each framing. The
column stands at C0, Lesson 6's own place for it (x 300 to 660, 25 lines from y 778 up to y 250,
22 px apart), from frame 0 to the end of the recall.

| #   | Time (cues) | Shot line | On screen | For | Out | Carried |
| --- | ----------- | --------- | --------- | --- | --- | ------- |
| 1a  | 0.00-4.09 (`open`, `o1`) | WS two-shot beside the column · eye level · 50 mm · F0, static: frame 0 on Lesson 6's last tease frame's pixels · a soft key glow behind each host; no colour on the column · thirds: the column on the left third (x 300 to 660, y 250 to 778), its bracket and label right of it, Merc (1290, 840) and Tavi (1800, 840) at 300 in the lower right, both turned toward it · real time · continuous | **Frame 0 is finished, and it is Lesson 6's last tease frame** (its 13b; `review/storyboard-00/l6-draft03-tease-524.60.jpg`): the two-octave column, its middle half lit as twelve row bands and its two ends at 60 %, three chrome beads on its centre line (foot, middle, top), the chrome bracket up its right side and "2 octaves" beside it, both hosts where that frame has them. Three things differ, each on purpose (HANDOFFS § Carried from Lesson 6): the hook is not in type (Tavi asks her own question first), the kicker "FIND YOUR PITCH · LESSON 07" stands top left (it leaves 4.10 to 4.30), and the hosts idle. For 0.6 s only the hosts' idle moves (the script's lead). From 0.60 Tavi talks, turned to Merc; he listens. On "more" (1.64) the column's top bead scales 1.2 with one echo ring: the highest note. On "better" (3.17) her belief lands in type by her, dashed under, right-aligned over her corner: "more notes = a better singer?" (x 1330 to 1800, baseline 596) | The misconception, as a sincere question, in the film's first second (FACTS 104); the last film's picture, picked up where it stopped | continuous | The column, bare of any tune; her belief |
| 1b  | 4.29-7.09 (`b1`) | **push in (4.31 to 5.61, power2.inOut) from F0 to F-col, 1.3x about the column's left edge**: the column grows to x 300 to 768, y 127 to 813, 28.6 px a line, the staves and bokeh parting behind; the hosts hold their places in screen space · it lands 0.14 s before "Twinkle" and stays to 37.60 | Merc talks, turned to the column; Tavi listens. As the push starts the three chrome beads slide off the column onto its bracket and shrink into three ticks, foot, middle and top (4.31 to 4.91, 0.08 s apart, the foot first): the column is bare, and it stays bare until the predict's hold has ended. Nothing lands during the push; her belief is frame-fixed and does not move. On "“Twinkle”" (5.75) a tag names the tune, top right of the column: "“Twinkle, Twinkle”" (x 860, baseline 180) | "Let's see": the experiment gets the frame | continuous | The bare column at F-col; the tune's tag |
| 1c  | 7.34-18.47 (`b2`) | MS on the column · F-col, static · the column on the left 40 %, the words right of it over the hosts | Merc talks. On "two" (11.62) the bracket's lower half lights, and on "octaves," (12.01) its upper half (each 0.75 s): two octaves, counted. On "twenty-four" (12.97) the label grows to "2 octaves · 24 semitones" (its second part lands; 52 px on screen) and **the column's semitones become lines**: a light runs up its 25 lines, foot to top (12.97 to 14.17, 0.05 s a line), each line staying at ink 30 %, while the twelve row bands close into one lit band between two chrome edges (13.20 to 13.80). On "semitones." (13.71) the band gets its word, "middle", left of the column, level with the band's middle; 0.59 s on (14.30) a fine hatch draws over both ends (0.4 s) and their word lands level with the top end, "the ends". Her belief leaves up fast (15.85 to 16.15). On "most" (16.43) the pill "Most of it" lands right of the column (from x 900, centred y 262), and on "less" (17.50) "Less than half" under it (centred y 336); each scales 1.08 once as it lands | The page's predict, aloud, with both units, by 0:18.5; lit and dimmed get their words | continuous | Two pills; the column on its lines, still bare |
| 1d  | 18.77-20.77 (`predict`) | as above · both hosts idle, turned toward the pills | A ring timer draws round a small dot right of the second pill, 16 px clear of it, over the 2.0 s; the pad swells (FACTS 103). **Nothing sits on the column**: no bead, no line, no gold (BRIEF, Must never appear) | The viewer predicts | continuous | Pills |
| 1e  | 20.97-22.06 (`o1a`) | as above | The ring timer fades (20.77 to 20.97, linear). Tavi commits: on "Most" (20.99) her dashed tag lands right of the first pill, on its baseline: "most of it?" | Her tempting guess, so the kind line has someone to answer | continuous | Her tag on the first pill |
| 1f  | 22.36-26.36 (`twinkle-col`) **signature 1** | as above · Merc sings (a breath in from 22.06; sound arcs on), Tavi idles, turned to the column | **The tune draws as it plays.** On each note's onset (22.36, 22.86, 23.36, 23.86, 24.36, 24.86, 25.36) its line lights across the column and an amber bead lands **on that line**, lit, at its place in a thread that runs left to right across the column (seven places 58.5 px apart on screen, x 358 to 710); a 2.5 px amber thread runs from each bead to the next while the note lasts, arriving on the next onset. A bead rests (amber at 70 %, no halo) when its note ends; its line goes back to rest. At 26.36: seven beads on three lines (one, eight and ten steps above the band's foot: E3, B3 and C♯4, never named on screen), joined by one thread, all of it inside the lit band | The tune is heard once and reads with the sound off: each note is a place on the column | continuous | Seven beads and their thread |
| 1g  | 26.66-32.33 (`b3`) | as above | Merc talks. On "Less" (26.68) the second pill gets its ink check (drawn on, 0.3 s) and the first dims its stroke: a muted viewer has the answer before anything else moves. On "half:" (27.23) her tag gives way to the kind line, "a fair guess" (a switch, in place). On "whole" (28.30) **a gold frame the height of the whole column closes down round the tune** (28.30 to 29.10, power2.inOut): its top edge comes down to the highest bead's line and its foot comes up to the lowest's, and it stands there, 3 px, just outside the column: the slice. On "nine" (30.12) the bracket's label switches to "the whole tune: 9 of 24 semitones" and the nine steps inside the frame light gold one by one, foot to top (30.12 to 30.84, 0.09 s apart, nine separate cells 2 px apart), then ease back (to 31.60); on "twenty-four." (31.46) the chrome bracket's two halves light once | The reveal: less than half, counted on the object (FACTS 27, 104) | continuous | The slice: beads, thread, gold frame |
| 1h  | 32.58-37.60 (`b4` to "sits.") | as above | On "slice" (34.19) the gold frame lights once; the pills, the check, the kind line and the tune's tag leave up fast (34.25 to 34.55). On "you" (35.59) **the slice lifts off its lines** (35.59 to 35.79: it rises 6 px and brightens 15 %, the column's lines dim to 40 %), on "choose" (35.80) "you choose where" lands right of the bracket (serif italic 48; x 860, baseline 410), and the slice **slides up six lines as one rigid thing** (35.85 to 36.55, power2.inOut; 172 px on screen), its top four steps inside the hatched end; it rests 0.15 s and **comes back** (36.70 to 37.40) to the lines it was sung on, sets down and loses its light (37.40 to 37.60): settled in the lit band. No bead lights; nothing sounds but his voice | "You choose where the slice sits", shown by moving it | continuous | The slice, at rest; "you choose where" |
| 1i  | 37.60-42.28 (`b4`, "Put it" to the end) | **pull out (37.60 to 38.80, power2.inOut) from F-col to F0**: the column back on its frame-0 pixels, its label 40 px · WS two-shot beside the column | Nothing lands during the pull. On "singing" (38.95) a chip of its own lands **by Merc, at the floor, left of him** (a panel x 756 to 1156, y 690 to 806): "comfortable middle:" at ink-2 over "where singing feels easiest", which lights as he says it; on "comfortable" (41.37) the first line lights (0.3 s, linear). The chip is under the band's foot (y 646) and 96 px right of the column: level with neither the band nor its top (LEAD-ANSWERS 26). The band keeps its one word | The term, defined at its first use, on a mark that is not the band (FACTS 32) | continuous | The chip; the slice |
| 1j  | 42.48-45.205 (`o2`) | as above | "you choose where" and the bracket's label leave up fast (42.10 to 42.40). Tavi asks, turned to Merc. On "Why" (42.50) the hook's first line lands top centre, over the column's top: "Why is your comfortable middle" (serif italic 60, centred, baseline 130); on "worth" (43.33) its second, "worth more than your highest note?" (baseline 200). On "highest" (44.20) the bracket's top tick scales 1.2 with one echo ring | The hook, in her words and in the title's, by 0:45.2 | continuous | The hook in type |
| 1k  | 45.205-46.505 (`hook`, and the gaps round it) | WS · F0, static · the hosts slide out to the right: Tavi 360 px (45.305 to 45.755, power2.in), Merc 800 px behind her (45.305 to 45.905) | The pad swells. The chip, the column's two labels, the bracket and the column fade (45.50 to 45.90, linear), the gold frame, the thread and six of the beads last (45.80 to 46.10). **The tune's first bead stays**: it lights amber, lifts off its line (46.00) and flies toward the title's staff, turning chrome as it goes (46.00 to 46.90, sine.out), across the cut. From 46.10 the hook stands alone on the room, in ink, on the pixels the title will hold it on | Into the title, on the question and the note the tune starts on | match cut on the hook's type | The hook; the note, in flight |
| 2   | 46.505-50.105 (`title`) | full-frame type · centre symmetry · slow zoom out 4 % (the series' S2; no parallax) · no hosts until 49.25 | The series' title composition under the carried hook: five living staff lines fade in (46.505 to 46.80; the lowest at y 696, 28 px apart), five quarter notes hop in with the sting's five chimes (46.555 to 46.915), each sending a ripple, and the note lands on the middle line (46.90) as the title's bead. The title lands under the hook (46.76; chrome serif italic 120, centred, baseline 360), "Slides, sirens and your range", and under it "Find Your Pitch · Lesson 07" (Outfit 48, baseline 460; 47.16). The notes bob 8 px on a 1.2 s cycle. From 48.93 the type leaves up fast, the hook with it (to 49.23), while the column's lines come up under it at C0 (48.93 to 49.23, linear); the five notes fade with the staff (49.23 to 49.83) and the bead lifts off its line and flies back to the column (49.25 to 50.25, sine.out). **Both hosts leap in** from opposite edges, Merc from the left to (110, 840) and Tavi from the right to (1800, 840), at 300 (from 49.25, in the air 49.40 to 49.83, settled 50.05) | Series identity; the hook read whole under the lesson's name (6.7 s in type, 42.50 to 49.23) | continuous across the cut: the bead in flight | The note, in flight; the column; both hosts |
| 3a  | 50.105-53.90 (`b5` to "siren,") | WS · F0, static · thirds: the column on the left third, the three labels right of it from x 760, level with its top end; Merc at (110, 840), Tavi at (1800, 840), 300 | Merc talks from his first word, landed. Kicker "BY THE END" (50.12; x 120, baseline 110). The column stands with its lit band and hatched ends and **without its words**, as the script notes. The note lands on the column's centre, on the line the tune began on (50.25), with one echo ring. On "warm" (51.51) "warm up: one gentle siren" lands (Outfit 44; x 760, baseline 250). On "gentle" (52.38) **the note glides** up nine lines and back, without a step (52.38 to 53.78: 0.65 s up, 0.1 s at the top, 0.65 s down, sine.inOut), silent: the siren, promised as a shape | The promise, part 1, on the object that will teach it | continuous | The kicker, label 1, the note at rest |
| 3b  | 54.03-56.30 ("start" to "middle,") | as above | On "start" (54.03) "start to find your comfortable middle" lands under the first (baseline 310): level with the column's top end, 63 px over the band's top edge, never level with the band (LEAD-ANSWERS 13). Nothing on the column moves or lights: the band is not pointed at | Part 2 | continuous | Labels 1 and 2 |
| 3c  | 56.41-59.74 ("and know" to the end) | as above | On "voice" (57.13) "voice types: what they can and can’t tell you" lands under the second (baseline 370), and six small two-octave outlines step out to the right of the column, low to high, each a little higher than the last (57.13 to 57.85, 0.12 s apart; x 820 to 1440, y 480 to 722); on "can’t" (58.44) the stretch they share lights once. The kicker, the three labels and the six outlines leave up fast after "you." (59.42 to 59.72), before the cut | Part 3; what the cold open has not shown | cut on `act1` - 0.15 (59.74) | The column; the note on its line; both hosts |
| 4a  | 59.74-61.49 (`act1`) | full-frame type over the dimmed column · F0, static · hosts at 300 in the corners | The column dims (its lines and fills to 25 %, its edges and hatch to 10 %; what crosses the title's ink to 0); card "01 What a siren does" in from 59.79, out up fast 61.11 to 61.49 | Chapter 1 opens before the recall, so the recall is the chapter's first beat (LEAD-ANSWERS 22) | continuous | The column (dim) |
| 4b  | 61.59-66.995 (`b6`) | WS · F0, static · the column on the left third; the folds centre right (a 340 px box centred (1010, 470)); the question top centre; hosts at 300 in the corners | Merc talks. Kicker "FROM LESSON 3" (61.61; it leaves 72.70 to 72.90). The column comes back up (61.50 to 61.80). On "sing" (63.65) the note on the column lights once, and on "higher" (64.02) **it hops up seven lines** (64.02 to 64.42, an arc), landing with a squash: a higher note, as a higher place. On "what" (65.06) the question lands top centre, "A higher note: what are your vocal folds doing?" (serif italic 56, baseline 190). On "vocal" (65.47) Lesson 3's folds grow out of a small chrome ring (65.47 to 66.37), seen from above, nearly closed and shimmering; on "doing?" (66.50) their label lands under them, "vocal folds, from above" (Outfit 30, ink-2) | Retrieve Lesson 3, asked afresh (FACTS 105); the note ties the question to the column | continuous | The folds, the question, the note on its higher line |
| 4c  | 67.295-69.095 (`q0`) | as above · both hosts idle, turned toward the folds | A ring timer right of the question, 16 px after its end, over the 1.8 s; the pad swells; the folds shimmer | The viewer answers in their head | continuous | As above |
| 4d  | 69.295-73.17 (`b7`) | as above | Merc talks. On "Stretched" (69.31) **the folds stretch**: a quarter longer, front to back, and thinner (69.31 to 70.31, power2.inOut). On "longer" (69.80) the question switches to the answer, "longer and tighter: faster" (serif italic 64). On "faster." (71.97) their shimmer quickens by half and the note on its higher line lights once | The answer, on the object that taught it; "them", for chapter 1's first line | cut on `o3` (73.17), the same framing both sides | The folds, stretched; the answer; the column and the note |

### Chapters 1, 2 and 3 [B]

The chart stands at P1 through chapters 1 and 2: the column x 300 to 560, its 25 lines from y 648
up to y 120 (22 px apart) running on to x 1640, 180 px a second, so the siren's 6.0 s fill the
field. The shelf under it is y 670 to 828. In chapter 3 the column stands alone at P3 (x 520 to
934, y 120 to 727). All places and every label are in HANDOFFS § World.

| #   | Time (cues) | Shot line | On screen | For | Out | Carried |
| --- | ----------- | --------- | --------- | --- | --- | ------- |
| 5a  | 73.17-74.625 (`o3`) | WS · F0, static · **the chart opens** (object) · hosts at 300 in the corners | Tavi asks, turned to Merc. The answer in type leaves up fast (73.20 to 73.50) and the folds' label fades. On "siren" (73.59) the column rises 130 px and narrows to 260 px while its 25 lines run out to the right, to x 1640 (73.59 to 74.79, power2.inOut): time now runs left to right beside it. The folds shrink to half and glide to the field's top right corner (centre (1500, 232)); the note rides its line to the column's middle | The step's question; the column becomes the chart | continuous | The chart at P1; the folds, small |
| 5b  | 74.825-80.145 (`b8`) | WS · F0, static · the chart across the top (x 169 to 1640, y 120 to 648), the shelf under it | Merc talks. On "It" (74.84) the band's word comes back, "middle", left of the column; on "them" (75.47) "the ends", level with the top end. The folds stretch smoothly and ease back, once (74.99 to 76.59, sine.inOut): "stretches them smoothly"; they fade (76.60 to 76.90). On "one" (76.92) the chip lands in the shelf: "siren: one smooth glide, up and back down" (Outfit 36, a capsule x 603 to 1317, centred y 730). On "low" (78.47) the note drops to the tune's first line and slides out to the field's left edge (78.47 to 79.07): the siren's head, parked on its low note, an amber ring | What a siren is, in eight words, before it is heard | continuous | The chart; the head, parked; the chip |
| 5c  | 80.445-86.445 (`siren`) **signature 2** | WS on the chart · **slow push in, 6 % about the chart's middle (80.445 to 86.445, `L.steady(6)`), F0 to F-siren**, the room's layers parting at the turn's rates · Merc sings and rides the glide, rising and settling with the line (a breath in from 80.145; arcs on); Tavi idles, turned to the chart | In the 0.2 s before the sound (80.245 to 80.445) the band's fill and the ends' hatch run out across the whole field: lit and dimmed from edge to edge. **The siren's glowing line sweeps the chart**: the head leaves its mark and travels right at 180 px a second, drawing a 5 px amber line with its halo: it rises evenly for 2.8 s to two lines under the band's top edge (83.245), holds level for 0.4 s (83.645), and comes down evenly to the line it left (86.445), at the field's right edge. The whole line glows while it sounds and settles to a plain 4 px line over the 0.6 s after. No step, no label, nothing else moving on the chart | CURRICULUM's signature, as it shows it: the siren's line sweeping the chart, the band lit and the ends dimmed (LEAD-ANSWERS 38) | continuous | The hill, whole |
| 5d  | 86.745-93.34 (`o4`) | **pull out (86.75 to 87.95, power2.inOut) from F-siren to F0** · WS | Tavi talks; the chip leaves up fast (86.75 to 87.05). On "no" (88.31) "no steps" lands over the rising line (x 640, baseline 357) and a light runs up that slope (0.6 s). On "turned" (89.88) the level top lights once and a small chrome bracket marks the two semitones left above it, up to the band's top edge (89.88 to 90.28); on "inside" (90.73) "turns round here" lands beside it (x 1124, baseline 274). On "lit" (91.38) the band's fill lights once across the chart | What she saw, in her words, then the step's Notice as her question (FACTS 106) | continuous | Two marks on the hill |
| 5e  | 93.54-98.20 (`b11` to "range.") | WS · F0, static | Merc talks. On "never" (95.69) **both hatched ends light once, together**, across the chart's whole width (0.75 s): the line touched neither. On "whole" (96.84) "never the whole range" lands in the top end's zone (x 600, baseline 197) | The reason is the siren's own, not the band's (LEAD-ANSWERS 26; FACTS 46) | continuous | Three marks |
| 5f  | 98.44-105.865 (`b11`, "When" to the end) | as above · the care card in the shelf (x 440 to 1480, y 690 to 822) | On "When" (98.44) "no steps", "turns round here" with its bracket and "never the whole range" leave up fast (to 98.74). On "your" (98.75) **the care card lands whole in the shelf**, in the page's order: the app's leaf icon and the comfort line in bold, "Sore, hoarse or unwell today? Just listen along." (Outfit 700 34), over Lesson 3's care line at ink-2, "Lesson 3’s care lines still apply: stop if your voice feels scratchy or hoarse." (Outfit 500 30). Then three short labels land under the hill's arch, one under another, centred on its top (Outfit 30): "gentle" on "gentle," (100.12), "about speaking volume" on "about" (101.27), "only as high as is easy" on "only" (103.32); the hill's start, its whole length and its top light once with them | The instruction, for later: no line asks anyone to sing here (FACTS 106); the care, on screen in the page's place (LEAD-ANSWERS 15) | cut on `act2` - 0.15 (105.865) | The chart with its hill; the three labels; the care card |
| 6a  | 105.865-107.615 (`act2`) | full-frame type over the dimmed chart · F0, static | The chart dims (its hill to 0 where it crosses the title, 10 % elsewhere) and every label hides; card "02 Lip trills and “ng”" in from 105.915, out up fast 107.235 to 107.615 | Chapter breath | continuous | The chart (dim) |
| 6b  | 107.715-110.685 (`o5`) | WS · F0, static · both hosts shrink in place to 240 at (100, 840) and (1820, 840) (107.72 to 108.42): the drawings get the room | Tavi asks. The chart comes back with its two labels; the stanza and the care card leave from hidden. The hill stands as a thin plain amber line: the "oo" siren just heard. On "lip" (108.11) **the key lands in the shelf**, three strokes in a row, each with its name (Outfit 36): a plain line, "oo", with an ink tick after it (just heard); a row of short wide dashes, "lip trill"; two thin lines a hair apart, "ng". The second and third stand at ink-2 | The chapter's question; three sounds get three strokes and three names before any is drawn on the chart (LEAD-ANSWERS 36) | continuous | The key |
| 6c  | 110.885-114.765 (`b12`) | as above · the workbench at the lower right (a panel x 1060 to 1700, y 548 to 820), under the hill's falling side | Merc talks. On "lip" (110.98) the key's second entry lights. On "loose," (112.94) the workbench panel lands with a small drawing of loose lips, seen from the front; on "buzzing" (113.72) the lips flutter (0.6 s) and "brrr" lands beside them (Outfit 36) | What a lip trill is, drawn where it happens (FACTS 107) | continuous | The lips |
| 6d  | 115.015-118.735 (`b12a`, `q-trill`) | as above | On "Will" (115.03) the pill "The line changes" lands under the hill's rising side (from x 640, centred y 580); on "change?" (115.73) "The same line" under it (centred y 652). `q-trill`: a ring timer right of the second pill over the 2.0 s; the pad swells; a soft light runs along the plain line once (116.90 to 117.80) | The film's predict, in words (LEAD-ANSWERS 17) | continuous | Pills |
| 6e  | 119.035-125.035 (`siren-trill`) | **slow push in, 10 % about the chart's left middle (`L.steady(6)`), F0 to F-listen**, held to 142.26 · Merc trills and rides the glide (a breath in from 118.735; arcs on); Tavi idles | **The same hill, drawn again, in dashes.** The head sweeps the path once more at the siren's own pace, and behind it the lip trill's line is laid along the same path: short dashes, 22 to the second, 10 px wide over the 4 px plain line, with gaps that show it. The buzz is in the stroke: no dash is higher or lower than the path. In the panel the lips flutter for as long as it sounds | The answer, seen before it is said: the path does not move | continuous | Two strokes on one path |
| 6f  | 125.335-126.43 (`b12b`) | F-listen, static | On "same" (125.56) the second pill gets its check and the first dims; both leave up fast after the line (126.45 to 126.75) | The reveal | continuous | The key, the lips |
| 6g  | 126.68-135.655 (`b13`) | as above | Merc talks. On "“Ng”" (126.70) the key's third entry lights, and in the panel the lips give way to a small side view of a head (a switch, 126.75 to 127.15), "brrr" leaving with them. On "“sing”:" (128.96) "as in “sing”" lands in the panel. On "back" (130.19) the back of the tongue rises to meet the soft palate (0.5 s); on "soft" (131.88) its label lands, "soft palate:" in ink over "the back of the roof / of your mouth" at ink-2 (three lines, Outfit 30). On "through" (134.53) a chrome arrow draws out through the nose (to 135.20) | What "ng" is, with its one gloss on screen (FACTS 12, 107) | continuous | The side view |
| 6h  | 135.955-141.955 (`siren-ng`) | as above · Merc hums and rides the glide (a breath in from 135.655; arcs on) | **The same hill a third time**: behind the head the "ng" line is laid as two thin lines, one 11 px above the path and one 11 px below, just outside the dashes. Now three strokes stand on one path and none hides another: the plain line in the middle, the dashes over it, the pair outside. In the panel the arrow through the nose lights for as long as it sounds | One path, three sounds, all visible at once (LEAD-ANSWERS 36) | continuous | Three strokes on one path |
| 6i  | 142.255-148.775 (`o6`, `b13a`, `o6a`) | **pull out (142.26 to 143.46, power2.inOut) from F-listen to F0** · WS | Tavi re-explains. The side view's words leave (142.30 to 142.60). On "shape," (143.61) a light runs the whole path, all three strokes at once. On "sound" (144.74) the key's three entries light in turn (0.15 s apart). On "choice?" (145.61) "one line · three sounds" lands over the key (Outfit 36; x 250, baseline 692). On "Yes." (146.50) the three samples in the key light once. On "those" (147.97) the key's second and third entries scale 1.08 once | The step's Notice, in her words; then her own question | continuous | The key; the summary |
| 6j  | 148.975-158.615 (`b14`) | WS · F0, static | Merc talks. On "Both" (149.00) the lips come back beside the side view in the panel (149.00 to 149.40). On "partly" (152.52) each drawing shows its narrowing: two small chrome arrows close on the opening between the lips, and two on the back of the mouth (to 153.12); on "close" (152.93) "partly closed" lands under the two (Outfit 36, centred x 1380, baseline 800). On "teachers" (155.72) the two pairs of arrows light once; on "used" (157.98) the key's second and third entries light once. Nothing shows what the narrowing does: the drawings stop where the line does | Why those two: the answer names both, and claims nothing more (FACTS 13, 14; BRIEF, Must never appear) | continuous | Two drawings, "partly closed" |
| 6k  | 158.815-167.195 (`o7`, `b15`) | as above | The two drawings and "partly closed" leave (158.62 to 158.82). On "Do" (158.84) the open question lands in the panel as a card: a chrome "?" in a ring, and "do they help singers?" (Outfit 40). On "open." (161.09) the "?" scales 1.08 once. On "Studies" (162.12) one line fills the card under the question, "studies that test singers: still few" (Outfit 30). On "no" (165.34) the "?" scales once more: it stays a question mark, neither a tick nor a cross | An open question, honestly left open (FACTS 16, 17) | cut on `act3` - 0.15 (167.195) | The chart with its three strokes; the key; the card |
| 7a  | 167.195-168.945 (`act3`) | full-frame type over the dimmed chart · F0, static | The chart, the key and the panel dim, their labels hidden; card "03 How many notes?" in from 167.245, out up fast 168.565 to 168.945 | Chapter breath | continuous | The chart (dim) |
| 7b  | 169.045-171.41 (`o8`) | WS · F0, static · **the field closes and the column grows** (object) · hosts at 240 | Tavi asks. The three strokes fade (169.05 to 169.35) and the field's lines draw back into the column, right to left (169.05 to 170.05), while the column widens to its first shape and grows to P3, 1.15 times its size (169.25 to 170.45, power2.inOut; x 520 to 934, y 120 to 727), its two labels with it; the key, the summary and the card leave from hidden. On "reach?" (170.91) the column's top line lights once | "The column alone, larger": the step's question is about the column itself | continuous | The column at P3 |
| 7c  | 171.61-179.86 (`b16`) | MS on the column · F0, static · the column centre left, its bracket and labels right of it (x 962 to 1509) | Merc talks. On "range" (171.85) "range: lowest note to highest" lands right of the column (Outfit 40; x 990, baseline 380). On "lowest" (173.23) the column's foot line lights and a chrome bead lands at its right end; on "highest." (174.20) its top line and a second bead, and a chrome bracket draws up between the two (174.20 to 174.90; x 962). On "Two" (175.47) "2 octaves: a guide, not a rule" lands under the first label (Outfit 36, baseline 440). On "voices" (178.72) the bracket's two ends each stir once, 6 px (0.5 s) | The word "range", on the column's two ends; two octaves is a guide | continuous | The bracket and its two labels |
| 7d  | 180.11-192.025 (`b17`) | **slow push in, 9 % about the bracket's middle (180.13 to 188.33, `L.steady(8.2)`), F0 to F-range**, held to the cut | The two labels leave up fast (180.13 to 180.43), and at 180.45, on "range", the chip "range" lands at the bracket's middle (a chip x 990 to 1098, centred y 424). On "move." (181.19) **the bracket's two ends begin to drift**, the top between two semitones down and two up, the foot the same, each visit leaving a faint chrome tick where it stood (to 190.70), and the chip "illustration" lands under them (x 990, centred y 594). On "recordings" (182.76) the study's label lands, four words and none of its numbers: "one study · repeated recordings" (Outfit 32; x 990, baseline 330). On "lowest" (185.96) the foot's ticks light once, on "highest" (187.38) the top's. On "varied" (189.46) "varied by several semitones" lands (Outfit 36, baseline 520). The labels land inside the slow push, each on its word (§ Camera plan, the rules) | A range can move: one study's gist, drawn as a drift and tagged as a drawing (FACTS 26, 108) | matched cut on `act4` - 0.15 (192.025) | The column at P3 under its bracket, on F-range's pixels |

### Chapters 4 and 5 [C]

Chapter 4's chart stands at P4: the column x 420 to 700, its lines from y 758 up to y 230; the
gauge over the space to its right (a bar x 720 to 1420, y 120 to 144); the trace under the gauge,
on the gauge's own axis. Chapter 5's six bars stand on a wider pitch axis, 12 px a semitone, their
feet from y 658 up. Hosts at 240 at the edges throughout. All places in HANDOFFS § World.

| #   | Time (cues) | Shot line | On screen | For | Out | Carried |
| --- | ----------- | --------- | --------- | --- | --- | ------- |
| 8a  | 192.025-193.775 (`act4`) | full-frame type over the dimmed column · **F0 from the matched cut**: the column, its bracket and its ticks keep the pixels F-range gave them and only the faint room crossfades to rest (0.3 s, `L.roomCut`) | The drawing dims and its labels hide (192.075 to 192.275); card "04 Why the middle?" in from 192.075, out up fast 193.395 to 193.775 | Chapter breath | continuous | The column (dim) |
| 8b  | 193.875-199.01 (`o10`) | WS · F0, static · **the column moves to P4** (object, 193.90 to 195.10, power2.inOut): it narrows to 280 px and settles lower left of centre, its two labels with it · hosts at 240 | Tavi asks. The bracket, its ticks, the chip, the study's label and "illustration" leave from hidden. On "middle" (194.68) the band's fill lights once (the band's own word, and hers). On "good" (196.58) her belief lands dashed, right of the column: "a good singer has the widest range?" (Outfit 36; x 1040, baseline 540). On "widest" (197.80) the column's top and foot lines light once | The step's question, then the mix-up's belief as her own (FACTS 109) | continuous | The column at P4; her belief |
| 8c  | 199.21-214.185 (`b19`) | as above · the gauge over the chart, clear of the column's height (its bar 86 px over the column's top) | Merc talks. Her belief leaves up fast (199.21 to 199.51). On "small" (199.68) the study's label lands in its place, five words and none of its numbers: "one small study · quietest notes" (Outfit 32). On "quietest" (204.03) **the gauge lands**: a horizontal bar draws left to right over the space beside the column (204.03 to 204.83) with its three words on one row above it, "less" at its left end, "push" over its middle, "more" at its right end, and its small print under it for as long as it is on screen, "illustration: the shape, not measurements" (Inter 30, ink-2). On "pitches" (205.38) the column's 25 lines run out under the gauge, faint, to its right end (to 206.18). On "least" (209.47) the bar's left end lights once; on "push" (209.88) the word "push" lights. The study's label leaves (210.90 to 211.20). On "very" (211.68) the pill "At the very bottom" lands low right (from x 1080, centred y 560); on "higher" (213.35) "Higher up" under it (centred y 634) | The study's gist; the gauge named before it moves; a predict that does not hold its answer (LEAD-ANSWERS 32) | continuous | Gauge, pills |
| 8d  | 214.485-216.485 (`predict2`) | as above · both hosts idle, turned toward the pills | A ring timer right of the second pill over the 2.0 s; the pad swells. Nothing is on the column or under the gauge | The viewer predicts | continuous | As above |
| 8e  | 216.685-217.805 (`o10a`) | as above | The ring timer fades. Tavi commits: on "At" (216.71) her dashed tag lands right of the first pill: "at the bottom?" | Her tempting guess | continuous | Her tag |
| 8f  | 218.105-225.105 (`climb`) **signature 3** | MS on the column and the trace · **slow push in, 8 % about a point by the trace's nearest dot (`L.steady(7)`), F0 to F-climb**, the room's layers parting · **neither host sings**: both watch, turned to the chart, with no sound arcs | The note lands on the column's lowest line (218.00) and **climbs to its highest, a line every 0.25 s** as its note sounds, waiting half a second longer a third of the way up (220.105 to 220.855) and holding the top (224.605 to 225.105). At each line the gauge's fill moves to that note's push: it shrinks from a third of the bar to its least, waits, then grows to the whole bar. And at each line the note leaves a chrome dot under the gauge, level with itself and as far from the column as the fill is long, each dot joined to the last by a 3 px line; a hairline drops from the fill's end to the newest dot. So the trace has two axes that are already on screen: its height is the note, and its distance to the right of the column is the push. It leans in toward the column a third of the way up and swings out to the gauge's far end at the top | The study, made visible: least near a comfortable pitch, greater towards the top (FACTS 85, 109) | continuous | The trace, whole |
| 8g  | 225.405-231.93 (`b20`) | **pull out (225.41 to 226.61, power2.inOut) from F-climb to F0** · WS | On "Higher" (225.43) the second pill gets its check and the first dims. On "near" (226.54), the pull landing, the trace's nearest dot scales 1.2 once. The pills, the check and her tag leave up fast (227.60 to 227.90). On "push" (228.66) the kind line lands where hers stood: "a fair guess: higher notes do need more push" (Outfit 32; x 1040). On "least" (229.36) the nearest dot is marked "least" (Outfit 36, right of it). On "top." (231.41) the trace's top dot and the full bar light once. No number and no note name marks any dot, and the trace's shape is given no name | The reveal, opening on the pill's own words; the kind line answers her with a fact (FACTS 31) | continuous | The trace and its one mark |
| 8h  | 232.18-240.805 (`b21`, and the gap after it) | WS · F0, static | The kind line and "least" leave up fast (232.20 to 232.50); the dot stays. On "comfortable" (233.06) the chip lands **left of the gauge's "less" end and tied to it by a short chrome line, over the column's top** (a panel x 150 to 690, y 62 to 178): "comfortable middle" in ink and "= tessitura" at ink-2 on its first line, "where singing feels easiest" on its second. It is off the chart's height axis, and never on the band (LEAD-ANSWERS 26). On "least" (236.59) the gauge's fill goes back to its least and the nearest dot lights once. On "tessitoora." (239.42) "= tessitura" lights. As the line ends **the gold slice comes back on the column** (240.31 to 240.71: its frame draws on at the lines the tune was sung on, its seven beads and thread come up inside it), and at 240.45 "9 of 24" lands at its left (Outfit 48, a 2 px gold rule under it) | The hook, answered in a sentence; the term named apart from the band; the slice back before her conclusion (LEAD-ANSWERS 28) | continuous | The chip; the slice; the trace |
| 8i  | 240.805-244.205 (`o11`) | as above | Tavi asks, turned to Merc. On "widest" (241.38) the column's top and foot lines light once; on "best" (243.43) the gold frame lights once | The better idea as her question, resting on the slice and the study | continuous | As above |
| 8j  | 244.405-258.27 (`b22`) | full-frame card · F0, static · **the chart shrinks once into the card's middle** (object, 245.48 to 246.28, power2.inOut) | Merc says "Right." On "good" (245.48) **the mix-up card takes the frame** (a panel x 290 to 1630, y 100 to 790): the gauge, its print, the chip, its tie and the faint lines leave (245.48 to 245.78) while the column with its slice and the trace with its nearest dot shrink to 0.64 and settle in the card's middle, and the card's first row lands: the eyebrow "COMMON MIX-UP" (ink-2) over the belief, dashed under and with no "?", "a good singer has the widest range" (serif italic 60). At 246.90 "least" lands again by the small trace's nearest dot. On "common" (247.92) the eyebrow lights. On "better" (249.76) the second row lands under the figure: the eyebrow "BETTER" over "a slice, sung with ease, in your comfortable middle" (serif italic 56) at ink-2, lighting part by part: "a slice" (253.82), "sung with ease" (255.38), "in your comfortable middle" (256.66). On "“Twinkle”" (252.34) the small slice's label switches from "9 of 24" to "“Twinkle”: 9 of 24 semitones" (Outfit 40) and its frame lights once. Two key phrases, one figure: the card keeps under half of its page's words | The belief named, word for word, only after she has left it; the better idea; both pieces of evidence small between them (LEAD-ANSWERS 30, 34) | cut on `act5` - 0.15 (258.27) | The mix-up card, complete |
| 9a  | 258.27-260.02 (`act5`) | full-frame type over the dimmed card · F0, static | The card's figure dims and its words hide; card "05 Voice types" in from 258.32, out up fast 259.64 to 260.02 | Chapter breath | continuous | The card's figure (dim) |
| 9b  | 260.12-262.42 (`o12`) | WS · F0, static · **the card's column comes back out and becomes the first of six bars** (object, 260.12 to 261.12) | Tavi asks. The card's panel and rows leave from hidden; its small column grows, loses its slice, its band and its hatch as it goes, and settles as a plain chrome outline two octaves tall at the left of a wider pitch axis (x 222 to 438, y 370 to 658): a two-octave span, about to be given a name. On "tenor," (260.76) her dashed tag lands where the third bar's name will stand, "tenor?"; on "alto?" (261.71) "alto?" where the fourth's will | The step's question; the column becomes a voice type's band | continuous | One outline; her two tags |
| 9c  | 262.62-270.89 (`b24`) | WS · F0, static · six bars across the frame (x 222 to 1698), each 216 px wide and two octaves tall, each standing higher than the last, their names over them | Merc talks. On "names" (263.50) the chip lands in the shelf: "voice type: a name for a kind of voice" (Outfit 32; x 250, baseline 742). Then **the six bands land as he names them**, low to high, each a chrome outline rising from its foot with its name over its top (Outfit 36), and none carries a note name: "Bass" on "bass," (265.77), "Baritone" (266.52), "Tenor" (267.56), "Alto" (268.14), "Mezzo-soprano" (268.85), "Soprano" (270.05). "Tenor" and "Alto" take the places of her two dashed tags and light once as they land | Voice types are names; the app's six, with no note names (FACTS 41, 110; LEAD-ANSWERS 34) | continuous | Six named bars |
| 9d  | 271.19-274.19 (`band-notes`) | as above · **no host sings**: both listen, turned to the bars, with no sound arcs | The six are heard, low to high, half a second each: a chrome bead lights at the middle of each bar as its middle note sounds in the page's soft tone (271.19, 271.69, 272.19, 272.69, 273.19, 273.69), each with one echo ring, each bead higher than the last | Chapter 5 is heard (LEAD-ANSWERS 33) | continuous | Six bars |
| 9e  | 274.49-278.18 (`b25`) | WS · F0, static · **the six bars shrink to the side** (object, 274.51 to 275.31): outlines at 0.37, upper left (x 222 to 768, y 250 to 445), without their names | The chip leaves up fast (274.25 to 274.55) and the names hide as the bars start to shrink. On "Two" (274.51) one range bar draws up in the frame's middle (275.00 to 275.60; x 1030 to 1230, y 150 to 636), and at 275.63, on "same", its two name tags land over it side by side: "Singer A" and "Singer B". On "Same" (276.90) the pill "Yes, the same type" lands right of the bar (from x 1300, centred y 330); on "type?" (277.75) "Not always" (centred y 404) | The page's predict, word for word | continuous | One bar, two tags, two pills |
| 9f  | 278.48-280.48 (`predict3`) | as above · both hosts idle | A ring timer right of the second pill over the 2.0 s; the pad swells. Tavi does not guess here, so no kind line follows | The viewer predicts | continuous | As above |
| 9g  | 280.68-287.925 (`b26`) | as above | On "Not" (280.70) the second pill gets its check and the first dims; both leave up fast (281.90 to 282.20). On "where" (284.02) "where it is most comfortable" lands right of the bar (Outfit 36; x 1290, baseline 340); on "how" (286.67) "how it sounds" under it (baseline 400) | The reveal: what else a teacher listens for (FACTS 37) | continuous | Two labels |
| 9h  | 288.175-295.82 (`b27`) | MS on the two bars · **slow push in, 8 % about a point between them (288.20 to 295.80, `L.steady(7.6)`), F0 to F-singers** | The two labels leave up fast (288.18 to 288.48). On "One" (288.19) **the bar splits into two with the same ends** (to 288.99): they slide apart to x 760 to 960 and x 1300 to 1500, each under its own tag. On "up" (289.49) an outlined bracket draws up Singer A's bar, higher up (a 3 px chrome outline, never a lit fill); on "could" (290.37) "could be a soprano" lands under her bar (Outfit 36). On "lower" (292.94) Singer B's bracket draws, lower down; on "could" (294.01) "could be a mezzo-soprano" under hers | One range, two comfortable spans, two "could be"s, as the voice says it (FACTS 38) | continuous | Two bars, two brackets, two labels |
| 9i  | 296.02-299.505 (`o13`) | **pull out (296.03 to 297.23, power2.inOut) from F-singers to F0** · WS | Tavi re-explains. On "One" (296.04) her summary lands whole in the shelf at ink-2, centred: "1 range · 2 comfortable middles · 2 labels" (Outfit 40, baseline 772), and its first part lights as the two bars' top and foot edges light together; "2 comfortable middles" lights on "two" (297.30) with the two brackets, "2 labels" on "two" (298.64) with the two labels. The summary stands in the shelf, under the bars' feet: it is level with nothing lit | The step's Notice, in her words | continuous | The summary |
| 9j  | 299.705-308.03 (`b28`) | WS · F0, static · **the swap** (object, 300.30 to 301.00): the two bars shrink to the upper left without their words, and the six bars come back to their place with their names | Merc says "Yes." The summary leaves up fast (300.00 to 300.30). On "label," (301.44) "a label, not a box" lands in the shelf (serif italic 56; x 250, baseline 744). On "spans" (303.32) **the stretches where neighbours overlap shade**, pair by pair, low to high (303.32 to 304.12): for each pair, the stretch both bars cover fills at ink 10 % from the middle of one bar to the middle of the next; on "overlap." (303.92) "the spans overlap" lands in the shelf (Outfit 32; x 660). On "range" (305.30) the small print lands beside it, "broad bands; books draw them differently" (Inter 30, ink-2; x 1000). On "alone" (305.80) the two small bars' shared top and foot light once; on "name" (306.69) the six names dim to ink-2 and come back | A label, not a box; a range alone names nobody (FACTS 39, 41) | cut on `sing` - 0.15 (308.03) | Six bars, shaded; three texts in the shelf |

### Sing it and your turn [D]

The guide is a world drawing at the right (x 900 to 1700 at F0: 25 plain lines 18 px apart, y 168
to 600, the siren's 6.0 s across them at 133.3 px a second), so the pushes enlarge it. It has no
column, no lit band, no hatch and no note names: nothing on it is anyone's range. The left block
is frame-fixed (x 236 to 570 for the care card; the feel block from x 262) and nothing of it
stands below y 828. Both hosts at 300 in the corners. HANDOFFS § The guide and the turn.

| #   | Time (cues) | Shot line | On screen | For | Out | Carried |
| --- | ----------- | --------- | --------- | --- | --- | ------- |
| 10a | 308.03-309.78 (`sing`) | full-frame type over the dimmed bars · F0, static · both hosts grow in place to 300 in the corners (308.20 to 308.90) | The six bars dim and their names and the shelf's words hide; card "Sing it" (no numeral, 170 px) in from 308.08, out up fast 309.40 to 309.78 | Chapter breath before the voice's turn | continuous | The bars (dim) |
| 10b | 309.88-314.355 (`b29`) | WS · F0, static · the guide right (x 900 to 1700, y 168 to 600), its title over it | Merc talks. The bars and the shelf's texts leave from hidden. On "warm-up:" (310.49) the title lands over the guide's place, "warm-up: one gentle siren" (serif italic 56; x 900, baseline 130), and **the guide's 25 plain lines draw**, left to right (310.49 to 311.69). On "one" (311.59) the note lands at their left, low on the guide, and **the hill of chapter 1 draws out of it along them** as an amber path (311.59 to 312.79): up nine lines, level, and back down, alone. On "“ng”" (313.25) the "ng" stroke from chapter 2's key lands after the title with its name (two thin lines and "ng", Outfit 36) | The task, named a warm-up, before any care line; the hill leaves the chart for a shape with no notes on it | continuous | The guide and its hill |
| 10c | 314.605-318.47 (`b30`) | as above · the care card left (a panel x 236 to 570, y 250 to 640) | On "Sore," (314.62) **the care card lands**: the app's leaf icon, and the comfort line in bold in three lines (Outfit 700 36), "Sore, hoarse or / unwell today?" in ink and "Just listen along." at ink-2 until "Just" (317.15); under it a row of six small empty rings | Care first (FACTS 48) | continuous | Care card |
| 10d | 318.72-336.57 (`b31`) | as above | The six conditions are voiced and captioned, **not set as type** (LEAD-ANSWERS 23, 31). On "listening" (319.13) "Nothing listens" lands under the guide (Outfit 30; world x 900, baseline 640). Then **one ring of the six fills as he says each condition**: on "if" (319.70), on "or" before "singing" (320.93), on "if" (323.61), on "if" (327.77), on "if" (331.01), on "if" (332.86), each scaling 1.2 once as it fills. No ring has a word | The page's one sentence, "if" on every clause, heard; six marks so a muted viewer sees a list being read | continuous | Six filled marks |
| 10e | 336.82-340.89 (`b32`) | as above | On "Listening" (336.84) "listening along? watch the line" lands under the guide beside "Nothing listens" (Outfit 32; world x 1150, baseline 640); on "watch" (339.38) a soft light runs the amber hill once (0.8 s). The title and its "ng" tag leave up fast after the line (340.55 to 340.85), before the push | A line of their own for anyone listening along (FACTS 52) | cut on `b34` (340.89), the same framing both sides | The guide; the care card; the two lines under the guide |
| 11a | 340.89-353.915 (`b34`) | MWS · **push in (340.91 to 342.31, power2.inOut) from F0 to F-turn, 1.2x**: the guide grows to x 840 to 1800, y 120 to 638, the room's layers parting; the care card and the hosts hold their places · it stays at F-turn to 391.25 | Merc talks. Nothing lands during the push. On "easy" (346.17) "easy low note" lands under the hill's start, which lights once; on "only" (348.56) "only as far as is easy" over its level top, which lights once; on "back" (350.95) "back down" over its falling side, which lights once (Outfit 30 in the world, 36 on screen). No label is a note name, and none is level with a target: they sit off the path | The page's Your turn, as three places on a shape | continuous | Three labels on the hill |
| 11b | 354.115-360.55 (`o13a`, `b33`) | as above | The three labels leave up fast (353.92 to 354.22). On "hit" (354.91) Tavi's question lands dashed over the hill's rising side, "hit your notes?" (Outfit 36; world x 920, baseline 260); on "Copy" (356.70) its answer lands over it, "copy the slide, not the notes" (baseline 210). On "slides," (358.00) a light glides the whole hill (0.8 s); on "exact" (359.45) the hill's two end points light once and ease back | The learner's first question; the page's cue as its answer (FACTS 56) | continuous | Question and answer |
| 11c | 360.75-370.425 (`o13b`, `b35`) | as above | The question and its answer leave (360.56 to 360.86). On "flips" (361.87) her second question lands in the same place, "voice flips?", and right of it a small copy of the hill draws with a break on the way up, the line jumping a little (361.87 to 362.67; world x 1150 to 1450, y 190 to 290). On "change" (364.37) "a change of register · every voice has them" lands under the two (Outfit 30; baseline 330), its second part at ink-2 until "every" (369.11). On "gears," (368.02) the small hill's break lights once. Nothing marks the break as a fault | The learner's second question; the register line as its answer (FACTS 57) | continuous | The flip, drawn and named |
| 11d | 370.675-374.19 (`b36`) | as above | The flip's question, its small hill and its line leave (370.43 to 370.73). On "Stop" (370.69) **the stop line joins the care card**, in bold, in three lines under the six marks: "Stop immediately / if anything feels / uncomfortable." The care card now holds its two lines and no more (LEAD-ANSWERS 23) | The stop line, before any singing (FACTS 51) | continuous | Care card, complete |
| 11e | 374.59-382.14 (`b37`, `model-merc`) | as above · Merc hums and rides the glide (a breath in from 375.84; arcs on); Tavi idles, turned to the guide | On "Listen" (374.61) the note lights at the start of the hill: the head, parked. `model-merc` (376.14): the head sweeps the hill at the siren's pace (160 px a second on screen) and **Merc's path lights behind it**, left to right, 5 px amber with its halo; as it starts "Merc: lower" lands under the hill's arch after a blue dot (Outfit 48; 58 px on screen). When it ends the path rests plain and thin | The model, once, in the lower voice (FACTS 54) | continuous | Merc's path, at rest |
| 11f | 382.44-390.925 (`o13c`, `model-tavi`) | as above · Tavi hums and rides the glide (a breath in from 384.625; arcs on); Merc idles, turned to the guide | Tavi asks to try. On "try" (382.94) a second hill draws twelve lines higher on the guide (to 383.74); on "octave" (383.79) "Tavi: an octave up" lands under its arch after an orange dot, and the head hops up to its start (383.90 to 384.40). `model-tavi` (384.925): the head sweeps the higher hill and **Tavi's path lights behind it**; Merc's stays plain and dim. The two are never lit together, and neither carries a note name | "Tavi tries": the same slide an octave up, on a path of its own (LEAD-ANSWERS 16) | continuous | Two paths, both at rest |
| 11g | 391.225-394.93 (`b38`) | **push in (391.25 to 392.45, power2.inOut) from F-turn to F-sing, 1.5x**: the guide grows to x 600 to 1800, y 96 to 744 · both hosts turn to the viewer | On "Now" (391.25), with the push, both paths, their dots and their labels fade (to 391.65) **into one plain dashed chrome hill at neither's height**, six lines over Merc's (drawn 391.45 to 391.85), and the head turns chrome and parks at its start. At 392.50, on "it", the push landed, one label lands under the arch: "notice where it feels easiest" (Outfit 36 in the world, 54 on screen). On "Breathe" (394.11) the window's title lands top left, over the care card: "Your siren" (serif italic 64; x 256, baseline 200) | "Now you": the turn, announced once; what to notice, said before the glide (LEAD-ANSWERS 27) | continuous | The dashed hill; the head, parked |
| 11h | 394.93-397.025 (`breathe`, `b38a`) | F-sing, static · both hosts idle; each rises on an in-breath through `breathe` | `breathe`, 1.1 s, room tone only: the parked head swells once and settles (1 to 1.15 to 1, the pause's length), with the hosts' in-breath. On "glide." (396.25) the head lights (chrome to ink) | The start cue: breathe in, and glide | continuous | The head, ready |
| 11i | 397.025-405.025 (`turn`) | F-sing, static for the head's 6.0 s; then **a slow pull out (403.025 to 405.025, sine.inOut) from F-sing to F-turn** · **both hosts still**, turned to the guide, idle with no arcs and never `listen`: nobody hears the viewer | The viewer's 8.0 s, room tone only. **The head sweeps the dashed hill at the siren's own 6.0 s** (200 px a second on screen) and fades out over the hill's last 0.3 s (402.725 to 403.025). For the last 2.0 s the dashed hill stands alone while the camera eases back: nothing counts, nothing runs on, and no line asks for more. No violet line, no reading, no microphone, no counter and no timer (LEAD-ANSWERS 27); no band lights when it ends | The viewer's siren; nothing listens (FACTS 58, 62, 111) | continuous | The dashed hill |
| 11j | 405.625-412.35 (`b39`, `feel`) | MWS · F-turn, static · the feel block left (from x 262), the guide right | On "How" (405.64) "Your siren" switches to "How did that feel?" (serif italic 64) and the care card leaves by lines (405.64 to 406.04), "notice where it feels easiest" and the two lines under the guide leaving with it. The four answers land as capsules as he says them (Outfit 30): "Easy" (407.21) and "Workable" (407.84) in one row, "Effortful" (408.52) under them, "Uncomfortable" (409.42) under that. `feel`, 1.8 s, room tone only: a soft light passes over the four in turn, once (0.45 s each) | The feeling question, after the one siren (FACTS 60) | continuous | Four answers |
| 11k | 412.55-434.265 (`b42`, `b42a`, `rest`) | as above · the guide dims while the doctor lines are up (its hill to 10 %, its lines to 25 %) | They light in the order he takes them. On "Uncomfortable?" (412.57) its capsule lights, filling as a chip; on "enough" (413.92) "enough singing for today" lands under the answers (Outfit 500 30; baseline 458). At 416.60, as his next line starts, **the doctor lines land at full size under it, where the care card stood** (Inter 40, seven lines, baselines 516 to 816, x 262 to 823), at ink-2, each line lighting to ink as he says it: 417.08, 419.38, 421.29, 424.73, 427.31, 429.78, 431.93; a chrome underline draws under "see a doctor" as he says it (421.29 to 421.89) and under "get help straight away." (431.93 to 432.53). `rest`, 1.0 s, room tone only: all seven lines stand in ink and the two underlines light once in turn (433.30, 433.75). They fade after it (434.27 to 434.57), with "enough singing for today" | First of three branches; the doctor lines voiced once, in type at full size through the line and 1 s after (LEAD-ANSWERS 15, 27) | continuous | The four answers |
| 11l | 434.565-439.63 (`o13d`, `b41`) | as above · the guide comes back from dim (434.57 to 434.87) | The "Uncomfortable" capsule goes back to its outline. On "effortful?" (435.62) Tavi's dashed tag lands right of the third answer: "effortful?". On "Keep" (436.56) the "Effortful" capsule lights; on "rest" (437.91) "rest before you sing again" lands under the answers | Second branch, asked by Tavi (LEAD-ANSWERS 34) | continuous | As above |
| 11m | 440.03-444.365 (`b40`) | as above | Her tag and the line leave (439.65 to 439.95). On "Easy" (440.05) "Easy" and "Workable" light together and "Effortful" goes back to its outline; on "one" (442.65) "one gentle siren, done" lands under the answers. No tick, no glow on the guide, no "again": nothing rewards the glide (BRIEF, Must never appear) | Last branch, the line most viewers are on | continuous | As above |
| 11n | 444.615-451.36 (`b40a`, `notice`, `b40b`) | as above | The feel block leaves by lines (444.37 to 444.67). On "Where" (444.63) the question lands in type under the dashed hill, alone: "where did the glide feel easiest?" (serif italic 52, centred x 1320, baseline 540); on "glide" (445.10) a soft light runs the dashed hill once. `notice`, 1.5 s, room tone only: the question alone; the light passes the hill once more, slowly (the pause's length). On "near" (448.96) its answer lands under it: "near your comfortable middle" (baseline 606). The guide has no column and no band, so the words are level with nothing lit. Both lines and the dashed hill fade (450.90 to 451.20) while the guide's 25 lines rise to ink 24 %, each on a whole pixel row | The promise kept: where it felt easiest is near your comfortable middle (FACTS 32); for the "Easy or workable" answer only | matched cut on `recap` - 0.15 (451.36) | The guide's 25 lines on F-turn's pixels |

### Recap, practise, next time, end [E]

The recap's chart stands at PR, P1's shape 20 px lower (the column x 300 to 560, lines from y 668
up to y 140, the field to x 1640), under a question line at baseline 104. HANDOFFS § The recap.

| #   | Time (cues) | Shot line | On screen | For | Out | Carried |
| --- | ----------- | --------- | --------- | --- | --- | ------- |
| 12a | 451.36-457.73 (`recap`, `b43`, `b44`, `q1`) | WS · **F0 from the matched cut**: the guide's 25 lines keep F-turn's pixels and the faint room crossfades to rest (0.3 s, `L.roomCut`) · the question as a line top centre, the chart under it, hosts at 300 in the corners | **The lines move, not the camera**: they glide left and settle as the recap chart's field (451.50 to 452.70, power2.inOut), and the column forms at their left as they arrive (452.10 to 452.70), its band lit, its ends hatched, its two labels with it. On "Quick" (451.83) the kicker "QUICK CHECK" lands. On "What" (452.99) the question lands over the chart, "What does a siren look like?" (serif italic 56, centred, baseline 104). `q1`: a ring timer right of the question over the 2.0 s; the pad swells. The field is empty: a stretch of chart, waiting | Recap question 1 (FACTS 112) | continuous | Question; the empty chart |
| 12b | 457.93-461.215 (`b45`) | as above | On "smooth" (458.12) **the amber hill draws across the field**, left to right, with no sound (458.12 to 460.10: up by "up", level, down by "down,"). On "no" (460.37) "a smooth hill · no steps" lands in the shelf (serif italic 56, centred, baseline 750) | Answered by the object that taught it | continuous | The hill, its two phrases |
| 12c | 461.465-469.545 (`b46`, `q2`) | as above | The question, the answer and the hill leave (461.23 to 461.53), each rising 24 px (power2.in), at full alpha for the first 40 % of its leave and then fading linearly, as every leave that rises in S12 and S13 does. On "best" (462.50) the belief lands dashed in the question's place: "the best singers have the widest range?" (serif italic 52). On "widest" (463.77) the column's top and foot lines light once. `q2`: a ring timer; the pad swells | Recap question 2, the mix-up itself | continuous | The belief; the bare column |
| 12d | 469.745-474.725 (`b47`) | as above | On "Not" (469.76) **the gold slice lights on the column** (469.76 to 470.36): its frame draws on, its beads and thread come up inside it. On "“Twinkle”" (471.86) its label lands beside it in the field: "“Twinkle”: 9 of 24 semitones" (Outfit 48; x 600, baseline 432, a gold rule under "9 of 24"). On "slice" (473.46) the frame lights once | Answered by the slice | continuous | The slice and its label |
| 12e | 474.975-482.365 (`b48`, `q3`) | WS · F0, static · the chart gives way to one bar (x 660 to 860, y 150 to 636) | The belief, the slice and its label leave (474.73 to 475.03) and the chart fades (474.98 to 475.38). On "Two" (475.00) one range bar draws up left of centre (475.00 to 475.60). On "same" (476.79) the question lands: "Same range: the same voice type?" (serif italic 56). `q3`: a ring timer; the pad swells | Recap question 3 | continuous | One bar |
| 12f | 482.565-489.065 (`o14`, `b49`) | as above | Tavi commits: on "Not" (482.58) her dashed guess lands left of the bar, "not always?" (Outfit 36, right-aligned x 630). On "Not" (483.84) it gets a check (drawn on, 0.3 s). On "where" (485.30) **the bar splits** (to 486.10): a second bar with the same ends slides out to its right (x 1060 to 1260); on "comfortable," (486.37) the two outlined brackets draw, one higher up and one lower down (to 486.97); on "sounds," (487.64) both brackets light once. No type names a singer or a voice type here | Her guess, confirmed; the two singers, without their words | continuous | Two bars |
| 12g | 489.065-490.665 (`break`, with the gap before it) | WS · F0, static · **Merc hops twice across the empty floor**, (110, 840) to (700, 840) and on to (1290, 840) (from 489.25 and 489.90; each 0.12 s of crouch, 0.41 s in the air, 0.1 s of landing: landed 490.53), to stand clear of the end card's left third; Tavi idles | **A clean break**: the kicker, the question, her guess and its check and the two bars leave up fast in turn (489.10 to 489.50, 0.05 s apart), so the floor is empty as he leaves it. The pad swells | Recap over; the floor rearranged for the cards | continuous | Empty room; Merc, landed |
| 12h | 490.665-501.23 (`b53`) | MWS · F0, static · the rest card top right (x 1034 to 1690, y 96 to 388), over Merc at (1290, 840) and Tavi in her corner | **The rest card lands whole** on "Felt" (490.69), every line at ink-2, each lighting as he says it: whom it is for, in two lines, "after “Effortful”, “Uncomfortable”" (491.11) and "or listening along" (493.66); "Rest today" (serif italic 72; 495.65); "The Vocal Range Test will be here when" (497.26) and "your voice feels comfortable" (499.61) | The page's order: the rest card first (FACTS 113) | continuous | Rest card |
| 12i | 501.83-515.405 (`b50`) | as above · the practise card left (x 130 to 1010, y 96 to 820), 24 px from the rest card | **The practise card lands whole** on "Felt" (501.85), every line at ink-2, each lighting as he says it: "Felt easy or workable?" (501.85); "Practise it." (504.32); "Vocal Range Test" (serif italic 96) with a rule under it (505.94); a three-part glyph (a small hill, a level bar, five dots) and the three tasks, "glide · hold · sing back five notes", their parts lighting in turn with the glyph's (507.69, 509.61, 512.36) | Who it is for; one test, three tasks (FACTS 65a) | continuous | Two cards |
| 12j | 515.655-522.68 (`b51`) | as above | All of it on the card since 501.85, at ink-2: the address, "free, in your browser", and four short notes (Outfit 500 30): "it scores the five notes and the hold"; "the span: today’s measurement, not a score"; "a broad voice-type guide: a label, not a box"; and the comfort line, "Sore, hoarse or unwell today? Just listen along." On "span" (516.42) the second note lights; on "measurement," (519.00) the glyph's hill lights once. The other three notes are never voiced and stay at ink-2 | The guard against rewarding a span, kept whole (LEAD-ANSWERS 35); the card's notes (LEAD-ANSWERS 31, 39) | continuous | As above |
| 12k | 522.93-530.545 (`b52`, `card`) | as above | On "Free," (522.95) "free, in your browser" lights. On "mercurypitch" (524.91) the address lights part by part as he says it, large (Outfit 48): "mercurypitch.com" (524.91), "/vocal" (526.42), "-range" (527.37), "-test" (527.86), underlined in chrome from "test.". No first-visit line: the address opens the test's own page (FACTS 116). `card`, 1.5 s, the pad under it: the two cards drift up 14 px (528.70 to 529.90, sine.inOut); they leave up in turn (529.95 to 530.35); from 530.00 four of the glyph's five dots brighten and fly left toward the tease's grid, across the cut (to 531.35), the fifth going with the card; from 530.20 the grid's lines come in under them | The address, read whole through its line and after (LEAD-ANSWERS 40) | continuous: four dots in flight | Four dots |
| 13a | 530.545-535.81 (`next`, `b54`, `b55`) | WS · F0, static · thirds: the grid on the left (x 200 to 760, y 300 to 620), the words beside it from x 840; Merc at (1290, 840), Tavi in her corner | Kicker "NEXT TIME" (530.91). The grid finishes coming in (to 531.00): two bars of four beat columns, a heavier line between the bars, the beats numbered over them, 1 2 3 4 and 1 2 3 4 (Outfit 48). The four dots land on beats 1 and 3 of each bar, each with a squash (531.35): claps. On "Same" (532.21) the tease line lands beside the grid, two lines of one text: "Same song, same speed." in ink over "Only the claps move." at ink-2 until "Only" (534.35). On "claps" (534.82) the four claps scale 1.2 in turn (0.12 s apart). On "move." (535.29) a dashed row of four dots lands under them on beats 2 and 4, with a "?" after the last | Lesson 8's set-up (FACTS 114), silent but for the voices | continuous | The grid |
| 13b | 536.01-543.235 (`o15`) | as above | The tease line and the kicker leave up fast (535.82 to 536.12). Tavi asks; Lesson 8's hook lands in the tease line's place in three lines (serif italic 60): "Why does the same song" (536.15), "feel different when you clap" on "feel" (537.69), "on 2 and 4 instead of 1 and 3?" on "on" (539.09). On "2" (539.39) and "4" (539.77) the dashed dots on those beats scale 1.2; on "1" (541.22) and "3?" (541.54) the claps on those. **The hook stands whole for 1.0 s after "3?"** (541.935 to 542.935) and leaves up fast over the scene's last 0.3 s; the grid starts its shrink toward the end card's top right with it (542.925 to 544.125), across the cut. Nothing sounds; nothing says which beats are strong | Lesson 8's question, on its figure, with no answer on it | continuous | The grid, in flight |
| 14  | 543.235-549.435 (`end`) | WS · slow zoom in 3 % (sine.inOut; no parallax to see) to the last frame · the hosts right: Merc grows in place to 400 at (1290, 840) and Tavi hops 190 px left to (1610, 840), growing to 400 (543.285 to 543.985) | The grid settles small at the top right (544.125). The lockup is revealed top left by a feathered wipe (543.385 to 543.885); "mercurypitch.com/vocal-range-test" (Outfit 600 64) lands under it (543.785) and "The Vocal Range Test is free, in your browser" under that (544.185); all at rest by 544.40. No first-visit line. The lower-left third carries no type and no drawing, for YouTube's next-video element (only the room's floor line runs through it), with room for Subscribe between it and the hosts; Lesson 1's end chimes. Complete for 5.0 s, the hosts idling past the last frame | The address, again; the series continues | end | none |

## The hosts' performances (`merc/shots/*.json`, from the cues by `tools/merc-shots.py`)

Three performances, as Lesson 6's: a pair for the cold open, then one continuous score for each
host from the leap to past the film's end, rendered in frame-range chunks that join exactly
(MERC-BIBLE § 6), so no pass boundary needs a cut of its own. Size changes and moves are the
scene's, in screen space; each chunk renders at the largest size it is shown at. The scoring is
Lesson 6's, with two things this film adds:

- `sing` (arcs on) from 0.15 s before to 0.15 s after a host's own sound; talk on the host's own
  lines (mouth from the line's loudness, arcs at half strength); `listen` with no arcs for the
  first 3 s of each line the other host speaks and then `idle` turned to the speaker; `idle`
  turned to the subject otherwise. **Only the host making a sound shows arcs** (trap 14).
- **A breath in before every sung sound** (the series' rule from Lesson 6's film): for the 0.3 s
  before each of a host's own sounds the host rises on an in-breath, mouth open, no arcs. Every
  sound of this film has its 0.3 s gap for it (`twinkle-col`, `siren`, `siren-trill`, `siren-ng`,
  `model-merc`, `model-tavi`).
- **A siren is ridden**: through a glide the singer's body follows the path, rising evenly to
  the turn and settling back (the renderer's `ride`, MERC-BIBLE § 5; `tools/merc-shots.py` gives
  it the siren's own path, FACTS 102). If the pinned bundle has no `ride`, the host sings with
  `sing` and its stretch by pitch, on the same path (§ Open for the director, 10).

| Pass | Span | Shown at | View |
| ---- | ---- | -------- | ---- |
| m01-blue, m01-orange | S1, 0.00 to 46.00 (both slide out 45.305 to 45.905) | 300 | front, both turned toward the column at their left; Tavi mirrored |
| m-blue | 49.25 to the film's end, past it (trap 15) | 300 (to 107.72, and from 308.20); 240 (107.72 to 308.20); 400 (S14) | front, turned toward the subject |
| m-orange | 49.25 to the film's end, past it | the same | front, mirrored, turned toward the subject |

| Scene | Merc | Tavi | Sizes and places |
| ----- | ---- | ---- | ---------------- |
| S1 | Listens to o1; talks b1, b2, b3, b4; breathes in and sings `twinkle-col`; listens to o1a and o2; idles through `open`'s 0.6 s, `predict` and `hook` | Talks o1, o1a, o2 (turned to Merc as she asks); listens to his four lines; idles, turned to the column, through `predict` and the tune | 300 at (1290, 840) and (1800, 840), Lesson 6's last places; both slide out to the right at the hook |
| S2 | absent to 49.25, then leaps in from the left | absent to 49.25, then leaps in from the right | landing at (110, 840) and (1800, 840), 300 |
| S3 | Talks b5 from his first word, landed (50.05) | Listens (3 s), then idles turned to the column | 300 in the corners |
| S4 | Talks b6, b7; idles through `q0`, turned to the folds | Listens; idles through `q0`: she is the one being asked | 300 in the corners |
| S5 | Listens to o3, o4; talks b8, b11; breathes in and **sings `siren`, riding the glide** | Talks o3, o4; listens; idles through `siren`, turned to the chart | 300 in the corners |
| S6 | Talks b12, b12a, b12b, b13, b13a, b14, b15; breathes in and sings `siren-trill` and `siren-ng`, riding each; listens to o5, o6, o6a, o7; idles through `q-trill` | Talks o5, o6, o6a, o7; listens; idles through his two sirens and `q-trill` | both shrink in place to 240 at (100, 840) and (1820, 840), 107.72 to 108.42 |
| S7 | Talks b16, b17; listens to o8 | Talks o8; listens | 240 at the edges |
| S8 | Talks b19, b20, b21, b22; listens to o10, o10a, o11; idles through `predict2`; **`idle` with no arcs through `climb`**, turned to the chart: no host sings it | Talks o10, o10a, o11; listens; idles through `predict2` and `climb`, no arcs | 240; screen space, so the push at `climb` does not move them |
| S9 | Talks b24 to b28; listens to o12, o13; **`idle` with no arcs through `band-notes`** and `predict3` | Talks o12, o13; listens; idles through `band-notes` and `predict3`, no arcs | 240; both grow in place to 300 in the corners, 308.20 to 308.90 (S10) |
| S10 | Talks b29, b30, b31, b32 | Listens (3 s of each), then idles turned to the guide: her longest silence, 54.6 s, across the care lines | 300 in the corners |
| S11 | Talks b34, b33, b35, b36, b37; breathes in and sings `model-merc`, riding; idles through `model-tavi`; talks b38, b38a; **`idle` with no arcs through `breathe` (an in-breath), `turn`, `feel`, `rest` and `notice`, never `listen`**: nobody hears the viewer; talks b39, b42, b42a, b41, b40, b40a, b40b | Talks o13a, o13b, o13c; breathes in and sings `model-tavi`, riding (arcs on); idles as he does through the viewer's turn and the holds; talks o13d; listens to his lines | 300 in the corners |
| S12 | Talks b43 to b49, then b53, b50, b51, b52; listens to o14; idles through `q1`, `q2`, `q3`, `card`; **two hops right in `break`** (489.25 and 489.90), nobody talking | Talks o14; listens; idles | 300; Merc at (1290, 840) from 490.53 |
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

**What was checked on this board, and how.** Inline, with `python3 -I` importing
`tools/board_lib.py` (its `measure`, `T`, `Para`, `R`, `G`, `C`, `capsule` and `check`), on
HANDOFFS' numbers, every type box measured from the font files. Nothing was rendered. Each still
below is a list of type boxes and strokes on screen, with the hosts that stand in it, checked at
12 px: type against the floor, the margins (x 120 to 1800), each host's keep-out and arcs, every
stroke and every other type. **61 stills, 0 failures.**

| Scene | Stills checked (framing) |
| ----- | ------------------------ |
| S1 | frame 0 with her belief (F0); the predict with her guess (F-col); the reveal (F-col); the slide at its top (F-col); the chip, the slice's label and "you choose where" after the pull (F0); the hook (F0) |
| S2 | the title under the hook, over the staff |
| S3 | the promise complete, with the six outlines |
| S4 | the question with its ring timer; the answer |
| S5 | the chip; "no steps" and "turns round here"; the hill at F-siren; "never the whole range"; the stanza and the care card |
| S6 | the key with the lips; the predict; the dashes drawn, with the pills and the panel (F-listen); the side view (F-listen); the key with "one line · three sounds"; "partly closed"; the open question |
| S7 | the range and its two labels; the drift with its four labels (F0 and F-range) |
| S8 | her belief; the study's label; the predict with her guess; the climb done (F-climb); the reveal; the chip with the slice and "9 of 24"; the mix-up card complete |
| S9 | the six bars with their names and the chip; the predict; the two labels; the two singers (F0 and F-singers); the last frame with the shelf's three texts |
| S10, S11 | the care card, the title and the guide (F0); the three labels on the hill (F-turn); the two questions and their answers (F-turn); each model with its label (F-turn); the window (F-sing); the doctor lines (F-turn); "effortful?" (F-turn); the noticing line (F-turn) |
| S12 to S14 | the three recap answers; the two cards; the tease line; Lesson 8's hook; the end card |

The tightest clearances (each 12 px or more; a builder who moves one of these checks it again):
"middle" and "9 of 24" to the gold frame, 12.5 px (the frame's outer edge is 3.5 px outside the
column, the labels 16 px); type inside its own pill, 12.6 to 13.0 px; "push" to the gauge's bar,
12.7 px; "partly closed" inside the workbench panel, 12.7 px; "illustration" and "range" inside
their chips, 12.9 px; the answer's ring timer in S4, 14.5 px; "Singer A" and "Singer B" over
their bar, 14.3 px; the bands' names over their bars, 14.7 px; the stanza's lines, 15.8 px; the
noticing line and its answer, 15.7 px.

**The landing sweep.** Every landing in the rows was listed by scene and sorted: 133 landings,
none under 0.4 s. The least gaps: 0.40 s, twice, each by design (the title and its series line,
46.76 and 47.16; the end card's address and its line, 543.785 and 544.185); 0.44 s (301.00 and
301.44); 0.58 s (267.56 and 268.14).

**To hold the checks as data**: `tools/board-geom.py` and `tools/board-sweep.py` still hold
Lesson 6's stills and landings. The stills above and the rows' landings go into them, in the
fix round or the kit step (§ Open for the director, 6), and the kit's `WIDTHS.md` then confirms
the measured widths in rendered pixels, as Lesson 6's did.

The motion rule is checked on pixels, in the build. These are binding, and each names what
Lessons 5 and 6's critics found, so it is designed out here, not found again.

- **Holds.** Each scene's lab clip goes through `measure.py render` at 60 fps before it joins the
  film: no hold over 0.5 s outside the end card. Check first: frame 0's first 0.6 s (the hosts'
  idle only); 1d, 6d, 8d, 9f and the recap's three (ring timers and idles); 3b (2.3 s with only
  Merc talking and one label landing); 6j, 155 to 158.6 (two counted lights under his voice);
  10d (b31: six marks in 17.9 s, the longest gap between two events 4.2 s); 11h (`breathe`: the
  head's swell and the hosts' in-breath); **11i, the window's last 2.0 s** (the slow pull must
  register: 31 px a second at its slowest corner); 11j's `feel` (the passing light, four steps
  of 0.45 s); 11k's `rest` (two underlines lighting); 11n's `notice` (the light along the hill:
  if it measures as a hold, it becomes a counted pulse of the hill's two ends); 12k's `card` (two
  cards drifting 14 px over 1.2 s: if the drift measures as a hold, raise it); S14's last 5.0 s.
- **Clearance in motion.** `tools/clearance.mjs` runs every scene at every 1/60 s: 0 failures.
  The moves that pass type most closely: the gold frame closing (1g) and sliding (1h) past
  "middle" and "the ends"; the bracket's ticks drifting (7d) beside the chip "range"; the head
  sweeping under "only as far as is easy" (11e); the bar splitting (9h) under its two tags; the
  doctor lines' underlines (11k).
- **No single-frame pops**: every object fades or draws in over 0.2 s or more, and every fade
  under 0.3 s is linear. A bead's light comes up over 0.2 s linear.
- **Seek order**: any frame of any scene renders the same reached directly or after two earlier
  frames (Lesson 6's kit pass: 0 pixels). Check first the scenes with a push and world type (S1,
  S5 to S9, S11), every matched cut's first frame (S8, S12), and every line that fades to
  nothing (the hill under the cards, Merc's path under Tavi's, the bracket's ghost ticks).
- **No empty frames at joins**: every cut carries an object across it (§ Scene table; HANDOFFS §
  The cuts). No scene begins on an empty room. No hole inside a scene: the chart is on screen
  once and changes on screen; the workbench panel never stands empty (its content switches).
- **The two matched cuts** (192.025, 451.36): the carried drawing sits on the same pixels,
  within 2 px, in the last frame before the cut and the first after it; the room crossfades
  over 0.3 s (`L.roomCut`) with no one-frame spike from the near layer.
- **Every slow push reads as a push**: on its 60 fps clip the staves and the floor's sheen part
  from the chart (the turn's rates), and its slowest frame corner travels more than 8 px a
  second (§ Camera plan's table). A push that does not read goes up by 2 %, if its still at the
  larger framing still clears.
- **The slice is rigid, and a slide is silent** (1h): a dense sheet shows the seven bead centres
  and the frame's four corners keeping their offsets to the pixel in every frame, no bead lit.
- **Beads sit on lines, never in cells** (1f, 8f, 8h, 12d): each bead's centre is on a line's
  y to the pixel at every framing. Nothing is on the column before 22.36 (the tune's first
  note): a still at 20.70 shows it bare.
- **The three strokes** (6e, 6h): a still at 141.9 (F-listen) shows all three along one path,
  the plain line visible in the dashes' gaps and the pair outside the dashes; no stroke's
  centre line leaves the path by a pixel. The dashes are 22 to the second of the siren's own
  time, whatever the framing.
- **The climb** (8f): at each of its 25 notes the gauge's fill end, the hairline and the newest
  dot share one x to the pixel; the fill is least from 220.105 to 220.855; no number and no note
  name is on screen.
- **Amber** only on what a host sings; **gold** only on the slice; **dashes** only where § Codes
  lists them. A still of 8h shows the gold frame told from the amber beads inside it and from
  the chrome trace by every viewer the colour gate simulates. Lit and dimmed are told apart with
  the colour gone: a grey-scale still of 5c shows the band's edges and the ends' hatch.
- **Nothing rewards a glide**: no tick, count, glow or sound answers `turn`; the only checks on
  screen in the film are the four on pills and the one on "not always?".
- **The care**: stills at 318, 374 and 400 show the care card holding the comfort line (and,
  from 370.69, the stop line) and nothing else but its six marks; a still at 425 shows the doctor
  lines at Inter 40 in ink up to the line being said; a still at 434.0 shows all seven, 0.7 s
  into `rest`. No note name is on the guide, on a band or on a singer's bar in any frame.
- **Text reads with the sound off**: the sound-off pass reads the film from stills at each row's
  settled moment; § Type's count of words standing is checked on those stills.

## For the kit step

The build's first step is `KIT-HYGIENE.md`. **This board relies on these of its items**:

| Item | The board needs it for |
| ---- | ---------------------- |
| 6, the per-layer push rig in `L.frameRig` | every push and pull (§ Camera plan): the turn's rates, the floor about its horizon |
| 10, `L.typeLayer` laying text out again after a scale change | the world labels under a push: S1 (the column's labels, the bracket's label), S5 to S9, S11 (the guide's labels to 1.5x) |
| 7 and 9, the matched cut's data and its ghost layers in the kit | two matched cuts now: `act4` (the column, on F-range's pixels) and `recap` (the guide's 25 lines, on F-turn's) |
| 4, a path mapped with gliding rows (`gd.draw({ rect })`) | 12a: the guide's lines gliding into the recap chart |
| 8, parts of one text lit as they are said | Tavi's summary (9i), the mix-up card's second row (8j), the three tasks and the address (12i, 12k), the chips' two lines |
| 1, `data-own` as `L.para`'s default | the comfort line, the stop line, the doctor lines, the stanza, the cards' notes |
| 11, a faded line out of the paint | the hill under the cards and the bands, Merc's path under Tavi's, the bracket's ghost ticks (seek order) |

Items 2, 3, 5 and 12 are Lesson 6's own objects (the lit guide row, the voice-line switch, the
anchor board's figures, the ghost line's rings) and this board does not use them. "Also found":
`L.FRAMES` and `L.MOVES` are replaced whole by this film's (HANDOFFS § Framings, § Camera moves).

**Two things the board needs that `KIT-HYGIENE.md` does not list** (§ Open for the director, 9):

- **Frame 0's column.** Lesson 6's tease draws the column's lit middle as twelve row bands with
  its lines at 24 % and its ends at 60 % in its scene (`s13-next.html`, `colLook`), not in
  `L.column`. Frame 0 is that look, so it moves into the kit.
- **The folds.** `L.folds` is Lesson 5's (`l5film/assets/lib/folds.js`); Lesson 6's kit did not
  carry it. It comes back, with one new state: `stretch` (a quarter longer, strokes from 8 to
  6 px, the shimmer half as fast again).

What the film needs that the kit does not have, each a drawing with a lab page of its own before
any scene uses it:

| Module | What | Used by |
| ------ | ---- | ------- |
| `L.column` (extended) | the column by its place (left edge, width, foot, line pitch); frame 0's look and the change to lines; the band, the hatch, the two labels at their fixed sizes; a bead on a line; the three octave beads becoming the bracket's ticks; the bracket and its label switch | every group |
| `L.rangeChart` | the column with its field: lines run out and back, the band and hatch across the field, a siren's path by FACTS 102 with its three strokes (plain, dashes at 22 a second, the pair), the head (parked, sweeping), the glow and its settling | B, E |
| `L.slice` | the seven beads on their lines, the thread, the gold frame closing and standing; the nine counted steps; the lift and the slide (rigid, Lesson 6's `L.TUNE.lift`); its small form | A, C, E |
| `L.key`, `L.workbench`, `L.lips`, `L.sideView` | the key's three entries at three times the strokes' size; the panel; the two small drawings with their states (flutter; tongue up; the arrow through the nose; the closing arrows) | B |
| `L.rangeBracket` | the bracket with its two end beads, the drift and the ghost ticks | B |
| `L.pushGauge` | the bar, its three words and print, the fill by `pushFill`, the hairline, the dots and the trace on the gauge's axis | C |
| `L.bands`, `L.singers` | six bars on the wide axis with names, middle beads and shaded overlaps, and their small form; a range bar that splits, with outlined brackets, and its small form | C, E |
| `L.guide` (re-made) | 25 plain lines, a hill path at any height (amber lit, amber plain, dashed chrome), the head, the small hill with a break | D, E |
| `L.TURN` (re-made) | the care card (comfort line, six marks, stop line), the feel block in three rows with its one line slot, the doctor lines at 516 to 816 with their two underlines | D |
| `L.MIXUP`, `L.RECAP` (re-made), the two cards, `L.grid` | the mix-up card's two rows round one figure; the recap's question line and chart; the rest and practise cards with the three-part glyph; the tease's grid, its claps and dashed row, its carry and its shrink | C, E |

The room, the camera, the hosts' gates, the title, the chapter card, `L.panel`, `L.pill`,
`L.chip`, `L.ringTimer`, `L.beliefRow`, `L.bracket`, `L.check`, `L.lockup` and `L.echoRings`
carry over. `L.HOSTS` gains the slide out to the right from Lesson 6's last places (Tavi 360 px,
Merc 800 px). The tune chart, the specimen, the staircase, the gap measure, the anchor board and
Lesson 5's tease are Lesson 6's own and are not used.

## Decided (LEAD-ANSWERS 1 to 40), and where the board stands by it

| Call | The board |
| ---- | --------- |
| 2, 15, 23, 31 | The care card holds the comfort line and the stop line only; the six conditions are voiced, with six wordless marks (10c, 10d); the comfort line and Lesson 3's care line show in chapter 1 (5f); the doctor lines are type at full size through their line and 1 s after (11k) |
| 3 | The first siren is on "oo" (5c); each new sound arrives with its name and its stroke (6b to 6h) |
| 4 | No host sings the climb; both watch with no arcs (8f) |
| 5, 27 | The window is 8.0 s; the head sweeps 6.0 s and fades at the hill's end; no counter and no timer (11i) |
| 6 | The tease is silent (13a, 13b) |
| 13, 26, 38 | The band's word is "middle", always; the term stands on a chip of its own, never on the band or level with it (§ Codes; 1i, 1j, 3b, 8h, 8j, 11n) |
| 14, 27 | The noticing line in two parts with its hold, for the "Easy or workable" answer only (11n) |
| 16 | The model goes in turn, each on its own path, "Merc: lower" and "Tavi: an octave up" (11e, 11f) |
| 17 | Tavi speaks first, by 1 s (1a); she commits after two predicts (1e, 8e); chapter 1 has no predict; the climb waits half a second at the least (8f) |
| 20, 24, 34 | Each study is a label of four or five words with no numbers (7d, 8c); about 20 words stand at most (§ Type) |
| 21, 34 | The six bands land as he names them; no note names on a band or a bar; "could be" on screen as in the voice (9c, 9h) |
| 22, 35 | Card 01 before the recall (4a); the promise after the title (3a); the chapter leads are 2.2 s, so the cards come in from the cut (§ Type) |
| 28, 30 | The gold slice is back on the column before her conclusion (8h); the mix-up card names the tune (8j) |
| 32 | The pills are "At the very bottom" and "Higher up" (8c) |
| 33 | Chapter 5 is heard: six beads, low to high (9d) |
| 36 | A key of three strokes with their names, and three strokes that do not hide each other (6b, 6h); the trace's two axes are the column's and the gauge's (8f); no note names in chapter 5; beads on lines, not in cells (1c, 1f) |
| 39 | The practise card carries "a broad voice-type guide: a label, not a box" and the comfort line (12j) |
| 40 | The script is locked: no word, sound or cue is changed by this board |

## What the picture does not do as the script notes it

`SCRIPT-DRAFT.md`'s picture notes are a starting point (DECISIONS 31). Where the board differs:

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
  stand at frame 0 and leave on Merc's first line, 14 s before the predict's hold (1a, 1b).
- **"Merc at the left and Tavi at the right"** (s01): as Lesson 6's last frame has them, both
  right of the column, Merc left of Tavi. From the promise on they stand in the two corners.
- **"Three short labels ... beside the column"** (s03): beside its top end, so that "comfortable
  middle" is never level with the band (3b).
- **"The lower voice's window, E2 to C5; the gutter names only the C and A lines"** (s05). The
  chart is the column's own two octaves, and no line is named: no line of the film names a
  note, the guide and the bars may not, and eight more semitones would make the hill a quarter
  smaller (§ Open for the director, 4).
- **"Beside the chart the care card"** (s05): under it, in the shelf, as one wide card of two
  lines. The three labels stand under the hill's arch (5f).
- **"At the chart's side stands a key of three rows"** (s06): the key is three entries in one
  row, in the shelf under the chart, and the two drawings and the open question share a
  workbench panel at the lower right, under the hill's falling side (6b to 6k).
- **"A chip of its own hangs from the gauge bar's "less" end"** (s08): it stands left of that
  end, tied to it by a short line, over the column's top. Under the "less" end is the chart
  itself, and anything hung there would sit at a height on it (8h).
- **"Between them the slice in miniature ... and the trace in miniature"** (s08): one small
  figure holds both, the chapter's own chart shrunk once (8j).
- **"The bands dim to outlines without their names"** (s09): they shrink to the side as outlines
  without their names, as the two bars later do (9e, 9j).
- **""the spans overlap" on one shaded stretch"** (s09): in the shelf under the bars; no shaded
  stretch is wide enough for it at 30 px (9j).
- **"The care card ... one small mark of six lights beside the comfort line"** (s10): the six
  marks stand in a row under the comfort line; the card is narrow, so that it stays whole
  beside the guide at 1.5x (10c).
- **"The doctor lines come up at full size on the care card"** (s11): in the left block, under
  the four answers, where the care card stood; the guide dims while they are up (11k).
- **"For the window's last 2.0 s the dashed hill stands alone"** (s11): it does, while the
  camera eases back; a 2.0 s still would be a hold (11i).
- **Recap card 3** (s12): the chart gives way to the bar; the column and a range bar on another
  scale would be two pitch axes in one frame (12e).

## Open for the director

Each with the board's recommendation. Nothing here changes a word, a sound or a cue.

1. **Frame 0.** The hosts stand where Lesson 6's last frame has them (both right of the
   column), not in the corners as Lesson 6's own frame 0 moved them; the three chrome beads stand
   at frame 0 and leave on b1. **Recommended: as boarded.** The alternative is Lesson 6's call
   26 again (corners at frame 0), which puts Merc beside the column and the words on both sides
   of it.
2. **The slice is a gold frame**, not a bracket at the column's side. **Recommended: as
   boarded.**
3. **The hook stands over the title**, on the pixels the cold open gives it. **Recommended: as
   boarded.** The alternative moves the hook 250 px down during the title, level with the band
   while the column fades.
4. **The chart is the column's two octaves, with no note names.** **Recommended: as boarded.**
   If the gutter's C and A names are wanted, they are five 30 px labels at the column's right
   edge inside the field, in chapters 1 and 2 only.
5. **One "the ends" label**, level with the top end; the foot end has the hatch and no second
   label. **Recommended: as boarded** (the script's notes count three words). A second label at
   the foot end clears every still but adds two words to every count.
6. **The board's checks as data.** `tools/board-geom.py` and `tools/board-sweep.py` hold Lesson
   6's board, and the brief for this step names neither, so they were not written; the checks
   ran inline. **Recommended: the fix round after the critic writes both from HANDOFFS and the
   rows** (about two hours), so the build's `--dump` and `--tight` work as Lesson 6's did.
7. **The chapter cards stand whole for about 1.0 s** (Lesson 6: 1.7 s), since the leads are
   2.2 s. They come in from the cut + 0.05 s to gain 0.3 s. **Recommended: accept.** If the
   critic finds a card unread, each lead needs 0.5 s back (3.0 s over six cards: 9:12.4), which
   DECISIONS 68's restore table does not hold.
8. **Eight pushes**: six return by a pull and two by a matched cut. Lesson 5's limit of two
   push-and-returns was passed by Lesson 6's final film on its director's calls. **Recommended:
   as boarded**: each push is onto one thing while it is heard or watched.
9. **Two kit items beyond `KIT-HYGIENE.md`**: frame 0's column look into `L.column`, and
   Lesson 5's `L.folds` with a `stretch` state. **Recommended: add both to the hygiene step.**
10. **`ride`.** The board has the singer ride each siren (5c, 6e, 6h, 11e, 11f). The pinned
    Merc bundle (built from `b5ddaf2d7`) is to be checked for `ride` at the hosts' passes.
    **Recommended: use it if it is there; else `sing` with its stretch by pitch on the same
    path.** Nothing else on the board depends on it.
11. **The break.** Merc's two hops take 1.28 s of the 1.6 s between b49 and b53. It fits with
    0.13 s to spare before his next word. **Recommended: as boarded.** If the final voices close
    that gap, `break` wants its 1.9 s back (0.9 s; DECISIONS 68's first restore).
12. **The care card does not come back after the turn**, and the guide dims under the doctor
    lines. **Recommended: as boarded**: the singing is over, and the doctor lines lead.
13. **The column becomes the first of the six bars** (9b). **Recommended: as boarded**: a
    two-octave span turning into a voice type's band is the chapter's first idea. If the coach
    reads it as "the column is a bass", the column fades and six bars land.
