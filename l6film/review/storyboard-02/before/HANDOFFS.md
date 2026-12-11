# Handoffs v2: exact frames where one scene meets the next

The last frame of scene N and the first frame of scene N+1 show every carried object on the same
pixels (within 2 px). Values marked **(provisional)** are starting values the builders on either
side confirm in a lab still; this file is then updated and the mark removed before either scene is
built further. Unmarked values follow from the formulas below and are fixed now. Times are the
board clock's (STORYBOARD, header): the scratch clock, frozen in `tools/board-cues.json`. They are
orientation only, since every scene computes its times from cues and words.

**Every number here is held as data in `tools/board-geom.py`**, which checks each still for
clearances (STORYBOARD § Build checks, "How to check the board"). A number changed here is changed
there first, and the script is run again: `python3 -I tools/board-geom.py`. To see one still's
boxes in screen pixels: `python3 -I tools/board-geom.py --dump 9m`.

Type widths are estimates until a lab still measures them, and the script uses the same ones:
Outfit and Inter 0.5 em a character, JetBrains Mono 0.78 em with its .18 em tracking, Instrument
Serif italic 0.4 em; a capital's top is 0.7 em over the baseline and a descender reaches 0.2 em
under it. Every clearance below that rests on a width says so by giving the width.

Builder groups (STORYBOARD): [A] S1 to S4, [B] S5 to S7, [C] S8 and S9, [D] S10 and S11, [E] S12
to S14.

## Shared formulas

- Film time `T = L.scene(SID).start + t`. Anything that travels across a cut (a bead in flight, the
  dust, a shrink) is drawn from `T` on both sides with GSAP's own easing, so it matches at the cut.
- **Framing.** `x' = s x + ox`, `y' = s y + oy` from world (F0) pixels to the screen; a push about
  the world point `(cx, cy)` to scale `s` keeping that point still has `ox = cx (1 - s)`,
  `oy = cy (1 - s)`. A change of framing moves `s`, `ox` and `oy` together on one curve. The room's
  far, mid and near layers follow `L.frameRig` with k = 0.25, 1 and 1.6; the bokeh (`room.under`)
  moves as the near layer and brightens while it slides. No move in this film is a pan. **The
  floor and the hosts' reflections are on none of these layers**: they are screen-space, with the
  hosts (`room.top`), at every framing and through every move, so the floor stays at y 840.
- **Matched cut.** `sing-d` to `recap` (F-turn, 442.66) is the only cut that changes framing; the
  cut at `sing-d` (384.23) has F-turn on both sides. The scene after a matched cut starts at F0
  and draws each carried object at the screen pixels the framing gave it; the room crossfades from
  the outgoing framing's layers to rest over 0.3 s (`L.roomCut`), so only the faint room changes
  at the cut.
- **Object move.** A move in brackets on STORYBOARD's camera plan moves the object's own
  coordinates (the tune chart's `place`); `s`, `ox`, `oy` and the room stay as they are.
- **World or frame.** A label that names a part of a drawing is a world label (mid layer, in the
  drawing's group): it rides every camera move and every object move and scales with it, so its
  size is given in the drawing's own units. Kickers, chapter cards, pills and their questions,
  ring timers, the hook, the mix-up card, the anchor board, the recap's question, the practise
  cards, the care block and the feel block are frame-fixed (`hud`) and never move with the camera.
- **Hosts** are in screen space (`room.top`). A host's body box is 0.53 of the shown size wide and
  0.64 of it tall, standing on its feet point (`L.mercBox`): at 240 it is x ±64, 154 tall; at 300
  ±80, 192; at 400 ±106, 256.

  | Place | Merc feet, size | Merc body | Tavi feet, size | Tavi body |
  | ----- | --------------- | --------- | --------------- | --------- |
  | Corners (S1, S4, S5, S9 from 348.40, S10 to S12's break) | (110, 840), 300 | x 30-190, y 648-840 | (1800, 840), 300 | x 1720-1880, y 648-840 |
  | Small (S6 to S9, to 348.40) | (100, 840), 240 | x 36-164, y 686-840 | (1820, 840), 240 | x 1756-1884, y 686-840 |
  | Merc right (486.88 to the end of S13) | (1290, 840), 300 | x 1210-1370, y 648-840 | (1800, 840), 300 | x 1720-1880 |
  | End (S14) | (1290, 840), 400 | x 1184-1396, y 584-840 | (1610, 840), 400 | x 1504-1716 |

  These are `L.HOSTS.corners`, `.small`, `.mercRight` and `.end`, unchanged from Lesson 5.
- **Keep-out.** No drawing, label or mark within 20 px of a host's body box, in every framing and
  through every move. A host's sound arcs reach about 40 px beyond the body on the side he faces at
  300 (Merc at (110, 840): x 229.3 at most, measured in Lesson 5) and about 32 px at 240; type
  stays 12 px from them. The chart's faint rows are the one thing that may pass behind a host:
  they are masked round each host in screen space (clear within 20 px of the body, back to full
  over the next 60 px, `L.TEASE.MASK`).
- **The floor** is the room's, y 840, full width, with each host's reflection at 16 %, whenever a
  host is on screen. **No type within 12 px of it**: nothing of a letter below y 828, in any
  framing.
- **The margins.** All type stays inside x 120 to 1800, in every framing.
- **Entrances and moves.** Two leaps, Lesson 4's `leap` (crouch 0.15 s off frame, 0.43 s in the
  air, carried in from 300 px beyond the edge): Tavi from the right, starting 1.38 s before `b4a`
  (52.39; in the air 52.54 to 52.97, settled 53.19); Merc from the left, starting 1.38 s before
  `b5` (58.65; in the air 58.80 to 59.23, settled 59.45). One exit pair: both slide 360 px outward
  over `hook` + 0.00 to + 0.45 (39.50 to 39.95, power2.in). Merc's two hops, in `break`: (110, 840)
  to (700, 840) from `break` + 0.60 (485.70), and on to (1290, 840) from 0.65 s later (486.35;
  landed 486.88), each carried 590 px through its 0.41 s in the air (power1.in); nothing is drawn
  below y 300 between x 0 and 1400 while he is in the air. A size change in place eases over 0.7 s
  (power2.inOut) about the feet point: to Small on `o6` (112.48 to 113.18), back to Corners as the
  octave draws (348.40 to 349.10), to End from `end` + 0.05 (Tavi hops 190 px left).
- **Text and marks** fade in over 0.2 s from their word and out over 0.2 s unless a row says
  otherwise; **every fade shorter than 0.3 s is linear** (an eased short fade reads as a pop). "Up
  fast" is 0.3 s, power3.in, rising 16 px. No two separate labels land within 0.4 s (STORYBOARD §
  Type, Staging; `tools/board-sweep.py`). Counted pulses as STORYBOARD § Type, each about its
  label's left baseline. Ring timers, pills, chips, tags, brackets, arrows, checks and guesses are
  Lesson 5's `assets/lib/marks.js`.
- **Capsules.** A pill, a chip or a feel capsule holds its type 12 px or more inside its outline:
  pills are 56 high for 32 px type and 52 for 30 px, with a 24 px pad; chips are 52 high for 30 px
  type (64 for the recall's 44 px), with a 14 px pad. The ink is centred in the height. **A pill's
  check** is `L.pill`'s own, 22 px, centred 20 px outside the pill's left end (its box x0 - 31 to
  x0 - 8); the board leaves that place clear wherever a pill is checked (1j, 7g, 8g).
- **Paragraphs.** Several lines of one text (the comfort line, the stop line, the doctor lines,
  the comfort check's conditions, a card's note) are one object, set with the leading given; the
  12 px rule is between objects.
- **Plates.** A label that must sit over a stroke gets a plate: its text box plus 4 px each side,
  ground `#0d1117` at 100 %, no outline. Only the seven "≠" (S1) need one. Everything else is
  placed 12 px or more from every stroke instead.
- **Moving type.** Type that moves slower than about 60 px a second (the promise's three labels
  on the pull, the practise cards' drift, any line leaving "up fast" in its slow start) is drawn in
  its own composited layer and moved by a CSS transform at sub-pixel positions (Lesson 5's
  `subLayer`), never by SVG attributes. **World type that changes size is rasterised at its
  largest size**: the promise's three labels at 1.5x, the guide's names, the voices' lines and
  the line under them at 1.2x.
- **Captions.** Everything essential above y 896; the care block and the feel block above y 828.

## World (F0, `s = 1`)

### The tune chart

One object, `L.tuneChart` (new; the kit step builds it from Lesson 5's `L.tease`). It is drawn in
**chart units** and placed by `place = { s, dx, dy }`: `x' = s x + dx`, `y' = s y + dy`, the same
`s` both ways, so an object move never changes the line's shape. At `{ 1, 0, 0 }` the chart is
Lesson 5's tease figure, pixel for pixel.

- **Units** (Lesson 5's `L.TEASE`): bead i (0 to 6) at `X(i) = 420 + 160 i`; semitone row k (C4 =
  0) centred `Y(k) = 745 - 30 k`, 30 units tall; rows from x 340 to 1500 (to 1620 in chapter 5,
  for the second tune's eighth note); beads r 20. A crotchet is one column (160); the line's last
  note, a minim, is a bead like the rest.
- **Rows**: fill ink 2.5 %, the black-key rows (k = 1, 3, 6, 8, 10, 13, 15, and -2) ink 6 %; a
  1-unit line at ink 6 % under each. Rows are ground, not strokes: a label may sit on them. Which
  rows show is the scene's (`rows: [kLo, kHi]`): sixteen (0 to 15: S1 to S5, S8, the recap),
  seventeen (-3 to 13, S7), ten (0 to 9, a band) or thirteen (-3 to 9, the octave).
- **The lines** (row k of each bead; FACTS 82):

  | Line | Rows k | Notes |
  | ---- | ------ | ----- |
  | from C | 0 0 7 7 9 9 7 | C4 C4 G4 G4 A4 A4 G4 |
  | from F♯ (+6) | 6 6 13 13 15 15 13 | F♯4 F♯4 C♯5 C♯5 D♯5 D♯5 C♯5 |
  | from E (+4) | 4 4 11 11 13 13 11 | E4 E4 B4 B4 C♯5 C♯5 B4 |
  | from A (-3) | -3 -3 4 4 6 6 4 | A3 A3 E4 E4 F♯4 F♯4 E4 |
  | swapped | 0 0 2 2 9 9 7 | C4 C4 D4 D4 A4 A4 G4 |
  | second line | 5 5 4 4 2 2 0 | F4 F4 E4 E4 D4 D4 C4 |
  | "Auld Lang Syne" | 0 5 5 5 9 7 5 7, at columns 0, 1, 2.5, 3, 4, 5, 6.5, 7 | C4 F4 F4 F4 A4 G4 F4 G4 |

  A tune's onsets are 0.5 s a column (`line-c`, `line-fs`, `shape`, `lines-c`, `line-e`, `line-a`,
  `compare`, `swapped`, `auld`), the last note 1.0 s.
- **A bead's states.** *Chrome*: a filled chrome `#c3ccd6` bead, r 20 (`L.bead`), a note of the
  tune; frame 0's seven are this. *Lit*: blue `#58a6ff` fill while Merc sings it (orange `#ff7448`
  for Tavi) with a soft halo to r + 12 at 18 %, up over 0.2 s linear on the note's onset and back
  to chrome over 0.3 s linear from its end. Nothing else leaves a lit bead, so 12 px from its edge
  clears its light. *Ghost*: a 2-unit chrome ring at 35 %, where the line was. *Dashed*: `L.GUESS`
  (ink-2, 3 units, dash 7 6), Tavi's guess and the contrast case. *Dashed ring*: an `L.GUESS` ring
  r 30 round a chrome bead, a note the swapped version shares with the tune; while such a note
  sounds in the swapped version the bead lights blue and the ring brightens to ink.
- **An echo ring** is a separate mark: a 2 px chrome ring growing from the bead's edge to twice
  its radius as it fades over 0.5 s. Used only on the cold open's two tunes (each onset, 1a and
  1g) and its two first beads on "any note" (1i), on the promise's first bead as it lands (3a) and
  on the column's top bead (13b). `tools/board-geom.py` checks each at its full reach.
- **The joining line**: chrome, 4 units, round, through the bead centres, under the beads; ghost
  2 units at 35 %; dashed `L.GUESS`. Segment g (1 to 6) joins beads g and g + 1; its gap is
  0, +7, 0, +2, 0, -2 semitones on every line but the swapped one (0, +2, 0, +7, 0, -2). On
  screen a gap number is written with its sign: a plus for a rise, a true minus sign (U+2212) for
  a fall, a bare 0 for a repeat.
- **Gold** `#ffd84d`, the gaps that stay: a gap number's fill, or a segment's stroke at 5 units
  with a 10-unit glow at 30 %. Lit over 0.2 s linear. Used in S1 (the six paired segments), S7
  (the six numbers, once at each landing and once on "every interval") and recap card 1 (numbers
  and segments). Nowhere else: never on the guide, whose amber it would sit beside.
- **The lift** (`L.tuneChart.lift`, one function for S1, S7, S8, S11 and S12, so every slide is
  the same move). Three parts, all rigid (the line and its seven beads move as one group; nothing
  scales, nothing bends):
  1. *off* (0.25 s): a shadow appears under the group (its own shape in `#000` at 35 %, blurred
     8 units, its offset growing to (0, +14) units on power2.out), the rows dim to 55 %, and a
     ghost fades in where the line stands; the three fades are linear, being under 0.3 s;
  2. *travel* (a row's length says how long; power2.inOut): the group rises or falls n rows, 30 n
     units, the shadow riding 14 units under it;
  3. *settle* (0.35 s, power2.out): the shadow closes to (0, 0) and fades, the rows return to 100 %.

  | Slide | Rows | Off | Travel | Settle, landed |
  | ----- | ---- | --- | ------ | -------------- |
  | S1 `lift` (signature 1) | +6 | 22.72-22.97 | 22.97-23.77 | 23.77-24.12 |
  | S7 up four (signature 2) | +4 | 180.40-180.65 | 182.62-183.62 | 183.62-183.97 |
  | S7 down seven (signature 2) | -7 | 198.28-198.53 | 198.63-199.73 | 199.73-200.08 |
  | S7 visit, A to E | +7 | 217.30-217.45 | 217.45-217.75 | 217.75-217.90 |
  | S7 visit, E to C | -4 | 218.40-218.55 | 218.55-218.85 | 218.85-219.00 |
  | S8 replay, C to F♯ | +6 | 269.27-269.42 | 269.42-269.92 | 269.92-270.07 |
  | S11 the path, D to F | +3 | 418.31-418.51 | 418.51-419.11 | 419.11-419.31 |
  | S12 card 1, a copy to F♯ | +6 | 446.16-446.31 | 446.31-446.81 | 446.81-446.96 |

  In S7's first slide the line hovers, lifted, from 180.65 to 182.62 while Merc says "the line off
  the chart, and": the shadow breathes 2 units (an accent). The quick slides (S7's visits, S8,
  S12) use 0.15 s for *off* and *settle*, both linear. Between S7's two visits the line rests on
  E from 217.90 to 218.40.
- **Strips** under the rows: the scene says which it shows and gives each a baseline on screen. A
  *names* strip holds one label under each bead (centred on the bead's column); a *gaps* strip
  holds one between each pair (centred half a column on). Letters, do-re-mi names and gap numbers
  are Outfit 600 48, tabular, ink.
- **The gap measure** (S5, the specimen, S9, S12; `L.gapMeasure`): a chrome 2-unit vertical line
  from the lower note's row centre (or its bead's top, where it stands in the bead's own column)
  to the upper note's row centre, with a 10-unit tick at each row line it crosses and a 1.5-unit
  level hairline from its end to each note's nearest edge. Its rows light chrome 18 % one by one
  when a row says "counted".
- **A ladder** (`L.ladder`): letters at their own rows, Outfit 600 48, bare type with no tile,
  baseline 16.8 px under the row's centre at 1x. In the specimen one column; on chapter 5's ruler
  two columns with a count beside each letter.

### The cold open (S1; chart at `{ 1, 0, 0 }`, sixteen rows, y 280 to 760)

- **Frame 0** is Lesson 5's S14 figure on its own pixels (§ Carried from Lesson 5): the rows; seven
  filled chrome beads on C at (420, 745), (580, 745), (740, 535), (900, 535), (1060, 475),
  (1220, 475), (1380, 535); the dashed copy six rows up at (420, 565), (580, 565), (740, 355),
  (900, 355), (1060, 295), (1220, 295), (1380, 355); its "?" Outfit 600 64, ink-2, x 1430,
  baseline 375. No joining line, no arrows, no type but the kicker "FIND YOUR PITCH · LESSON 06".
  Hosts at Corners.
- **The line is drawn by the tune** (1a): each bead lights on its onset (0.60 + 0.5 i) with one
  echo ring (to r 40), and segment g draws from bead g to bead g + 1 over the 0.5 s its note
  lasts. At 4.60 the line is whole.
- **The arrows** (1b): Lesson 5's seven, 1.5 px chrome at 40 %, head 8, from each bead's top
  (y - 24) to its copy's bottom (y - 154), rising 0.08 s apart from "move" (5.53), 0.4 s each.
  They stay through the lift, under the line, as the rails it slides along; from 24.12 each runs
  from a ghost bead to the moved bead above it.
- **"+6 semitones"**: Outfit 600 36, ink, x 1424, baseline 455 (about x 1424 to 1640): 24 px right
  of arrow 7 and of bead 7's path (x 1360 to 1400), 54 px under the "?". At F-lift: x 1525 to
  1784, baseline 442, 43 px.
- **The statement slot** (world, in the chart group): x 352; line A baseline 345, line B baseline
  395; Outfit 600 36. Line A holds "a different tune?" (ink-2, with an `L.GUESS` underline at
  y 356 from x 352 to 658; 10.88 to 22.92), then "no note the same" (ink, from 29.43; to x 640).
  Line B holds "every gap the same" (ink, from 37.59; to x 676). At F-lift the slot is x 238,
  baselines 310 and 370, 43 px: line B ends at x 627, 24 px from the moved line's leap.
- **Pills** (hud, at F-lift): Outfit 600 32 in chrome capsules 56 high. "Some of the notes" x 680
  to 1000, centred y 646; "The gaps between the notes" x 680 to 1144, centred y 716; the ring
  timer at (1040, 646), r 18. Pill 2's check (on "gaps:", 36.98) at x 649 to 672, y 707 to 725.
  At F-lift the line on C (later its ghost) runs from (512, 790) to (704, 538): x 568 at y 716,
  81 px left of the check; beads 3 and 4 end at y 562, 56 px above pill 1.
- **The "≠"** (1h): Outfit 600 30 (world; 36 px at F-lift), ink, one on each arrow's middle, each
  on a plate; they land left to right 0.06 s apart from "Not" (28.59).
- **The hook** (hud): Lesson 5's own type and places (`L.TEASE.HOOK`): serif italic 60, ink,
  centred x 960, 'Why can you start "Twinkle, Twinkle" on any note' baseline 130 (about x 384 to
  1536) and "and it is still the same tune?" baseline 200 (about x 600 to 1320; no descenders).
  At F-lift the rows' top is y 232 and the moved line's highest beads end at y 226: 26 px under
  line 2's baseline.
- **The answer** (1j, 1k): on "gaps:" (36.98) pill 2's check draws (0.3 s) and pill 1's stroke
  dims; from the same word segment g of the ghost and segment g of the moved line light gold
  together, g = 1 to 6, 0.1 s apart, and stay lit; "every gap the same" on "every" (37.59). From
  37.79 nothing changes until 39.90: the pills, the ring, the two statements, the seven "≠", the
  gold pairs, the ghost and the arrows all hold, and fade under the bead's light (39.90 to 40.20,
  linear).
- **The first bead** (1k): the moved line's bead 1, world (420, 565), chrome; at F-lift screen
  (320, 574), r 24. On "any" (33.51) the ghost's first bead and then (33.79) this one scale 1.2
  with an echo ring (to r 48). The approach, 39.90 to 40.60 (`hook` + 0.40 to + 1.10): the bead
  itself, in its own screen layer, grows from r 24 to r 1200 in log scale, crisp to r 300 and then
  defocusing (60 px of blur by r 900), dimmed to 62 % by r 500, its place eased to the frame's
  centre; the camera reaches F-bead with it; the field (`L.field`) comes up over the last 0.25 s
  and breathes to the cut. Lesson 5's approach, on this film's bead.

### The promise (S3; chart at P0 `{ 1, 0, -135 }`, sixteen rows, y 145 to 625)

- The line on C: beads (420, 610), (580, 610), (740, 400), (900, 400), (1060, 340), (1220, 340),
  (1380, 400). At F-start (1.5x) they are (330, 700), (570, 700), (810, 385), (1050, 385),
  (1290, 295), (1530, 295), (1770, 385), r 30: all seven in frame, the last 120 px from the right
  edge. The title's bead lands on bead 1 at 44.42 with one echo ring and turns from the title's
  chrome to the bead's; beads 2 to 7 and the joining line draw left to right, 44.42 to 45.42
  (power2.out), each bead fading in over 0.2 s linear as the line reaches it.
- Labels (world; Outfit 600 40, ink; each in its own composited layer through the pull): "step or
  leap" x 760, baseline 540; "intervals by tunes you know" x 700, baseline 250; "one phrase · two
  starting notes" x 760, baseline 600 (cap top 572, 24 px under "step or leap"'s descender). On screen at
  their landings: x 836 to 1190, y 551 to 604, 59 px (45.71); x 731 to 1436, y 158 to 205, 52 px
  (47.94); x 767 to 1416, y 579 to 616, 42 px (50.86). All three hold through "two different
  notes." and leave up fast 53.20 to 53.50.
- **The second start** (3c): a ghost bead at (420, 520), three rows over bead 1, with a 1.5 px
  chrome arrow from (420, 586) to (420, 544), on "two" (51.96); it leaves with the labels.

### The recall (S4; chart at P0; F0)

- **The staircase on D** (`L.stairs`, new, small: Lesson 4's drawing redrawn on this chart's
  rows). Stair n (1 to 8) rises h = 0, 2, 4, 5, 7, 9, 11, 12 rows above D4 (row 2): its tread is
  the top of row 2 + h, y = 535 - 30 h (535, 475, 415, 385, 325, 265, 205, 175); its column is 112
  wide, centred x = 500 + 120 (n - 1) (500 to 1340); the block runs down to the foot, y 611.
  Fills `#1b232d` with a 2 px chrome rim at 40 % and a 3 px chrome tread line at 70 %; lit, a 40 %
  chrome mix. The stairs rise 0.08 s apart from 54.20, each over 0.4 s, the last up by 55.16.
  Names (do re mi fa so la ti do) Outfit 600 48, ink, centred, baseline 599. Letters above a
  tread, Outfit 600 48, ink, baseline tread - 14: "E" centred over stair 2 (461), "?" then "F♯"
  centred over stair 3 (401), and "D" beside stair 1's house, right-aligned x 456, baseline 521
  (16 px left of the house). The house (Lesson 4's home mark, 56 x 52, a 3 px chrome outline at
  55 %; lit, ink fill) stands over stair 1, do, centred x 500, y 469 to 521, its base 14 px over
  the tread; it lands with "D" on "D" (55.52) and lights on "home." (65.05).
- **The question** (hud): "In D major, which note is mi?" Outfit 600 44, ink, centred x 920,
  baseline 690 (about x 601 to 1239), on "which" (56.32); its ring timer at (1284, 676). It
  switches to "mi = F♯" (serif italic 64, centred, baseline 690) at 60.45; "the names move with
  home" (serif italic 48, centred, baseline 752; no descenders) lands under it at 64.12. Both
  leave up fast 65.70 to 66.00.
- **The four words** (hud): "FOUR WORDS YOU'LL MEET" JetBrains Mono 500 30, tracking .18em,
  ink-2, centred x 920, baseline 676; the chips Outfit 600 44 in outlines 64 high, a centred row
  at y 722 (y 690 to 754), 24 px apart: "interval" x 553 to 757, "step" 781 to 897, "leap" 921
  to 1037, "transpose" 1061 to 1287 **(provisional: laid out again once the fonts are in,
  `L.chipRow`)**. They leave with the scene: hidden under the chapter card from 71.13 and gone when
  the stairs sink (73.33).

### Chapter 1 (S5; chart from P0 to P1 `{ 1.2, -144, -186 }`, sixteen rows)

- **P1**: rows x 264 to 1656, y 150 to 726; row 36, column 192, beads r 24: (360, 708),
  (552, 708), (744, 456), (936, 456), (1128, 384), (1320, 384), (1512, 456). The move from P0 runs
  75.40 to 76.60 (power2.inOut).
- **"higher"** (world): a 2 px chrome arrow up the rows' left margin, x 300, from y 700 to y 172,
  with "higher" Outfit 600 30, ink-2, x 314, baseline 186 (to about x 404). **"one row = one
  semitone"**: a chrome bracket (vertical) at x 344 spanning row 10 (y 330 to 366) and the label
  Outfit 600 34, ink, x 360, baseline 360 (to about x 734; 72 px over bead 3).
- **The contour marks** (the gaps strip): a word with its glyph before it (a level dash, an arrow
  up, an arrow down; chrome), Outfit 600 36, ink, centred on the gap, baseline 772: at x 456
  "same", 648 "up", 840 "same", 1032 "up", 1224 "same", 1416 "down". Cap top 747, 21 px under the
  rows' foot; the lowest descender 61 px over the floor.
- **"contour"** then **"contour: which way"**: serif italic 64, ink, x 360, baseline 262 (to
  about x 821). Its cap top, about y 217, is 25 px under "higher"'s descender, and the arrow is
  60 px to its left; "one row = one semitone" (cap top 336) is 61 px under its descenders.
- **The trace** (5g): an ink stroke 8 px, round, run along the joining line from bead 1 to bead 7
  with a dot r 10 at its head (the finger), 103.44 to 104.86; it fades back over 0.6 s.
- **"how far?"**: Outfit 600 44, ink, x 352, baseline 580 (to about x 528), with the leap's gap
  measure at x 552 from y 684 to y 456 and its hairline on to bead 3's edge (x 720): 24 px between
  the label and the measure.

### Chapter 2 (S6; two bands at 0.75, the specimen)

- **Band 1** `{ 0.75, -25, -205 }`, ten rows (0 to 9): rows x 230 to 1100, y 140 to 365; row
  22.5, column 120, beads r 15: (290, 353.75), (410, 353.75), (530, 196.25), (650, 196.25),
  (770, 151.25), (890, 151.25), (1010, 196.25). **Band 2** `{ 0.75, -25, 149 }`, ten rows: y 494
  to 719; the second line's beads (290, 595.25), (410, 595.25), (530, 617.75), (650, 617.75),
  (770, 662.75), (890, 662.75), (1010, 707.75). The chart moves from P1 to band 1's place over
  112.50 to 113.70 (power2.inOut), rows 10 to 15 fading as it goes; band 2's empty rows and the
  specimen's rows (dim, 40 %) fade in 112.50 to 113.10, so all three places are on screen from the
  chapter's first second.
- **Syllables** (names strips): Outfit 500 30, ink-2, centred under each bead, baselines 414 and
  768: "Twin-", "kle,", "twin-", "kle,", "lit-", "tle", "star" / "How", "I", "won-", "der",
  "what", "you", "are" (cap top 24 px under the lowest beads). **Gap numbers** (gaps strips):
  Outfit 600 48, tabular, ink, centred on each gap, baselines 466 and 820: 0, +7, 0, +2, 0, -2 at
  x 350, 470, 590, 710, 830, 950, and the move between the lines, -2, at x 1070, half a column
  past the last note; 0, -1, 0, -2, 0, -2 at the same x in band 2. Each number is 13.8 px or more
  under the syllables over it. The lowest type ends at y 820, 20 px over the floor.
- **The specimen** (`L.specimen`, new): ten rows of 48 (row j, C to A, centred y = 606 - 48 j),
  x 1180 to 1680, y 150 to 630, drawn like the chart's rows; at 40 % until a pair stands in it.
  Two beads, r 24, the first sung at x 1440 and the second at x 1570, each at its own row; no
  line joins them. **Its measure** stands left of both beads: a chrome 2 px vertical at x 1352
  between the two notes' row centres, a 10 px tick at every row line between, and a 1.5 px level
  hairline from it to each bead's left edge. The rows it spans light chrome 18 % one by one when
  a row says "counted". The number stands left of the measure: Outfit 600 64, tabular, ink,
  right-aligned x 1330, its baseline 22 px under the measure's middle. A label under the rows:
  Outfit 600 36, ink, x 1180, baseline 678. Tavi's keep-out starts at x 1736 and y 666.

  | Pair | First bead | Second bead | Measure | Number | Label | Grows out of |
  | ---- | ---------- | ----------- | ------- | ------ | ----- | ------------ |
  | the leap (6c, 6f, 6i) | C, (1440, 606) | G, (1570, 270) | y 606 to 270, seven rows | "+7", baseline 460 | "C up to G: 7 semitones" | band 1, beads 2 and 3 |
  | the tone (6g) | A, (1440, 174) | G, (1570, 270) | y 270 to 174, two rows | "-2", baseline 244 | "a tone" | band 1, beads 6 and 7 |
  | the semitone (6h, 6i) | F, (1440, 366) | E, (1570, 414) | y 414 to 366, one row | "-1", baseline 412 | "a semitone" | band 2, beads 2 and 3 |

  A pair grows out of its band over 0.6 s (power2.inOut): copies of the two beads fly to their
  places and grow from r 15 to r 24. In 6c the leap's pair stands with its measure and one row
  lit on "one" (120.84); its seven rows are counted only in 6f (141.66).
- **A number's route** (6g, 6h; a move, not a landing; 0.6 s, power2.inOut along the whole
  route). The number's left baseline point runs from (1266, b) left to (1116, b), shrinking from
  64 to 48 px on that leg; down the empty lane between the bands (to x 1100) and the specimen
  (from x 1180) to its strip's baseline (466 or 820); then left along the strip to its gap,
  (gap x - 24, baseline). `tools/board-geom.py` runs each along its route against everything on
  screen at the time: nothing is nearer than 12 px.

  | Number | Leaves | From baseline b | To | What is in its strip on the way |
  | ------ | ------ | --------------- | -- | ------------------------------- |
  | "+7" | 146.39-146.99 | 460 | strip 1, gap 2 (x 470) | nothing |
  | "-2" | 151.65-152.25 | 244 | strip 1, gap 6 (x 950) | "+7", 432 px further on |
  | "-1" | 155.60-156.20 | 412 | strip 2, gap 2 (x 470) | nothing: strip 2's other numbers land at 156.25 |

- **"interval"** (6c, on "interval." 117.30): the chip (lit) Outfit 600 30, x 1180 to 1328,
  centred y 112, and "the distance between two notes" Outfit 600 30, ink, x 1344, baseline 122.5
  (to about x 1794).
- **"How many big jumps?"** (hud): Outfit 600 44, ink, x 1180, baseline 122 (to about x 1598);
  its ring timer at (1640, 108). It switches to "One big jump" at 137.62 and leaves 139.90 to
  140.20.
- **The ladder** (6i): letters Outfit 600 48, ink, centred x 1222, one at each letter's row: "F"
  (y 366) and "E" (y 414) at 157.50; then "C" (606), "D" (510), "E" (414), "F" (366), "G" (270)
  at 162.12, the three between at ink-2 (the letters the leap passes). "E" and "F", one row
  apart, are 14.4 px apart.
- **The three words**: chip "step" x 426 to 514, centred y 542 (over the F to E gap, 12 px over
  its beads' tops); chip "leap" x 300 to 388, centred y 256 (left of the leap, 57 px over beads 1
  and 2); "same" Outfit 600 30, ink, centred x 350, baseline 326 (13 px over beads 1 and 2).
- **The tally**: "1 leap · 6 steps · 6 repeats" Outfit 600 36, ink, x 1180, baseline 678 (to
  about x 1684: 52 px left of Tavi's keep-out), in the specimen's label's place.
- **The listen** (6e): F-two, 1.06 about world (713, 477); the question and its ring are
  frame-fixed.

### Chapter 3 (S7; chart at P7 `{ 1, -60, -195 }`, seventeen rows, y 145 to 655)

- **P7**: rows x 280 to 1440, k -3 to 13; the C row centred y 550. Lines: on C (360, 550),
  (520, 550), (680, 340), (840, 340), (1000, 280), (1160, 280), (1320, 340); on E 120 higher (its
  top beads at y 160); on A 90 lower (its low beads at y 640, their feet 5 px under the rows'
  foot). Band 1 grows into it over 166.85 to 167.85 (power2.inOut): rows -1 to -3 fade in below
  and 10 to 13 above.
- **Strips**, all Outfit 600 48: letters baseline 706 (cap top 672: 12.4 px under the line on A's
  lowest beads, 17 px under the rows' foot); do-re-mi names baseline 756, a row left empty until
  the switch (217.00); gap numbers baseline 806 (34 px over the floor). Cap tops 672, 722 and
  772: 16.4 px between rows. Nothing changes size at the switch.
- **Tavi's what-if** (7b): two `L.GUESS` arrows in bead 1's column, x 360: up from y 526 to
  y 440 and down from y 574 to y 620, with "?" Outfit 600 48, ink-2, x 394, baseline 500.
- **The predict** (right of the rows): "Which changes?" Outfit 600 36, ink, x 1456, baseline 640
  (to about x 1708); the ring timer at (1740, 628), r 18; pills Outfit 600 30 in capsules 52
  high, x 1456 to 1669: "The letters" centred y 689, on the letters' line, and "The numbers"
  centred y 789, on the numbers' line (y 763 to 815, 25 px over the floor). No leaders. The
  check, on "letters." (190.71), at x 1425 to 1448, y 680 to 698. Tavi's arcs start at x 1724:
  55 px.
- **"+4"** (7g): seven arrows from the ghost's beads to the line's, and "+4" Outfit 600 48, ink,
  x 1356, baseline 297 (16 px right of bead 7).
- **"transpose"** (7j): the chip (lit) x 1456 to 1619, centred y 250; "every note moved" and "by
  the same interval" Outfit 600 30, ink, x 1456, baselines 318 and 358 (to about x 1756).
- **The names switch** (7k): two chips at x 1456, "Letters" centred y 689 and "Do-re-mi" centred
  y 789, where the pills were (gone at 197.90); the lit one is the strip's. **"the names move"**
  and "with home (Lesson 4)": Outfit 600 30, ink, x 1456, baselines 430 and 470.
- **The visits** (7l): the letters turn over all seven together in 0.2 s (linear cross-fade) as
  the line lands, at 217.90 and at 219.00.

### Chapter 4 (S8; chart at P8 `{ 1, -60, -105 }`, sixteen rows, y 175 to 655; then the mix-up card)

- **P8**: rows x 280 to 1440, k 0 to 15; the C row centred y 640, the lowest. On C: (360, 640),
  (520, 640), (680, 430), (840, 430), (1000, 370), (1160, 370), (1320, 430). The chart settles
  from P7 over 226.60 to 227.60 (power2.inOut): rows -1 to -3 fade, 14 and 15 fade in, the line
  and its rows slide 90 px down; nothing changes size. The swapped copy: dashed rings r 30 round
  beads 1, 2, 5, 6 and 7, dashed beads r 20 at (680, 580) and (840, 580), a dashed joining line,
  and its "?" Outfit 600 64, ink-2, x 1366, baseline 452.
- **Strips**: contour marks (as S5's, 36 px) baseline 700 (13.4 px under the dashed rings); the
  tune's gap numbers Outfit 600 48, ink, baseline 756; the swapped copy's two numbers, "+2" at
  gap 2 (x 600) and "+7" at gap 4 (x 920), Outfit 600 48, ink-2, baseline 808, each over an
  `L.GUESS` underline at y 818 (52 px wide; 20 px over the floor).
- **Labels** (world): "every up and down the same" Outfit 600 36, ink, x 300, baseline 240; "5 of
  7 notes the same" baseline 295; "2 intervals changed" Outfit 600 44, ink, baseline 360 (to
  about x 718; 41 px over bead 3).
- **The predict** (hud, top right, over the rows' empty corner): "Is it still "Twinkle"?" Outfit
  600 36, ink, x 800, baseline 208 (to about x 1196); pill "Yes: most notes are the same" Outfit
  600 32, 56 high, x 800 to 1296, centred y 258; pill "No: it changes" x 1344 to 1616, centred
  y 258; the ring timer at (1656, 258); the check, on "changes:" (255.61), between the pills at
  x 1313 to 1336; "a fair guess: most notes did match" Outfit 500 30, ink, x 824, baseline 319
  (12 px under the pills, 15 px over the rings round beads 5 and 6).
- **The compare** (8f, 8g): F-swap, 1.06 about world (860, 820), reached on `L.steady` over the
  8.6 s of the sound; the strips' foot holds and the chart opens upward (bead 5's ring top rises
  from y 340 to 311, 25 px under the pills). The pull back runs 255.15 to 255.95 (power2.inOut).
  The predict's block is frame-fixed.
- **The mix-up card** (hud, built over `o10` to `b26`; text from x 300, miniatures x 1180 to 1640):

  | Row | Words | Type, baseline | Beside it |
  | --- | ----- | -------------- | --------- |
  | 1 | "Change every note, keep the intervals:" / "still "Twinkle"" | Outfit 600 36, ink, 210 / serif italic 48, ink, 266 | miniature 1: the ghost on C and the line on F♯, sixteen rows, the chart at `{ 0.396, 1045, 39 }`: x 1180 to 1640, y 150 to 340 |
  | 2 | "Keep five notes, swap two intervals:" / "not "Twinkle"" | the same, 380 / 436 | miniature 2: the line on C and the dashed copy, ten rows, at `{ 0.396, 1045, 180 }`: x 1180 to 1640, y 362 to 481 |
  | 3 | "not a list of notes" | Outfit 600 40, baseline 520: ink-2 with an `L.GUESS` underline and "?" until "Right." (277.31), then ink with an ink check at x 696 to 720 | - |
  | 4 | "COMMON MIX-UP" / "a tune is a list of notes" / "on a piano: a row of keys to press" | Mono 500 30, ink-2, 580 / Outfit 600 36, ink-2, with an `L.GUESS` underline at y 634, 622 / Outfit 600 32, ink, 674 (16 px under the underline) | eight keys, x 1180 to 1500, y 612 to 682, seven presses lit in the tune's order (a drawing: no names, no numerals) |
  | 5 | "THE BETTER IDEA" / "a tune is a pattern of intervals" | Mono 500 30, ink-2, 728 / serif italic 72, ink, 792 | - |

  Row 5's descenders end at about y 806, 34 px over the floor; the hosts are at Small.
- **How the card is built** (8i): the copy, its numbers, the marks and the three labels leave
  268.93 to 269.25; the line lifts to F♯ (269.27 to 270.07); **the chart shrinks once**, from P8
  to miniature 1's place (270.94 to 271.54, power2.inOut), and row 1 lands as it arrives
  (271.54). Miniature 2 is built where it stands: a copy of the line on C drops 141 px out of
  miniature 1 with ten rows (272.22 to 272.72) and the dashed copy draws over it left to right
  (272.80 to 273.40); row 2 lands at 273.52, row 3 at 275.67. Nothing is seen large twice.

### Chapter 5 (S9; chart at P5a `{ 1.15, -133, -299 }`, ten rows, then P5b and P5c; the board)

- **P5a**: rows x 258 to 1730 (chart x 340 to 1620), y 230 to 575; row 34.5, column 184, beads
  r 23. On C: (350, 557.75), (534, 557.75), (718, 316.25), (902, 316.25), (1086, 247.25),
  (1270, 247.25), (1454, 316.25). Miniature 1 grows into it over 295.20 to 296.40 (power2.inOut).
  **P5b** `{ 1.15, -133, -379 }` is the same 80 px higher (y 150 to 495), from 315.92 to 316.72.
  **P5c** `{ 1, 40, -330 }` is thirteen rows (k -3 to 9), x 380 to 1660, y 130 to 520, from
  347.90 to 348.40. 1.15x is the widest the frame takes: Tavi's keep-out (Small) starts at
  x 1736.
- **The ruler** (9c, 9d; in the rows' left margin, left of bead 1): a chrome 2 px vertical at
  x 300 from the C row's centre to the G row's (P5a: y 557.75 to 316.25), a 10 px tick at each
  row line, a 1.5 px hairline from its foot to bead 1's left edge (x 327) and from its top to the
  upper note's left edge (bead 3, x 695). **Its ladder**: C, D, E, F, G, Outfit 600 48, each at
  its own row (baseline = row centre + 16.8), in two columns so that E and F, one row apart, do
  not crowd: C, E, G centred x 262, D and F centred x 182; a count beside each, "1" to "5",
  Outfit 600 48, tabular, centred 40 px left of its letter (x 222 or 142; 16 px between the two
  boxes). Letters and counts land together at ink-2 (302.24) and light in turn. "P5 · 7" Outfit
  600 48, ink, right-aligned x 274, baseline 33 px over the G row's centre (P5a: 283; P5b: 203).
  The outermost count starts at x 130.
- **Labels** (world; they ride the rise): "5 letters: a fifth" and "7 semitones: perfect" Outfit
  600 40, ink, x 980, baselines 410 and 470 at P5a (330 and 390 at P5b); 43 px under bead 7.
- **The anchor board** (hud; `L.board`, new): panel x 270 to 1650, y 535 to 787 (`L.panel`),
  opening over 315.92 to 316.40 with three faint slot lines; heading "hear a leap: which tune
  starts that way?" Outfit 500 30, ink, x 300, baseline 571 (to about x 900); rows Outfit 600 36,
  ink, baselines 631, 695 and 759: a two-bead figure x 300 to 380 (two beads r 8 on five faint
  rows, lit as its interval sounds), the name from x 410, the label from x 800, the tune from
  x 980. **The stem**: a 1.5 px chrome line from the ruler's foot (300, 477.75 at P5b) down to
  the board's top edge (300, 535), over row 1's figure; it comes with the board and goes with the
  ruler.

  | Row | Name | Label | Tune | Lands |
  | --- | ---- | ----- | ---- | ----- |
  | 1 | Perfect fifth | P5 · 7 | "twin-kle, twin-kle" | 316.40 |
  | 2 | Perfect fourth | P4 · 5 | "Should auld" | 322.50 waiting, 341.24 filled |
  | 3 | Octave | P8 · 12 | Lesson 1's two As | 349.31 |

  Row 2 waits with a "?" (Outfit 600 36, ink, x 410); Tavi's "narrower?" (Outfit 600 36, ink-2,
  an `L.GUESS` underline) takes its place at 334.06, gets an ink check on "Yes." and gives way to
  the filled row at 341.24.
- **The second tune** (9h to 9l; at P5b): beads (350, 477.75), (534, 305.25), (810, 305.25),
  (902, 305.25), (1086, 167.25), (1270, 236.25), (1546, 305.25), (1638, 236.25). The question
  before it, "wider or narrower than a fifth?" Outfit 600 40, ink, x 900, baseline 420 (to about
  x 1520), its ring timer at (1570, 406). '"Auld Lang Syne"' serif italic 48, ink, x 900,
  baseline 400 (cap top 366, 38 px under the beads at y 305); "4 letters · 5 semitones" Outfit
  600 36, ink, x 900, baseline 452.
- **The fourth** (9l): the ruler again at x 300, from the C row to the F row (y 477.75 to
  305.25), hairlines to bead 1 and to bead 2's left edge (x 511); ladder C (x 262), D (182), E
  (262), F (182) with counts 1 to 4; "P4 · 5" right-aligned x 274, baseline 272.
- **Side by side** (9m): the fourth's pair stays, (350, 477.75) and (534, 305.25), with its ruler
  and "P4 · 5"; from 342.60 to 343.00 the tune's other six beads, its name, the ladder and "4
  letters · 5 semitones" fade. At 344.15 the fifth's pair lands two columns on, C at
  (718, 477.75) and G at (902, 236.25), r 23, joined by a line, with its measure at x 718 from
  the C bead's top to the G row and a hairline on to the G bead; "P5 · 7" Outfit 600 48, ink,
  x 942, baseline 253, right of the G; a 1.5 px chrome level line at y 305.25 from the F bead's
  right edge (x 557) to x 690; a 2 px chrome bracket at x 690 from y 305.25 up to y 236.25 (the
  two rows more). On the G (345.50) the bracket's two rows light and "the fifth: a tone wider"
  lands, Outfit 600 36, ink, right-aligned x 676, baseline 222: its end 14 px left of the
  bracket's top, 17 px over "P4 · 5". All of it holds to 347.90.
- **The octave** (9n; at P5c): A3 at (1180, 505) and A4 at (1340, 145), r 20, chrome (lit blue
  and orange as each is sung); the gap measure at x 1180 from y 485 to y 145, twelve rows, with a
  hairline on to A4; "A3 · Merc" Outfit 600 36, ink, right-aligned x 1136, baseline 517 (24 px
  left of its bead, 18 px over the board); "A4 · Tavi" x 1384, baseline 157.

### The guide and the turn (S10, S11)

- **The guide** (`L.guide`, new; world): thirteen rows of 24, row j (0 to 12) centred
  y = 500 - 24 j, x 1000 to 1640, y 200 to 512; a crotchet is 80 px, so the line is 640 px for its
  4.8 s (133.3 px a second; 160 on screen at F-turn). **The path**: seven bars, each 16 high on
  its row, from x = 1004 + 80 b to 72 px on (the last, a minim, 152 px), joined by 2 px risers,
  at rows j0 + 0, 0, 7, 7, 9, 9, 7 (j0 = 0 from D, 3 from F). While the hosts sing: amber
  `#f59e0b`, fill 30 %, edges 2 px at 70 %, a bar filling to 100 % while its note sounds. On the
  viewer's turn: the rows plain chrome (fill 2.5 % and 6 %, as the chart's), the path a dashed
  chrome outline (2 px, dash 7 6), no amber anywhere. **Names**: do, re, mi, fa, so, la, Outfit
  600 44 (world; 53 px at F-turn), ink, at rows j0 + 0, 2, 4, 5, 7, 9, baseline = row centre +
  15.4, in two columns: do, mi, so right-aligned x 986, and re, fa, la right-aligned x 930 (mi
  and fa, one row apart, are 12 px apart); they ride the path when it slides. **The sweep**: a
  3 px chrome line the rows' height, x = 1000 + 133.3 t; it stands parked at x 1000 from the
  count-in's start (389.33, 424.94), 12.5 px right of the names.
- **The counter**: the note's number, "1" to "7", Outfit 600 40 (world; 48 px at F-turn),
  tabular, ink, bare type with no tab, centred on the sweep, baseline 186 (world; 133 at F-turn,
  17 px over the rows' top); "1" stands with the parked sweep, and it switches at each later
  onset, 0.6 s apart. Its centre stops at x 1620 while the line runs on to 1640.
- **Under the guide** (world; Outfit 600; they ride the push):

  | Line | Baseline (world; at F-turn) | Words |
  | ---- | --------------------------- | ----- |
  | Merc's line | 556; 577 | a blue dot r 6 at (1008, 540.6), then "do = D3 · Merc" 44 px (53 at F-turn), ink, from x 1030 (to about x 1338); from 417.25 "do = F3 · Merc"; "+3 semitones" 30 px (36), ink-2, x 1350 (from 417.70) |
  | Tavi's line | 600; 630 | an orange dot at (1008, 584.6), then "do = D4 · Tavi" 44 px, ink, from x 1030; "an octave up" 30 px (36), ink-2, x 1350 (to about x 1530; at F-turn to x 1668, 12.5 px left of her arcs); from 417.25 "do = F4 · Tavi" |
  | nothing listens | 640; 678 | "Nothing listens" 30 px (36), ink, x 1000; 359.21 to 431.04 |
  | 11j's label | 640; 678 | "one tune · two starting notes" 30 px (36), ink, x 1000 (at F-turn x 1032 to 1554); from 437.98, in the place "Nothing listens" left |

  At F-turn the guide is x 1032 to 1800, y 150 to 524; rows 28.8; the names start at x 895. The
  two voices' lines are 13.2 px apart at F0 and 15.8 after the push. 44 px is the largest these
  two lines and the names can be at F0: at 48 px, 58 px after the push, "an octave up" would end
  under Tavi's arcs (x 1680) and the names' two columns could not clear both each other and the
  feel block's "enough singing for today" (which ends at x 879).
- **"transpose"** (11j, 440.31): the chip (lit), world x 1180 to 1343, centred y 440, Outfit 600
  30: at F-turn x 1248 to 1444, y 407 to 469, 36 px, in the empty rows under the path's leap and
  its ghost.
- **The care block** (hud; x 260, nothing below y 828; S10 at F0, where the guide starts at
  x 1000 and its names at x 886):

  | Line | Type | Baseline |
  | ---- | ---- | -------- |
  | "Your turn." | serif italic 110, ink | 200 |
  | "Sore, hoarse or unwell today?" / "Just listen along." (after the leaf icon, 36 px, at (260, 240)) | Outfit 700 36, ink, x 310 (to about x 832) | 268, 310 |
  | the comfort check's six conditions (FACTS 50) as five phrases, four lines: "hurts or uncomfortable ·" / "unusually hoarse or tired ·" / "usual notes suddenly gone · ill ·" / "talking or singing is hard work" | Outfit 500 30, ink-2 | 352, 386, 420, 454 |
  | "on the words · on do-re-mi · on "ooh"" | Outfit 600 30, ink-2, each part to ink as it is said | 494 |
  | "at about speaking volume" | Outfit 600 30, ink | 528 |
  | "Stop immediately if anything" / "feels uncomfortable." | Outfit 700 36, ink | 572, 614 |
  | the doctor lines, small, six lines: "If hoarseness or discomfort lasts more" / "than a couple of weeks, see a doctor" / "(a GP or an ear, nose and throat" / "specialist). If it's very painful, or" / "breathing or swallowing is hard, get" / "help straight away." | Inter 30, ink-2, within x 260 to 830 | 648 to 818, 34 apart |

  The last line ends at y 824. Merc's arcs reach x 229.3: 30.7 px. Objects are 12.8 px or more
  apart.
- **The closed block** (hud; from 381.95, at F-turn through both of the viewer's lines). Before
  the push the comfort line and its icon, the conditions, the three ways and "at about speaking
  volume" fade (381.20 to 381.50, linear), and the stop line and the small doctor lines rise 112
  and 88 px (381.50 to 381.90, power2.out):

  | Line | Type | Baseline |
  | ---- | ---- | -------- |
  | "Your turn." | serif italic 110, ink | 200 |
  | the status list: "Listen" / "Get ready" / "Sing with the line" | Outfit 600 32, ink-2, the current one ink | 270, 312, 354 |
  | "Resting? Just listen" (416.80 to 431.04) | Outfit 600 32, ink | 396 |
  | the stop line, two lines | Outfit 700 36, ink | 460, 502 |
  | the doctor lines, small, six lines | Inter 30, ink-2 | 560 to 730, 34 apart |

  The status list fades with each sweep (395.13 to 395.43; 430.74 to 431.04) and comes back with
  the block at 416.40. The block has no gap wider than 75 px in it (the place "Resting? Just
  listen" takes in the second version).
- **The feel block** (hud; S11 at F-turn; x 260 to 880):

  | Line | Type | Place |
  | ---- | ---- | ----- |
  | "How did that feel?" | serif italic 64, ink | baseline 200 (in "Your turn."'s place) |
  | "Easy", "Workable" | capsules, Outfit 600 30, 52 high | centred y 262: x 260 to 368, 384 to 552 |
  | "Effortful", then "rest before you sing again" | capsule; Outfit 500 30, ink | centred y 326, x 260 to 443; the line from x 459, baseline 336.5 |
  | "Uncomfortable", then "enough singing for today" | capsule; Outfit 500 30, ink | centred y 390, x 260 to 503; the line from x 519, baseline 400.5 (to about x 879, 16 px left of the guide's names) |
  | "either way: just listen to the next one" | Outfit 600 30, ink | baseline 452, with a chrome bracket (vertical) at x 246 from y 300 to 416, joining the two rows above |
  | the doctor lines, full size, eight lines: "If hoarseness or discomfort" / "lasts more than a couple of" / "weeks, see a doctor (a GP or an" / "ear, nose and throat" / "specialist). If it's very" / "painful, or breathing or" / "swallowing is hard, get help" / "straight away." | Inter 40, ink | baselines 500 to 815, 45 apart |

  Until "Uncomfortable?" the stop line (460, 502) and the small doctor lines (from 560) stand
  under the answers, as in the closed block; the doctor lines at full size take their place
  (401.50 to 402.30; 434.00 to 434.80). The last full-size line ends at about y 823: 17 px over
  the floor. **The reading mark** (`rest`, 408.79 to 412.79): a chrome bar 6 px wide and 40 px
  high at x 241, gliding from the first line (y 472 to 512) to the last (y 787 to 827) at an
  even 79 px a second; "see a doctor" and "get help" / "straight away." each get a 2 px chrome
  underline, drawn as the mark passes (409.60, 411.20) and again in `feel` (436.30, 437.00).

### The recap and the practise cards (S12; F0)

- **The recap chart** `{ 1.12, -70.8, -163.6 }`, sixteen rows: x 310 to 1609, y 150 to 687.6;
  row 33.6, column 179.2, beads r 22.4. On C: (399.6, 670.8), (578.8, 670.8), (758, 435.6),
  (937.2, 435.6), (1116.4, 368.4), (1295.6, 368.4), (1474.8, 435.6); from F♯ 201.6 higher; the
  swapped beads 3 and 4 at (758, 603.6) and (937.2, 603.6).
- **The question** (hud): one line over the chart, serif italic 56, ink, centred x 960, baseline
  116; its ring timer r 18 at y 100, 28 px after the line's end. "What stayed the same?"
  (447.88), "A step or a leap?" (458.37), "Is this "Twinkle"?" (470.27). The top beads of the
  line from F♯ end 17 px under it.
- **Card 1**: the six gap numbers, Outfit 600 48, tabular, gold, no plate, each centred between
  its two paired segments: x 489, 668, 848, 1027, 1206, 1385; baselines 587, 469, 352, 318, 284,
  318 (each 29.7 px or more from both segments). "the intervals" serif italic 64, ink, centred
  x 960, baseline 772 (39 px under the rows' foot).
- **Card 2**: C at (758, 670.8) and F at (937.2, 502.8), plain chrome beads lit as they sound;
  the gap measure at x 758 from the C bead's top to y 502.8, with its hairline on to the F bead;
  Tavi's "a leap?" Outfit 600 40, ink-2, an `L.GUESS` underline, x 979, baseline 515, its check
  after it; "P4 · 5" Outfit 600 48, ink, right-aligned x 740, baseline 577; "like "Should auld""
  Outfit 600 30, ink-2, right-aligned x 740, baseline 623 (17 px left of the measure).
- **Card 3**: the seven swapped beads, plain chrome with a chrome joining line while the question
  is open. On "No:" (478.42) "2 intervals changed" lands, Outfit 600 44, ink, x 340, baseline 250;
  the line and its beads turn dashed (0.3 s linear), with no "?"; the tune's own beads 3 and 4
  come up behind as ghosts at (758, 435.6) and (937.2, 435.6) with their three segments. On
  "intervals" (479.04) the numbers, in chapter 4's stacking: the tune's "+7" (x 668) and "+2"
  (x 1027) Outfit 600 48, ink, baseline 748; under each the swap's, "+2" and "+7", Outfit 600 48,
  ink-2, baseline 800, over an `L.GUESS` underline at y 810 (28 px over the floor). "the sizes
  count too" serif italic 56, ink, x 340, baseline 316 (483.26).
- **The Interval Trainer card** (hud): panel x 130 to 1010, top y 96, its foot easing down as rows
  land (300, 370, 496, 568, 616, 748; 0.3 s, power2.out, each ending as its row lands). Text from
  x 170:

  | Line | Type | Baseline | Lands |
  | ---- | ---- | -------- | ----- |
  | "Practise it." | Outfit 600 40, ink | 150 | 487.31 |
  | "Interval Trainer" (a 2 px chrome rule at y 272, x 170 to 970) | serif italic 96, ink | 250 | 488.60 |
  | (a two-bead glyph, the second higher, x 170 to 210, y 318 to 346) "two notes, the second higher · sing them back" | Outfit 600 32, from x 226; ink-2, its three parts to ink at 489.91, 491.03 and 493.05 | 338 | 489.91 |
  | "FREE" | Mono 500 30, ink-2 | 398 | 494.25 |
  | "mercurypitch.com/pitch-training" (underlined at y 472 from "pitch", x 586 to 976, 496.85) | Outfit 600 52, ink (about x 170 to 976) | 458 | 494.82 |
  | "First set your voice range:" / "Settings › Singing Voice Range" | Outfit 500 30, ink-2 | 512, 546 | 496.30 |
  | "then tap Interval Trainer" | Outfit 600 32, ink | 592 | 497.20 |
  | "Sore, hoarse or unwell today? Just listen along." / "Sing at about speaking volume, and stop immediately" / "if anything feels uncomfortable." | Inter 30, ink-2 | 650, 684, 718 | 497.80 |

  The card reads top to bottom in the order of its steps: the address, the range, the tap. It
  has no first-visit line (FACTS 96).
- **The rest card** (hud): panel x 1040 to 1690, y 96 to 350; text from x 1070: 'after
  "Effortful", "Uncomfortable"' / "or listening along" Outfit 500 30, ink-2, baselines 138 and
  172; "Rest today" serif italic 72, ink, 244 (16 px under the eyebrow, 16.6 px over the next
  line); "Interval Trainer will be here when" / "your voice feels comfortable" Outfit 500 30,
  ink-2 until said (504.86, 506.69), baselines 296 and 330.
- **The Leap card** (hud): panel x 1040 to 1690, y 364 to 606 (22 px over Merc's keep-out, which
  starts at y 628; Tavi's starts at x 1700): "For your ear · no singing" Outfit 500 30, ink-2,
  baseline 400; "Ear Lab's Leap" serif italic 64, ink, 463; a two-bead glyph (beads r 8 at
  (1078, 510) and (1096, 498)) and "two notes: name the interval" Outfit 600 30, ink, from x 1116,
  baseline 519; "mercurypitch.com/ear-lab," / "then tap Shape, then Leap" Outfit 600 30, ink,
  baselines 552 and 586. No "Free:" on this card (FACTS 93).
- **The drift** (`card`): the three cards and their lines move up 14 px together over 1.2 s
  (512.79 to 513.99, sine.inOut), in composited layers; they leave up in turn 514.00 to 514.50.

### The tease and the end card (S13, S14)

- **The column** (`L.column`, new; world): 24 rows of 22, x 300 to 660, y 250 to 778 (row lines
  ink 6 %, fills as the chart's without the black-key shading: no key is named); three chrome
  beads r 14 on its centre line, x 480, at y 778, 514 and 250. The first octave is its lower
  twelve rows (y 514 to 778), in from 515.20 to 515.90. Right of it a 2 px chrome bracket
  (vertical) at x 684 from y 778 to y 514, with "an octave · 12" Outfit 600 36, ink, x 704,
  baseline 658 (516.10). The second octave is a copy of the first (its rows and its top bead)
  that rises 264 px out of it (518.77 to 519.17, power2.out); the bracket grows to y 250 (519.17
  to 519.50) and its label switches to "2 octaves" Outfit 600 40, ink, x 704, baseline 526
  (519.57). **The middle half**: rows 6 to 18 (y 646 to 382) at ink 14 % with a 2 px chrome edge
  top and bottom; the six rows at each end at 40 % of their rest. The top bead's echo ring
  reaches r 28.
- **The words beside it** (hud): the tease line "Books often give a voice type two octaves."
  Outfit 600 44, ink, x 780, baseline 330 (to about x 1704); the hook serif italic 60, ink,
  x 780, "Why is your comfortable middle" baseline 330 (to about x 1500) and "worth more than
  your highest note?" baseline 410 (to about x 1596), 95 px right of the bracket. The hook leaves
  up fast over the last 0.3 s of the scene (524.14 to 524.44); when the re-time adds its beat
  after `o14`, the hook holds through it and still leaves over the scene's last 0.3 s.
- **The end card** (S14): the column on `x' = 1425 + 0.45 x`, `y' = 37.5 + 0.45 y`, so x 1560 to
  1722, y 150 to 388, its bracket and label gone; the lockup
  (`assets/brand/lockup-horizontal.svg`) at x 120 to 574, y 80 to 180; "mercurypitch.com/pitch-training"
  Outfit 600 72, ink, x 120, baseline 320 (about x 120 to 1236); "Interval Trainer and Leap are
  free" Outfit 500 44, ink, x 120, baseline 395. No first-visit line. **Clear zone**: x 80 to
  1100, y 460 to 880: no type, no drawing and no glow; only the room's floor line (y 840) runs
  through it, as in every frame with a host. F-end: the room and the column ride a 3 % push about
  (960, 540); the type is frame-fixed.

## Framings

| Framing | s | ox | oy | About | Used | What it holds (screen px) |
| ------- | - | -- | -- | ----- | ---- | ------------------------- |
| F0 | 1 | 0 | 0 | - | most shots | the world as drawn |
| F-lift | 1.2 | -184 | -104 | world (920, 520) | 14.40 to 39.90 | the cold open's rows x 224 to 1616, y 232 to 808; the line on C (320, 790), (512, 790), (704, 538), (896, 538), (1088, 466), (1280, 466), (1472, 538), r 24; from F♯ 216 higher; the "?" at (1532, 346); Merc's keep-out ends at x 210 and Tavi's starts at x 1700, both only below y 628 |
| F-bead | 2.4 | -48 | -816 | world (420, 565) to screen (960, 540) | 40.60 | the first bead at the frame's centre, its own layer r 1200, the field over it |
| F-start | 1.5 | -300 | -215 | world (420, 610) to screen (330, 700) | 44.30 to 44.60 | the promise's seven beads, (330, 700) to (1770, 385), r 30; world x 200 to 1480, y 143 to 863 in frame |
| F-two | 1.06 | -42.8 | -28.6 | world (713, 477) | 135.56 to 137.62 | the two bands 6 % closer |
| F-swap | 1.06 | -51.6 | -49.2 | world (860, 820) | 255.11 to 255.15 | the chart 6 % closer, its strips' foot where it was; rows x 245 to 1475, y 136 to 645 |
| F-turn | 1.2 | -168 | -90 | world (840, 450) | 383.70 to 442.66 | the guide x 1032 to 1800, y 150 to 524; its lines at baselines 577, 630 and 678 |
| F-end | 1.03 | -28.8 | -16.2 | world (960, 540) | 530.64 | the room and the column 3 % closer |

## Camera moves

Each changes framing on one curve (`s`, `ox`, `oy` together); every move is a push or a pull, so
the layers part. Outside these the camera is still. Object moves are in STORYBOARD's camera plan,
in brackets.

| Time | Move | From | To | Ease | Returns |
| ---- | ---- | ---- | -- | ---- | ------- |
| 12.20-14.40 | push | F0 | F-lift | power2.inOut | does not: it goes on into the bead |
| 39.90-40.60 | through the first bead | F-lift | F-bead | log scale (the bead's progress) | does not: the bead becomes the title bead |
| 40.70 | cut | - | the title's own zoom | - | |
| 44.30 | cut | - | F-start | - | the bead in flight (§ The cuts) |
| 44.60-52.40 | pull | F-start | F0 | sine.inOut | does not: F0 is where the film lives |
| 127.56-135.56 | push | F0 | F-two | steady (`L.steady(8)`) | push-and-return 1 |
| 137.62-138.82 | pull | F-two | F0 | power2.inOut | (1's return) |
| 246.51-255.11 | push | F0 | F-swap | steady (`L.steady(8.6)`) | push-and-return 2 |
| 255.15-255.95 | pull | F-swap | F0 | power2.inOut | (2's return) |
| 382.50-383.70 | push | F0 | F-turn | power2.inOut | by the matched cut at `recap` (442.66) |
| 524.44-530.64 | push | F0 | F-end | sine.inOut | the film ends |

## Carried from Lesson 5 (fixed)

- **The room**: Lesson 5's (`assets/lib/lesson.js`, `frames.js`, `hosts.js`), seeded as there.
- **Frame 0**: Lesson 5's `s14-next` figure (`L.TEASE`): the rows (k 0 to 15, x 340 to 1500,
  y 280 to 760), the seven beads at `x = 420 + 160 i`, the copy at y - 180 and its "?" at
  (1430, 375), all on the same pixels (the critic measured Lesson 5's render at 542.0 s: beads
  within 0.5 px, rows x 340 to 1499). **Five things differ from that film's last tease frame**,
  each on purpose (LEAD-ANSWERS 25, 26 and 42):
  1. **The beads are chrome**, filled, where Lesson 5 left them lit blue: no note is sounding at
     frame 0, and a bead is lit only while its note sounds. This film's first sound lights them.
  2. **The seven arrows are not up.** They rise on `b1`'s "move" (5.53), as they rose on Lesson
     5's b60.
  3. **The hosts stand at Corners.** Lesson 5 left Merc at (1290, 840), under the tune's right
     end.
  4. **The hook is not in type.** Lesson 5's last frame carried it top centre; here the top band
     is clear until Tavi asks it (30.79), on the same pixels.
  5. **The kicker** reads "FIND YOUR PITCH · LESSON 06", where Lesson 5's read "NEXT TIME".
- **The hook's type**: `L.TEASE.HOOK`, the two lines Lesson 5 ended on, at its baselines 130 and
  200.
- **Chapter cards**: `L.chapterCard(hud, { num, title, baseline: 480, tIn, tOut })` with the
  title at 140 px and the numeral at 250 px for all five; "Sing it" with no numeral at 170 px.
- **Title (S2)**: Lesson 4's and 5's `s02-title`: the staff (bottom line y 696, 28 px apart), the
  bead's rest (1060, 640) on the middle line, the 4 % zoom, the five chimes' notes at x 560, 760,
  960, 1160, 1360. The title in two sizes, both chrome serif italic, centred: "Intervals" 170 px,
  baseline 330, and "the distance between notes" 84 px, baseline 440 (about 870 px wide); kicker
  "LESSON 06" above (Mono 500 30, baseline 150); "Find Your Pitch" Outfit 48, baseline 510, 74 px
  over the staff's top line.
- **The entrances, the hops, the exit, the end card's moves**: Lesson 5's, at this film's cues (§
  Shared formulas).
- **End card (S14)**: Lesson 5's `s15-end` wipe and timing pattern, this film's words.

## The cuts

- **S1 to S2 (40.70).** The same full-frame field on both sides (`L.field`: chrome over the ground
  at 75 % at the centre falling to 35 % at the corners, breathing 2 % from film time). No hosts
  (out by 39.95), no type (the hook's lines leave up fast 39.95 to 40.25; the answer under the
  bead's light by 40.20). S2 shrinks the field back into the title bead.
- **S2 to S3 (44.30).** The bead in flight on one curve both scenes compute from film time
  (`L.TITLE.flight`, re-aimed): lifting off its rest at 43.42 (`title` + 2.72), a cubic from the
  rest (z-mapped) through (1060, 300) and (560, 480) to (330, 700), sine.out, landing at 44.42 and
  growing from the title bead's r 22 to the first bead's r 30 (r 20 at F-start's 1.5) over its
  last 0.3 s **(provisional: the lab confirms the flight clears the fading staff)**. At 44.30 the
  chart is at P0 under F-start, rows only, fading up since 43.42 with the staff's fade; no hosts.
- **S3 to S4 (53.77).** F0 (the pull landed at 52.40). The chart at P0 with the line on C; the
  promise's three labels and the second start gone (53.50). Tavi at (1800, 840), 300, landed
  (53.19), turned to the frame's left; Merc not yet in. m-orange spans the cut.
- **S4 to S5 (70.98, group A to B).** F0. The chart's rows at P0; the staircase on D, three stairs
  lit, the house lit, its names and letters; the heading and the four chips. Hosts at Corners. S5
  dims the stairs to 25 % and hides every label from 71.13 (to 71.33).
- **S5 to S6 (110.13).** F0. The chart at P1 with the line on C, its six contour marks, "contour:
  which way", "higher" and its arrow, "one row = one semitone" and its bracket, "how far?" and the
  leap's measure. Hosts at Corners. S6 dims the drawing and hides the labels from 110.28 (to 110.48).
- **S6 to S7 (164.50).** F0. The two bands with their fourteen beads, syllables and thirteen
  numbers; chips "step" and "leap", "same"; the specimen with the leap's pair, its measure and
  the ladder C (D E F) G; the tally. Hosts at Small. S7 dims the drawing and hides the labels from
  164.65 (to 164.85).
- **S7 to S8 (224.21, group B to C).** F0. The chart at P7, seventeen rows, the line on C; the
  three strips at 48 px (letters, do-re-mi, numbers); the ghost gone (it left as the line came
  home, 219.00); the names switch, "Do-re-mi" lit; "transpose" and its definition; "the names
  move with home (Lesson 4)". Hosts at Small.
- **S8 to S9 (292.83).** F0. The mix-up card, complete: five rows, two miniatures, the keys. Hosts
  at Small. S9 dims the miniatures and the keys and hides the words from 292.98 (to 293.18); on `o11`
  miniature 1 grows back into the chart at P5a, its moved line fading, while the rest leaves.
- **S9 to S10 (353.64, group C to D).** F0. The chart at P5c, thirteen rows, the octave's pair with
  its measure and two labels; the board with three rows. Hosts at Corners (grown at 348.40).
- **S10 to S11 (384.23).** F-turn on both sides (the push landed at 383.70): the guide with its
  amber path from D, the names, the two voices' lines, "Nothing listens"; on the left the closed
  block: "Your turn.", the status list, the stop line and the small doctor lines. Hosts at
  Corners. Nothing changes at the cut but the scene.
- **S11 to S12 (442.66, group D to E), a matched cut.** S11 ends at F-turn; S12 starts at F0. The
  guide's empty rows on the same screen pixels: x 1032 to 1800, y 150 to 524, thirteen rows of
  28.8; every other mark of the turn gone by 442.30, and the doctor lines' fade (442.30 to 442.65)
  ending on the cut. Only the room changes, crossfading from F-turn's layers to rest over 0.3 s
  (`L.roomCut`). From 442.80 the rows grow from 28.8 to 33.6 px about their top edge while their
  ends move to x 310 and 1609, becoming the recap chart's upper thirteen rows (y 150 to 587;
  1.2 s, power2.inOut), and the three rows under them fade in (to y 688) before the line on C
  draws (445.01 to 445.60).
- **S12 to S13 (515.13).** The Leap card's two glyph beads in flight on one curve both scenes
  compute from film time: from (1078, 496) and (1096, 484), where the drift left them, at 514.20,
  growing from r 8 to r 14, to the column's (480, 778) and (480, 514) at 515.80 (power2.inOut),
  each a cubic bowed 40 px down. The cards and their panels are gone by 514.50, when the beads
  are still at about x 1044, inside the Leap card's own place; they cross the Interval Trainer
  card's place after it has gone and pass no type. They start 86 px left of Merc's keep-out
  (x 1190) and above it, and move away from it. Merc at (1290, 840) since 486.88, Tavi at
  (1800, 840).
- **S13 to S14 (524.44).** The column in flight on its shrink (524.13 to 525.33, power2.inOut)
  from its place to the end card's box, computed from film time on both sides; its bracket and
  label fading (524.13 to 524.53); the hook leaving up fast (524.14 to 524.44), gone at the cut.
  In flight the column is 105 px or more from the lockup and 122 px from the address as they
  land. Merc (1290, 840) and Tavi (1800, 840) at 300, both beginning their moves at 524.49.

## Provisional values (each confirmed in a lab still, then unmarked)

- Every clearance above that rests on a type width (the estimates in this file's header). The
  script's tightest, the first to measure: the letters under the line on A (12.4 px, S7); the
  kind line under the pills (12.0 px, S8); the guide's "mi" and "fa" and "an octave up" beside
  Tavi's line (12.0 px at F0, S10); the Leap card's lines (12.0 to 13.0 px, S12); the hook's
  second line over the moved line's top beads at F-lift (26 px, S1); "every gap the same" beside
  the leap (24 px, S1).
- The four chips' layout (S4); the bead's flight S2 to S3; the first bead's approach (1k), against
  Lesson 5's `kit-hook` lab.
- The lift's shadow (35 %, 8 units of blur, 14 units of offset) and the rows' dim (55 %): the lab
  shows the line reading as off the chart, at F-lift and at P7.
- The gold of a lit segment against chrome (a segment 5 units wide with its glow): told from the
  chrome line by a viewer with each colour-vision deficiency (the colour gate), and from the lit
  blue beads.
- The strips at 48 px and the syllables at 30 px on a phone (LEAD-ANSWERS 47): judged on the
  component rounds' stills.
- The number's route in chapter 2 at 0.6 s: if it reads as a blur, it takes 0.8 s and the
  specimen's next pair starts 0.2 s later; the landing sweep is not affected (a move is not a
  landing).
