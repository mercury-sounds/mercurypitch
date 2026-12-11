# Handoffs v2.1: exact frames where one scene meets the next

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

**Type boxes are measured** (since the touch-up after storyboard critic 02): `tools/board_lib.py`
reads the film's own font files in `assets/fonts/` with PIL and gives each string its advance and
its own ink above and below the baseline. Outfit 600 with tabular figures unless a line says 500
or 700; Inter 400 (600 for the "≠") at its optical size; JetBrains Mono 500 with its .18 em
tracking; Instrument Serif italic; a sharp in Noto Music as the kit's `L.spellInto` sets it (LEAD-ANSWERS 86):
1.06 of the size (15 % over Lesson 5's 0.92, so its counters are 3 px or more at 48 px), raised
0.3 em, 0.06 em further after an italic capital, and stroked in its own fill as the parent's stem
asks: 0.8 px at 48 px in Outfit 600 (in proportion to the size and the weight over 400), nothing in
the serif. A text's extent below ("to x 1610") is its measured ink. A box runs
from the string's ink top to its ink bottom, so "same" is lower than "Same" and "do" has no
descender. Rendered pixels may still differ by a pixel: the kit's `WIDTHS.md` confirms them, and
a difference is changed in `board_lib.py` and here, and both scripts run again. **A stroke is
measured to its outer edge** (LEAD-ANSWERS 79): an outline stroked outside its box (a pill or
capsule 2 px, a chip 1.5, a panel 2, a stair's rim 2) is cleared from outside to its stroke's outer
edge, while type inside it still measures to the box (the ink's inner edge); a stroked ring (a
dashed ring or bead 3 px, a ring timer 3 px) to its radius plus half its stroke; a line to half its
width.

Builder groups (STORYBOARD): [A] S1 to S4, [B] S5 to S7, [C] S8 and S9, [D] S10 and S11, [E] S12
to S14.

## Shared formulas

- Film time `T = L.scene(SID).start + t`. Anything that travels across a cut (a bead in flight, the
  dust, a shrink) is drawn from `T` on both sides with GSAP's own easing, so it matches at the cut.
- **Framing.** `x' = s x + ox`, `y' = s y + oy` from world (F0) pixels to the screen; a push about
  the world point `(cx, cy)` to scale `s` keeping that point still has `ox = cx (1 - s)`,
  `oy = cy (1 - s)`. A change of framing moves `s`, `ox` and `oy` together on one curve. The room's
  far, mid and near layers follow `L.frameRig` with k = 0.25, 1 and 1.6; the bokeh (`room.under`)
  moves as the near layer and brightens while it slides. A slow push (3 s or longer, 12 % of scale
  or less: push-and-return 1 at 12 %, which passes `{ slow: true }` since the kit's `L.SLOW_SCALE` is
  10 %, push-and-return 2 at 8 % and the 3 % end push) slides the layers too slowly to brighten them,
  so it takes real parallax instead: over that move the far layer stands still (k 0) and the near
  layers move 2.5 times the chart, with no change of light (LEAD-ANSWERS 88, replacing 73's
  brightening); the pull that returns from it brings each layer back from where the push left it
  (the far layer stays still, the near ones return 2.5 times the chart). No move in this film is a
  pan. **The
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
  (52.39; in the air 52.54 to 52.97, settled 53.19); Merc from the left with her (LEAD-ANSWERS 141
  item 6: 52.40, his pass's own leap shown early, settled 53.19; then a stand-in of his own pass to
  59.70, § The recall). His pass's own leap (58.65) no longer shows. One exit pair: both slide 360 px outward
  over `hook` + 0.00 to + 0.45 (39.50 to 39.95, power2.in). Merc's two hops, in `break`: (110, 840)
  to (700, 840) from `break` + 0.60 (485.70), and on to (1290, 840) from 0.65 s later (486.35;
  landed 486.88), each carried 590 px at a constant speed through its 0.41 s in the air, its
  apex about 120 px (the pass's own rise of about 37 px and S12's lift of 83 px on a parabola over
  the air, the reflection held on the floor: LEAD-ANSWERS 131), and
  slowing to rest over the landing's first 0.1 s (LEAD-ANSWERS 74; Tavi's 190 px in S14 and the two
  leaps' carries the same: no dead stop at touchdown); nothing is drawn
  below y 300 between x 0 and 1400 while he is in the air. A size change in place eases over 0.7 s
  (power2.inOut) about the feet point: to Small on `o6` (112.48 to 113.18), back to Corners as the
  octave draws (348.40 to 349.10), to End from `end` + 0.05 (Tavi hops 190 px left).
- **Text and marks** fade in over 0.2 s from their word and out over 0.2 s unless a row says
  otherwise; **every fade shorter than 0.3 s is linear** (an eased short fade reads as a pop). "Up
  fast" is 0.3 s: the label rises 16 px on power3.in while its alpha falls linearly, in its own
composited layer; a label's switch (0.25 s) likewise eases its slides and keeps its alphas linear
(LEAD-ANSWERS 72). No two separate labels land within 0.4 s (STORYBOARD §
  Type, Staging; `tools/board-sweep.py`). Counted pulses as STORYBOARD § Type: a label of 48 px or
  more 1.2 about its own left baseline (8h's two swap numbers 1.08), a bead 1.2 about its centre,
  a pill, a chip or a contour mark 1.08 about its own centre (S4's four chips 1.06, LEAD-ANSWERS
  99); a bead and its label never pulse
  together. Ring timers, pills, chips, tags, brackets, arrows, checks and guesses are Lesson 5's
  `assets/lib/marks.js`.
- **Ring timers**: r 24 (for phones: LEAD-ANSWERS 131 and 136; it was 18; the stroke 3 px, the dot r 3.5), standing 16 px after the measured end of their line (or of their pill's
  outline), centred on the line's middle (half a capital over its baseline). Each draws round over
  its pause and fades out over the 0.2 s after it, linear, the cold open's too (22.72 to 22.92,
  from the lift's start: LEAD-ANSWERS 106).
- **Capsules.** A pill, a chip or a feel capsule holds its type 12 px or more inside its outline:
  pills are 56 high for 32 px type and 54 for 30 px, with a 24 px pad; chips are 54 high for 30 px
  type (66 for the recall's 44 px), with a 14 px pad. A capsule is its text's measured advance
  plus its two pads wide. Its baseline centres the family's ascender and descender on the
  capsule's middle line (`cap_base`), the same for every word, so capsules in a row share a
  baseline whatever their letters. **A pill's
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
  on the column's top bead (13b). `tools/board-geom.py` checks each at its full reach, to its ink:
  half its stroke beyond its centre line, and the stroke is 2.4 px on screen under F-lift's 1.2.
  The moved line's seventh ring in 1g grows to 1.9 times, not twice, so its ink stays 13 px from
  the copy's "?" (LEAD-ANSWERS 98).
- **The joining line**: chrome, 4 units, round, through the bead centres, under the beads; ghost
  2 units at 35 %; dashed `L.GUESS`. Segment g (1 to 6) joins beads g and g + 1; its gap is
  0, +7, 0, +2, 0, -2 semitones on every line but the swapped one (0, +2, 0, +7, 0, -2). On
  screen a gap number is written with its sign: a plus for a rise, a true minus sign (U+2212) for
  a fall, a bare 0 for a repeat.
- **Gold** `#ffd84d`, the gaps that stay: a gap number's fill, or a segment's stroke at 5 units
  with a 10-unit glow at 30 %. Lit over 0.2 s linear. Used in S1 (the six paired segments), S7
  (the six numbers, once at each landing and once on "every interval") and recap card 1 (numbers
  and segments). Nowhere else: never on the guide, whose amber it would sit beside.
- **The lift** (`L.TUNE.lift`, one function for S1, S7, S8, S11 and S12, so every slide is the
  same move), made with light, not shadow (LEAD-ANSWERS 69). Three parts, all rigid (the line and
  its seven beads move as one group; nothing scales, nothing bends):
  1. *off* (0.25 s): the group rises 10 units off its rows (power2.out), so the ghost that fades in
     where it stood shows under it; the line and its beads brighten 15 % and the rows dim to 40 %;
     the brightening, the dim and the ghost are linear, being under 0.3 s;
  2. *travel* (a row's length says how long; power2.inOut): the group rises or falls n rows, 30 n
     units, held 10 units off its rows;
  3. *settle* (0.35 s, power2.out): it sets down the 10 units onto its new rows, the light goes and
     the rows return to 100 %.

  In S7 (its four slides, `count: 0.7`) the rows dim to 40 % only during the off, come back to
  70 % over the next 0.25 s (0.15 s for a quick one), linear, and stand at 70 % for the hover and
  the travel, so "up four rows" can be counted; the settle takes them from 70 % to 100 %
  (LEAD-ANSWERS 93).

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
  the chart, and": it bobs rigidly, a 5-unit sine on a 1.2 s cycle eased in over 0.3 s and out over the
  travel's first 0.3 s (the travel takes it over still moving), on a
  narrow ellipse (a quarter turn out of step it sways 1.5 units each way across), so it is still
  moving at the top and bottom of each bob and never holds. The quick slides (S7's visits, S8,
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
  baseline half a capital under the row's centre (16.9 px at 48 px). In the specimen one column; on
  chapter 5's ruler two columns with a count beside each letter.

### The cold open (S1; chart at `{ 1, 0, 0 }`, sixteen rows, y 280 to 760)

- **Frame 0** is Lesson 5's S14 figure on its own pixels (§ Carried from Lesson 5): the rows; seven
  filled chrome beads on C at (420, 745), (580, 745), (740, 535), (900, 535), (1060, 475),
  (1220, 475), (1380, 535); the dashed copy six rows up at (420, 565), (580, 565), (740, 355),
  (900, 355), (1060, 295), (1220, 295), (1380, 355); its "?" Outfit 600 64, ink-2, x 1430,
  baseline 375. No joining line, no arrows, no type but the kicker "FIND YOUR PITCH · LESSON 06".
  Hosts at Corners. On screen at frame 0 the chart stands at F-tease (§ Framings; LEAD-ANSWERS 141): the
  beads, rings and "?" on Lesson 5's last tease frame's pixels (its film at 563.45, measured on both
  films: beads within 0.2 px, rings 0.6, the "?" 0.3; `lab/s01-cold-open/F0-L5.md`), and the camera
  settles to F0 over the tune, 0.60 to 3.60 (`line-c` to its seventh onset, sine.inOut, the room at
  the turn's layer rates), so every place from 3.60 is as written here.
- **The line is drawn by the tune** (1a): each bead lights on its onset (0.60 + 0.5 i) with one
  echo ring (to r 40), and segment g draws from bead g to bead g + 1 over the 0.5 s its note
  lasts. At 4.60 the line is whole.
- **The arrows** (1b): Lesson 5's seven, 1.5 px chrome at 40 %, head 8, from each bead's top
  (y - 24) to its copy's bottom (y - 154), rising 0.08 s apart from "move" (5.53), 0.4 s each.
  They stay through the lift, under the line, as the rails it slides along; from 24.12 each runs
  from a ghost bead to the moved bead above it.
- **The ghost** (from the lift): the line on C in faint chrome, its beads hollow rings (r 19, 2
  wide); its line stops at the rings' outer edges (r 20), so nothing runs inside a ring
  (LEAD-ANSWERS 110 and 118). S1 cuts it locally with a clip path, the plane less the seven discs
  (the first disc following its bead's pulse on "any"); a mask cut the same discs, but made the
  beads' and rings' edges depend on the frames rendered before (the kit pass, LEAD-ANSWERS 120).
  Whether `L.TUNE` draws every ghost so is for Lesson 7 (`KIT-HYGIENE.md`).
- **"+6 semitones"**: Outfit 600 36, ink, x 1424, baseline 455 (x 1424 to 1638): 24 px right
  of arrow 7 and of bead 7's path (x 1360 to 1400), 54 px under the "?". At F-lift: x 1525 to
  1781, baseline 442, 43 px. It stands from "six" (6.83) through the tune from F♯ and leaves up
  fast after its last note, 28.25 to 28.55 (`line-fs`'s end + 0.03, 0.3 s), before "Not" (28.59):
  no "≠" ever stands beside it (LEAD-ANSWERS 105).
- **The statement slot** (world, in the chart group): x 352; line A baseline 345, line B baseline
  395; Outfit 600 36. Line A holds "a different tune?" (ink-2, with an `L.GUESS` underline at
  y 356 from x 352 to its end, 621; 10.88 to 22.92), then "no note the same" (ink, from 29.43; to
  x 629). Line B holds "every gap the same" (ink, from 37.59; to x 668). At F-lift the slot is
  x 238, baselines 310 and 370, 43 px: line B ends at x 618, 31 px from the moved line's leap.
- **The kicker** (hud; LEAD-ANSWERS 118): "WHAT WILL STILL MATCH?", b2's own words shortened, the
  predict's question on mute, in the series' kicker style (JetBrains Mono 500 30, tracking .18em,
  ink-2) at (120, 110); its ink x 121 to 626, y 88 to 110. It lands on "What" (14.75) and stands
  through the predict; it leaves with the ring timer, 22.72 to 22.92 (0.2 s, linear, from the
  lift's start). Nothing of the board comes near it (the nearest, "a different tune?", is at y 270
  to 320 at F-lift).
- **Pills** (hud, at F-lift): Outfit 600 32 in chrome capsules 56 high. "Some of the notes" x 680
  to 986, centred y 646; "The gaps between the notes" x 680 to 1131, centred y 716; the ring timer
  at (1026, 646), r 24, 16 px after pill 1: it draws round over the predict and fades 22.72 to
  22.92 (0.2 s, linear, from the lift's start, as every timer: LEAD-ANSWERS 106), and nothing
  stands beside pill 1 after that. Pill 2's check (on "gaps:", 36.98), its ink 12 px
  from the pill's outline (LEAD-ANSWERS 93), at x 639 to 666, y 705 to 727. At F-lift the line on
  C (later its ghost) runs from (512, 790) to (704, 538): x 568 at y 716, 71 px left of the check;
  beads 3 and 4 end at y 562, 56 px above pill 1.
- **The "≠"** (1h): Inter 600 30 (Outfit has no such glyph; world, 36 px at F-lift), ink, one on
  each arrow's middle, each on a plate; they land left to right 0.06 s apart from "Not" (28.59).
- **The hook** (hud): Lesson 5's own type and places (`L.TEASE.HOOK`): serif italic 60, ink,
  centred x 960, 'Why can you start "Twinkle, Twinkle" on any note' baseline 130 (x 424 to 1497)
  and "and it is still the same tune?" baseline 200 (x 661 to 1260; no descenders).
  At F-lift the rows' top is y 232 and the moved line's highest beads end at y 226: 26 px under
  line 2's baseline.
- **The answer** (1j, 1k): on "gaps:" (36.98) pill 2's check draws (0.3 s) and pill 1's stroke
  dims, and the check is seen alone first; when it has landed (37.28: LEAD-ANSWERS 109) segment g
  of the ghost and segment g of the moved line light gold together, g = 1 to 6, 0.1 s apart (0.2 s
  each, linear, the last gold at 37.98), and stay lit; "every gap the same" on "every" (37.59).
  From 37.98 nothing changes until 39.60 (1.62 s). Then the two statements (world) and the pills
  fade out, 39.60 to 39.90 (`hook` + 0.10, 0.3 s, linear), before the camera moves, so nothing of
  them rides the pass through the hook (LEAD-ANSWERS 84); the seven "≠", the gold pairs, the ghost
  and the arrows hold, and go under the bead's light as it grows, from 39.90. The "≠", the only
  type among them, go first (39.90 to 40.05, linear: gone before the sphere's edge is 12 px from
  the first of them, r 115 at 40.10; LEAD-ANSWERS 141's shorter pass). The drawing's alpha is 1
  less the approach's `lift`, the share of the frame's brightening the sphere has done (91 % at
  40.10, 69 % at 40.20, 43 % at 40.30, 29 % at 40.35, gone at 40.45, the sphere covering them as
  they go), so the frame never gives up more light than the sphere has added
  (LEAD-ANSWERS 104; a fade of 0.3 s on the clock let the frame's mean luma sag). The hook's two
  lines leave up fast 39.65 to 39.95 (`hook` + 0.15): its last line has stood 5.0 s by then, 3.7 s
  after its last word ("tune?", 35.91).
- **The first bead** (1k): the moved line's bead 1, world (420, 565), chrome; at F-lift screen
  (320, 574), r 24. On "any" (33.51) the ghost's first bead and then (33.79) this one scale 1.2
  with an echo ring (to r 48). The approach, 39.90 to 40.45 (`hook` + 0.40 to + 0.95; LEAD-ANSWERS
  104, and 141: 0.55 s, not 0.7, so the field covers the frame from 40.45 and holds 0.25 s to the cut): the bead itself, in its own screen layer over everything, grows from r 24 to r 1200 in log
  scale as one opaque body, at alpha 1 all the way (chrome at every size: from r 40 to 120 the
  chart's bead hands over to a chrome sphere, smoothly shaded from the upper left to its edge, with
  one small crisp specular, no rim, no stroke and no horizon step, never a soft plastic bloom;
  LEAD-ANSWERS 77 and 93), crisp to r 300 and then defocusing (60 px of blur by r 900), its place
  eased to the frame's centre; its first 0.12 s ease in from rest (the first frame travels 4.4 px,
  and the staves' and the bokeh's lift eases in with it); the camera reaches F-bead with it. As it
  covers the frame its shading darkens toward the field's values (by k = 1.1 c / (c + 0.1), c the
  share of the frame it covers) and its one small crisp specular stays whole, never defocused, to
  r 900 (40.40) and goes by r 1200 (40.45); the light it keeps is taken out of the falloff, whose
  outer stops darken toward the ground, so the frame's mean luma stays on its curve (LEAD-ANSWERS
  118): at r 1200 it is the field (`L.field`'s
  values, grain and 2 % breathing), and holds so to the cut. The pass's time follows the frame's
  brightening, so the frame's mean luma rises on every frame of it, 25.1 at 39.95 to 41.0 at 40.45
  (Rec. 709; critic A-02 read 27.1 to 42.9), +0.14 to +0.90 a frame at 60 fps from 39.967 to 40.450
  (LEAD-ANSWERS 141's 0.55 s pass), then the field holds 40.85 to 41.21 to the cut (its breathing:
  no fall over 0.11): no flash and no grey dip (LEAD-ANSWERS 92 and 104). Lesson 5's approach, on
  this film's bead.

### The promise (S3; chart at P0 `{ 1, 0, -135 }`, sixteen rows, y 145 to 625)

- The line on C: beads (420, 610), (580, 610), (740, 400), (900, 400), (1060, 340), (1220, 340),
  (1380, 400). At F-start (1.5x) they are (330, 700), (570, 700), (810, 385), (1050, 385),
  (1290, 295), (1530, 295), (1770, 385), r 30: all seven in frame, the last 120 px from the right
  edge. The title's bead lands on bead 1 at 44.42 with one echo ring and turns from the title's
  chrome to the bead's; beads 2 to 7 and the joining line draw left to right out of it, 44.30 to
  45.30 (power2.out), from the cut, as it lands (LEAD-ANSWERS 141: at 44.30 the bead stands 16.9 px
  from bead 1 with r 23.8 on screen, over the line's root; it drew from 44.42), each bead fading in
  over 0.2 s linear as the line reaches it.
- **The kicker** (hud; LEAD-ANSWERS 108): "BY THE END", the voice's own first words, in the
  series' kicker style (JetBrains Mono 500 30, tracking .18em, ink-2, as "FOUR WORDS YOU'LL
  MEET"), x 120, baseline 110 (its ink x 120 to 354, y 88 to 110). It lands on b4's first word
  (44.32) and leaves up fast with the labels (53.20 to 53.50).
- Labels (world; Outfit 600 40, ink; each in its own composited layer through the pull), on one
  left edge, x 760 (LEAD-ANSWERS 108): "step or leap" baseline 540; "intervals by tunes you know"
  baseline 250; "one phrase · two starting notes" baseline 600 (cap top 571, 23 px under "step or
  leap"'s descender). On screen at their landings: x 836 to 1149, y 550 to 604, 59 px (45.71);
  x 809 to 1450, y 157 to 206, 52 px (47.94); x 767 to 1343, y 578 to 617, 42 px (50.86). All
  three hold through "two different notes." and leave up fast 53.20 to 53.50.
- **The second start** (3c; LEAD-ANSWERS 108): on "two" (51.96) it lands as a full chrome bead at
  bead 1's size, at (420, 520), three rows over bead 1, with a 1.5 px chrome arrow from (420, 581.25)
  to (420, 548.75) at rest: its ink stops 8 px short of each bead's edge on every frame, its ends
  following both beads' pulse on "two" (at the pulse's peak (420, 577.25) to (420, 552.75)), and it
  grows from its head's length (LEAD-ANSWERS 118); both beads scale 1.2 once; it settles to its ghost ring 52.56 to 52.96 (0.4 s,
  linear: the chrome out, the ghost in) and leaves with the labels.
- **The rows' left edge** (LEAD-ANSWERS 107): while the framing is tighter than 1.3x the panel's
  left edge is feathered over 80 chart units (x 340 to 420; 120 px on screen at F-start, x 210 to
  330), in S2 and in S3 alike: full at 1.5x, easing out to the chart's own edge at 1.3x (47.99).

### The recall (S4; chart at P0; F0)

- **Merc on screen through b4a** (LEAD-ANSWERS 141 item 6). He leaps in from the left with Tavi
  (52.40, his pass's own leap: m-blue-s04's first 0.8 s, shown early) and is landed at Corners by
  53.19. His pass itself starts at 58.67 and may not change, so from 53.50 a stand-in of his own pass
  carries him through b4a and q0: pass frame j at film (j + 201) / 30, b9's idle, talk and idle
  (chunk s05 to pass frame 1543, chunk s06 from 1544, the frames both chunks hold), its talk
  53.72 to 57.73 under b4a (53.77 to 57.53). From 59.70 his pass itself shows, at frame 31 (idle,
  after its leap, which no longer shows). Each switch is at the closest pair of idle poses (alpha
  mean 1.23 and 1.78 of 255, against 0.05 to 0.8 between two frames of one pass) and the incoming
  host fades in over the outgoing one in 0.1 s; the tags are hand-timed (`data-merc-manual`) on
  `tools/merc-tags.py`'s arithmetic.

- **The staircase on D** (`L.stairs`, new, small: Lesson 4's drawing redrawn on this chart's
  rows). Stair n (1 to 8) rises h = 0, 2, 4, 5, 7, 9, 11, 12 rows above D4 (row 2): its tread is
  the top of row 2 + h, y = 535 - 30 h (535, 475, 415, 385, 325, 265, 205, 175); its column is 112
  wide, centred x = 500 + 120 (n - 1) (500 to 1340); the block runs down to the foot, y 611.
  Fills `#1b232d` with a 2 px chrome rim at 40 % and a 3 px chrome tread line at 70 %; lit, a 40 %
  chrome mix. The stairs rise 0.08 s apart from 54.20, each over 0.4 s, the last up by 55.16. The
  line on C fades as they rise, 54.20 to 54.60 (0.4 s, linear), so the staircase grows from the
  line's place as the line goes (LEAD-ANSWERS 141: it faded 53.79 to 54.09, and the chart stood
  empty to 54.20).
  Names (do re mi fa so la ti do) Outfit 600 48, ink, centred, baseline 598 (12.5 px or more
  inside their stairs). Letters above a tread, Outfit 600 48, ink, baseline tread - 16: "E"
  centred over stair 2 (459), "?" then "F♯" centred over stair 3 (399), 14.0, 13.5 and 13.9 px from
  the rims' outer edge (tread - 14 until the rims were measured to their outer edge: LEAD-ANSWERS
  79), and "D" beside stair 1's
  house, right-aligned x 448, baseline 521 (24 px left of the house; 16.8 px at the peak of its
  pulse on "Doh", 61.14). The house (Lesson 4's home mark, 56 x 52, a 3 px chrome outline at
  55 %; lit, ink fill) stands over stair 1, do, centred x 500, y 469 to 521, its base 14 px over
  the tread; it lands with "D" on "D" (55.52) and lights on "home." (65.05).
- **The question** (hud): "In D major, which note is mi?" Outfit 600 44, ink, centred x 920,
  baseline 690 (x 642 to 1198), on "which" (56.32); its ring timer at (1238, 675). It
  switches to "mi = F♯" (serif italic 64, centred, baseline 690) at 60.45; "the names move with
  home" (serif italic 48, centred, baseline 752; no descenders) lands under it at 64.12. Both
  leave up fast 65.70 to 66.00.
- **The four words** (hud): "FOUR WORDS YOU'LL MEET" JetBrains Mono 500 30, tracking .18em,
  ink-2, centred x 920, baseline 676; the chips Outfit 600 44 in outlines 66 high, a row centred
  on x 920 at y 726 (y 693 to 759), 24 px apart, each its measured word plus 14 px a side:
  "interval" x 566 to 747, "step" 771 to 885, "leap" 909 to 1023, "transpose" 1047 to 1274
  (`L.chipRow`). Each scales 1.06 once as it lands (at 1.08 the heading came 11.7 px from it on
  the render; LEAD-ANSWERS 99). They leave with the scene: hidden under the chapter card from 71.13 and gone when
  the stairs sink (73.33).

### Chapter 1 (S5; chart from P0 to P1 `{ 1.2, -144, -186 }`, sixteen rows)

- **P1**: rows x 264 to 1656, y 150 to 726; row 36, column 192, beads r 24: (360, 708),
  (552, 708), (744, 456), (936, 456), (1128, 384), (1320, 384), (1512, 456). The move from P0 runs
  75.40 to 76.60 (power2.inOut).
- **"higher"** (world): a 2 px chrome arrow up the rows' left margin, x 300, from y 700 to y 172,
  head 10, with "higher" Outfit 600 30, ink-2, x 319, baseline 186 (to x 407; 13.2 px from the
  arrowhead's right arm, which reaches x 305.8: LEAD-ANSWERS 90).
  **"one row = one semitone"**: a chrome bracket (vertical) at x 344 spanning row 10 (y 330 to
  366) and the label Outfit 600 34, ink, x 360, baseline 360 (to x 719; 72 px over bead 3).
- **The contour marks** (the gaps strip): a word with its glyph before it (a level dash, an arrow
  up, an arrow down; chrome), Outfit 600 36, ink, the glyph 0.62 em wide and 0.22 em before the
  word, from 0.06 em under the baseline to 0.56 em over it, glyph and word centred together on
  the gap, baseline 772: at x 456 "same", 648 "up", 840 "same", 1032 "up", 1224 "same", 1416
  "down". The highest ink ("down"'s d) at y 746, 20 px under the rows' foot; the lowest
  descender 61 px over the floor. A mark's pulse (5g, 8c) scales the glyph and the word together,
  1.08 about their middle.
- **"contour"** then **"contour: which way"**: serif italic 64, ink, x 360, baseline 262 (to
  x 819). Its top, y 214, is 22 px under "higher"'s descender, and the arrow is 60 px to its
  left; "one row = one semitone" (top y 336) is 60 px under its descenders.
- **The trace** (5g): an ink stroke 8 px, round, run along the joining line from bead 1 to bead 7
  with a dot r 10 at its head (the finger), 103.44 to 104.86; it fades back over 0.6 s.
- **"how far?"**: Outfit 600 41, ink, x 359, baseline 580 (to x 523; LEAD-ANSWERS 116: its ink's left
  edge on 361, with "contour" and "one row = one semitone" above it), with the leap's gap measure at
  x 552 from y 684 to y 456, its 10 px ticks from x 547, and its hairline on to bead 3's edge (x 720):
  24 px between the label's ink and the measure's ticks.

### Chapter 2 (S6; two bands at 0.75, the specimen)

- **Band 1** `{ 0.75, -25, -205 }`, ten rows (0 to 9): rows x 230 to 1100, y 140 to 365; row
  22.5, column 120, beads r 15: (290, 353.75), (410, 353.75), (530, 196.25), (650, 196.25),
  (770, 151.25), (890, 151.25), (1010, 196.25). **Band 2** `{ 0.75, -25, 149 }`, ten rows: y 494
  to 719; the second line's beads (290, 595.25), (410, 595.25), (530, 617.75), (650, 617.75),
  (770, 662.75), (890, 662.75), (1010, 707.75). The chart moves from P1 to band 1's place over
  112.50 to 113.70 (power2.inOut), rows 10 to 15 fading as it goes; band 2's empty rows and the
  specimen's rows (at 100 %, as band 2's: LEAD-ANSWERS 111) fade in 113.10 to 113.70, as the shrinking chart clears their places
  (at 113.10 it still spans x 247 to 1378, y 78 to 546), so all three places are on screen within
  the chapter's first line.
- **Syllables** (names strips): Outfit 500 30, ink-2, centred under each bead, baselines 414 and
  768: "Twin-", "kle,", "twin-", "kle,", "lit-", "tle", "star" / "How", "I", "won-", "der",
  "what", "you", "are" (cap top 24 px under the lowest beads). **Gap numbers** (gaps strips):
  Outfit 600 48, tabular, ink, centred on each gap, baselines 466 and 820: 0, +7, 0, +2, 0, -2 at
  x 350, 470, 590, 710, 830, 950, and the move between the lines, -2, at x 1070, half a column
  past the last note; 0, -1, 0, -2, 0, -2 at the same x in band 2 (each minus a true minus,
  U+2212). Each number is 14.7 px or more from the syllables over it. The lowest type ends at
  y 820.5, 19.5 px over the floor. **The 13th gap's link** (LEAD-ANSWERS 77): the move between the
  lines, star to How, is drawn as a chrome stroke at the line's weight and 40 % (4 units, 3 px)
  from band 1's last bead (1010, 196.25) toward How's pitch one column on (1130, 241.25), where it
  ends on the outer edge of a dashed chrome ring at 40 % (r 19 units, 14.25 px; 2.25 px, the
  bead dash), so the "-2" under it (x 1070) measures a drawn move to a place; it draws with the
  second line (123.97), the ring coming in over its last 15 % (LEAD-ANSWERS 93).
- **The specimen** (`L.specimen`, new): ten rows of 48 (row j, C to A, centred y = 606 - 48 j),
  x 1180 to 1680, y 150 to 630, drawn like the chart's rows; at 100 % from the time they fade in,
  empty or not, so the frame's third place is seen (LEAD-ANSWERS 111; the kit's `DIM`, 40 %, unused).
  Two beads, r 24, the first sung at x 1440 and the second at x 1570, each at its own row; no
  line joins them. **Its measure** stands left of both beads: a chrome 2 px vertical at x 1352
  between the two notes' row centres, a 10 px tick at every row line between, and a 1.5 px level
  hairline from it to each bead's left edge. The rows it spans light chrome 18 % one by one when
  a row says "counted". The number stands left of the measure: Outfit 600 64, tabular, ink,
  right-aligned x 1330, its baseline 22 px under the measure's middle. A label: the leap's under
  the rows, Outfit 600 36, ink, x 1180, baseline 678; "a tone" and "a semitone" beside their
  pairs (LEAD-ANSWERS 77), the same type, x 1610 (16 px right of the second bead), centred on the
  pair's middle: baselines 235 and 403 (to x 1712 and 1788). Tavi's keep-out starts at x 1736 and
  y 666.

  | Pair | First bead | Second bead | Measure | Number | Label | Grows out of |
  | ---- | ---------- | ----------- | ------- | ------ | ----- | ------------ |
  | the leap (6c, 6f, 6i) | C, (1440, 606) | G, (1570, 270) | y 606 to 270, seven rows | "+7", baseline 460 | "C up to G: 7 semitones" | band 1, beads 2 and 3 |
  | the tone (6g) | A, (1440, 174) | G, (1570, 270) | y 270 to 174, two rows | "-2", baseline 244 | "a tone", x 1610, baseline 235 | band 1, beads 6 and 7 |
  | the semitone (6h, 6i) | F, (1440, 366) | E, (1570, 414) | y 414 to 366, one row | "-1", baseline 412 | "a semitone", x 1610, baseline 403 | band 2, beads 2 and 3 |

  A pair grows out of its band over 0.6 s (power2.inOut): copies of the two beads are carried to
  their places, growing from r 15 to r 24, on routes that clear every label (LEAD-ANSWERS 70):
  out of band 1, up a diagonal (290 px to the right) to y 96, above the band's rows and right of
  the kicker, across, and down into the specimen; out of band 2 (the copies drawn under band 2's
  beads and line, so the semitone's E copy passes under bead 4: LEAD-ANSWERS 116), along its own level to x 1160,
  past the rows' end, then up into the specimen; each corner rounded 70 px, the copy at a speed
  along its route that follows the 0.6 s's power2.inOut. In 6c the leap's pair stands with its measure and one row
  lit on "one" (120.84); its seven rows are counted only in 6f (141.66).
- **A number's move to its gap** (6g, 6h; a move, not a landing; 0.6 s, power2.inOut along its
  route). It is seen the whole way (LEAD-ANSWERS 77, replacing call 59's two 90 px moves with the
  stretch between unseen): from its place in the specimen (its right end at x 1330, baseline b) it
  drops straight down the specimen's left column, its left end held, to its strip's baseline,
  then slides left along that baseline into its gap, the corner rounded 60 px; it shrinks from
  64 to 48 px over the first 160 px of its route (or its drop, if longer), linear. Along a strip's
  baseline at 48 px it is a landed number travelling, 14.7 px or more under the syllables.
  `tools/board-geom.py` runs both legs against everything on screen at the time, and
  `tools/clearance.mjs` every 1/60 s of the lab (`lab/kit-specimen/CLEARANCE.md`: none under 12 px).

  | Number | Moves | From baseline b | Drop | Along | To |
  | ------ | ----- | --------------- | ---- | ----- | -- |
  | "+7" | 146.39-146.99 | 460 | to 466 | strip 1's baseline | strip 1, gap 2 (x 470) |
  | "-2" | 151.65-152.25 | 244 | to 466 | strip 1's baseline | strip 1, gap 6 (x 950) |
  | "-1" | 155.40-156.20 (0.8 s: LEAD-ANSWERS 116) | 412 | to 820 | strip 2's baseline | strip 2, gap 2 (x 470); strip 2's other six land at 156.25 |

  Strip 1's other four numbers (0, 0, +2, 0) land in one run as `b14` ends (154.32), before
  "-1" moves.

- **"interval"** (6c, on "interval." 117.30): the chip (lit) Outfit 600 30, x 1180 to 1312,
  centred y 112, and "the distance between two notes" Outfit 600 30, ink, 16 px after it, x 1328,
  on the chip's baseline, 120 (to x 1755).
- **"How many big jumps?"** (hud; LEAD-ANSWERS 111): large in the specimen's middle, Instrument
  Serif italic 72, ink, two lines, "How many" and "big jumps?", each centred on x 1430 (the rows'
  middle), baselines 340 and 422 (ink about x 1288 to 1573, y 288 to 438); its ring timer centred
  under it at (1430, 479), r 24 (its outer edge 15.8 px under the second line's descenders): the
  block, from the first line's cap top to the ring's outer edge (288 to 504.5), stands 6 px under
  the rows' middle (its middle 396 against 390: the ring grew 6 px down, LEAD-ANSWERS 131 and 136). Nothing else stands in the specimen from 122.50 to 140.41, so nothing comes
  within 12 px of it; at F-two the rows have grown round it (x 1242 to 1802 on screen) and it still
  lies inside them, 161 px from Tavi's keep-out. It switches in place on "One." (137.62, `L.swap`'s
  12 px slides) to the answer, "One" and "big jump" on the same two baselines, centred on x 1430,
  which leaves up fast 139.90 to 140.20.
- **The ladder** (6i): letters Outfit 600 48, ink, centred x 1222, one at each letter's row: "F"
  (y 366) and "E" (y 414) at 157.50. The F to E pair, its measure and its two letters fade
  (161.30 to 161.50), and the leap's two notes grow out of band 1 into the specimen again with
  their measure (161.52 to 162.12); then "C" (606), "D" (510), "E" (414), "F" (366), "G" (270)
  land at 162.12, the three between at ink-2 (the letters the leap passes). "E" and "F", one row
  apart, are 14.1 px apart.
- **The three words**: chip "step" x 426 to 513, centred y 542 (over the F to E gap, its outline
  11 px over its beads' tops); chip "leap" x 500 to 587, centred y 300, in the leap's crook: right
  of the leap's line (40 px from it) and under the level stretch that follows (its type 75 px
  from bead 3); "same" Outfit 600 30, ink, centred x 350, baseline 326 (21 px from beads 1 and 2).
- **The tally**: "1 leap · 6 steps · 6 repeats" Outfit 600 36, ink, x 1180, baseline 678 (to
  x 1587: 149 px left of Tavi's keep-out), in the specimen's label's place.
- **The listen** (6e): F-two, 1.12 about world (665, 429.5), the two bands' centre (their rows x 230
  to 1100, y 140 to 719; LEAD-ANSWERS 115); the question and its ring are frame-fixed. The frame's
  corners travel 95 to 170 px over the 8 s (12 to 21 px a second on average), under 8 px a second only
  in `L.steady`'s ramps at either end.

### Chapter 3 (S7; chart at P7 `{ 1, -60, -195 }`, seventeen rows, y 145 to 655)

- **P7**: rows x 280 to 1440, k -3 to 13; the C row centred y 550. Lines: on C (360, 550),
  (520, 550), (680, 340), (840, 340), (1000, 280), (1160, 280), (1320, 340); on E 120 higher (its
  top beads at y 160); on A 90 lower (its low beads at y 640, their feet 5 px under the rows'
  foot). Band 1 grows into it over 166.85 to 167.85 (power2.inOut): rows -1 to -3 fade in below
  and 10 to 13 above.
- **Strips**, all Outfit 600 48: letters baseline 713 (cap top 679: 19 px under the line on A's
  lowest beads, 12.2 px at the peak of 7h's pulse on the letter; 24 px under the rows' foot);
  do-re-mi names baseline 767, a row left empty until the switch (217.00); gap numbers baseline
  814 (25.5 px over the floor). Ink 18.7 px between the letters and the names, 12.2 px between
  the names and the numbers, which stand half a column apart (27.8 px or more between boxes).
  Nothing changes size at the switch.
- **Tavi's what-if** (7b): two `L.GUESS` arrows in bead 1's column, x 360: up from y 526 to
  y 440 and down from y 574 to y 620, with "?" Outfit 600 48, ink-2, x 394, baseline 500.
- **The predict** (right of the rows): "Which changes?" Outfit 600 36, ink, x 1456, baseline 646
  (to x 1720; 2 px higher than v2.1, so its "g" clears the letters' pill's outer edge by 13.3 px:
  LEAD-ANSWERS 79); the ring timer at (1760, 633), r 24; pills Outfit 600 30 in capsules 54 high:
  "The letters" x 1456 to 1648, centred y 696, the middle of the letters' line, and "The numbers"
  x 1456 to 1680, centred y 797, the middle of the numbers' line (y 770 to 824, 16 px over the
  floor). No leaders. The check, on "letters." (190.71), its ink 12 px from the pill's outline, at
  x 1415 to 1442, y 685 to 707.
  Tavi's arcs start at x 1724: 44 px.
- **"+4"** (7g): seven arrows from the ghost's beads to the line's, and "+4" Outfit 600 48, ink,
  x 1356, baseline 297 (16 px right of bead 7), lands on "semitones," (194.28), 0.50 s after the
  seventh arrow (LEAD-ANSWERS 121 and 123); with it the four rows the last arrow
  climbs (k 8 to 11, centred y 310, 280, 250, 220) light one by one in its column, x 1240 to 1400,
  chrome 18 % (fills, ground under "+4"), 0.12 s apart, and leave with the arrows (LEAD-ANSWERS 113).
- **"transpose"** (7j): the chip (lit) x 1456 to 1620, centred y 250; "every note moved" and "by
  the same interval" Outfit 600 30, x 1456, baselines 318 and 358 (to x 1729), at ink-2 until said:
  each line lights to ink (0.3 s) on its first word, "every" (208.91) and "by" (209.64)
  (LEAD-ANSWERS 116).
- **The names switch** (7k): one capsule of two parts sharing an edge (its outline stroked 1.5 px
  outside, the shared edge one 1.5 px line centred on y 723, 12.5 px from "Do-re-mi"), x 1456 to 1614, where the
  pills were (gone at 197.90): "Letters" y 669 to 723, centred on the middle of the letters' line
  (696), and "Do-re-mi" y 723 to 777, centred on the middle of the names' line (750); each part
  is the width of the longer word plus 14 px a side. Nothing stands level with the numbers. The
  lit part is the strip that shows. **"the names move"** and "with home (Lesson 4)": Outfit 600
  30, ink, x 1456, baselines 430 and 470.
- **The visits** (7l): the letters turn over all seven together in 0.2 s as the line lands, at
  217.90 and at 219.00. **A turnover is a flip** (7e and 7l; LEAD-ANSWERS 70): about the letter's
  middle the old letter closes, scaleY 1 to 0 over 0.1 s, then the new one opens, 0 to 1 over
  0.1 s, both linear; the two are never drawn at once.

### Chapter 4 (S8; chart at P8 `{ 1, -60, -105 }`, sixteen rows, y 175 to 655; then the mix-up card)

- **P8**: rows x 280 to 1440, k 0 to 15; the C row centred y 640, the lowest. On C: (360, 640),
  (520, 640), (680, 430), (840, 430), (1000, 370), (1160, 370), (1320, 430). The chart settles
  from P7 over 226.60 to 227.60 (power2.inOut): rows -1 to -3 fade, 14 and 15 fade in, the line
  and its rows slide 90 px down; nothing changes size. It comes back from dim under the card's exit,
  from 226.08 to the settle's end (227.60), linear, and what crosses the card's title from 226.38, when the
  card stands under half its alpha, so 226.46 to 226.75 is never empty (LEAD-ANSWERS 124). The swapped copy: dashed rings r 30 round
  beads 1, 2, 5, 6 and 7, dashed beads r 20 at (680, 580) and (840, 580), a dashed joining line,
  and its "?" Outfit 600 64, ink-2, x 1366, baseline 452.
- **Strips**: contour marks (as S5's, 36 px) baseline 702 (16.8 px from the dashed rings, 14.0
  at the peak of their pulse on "every", 233.57); the tune's gap numbers Outfit 600 48, ink,
  baseline 758; the swapped copy's two numbers, "+2" at gap 2 (x 600) and "+7" at gap 4 (x 920),
  Outfit 600 48, ink-2, baseline 808, each over an `L.GUESS` underline at y 818 (56 px wide;
  22 px over the floor). Their pulse in 8h is 1.08 (at 1.2 they would come 9 px under the
  tune's numbers); the five dashed rings in 8c brighten and do not scale. **The swap is seen**
  (LEAD-ANSWERS 124): over the 0.6 s before "swap" (237.85 to 238.45, power2.inOut along the
  route's length) copies of the tune's "+7" (x 600) and "+2" (x 920) leave their places, drop
  50 px into the lane under the tune's strip and cross along baseline 808, each to the other's
  gap, from ink to ink-2, corners rounded 30 px; they hand over to the pair on "swap" (peak 29 px
  a frame at 60 fps). The "+2" crosses 20 px under the "+7", on baseline 828, and rises into its
  place as it lands, so the two never print as one ("+7+2"); 20 px is as low as the floor allows
  (its ink 12 px over it), and higher it would run into the tune's middle number (LEAD-ANSWERS 126). Each underline's dashes are fitted to its 55 px: L.GUESS's 10 and 8 scaled
  to 11.95 and 9.56, a whole dash at each end.
- **Labels** (world): "every up and down the same" Outfit 600 36, ink, x 300, baseline 240; "5 of
  7 notes the same" baseline 295; "2 intervals changed" Outfit 600 44, ink, baseline 360 (to
  x 688; 41 px over bead 3). Through `compare` the two evidence labels, "every up and down the
  same" and "5 of 7 notes the same", dim to 60 % as the copy dims to 40 %, from 246.51 (0.3 s)
  until both lines come back as the pull starts, 255.15 (LEAD-ANSWERS 124, 126), so they hold
  4.5:1 or more over the ground (at 40 % they stood at 3.7:1); the swap's two numbers, what is
  being compared, stay at ink-2.
- **The predict** (hud, top right, over the rows' empty corner. LEAD-ANSWERS 141: the camera holds
  F-gap from b22 while the answer stands, so the block stands 124 px higher and 100 px further
  right than 126's, and the chart at F-gap never meets it): "Is it still "Twinkle"?" Outfit
  600 36, ink, x 960, baseline 84 (to x 1261; its ink top at y 58, inside the 54 px action-safe
  margin); pill "Yes: most notes are the same" Outfit 600 32, 56 high, x 960 to 1424, centred
  y 131; pill "No: it changes" x 1479 to 1770, centred y 131, 55 px after the first and 39 px
  wider than its words from the start (the tick's room: its 27 px of ink and 12 px to the words),
  so nothing moves when it fills; the ring timer (r 24) at (1810, 131). **The answer** (LEAD-ANSWERS
  141, item 1), on "changes:" (255.61, 0.3 s): the No pill fills, ink at full, its words obsidian
  (the ground), with the tick inside it before its words (its ink at x 1503 to 1530, 25 px inside
  the outline, 12 px from the words; obsidian, 4 px), and the Yes pill dims to 50 %, so it reads
  "No" with the sound off. "a fair guess: most notes did match" Outfit 500 30, ink-2, x 984,
  baseline 195, under the Yes pill (12.1 px under the pills' outer edge; at F-gap the dashed
  rings round beads 5 and 6 stand 14.6 px under its ink).
- **The compare** (8f): a slow zoom (LEAD-ANSWERS 124: the room shows no parallax to see under
  it; whether its near layer can is the kit pass's question): F-swap, 1.08 about world (860, 820), reached on `L.steady` over the
  8.6 s of the sound, so the frame's corners travel 8.4 to 12.5 px a second (LEAD-ANSWERS 115; at
  v2.1's 1.06 the lower ones made 6.3 and 7.6); the strips' foot holds and the chart opens upward
  (bead 5's ring top rises from y 340 to 301.6, 97 px under the predict's lowest ink).
  The predict's block is frame-fixed. The two evidence labels stay at 60 % until the predict has
  left (264.07: LEAD-ANSWERS 141; at F-gap they meet the question's row).
- **The close shot** (8g; LEAD-ANSWERS 141, item 3): no pull. On b22 ("It", 255.46) the camera goes
  on in from F-swap to F-gap (1.8 s, power2.inOut, landed 257.26, before "rise"), the two traded
  gaps close while the answer is said; the frame's corners travel at most 219 to 367 px a second.
  It parts the room's layers at the turn's rates (132), each from where the slow zoom left it: at
  F-gap the far glows 1.04, the staves 1.135, the bokeh and the dust 1.432, the floor 1.405 about
  its horizon (y 840 holds), the chart 1.27. The world's type is laid out again at each scale
  (a dx under 0.01 px, 128). It replaces 124's pull (255.15) and its push at `swapped` (264.63).
- **The swap alone** (8h): at F-gap, 1.27 about world (800, 790), held from 8g (LEAD-ANSWERS 141
  moved 124's push here to b22). It returns to F0 over 268.63 to 269.23 (power2.inOut, the layers
  at the same rates), before the lift (269.27), so S8's last frame is unchanged by it. At F-gap the tune's numbers stand 61 px high and the line's top bead at y 257;
  "every up and down the same" starts at x 165, its ink top at y 58, inside the 54 px action-safe
  margin (LEAD-ANSWERS 126: at 124's 1.3 it stood at y 41; a pivot moved up instead would take the
  swap's underlines under the floor's 12 px). S8's world type is rastered at 1.27.
- **The mix-up card** (hud, built over `o10` to `b26`; text from x 300, miniatures x 1180 to 1640):

  | Row | Words | Type, baseline | Beside it |
  | --- | ----- | -------------- | --------- |
  | 1 | "Change every note, keep the intervals:" / "still "Twinkle"" | Outfit 600 36, ink, 226 / serif italic 48, ink, 285 | miniature 1: the ghost on C and the line on F♯, sixteen rows, the chart at `{ 0.33, 1067.8, 46.1 }`: x 1180 to 1562.8, y 138.5 to 296.9 |
  | 2 | "Keep five notes, swap two intervals:" / "not "Twinkle"" | the same, 356 / 415 | miniature 2: the line on C and the dashed copy, ten rows, at `{ 0.33, 1067.8, 171.15 }`: x 1180 to 1562.8, y 322.95 to 421.95 (centred on row 2's ink) |
  | 3 | "not a list of notes" | Outfit 600 40, baseline 489 (to x 606): ink-2 with an `L.GUESS` underline and "?" until "Right." (277.31), then ink with an ink check 16 px after it, x 622 to 646 | - |
  | 4 | "COMMON MIX-UP" / "a tune is a list of notes" / "on a piano: a row of keys to press" | Mono 500 30, ink-2, 555 / Outfit 600 36, ink-2, with an `L.GUESS` underline at y 610 to its end (x 654), 598 / Outfit 600 32, ink, 651 (16 px under the underline) | a piano's keys, x 1180 to 1500, y 588 to 658 (LEAD-ANSWERS 124, 126): eight white keys butted, square corners, chrome 2 px at 40 %; five black keys in a two and a three (after the first, second, fourth, fifth and sixth white keys; 24 px wide, 43 high, solid chrome 40 % over the ground); seven presses lit in the tune's order (a drawing: no names, no numerals) |
  | 5 | "THE BETTER IDEA" / "a tune is a pattern of intervals" | Mono 500 30, ink-2, 723 / serif italic 72, ink, 790 | - |

  The rows stand at equal gaps, 43 px of ground between one row's ink and the next's (43.4 to
  44.0 by the board's type model; LEAD-ANSWERS 126: rows 4 and 5 and the keys 14 px higher than
  124's, so row 3 to row 4 is 43 px once row 3's underline has gone at 277.31, not 57; the
  underline, at y 501 and gone before row 4 lands, would stand 30 px over row 4's caps), with the miniatures at 0.33 (LEAD-ANSWERS 124:
  at v2.1's 0.396 the left column's baseline steps ran 121, 70, 48, 43, 53, 54 and 67 px).
  Miniature 2 is centred on row 2's ink, miniature 1 stands 26 px over it, and the keys end level
  with row 4's last line. Rows 1b and 2b stand 3 px lower than the board first set them (286, 466), so their
  typographic quotes clear the line over them by 12 px as rendered (LEAD-ANSWERS 62 and 70). Row 5's descenders end at about y 805, 35 px over the floor; the hosts are at
  Small. On "start" (290.95, 8k) the two lines in miniature 1 brighten to ink along their length
  in turn, the one on C and then the one on F♯ (0.3 s apart, 0.6 s each).
- **How the card is built** (8i): the copy and its two numbers, the tune's own six numbers, the
  marks and the three labels leave 268.93 to 269.25, so nothing is left to shrink at 19 px; the
  line lifts to F♯ (269.27 to 270.07); **the chart shrinks once**, from P8 to miniature 1's place
  (270.94 to 271.54, power2.inOut), and row 1 lands as it arrives (271.54). Miniature 2 is built
  where it stands: a copy of the line on C drops 125.05 px out of
  miniature 1 with ten rows (272.22 to 272.72) and the dashed copy draws over it left to right
  (272.80 to 273.40); row 2 lands at 273.52, row 3 at 275.67. Nothing is seen large twice.

### Chapter 5 (S9; chart at P5a `{ 1.15, -133, -179 }`, ten rows, then P5b, P5m and P5c; the board)

- **P5a** (120 px lower than v2.1's, LEAD-ANSWERS 124, so the band fills the frame's lower third
  through 9c to 9e): rows x 120 to 1730, y 350 to 695: the notes' columns from x 258 (chart x 340) to 1730
  (chart x 1620), and the rows run on left to x 120 (chart x 220), so the ladder's letters stand
  on rows; row 34.5, column 184, beads r 23. On C: (350, 677.75), (534, 677.75), (718, 436.25),
  (902, 436.25), (1086, 367.25), (1270, 367.25), (1454, 436.25). Miniature 1 grows into it over
  295.20 to 296.40 (power2.inOut). It comes back from dim under the card's exit, as S8's chart does:
  its line on C and its rows from 294.70 to 296.40, linear, and what crosses the card's title from
  295.00, when the card stands under half its alpha, so 295.10 to 295.55 is never empty
  (LEAD-ANSWERS 126); its moved line on F♯ and miniature 2 leave from dim. **P5b** `{ 1.15, -133, -379 }` is the same 200 px higher
  (y 150 to 495), from 315.56 to 316.21 (power2.inOut, 0.65 s): by 316.05, when the board starts to open,
  the C row's beads (their feet at y 525) and the ladder's "C" are above y 535. **P5m**
  `{ 1.725, -353.49, -820.125 }` is 9m's framing, an object move (LEAD-ANSWERS 124): 1.5 times P5b
  about the two pairs, from 342.60 to 343.30 (power2.inOut), the ruler held at x 308 and the C
  row at y 465; row 51.75, column 276, beads r 34.5. **P5c** `{ 1, 40, -350 }` is thirteen
  rows (k -3 to 9), x 380 to 1660, y 110 to 500, from 347.90 to 348.40 (from P5m), the left run drawing
  back with it. 1.15x stands (LEAD-ANSWERS 51; at 1.25x the band would gain only 30 px of
  height).
- **The ruler** (9c, 9d; in the rows' left margin, left of bead 1): a chrome 2 px vertical at
  x 308 from the C row's centre to the G row's (P5a: y 677.75 to 436.25), a 10 px tick at each
  row line, a 1.5 px hairline from its foot along the C row to the leap's lower note, bead 2
  (its left edge, x 511; the hairline passes behind bead 1, the same note), and from its top to
  the upper note's left edge (bead 3, x 695). **Its ladder**: C, D, E, F, G, Outfit 600 48, each
  at its own row (baseline = row centre + 16.9), in two columns so that E and F, one row apart,
  do not crowd: C, E, G centred x 271, D and F centred x 182; a count beside each, "1" to "5",
  Outfit 600 48, tabular, centred 46 px left of its letter (x 225 or 136; 13.2 px or more
  between the two boxes). Letters and counts land together at ink-2 (302.24) and light in turn.
  "P5 · 7" Outfit 600 48, ink, right-aligned x 282, baseline 33 px over the G row's centre (P5a:
  403; P5b: 203). The outermost count starts at x 122; the right column ends at x 290 ("G"),
  18 px left of the ruler and 12 px or more from its top tick, which reaches x 303 (C, E and G
  3 px left of v2.1's: LEAD-ANSWERS 90). Each letter lights to ink as it is said; its count
  flashes with it and stays ink-2, so "5 G" cannot read as "G5" (LEAD-ANSWERS 124). **Its
  counted rows** (9d, 9l, 9m, 9n; LEAD-ANSWERS 124, in S7's language): each semitone a cell of its
  own, chrome 18 %, the row less 2 px at each edge (4 px of ground between cells on screen), from
  12 px left of the measure to the far note's edge; they light in turn, 0.12 s apart from their
  word, each over 0.2 s, and 1.0 s after the last is up they settle back to the ticks over 0.3 s.
- **Labels** (world; they ride the rise): "5 letters: a fifth" and "7 semitones: perfect" Outfit
  600 40, ink, x 980, baselines 530 and 590 at P5a (330 and 390 at P5b); 41 px under bead 7.
- **The anchor board** (hud; `L.board`, new): panel x 270 to 1650, y 535 to 787 (`L.panel`),
  opening over 316.05 to 316.40 (on ground the rising chart has left) with three faint slot
  lines; heading "hear a leap: which tune starts that way?" Outfit 500 30, ink, x 300, baseline
  571 (to x 829); rows Outfit 600 48, ink-2, each part lit to ink as it is said, baselines 631,
  695 and 759 (21 px between rows): a two-bead figure x 300 to 380, y baseline - 40 to + 8 (two
  beads r 8 on five faint rows, lit as its interval sounds: the lower on baseline - 3, the upper
  higher by its semitones at 26 px an octave, so both beads' ink stands 3 px inside the rows,
  LEAD-ANSWERS 93; drawn 1.1 times about its top edge, x 296 to 384, y baseline - 40 to + 12.8,
  its beads r 8.8 joined by their line, 3 px chrome, so it reads as an interval and not as
  bullets: LEAD-ANSWERS 124), the name from x 410, the label from
  x 800, the tune from x 980 (row 1's, the longest, ends at x 1405). **The stem**: a 1.5 px
  chrome line from the ruler's foot (308, 477.75 at P5b) down to the board's top edge (308, 535),
  over row 1's figure; it comes with the board and goes with the ruler.

  | Row | Name | Label | Tune | Lands |
  | --- | ---- | ----- | ---- | ----- |
  | 1 | Perfect fifth | P5 · 7 | "twin-kle, twin-kle" | 316.40 |
  | 2 | Perfect fourth | P4 · 5 | "Should auld" | 322.50 waiting, 341.24 filled |
  | 3 | Octave | P8 · 12 | Lesson 1's two As | 349.31 |

  Row 2 waits with a "?" (Outfit 600 48, ink, x 410) and an empty two-bead figure: both beads as
  chrome rings, 2 px, unfilled, at the figure's two places on the lower bead's row, with no line,
  so it does not read as a bullet (LEAD-ANSWERS 126); Tavi's "narrower?" (Outfit 600 48, ink-2,
  an `L.GUESS` underline 12 px under its baseline) takes its place at 334.06, gets an ink check on
  "Yes." and gives way to the filled row at 341.24.
- **The second tune** (9h to 9l; at P5b): beads (350, 477.75), (534, 305.25), (810, 305.25),
  (902, 305.25), (1086, 167.25), (1270, 236.25), (1546, 305.25), (1638, 236.25). The question
  before it, "wider or narrower than a fifth?" Outfit 600 40, ink, x 900, baseline 420 (to
  x 1458), its ring timer at (1498, 406). '"Auld Lang Syne"' serif italic 48, ink, x 900,
  baseline 400 (top 364, 36 px under the beads at y 305); "4 letters · 5 semitones" Outfit 600
  36, ink, x 900, baseline 452.
- **The fourth** (9l): the ruler again at x 308, from the C row to the F row (y 477.75 to
  305.25), hairlines to the leap's lower note, bead 1 (its left edge, x 327), and to bead 2's
  left edge (x 511); ladder C (x 271), D (182), E (271), F (182) with counts 1 to 4; "P4 · 5"
  right-aligned x 282, baseline 272.
- **Side by side** (9m; at P5m, LEAD-ANSWERS 124): the fourth's pair stays, with its ruler and
  "P4 · 5"; from 342.60 to 343.00 the tune's other six beads, its name, the ladder and "4
  letters · 5 semitones" fade, riding the zoom as they go, and the chart zooms to P5m (342.60 to
  343.30). There the fourth's pair stands at (371, 465) and (647, 206.25), r 34.5, its ruler at
  x 308 from y 465 to 206.25 (its strokes 1.5 times theirs at P5b, as the chart's), "P4 · 5"
  right-aligned x 282, baseline 173.25 (it keeps its 48 px: the labels keep their size and are
  pinned to their points). On the F (343.35) its five cells count. At 344.15 the fifth's pair
  lands two columns on, C at (923, 465) and G at (1199, 102.75), joined by a line, with its
  measure at x 923 from the C bead's top (430.5) to the G row and a hairline on to the G bead
  (x 1164.5); "P5 · 7" Outfit 600 48, ink, x 1250.5, baseline 119.75, 17 px past the G's edge;
  a 1.5 px chrome level line at y 206.25 from the F bead's right edge (x 681.5) to the fifth's
  measure (x 923). No bracket: one line stands at the fourth's edge. On the G (345.50) both pairs
  count again in step, cell for cell (0.12 s apart): the fourth's stops at five, the fifth's runs
  on two cells over the level line to seven, and "the fifth: a tone wider" lands right of
  "P5 · 7", Outfit 600 36, ink, x 1391.3 to 1741, baseline 119.75; the twelve cells settle back
  to the ticks over 347.42 to 347.72. The C beads' light ends at y 520, 15 px over the board. The
  payoff (the two pairs, their measures and labels) spans x 169 to 1741, y 68 to 500: 82 % of the
  frame's width, 40 % of its height. All of it holds to 347.90.
- **The octave** (9n; at P5c): A3 at (940, 485) and A4 at (1100, 125), r 20, in the rows' middle
  (they run x 380 to 1660), chrome (lit blue and orange as each is sung); the gap measure at
  x 940 from y 465 to y 125, twelve rows, with a hairline on to A4. It draws as the move to P5c
  lands: its beads and measure from "octave:" (348.28; A3's bead is then 12 px over the board, which
  it would cross any earlier), while the comparison leaves over the move, 347.90 to 348.28
  (linear), so the rows never stand empty (LEAD-ANSWERS 126); its twelve cells count from
  348.45, 0.12 s apart, all up at 349.97, and settle back to the ticks over 350.97 to 351.27, so at
  the cut the measure stands with its ticks (LEAD-ANSWERS 124). A3's bead ends at y 505 and
  its light at 517, 18 px over the board. "A3 · Merc" Outfit 600 36, ink, right-aligned x 896,
  baseline 498 (24 px left of its bead); "A4 · Tavi" x 1144, baseline 138.

### The guide and the turn (S10, S11)

- **Before the title** (10b): the chart's thirteen rows stand at P5c (x 380 to 1660, y 110 to
  500) from the card, their fills dim (25 %) and their 1 px lines at 24 % (ink; 2.0:1 on the
  ground; each line on one row of pixels while the rows stand at P5c, half a pixel up, so it is not
  split into two rows at 12 %), risen from 6 % with the hide (353.79 to 353.99) and back to 6 % as the names land
  (358.45 to 358.75; LEAD-ANSWERS 129), so the rows and their glide are seen. The card "Sing it"
  leaves up fast 355.90 to 356.28 (0.38 s, power3.in), ending one 60 fps frame after "Your turn."
  starts, so no frame between them is empty. As `b33` starts, the rows' left third (x 380 to 807)
  wipes back to the right, linear (355.99 to 356.24), so "Your turn." (serif italic 96, x 260,
  baseline 200; x 260 to 621, y 131 to 201) lands on "turn:" (356.26) with no row under it. On "one" (357.25) the rows
  that are left glide right and shrink into the guide (to 358.45, power2.inOut), growing their
  left third back as they go.
- **The guide** (`L.guide`, new; world): thirteen rows of 24, row j (0 to 12) centred
  y = 500 - 24 j, x 1000 to 1640, y 200 to 512; a crotchet is 80 px, so the line is 640 px for its
  4.8 s (133.3 px a second; 160 on screen at F-turn, 200 at F-sing). **The path**: seven bars, each 16 high on
  its row, from x = 1004 + 80 b to 72 px on (the last, a minim, 152 px), joined by 2 px risers,
  at rows j0 + 0, 0, 7, 7, 9, 9, 7 (j0 = 0 from D, 3 from F). While the hosts sing: amber
  `#f59e0b`, fill 30 %, edges 2 px at 70 %, a bar filling to 100 % while its note sounds. On the
  viewer's turn: the rows plain chrome (fill 2.5 % and 6 %, as the chart's), the path a dashed
  chrome outline (2 px, dash 7 6), no amber anywhere. **Names**: do, re, mi, fa, so, la, Outfit
  600 48 (world; 58 px at F-turn), at rows j0 + 0, 2, 4, 5, 7, 9, baseline = row centre + 16.9,
  in two columns: do, mi, so right-aligned x 986, and re, fa, la right-aligned x 920 (mi and fa,
  one row apart, are 12.5 px apart at F0 and 14.9 at F-turn). They land at ink-2 as the rows
  arrive (358.45 to 358.75), light to ink do to la on "doh" (370.37, 0.05 s apart; a light, not a
  scale) and stay lit, but dim to ink-2 while a feel block is up (395.75 to 416.30, from 431.36;
  0.3 s, LEAD-ANSWERS 129); they ride the path when it slides. One row of names under the bars
  (129, small ones) does not clear: the do bars stand on the lowest row, 12 px over Merc's line,
  where a 48 px name needs 35 px of ink, so the two columns stand as built. **The sweep**: a 3 px chrome line the
  rows' height, x = 1000 + 133.3 t; it stands parked at x 1000 from the count-in's start
  (389.33, 424.94), 12.5 px right of the names.
- **The counter**: the note's number, "1" to "7", Outfit 600 40 (world; 48 px at F-turn, 60 at F-sing),
  tabular, ink, bare type with no tab, centred on the sweep, baseline 186 (world; 133 at F-turn,
  16 px over the rows' top); "1" stands with the parked sweep, and it switches at each later
  onset, 0.6 s apart. Its centre stops at x 1620 while the line runs on to 1640.
- **Under the guide** (world; Outfit 600; they ride the pushes; at F-sing, 1.5x, the 48 px lines are
  72 px, Merc's at baseline 668.5, Tavi's 740.5, "Nothing listens" 797.5, its ink 21 px over the
  floor's 12 px, and "an octave up" ends at x 1629, 52 px left of Tavi's arcs):

  | Line | Baseline (world; at F-turn) | Words |
  | ---- | --------------------------- | ----- |
  | Merc's line | 559; 581 | a blue dot r 6 at (1008, 542), then "do = D3 · Merc" 48 px (58 at F-turn), ink, from x 1030 (to x 1331); from 417.25 "do = F3 · Merc"; "+3 semitones" 30 px (36), ink-2, x 1347 (from 417.70) |
  | Tavi's line | 607; 638 | an orange dot at (1008, 590), then "do = D4 · Tavi" 48 px, ink, from x 1030; "an octave up" 30 px (36), ink-2, x 1347 (to x 1519; at F-turn to x 1655, 25 px left of her arcs); from 417.25 "do = F4 · Tavi" |
  | nothing listens | 645; 684 | "Nothing listens" 30 px (36), ink, x 1000; 359.21 to 431.04 |
  | 11j's label | 647; 686.4 | "one tune · two starting notes" 30 px (36), ink, x 1000 (at F-turn x 1032 to 1487); from 437.98, in the place "Nothing listens" left, 2 px lower (the voices' lines stay to 442.10, and "an octave up" over it is 15.1 px away at F-turn: LEAD-ANSWERS 79) |

  "an octave up" and "+3 semitones" stand 16 px after the end of the longer line, "do = D3 ·
  Merc", and do not move when the lines change to F. At F-turn the guide is x 1032 to 1800,
  y 150 to 524; rows 28.8; the names start at x 879. The two voices' lines are 12.7 px apart at
  F0 and 15.3 after the push. They and the names are 48 px at F0 on measured widths (v2 set them
  at 44 px on estimates; LEAD-ANSWERS 48 accepted that, and it is no longer needed): after the
  push "an octave up" ends 25 px left of Tavi's arcs (x 1680), and the names clear each other by
  14.9 px and the feel block's "enough singing for today" (which ends at x 861) by 18 px.
- **"transpose"** (11j, 440.31): the chip (lit), world x 1180 to 1344, centred y 440, 54 high,
  Outfit 600 30: at F-turn x 1248 to 1445, y 406 to 470, 36 px, in the empty rows under the
  path's leap and its ghost. It and the other marks of the turn fade 442.10 to 442.40, so it
  stands 1.8 s.
- **The care block** (hud; x 260, nothing below y 828; S10 at F0, where the guide starts at
  x 1000 and its names at x 873). The small doctor lines land in the block's next empty place,
  under the conditions (first baseline 491), and step down as each later line lands, over the
  0.4 s before its word: to 526 before "on" (368.96 to 369.36), 572 before "at" (372.58 to
  372.98) and their place at the foot, 649, before "Stop" (374.54 to 374.94); so no hole stands
  for a line not yet said (LEAD-ANSWERS 129):

  | Line | Type | Baseline |
  | ---- | ---- | -------- |
  | "Your turn." | serif italic 96, ink (x 260 to 621) | 200 |
  | "Sore, hoarse or unwell today?" / "Just listen along." (after the leaf icon, 36 px, at x 260 to 296, y 236 to 272) | Outfit 700 36, ink, x 310 (to x 796) | 264, 306 |
  | the comfort check's six conditions (FACTS 50) as five phrases, four lines: "hurts or uncomfortable ·" / "unusually hoarse or tired ·" / "usual notes suddenly gone · ill ·" / "talking or singing feels like hard work" (the source's words, LEAD-ANSWERS 129) | Outfit 500 30, ink-2 | 348, 382, 416, 450 |
  | "on the words · on do-re-mi · on "ooh"" | Outfit 600 30, ink-2, each part to ink as it is said | 491 |
  | "at about speaking volume" | Outfit 600 30, ink | 526 |
  | "Stop immediately if anything" / "feels uncomfortable." | Outfit 700 36, ink | 572, 614 |
  | the doctor lines, small, six lines: "If hoarseness or discomfort lasts more" / "than a couple of weeks, see a doctor" / "(a GP or an ear, nose and throat" / "specialist). If it's very painful, or" / "breathing or swallowing is hard, get" / "help straight away." | Inter 30, ink-2, within x 260 to 761 | 649 to 819, 34 apart (from 491, 526 and 572 before the later lines land) |

  The last line ends at y 825. Merc's arcs reach x 229.3: 30.7 px. Objects are 12.3 px or more
  apart (the comfort line over the conditions; the stop line 12.6 over the small doctor lines;
  the rest 12.9).
- **The closed block** (hud; from 381.95, through both of the viewer's lines, at F-turn and at
  F-sing): a narrow strip, x 260 to 636, so the guide's names at F-sing (from x 659) clear it by
  23 px (LEAD-ANSWERS 129). Before the push the block closes as the wipe by lines (LEAD-ANSWERS
  134 and 145): from "to" (381.21) a front runs down it in 0.4 s; the comfort line and its icon,
  the conditions, the three ways, "at about speaking volume", the stop line and the small doctor
  lines each leave by alpha as it reaches them (0.1 s, linear, no rise; 381.21 to 381.69), and
  each narrow line lands by alpha at its own place (0.15 s, linear, no rise; 381.43 to 381.80)
  once no outgoing line within 12 px of its ink stands at 8 % or more:

  | Line | Type | Baseline |
  | ---- | ---- | -------- |
  | "Your turn." | serif italic 96, ink | 200; in the second version it glides down 20 px with the push to F-sing (419.84 to 424.64, sine.inOut) to 220, so the lifted path's "la" (baseline 173.4 at F-sing) stands 48.7 px right of it, ink to ink, on a baseline 46.6 px higher, and its ink 26 px over the status list's (LEAD-ANSWERS 133) |
  | the status list: "Listen" / "Get ready" / "Sing with the line" | Outfit 600 32, ink-2, the current one ink, with a marker: an ink dot r 6 at x 238 on its cap middle (baseline - 11), gliding to the next line as it lights (0.3 s, power2.inOut) | 270, 313, 356 |
  | "Resting? Just listen" (416.80 to 431.04) | Outfit 600 32, ink | 399 (12.6 px under "Sing with the line") |
  | the stop line, three lines: "Stop immediately" / "if anything feels" / "uncomfortable." | Outfit 700 36, ink, x 260 to 551 | 462, 504, 546 (first version 419, 461, 503) |
  | the doctor lines, small, seven lines, word for word: "If hoarseness or discomfort" / "lasts more than a couple of" / "weeks, see a doctor (a GP or" / "an ear, nose and throat" / "specialist). If it's very painful," / "or breathing or swallowing is" / "hard, get help straight away." | Inter 30, ink-2, x 260 to 637 | 604 to 808, 34 apart (first version 561 to 765) |

  In the first version, before "Resting? Just listen" has a place, the stop line and the doctor
  lines stand 43 px higher, so no hole stands for it; they step down 43 px into the room the
  status list leaves (395.43 to 395.83, under the feel block's answers), and in the second version
  over the 0.4 s before "Now" (416.40 to 416.80), as the line lands. The status list fades with
  each sweep (395.13 to 395.43; 430.74 to 431.04) and comes back with the block, line by line, from 416.15.
- **The feel block** (hud; S11 at F-turn; x 260 to 840). The capsules have about the chip's inner
  margin, 13.5 px (the kit's 24), and their lines stand 14 px after them (the kit's 16), so "enough
  singing for today" ends at x 838, 41.0 px left of the guide's nearest name at F-turn ("fa"; "re" in
  the second version, 43.4; 40.6 rendered, ink to ink); the names dim to ink-2 while a feel block is up. A lit capsule fills as a
  chip (chrome at 90 % behind ground-coloured type, 11:1; the fill over 0.3 s, linear, the type
  switching from ink to ground at half light, so it stands at 3.9:1 or more throughout); unlit it
  is its outline (LEAD-ANSWERS
  129):

  | Line | Type | Place |
  | ---- | ---- | ----- |
  | "How did that feel?" | serif italic 64, ink | baseline 200 (in "Your turn."'s place) |
  | "Easy", "Workable" | capsules, Outfit 600 30, 54 high, 16 px apart | centred y 262: x 260 to 352, 368 to 526 |
  | "Effortful", then "rest before you sing again" | capsule; Outfit 500 30, ink | centred y 326, x 260 to 403; the line 14 px after it, from x 417, on the capsule's baseline, 334 |
  | "Uncomfortable", then "enough singing for today" | capsule; Outfit 500 30, ink | centred y 390, x 260 to 494; the line from x 508, baseline 398 (to x 838, 41 px left of the guide's names at F-turn) |
  | "either way: just listen to the next one" | Outfit 600 32, ink (the instruction) | baseline 455 (12.8 px under the Uncomfortable capsule), with a chrome bracket (vertical) at x 246 from y 300 to 416, joining the two rows above |
  | the doctor lines, full size, seven lines (asked again, glided up 42 px to 474 to 774: see below), each underlined phrase whole on one line: "If hoarseness or discomfort lasts" / "more than a couple of weeks," / "see a doctor (a GP or an ear," / "nose and throat specialist)." / "If it's very painful, or breathing" / "or swallowing is hard," / "get help straight away." | Inter 40, ink-2 until the reading mark lights them, then ink | baselines 516 to 816, 50 apart (24.9 px under "either way"; LEAD-ANSWERS 128 and 129) |

  Until "Uncomfortable?" the stop line and the small doctor lines stand under the answers at
  their second-version places (462, 604), as in the closed block; the doctor lines at full size
  take their place in a wipe by lines (LEAD-ANSWERS 134), top to bottom: its front runs from the
  stop line's top to the last line's foot in 0.4 s; each outgoing line leaves by its alpha (0.1 s,
  linear, no rise) as the front reaches it, and each incoming line lands by its alpha (0.15 s,
  linear) once the front has reached it and every outgoing line within 12 px of its ink is under
  8 %, so no two lines within 12 px stand above 8 % together. Out 401.50 to 401.96, in 401.68 to
  402.10; again 434.00 to 434.46 and 434.18 to 434.60. The first
  time they come in at ink-2, and asked again they come back read, at ink. The last full-size
  line ends at y 824.4: 15.6 px over the floor. Asked again there is no "either way", so once
  landed they glide up 42 px (434.60 to 435.20, power2.inOut) to baselines 474 to 774, closing
  the 68 px it leaves: their first line's ink stands 26 px under the Uncomfortable capsule and
  39.4 px under "enough singing for today", and the last ends at y 783. **Alone through `rest`**
  (408.79 to 412.79; LEAD-ANSWERS 141, item 5; BRIEF: "at full size, alone, for 4 s"): as b39 ends
  everything else clears to the room (408.49 to 408.79, linear: the feel block's layer, the world
  with the guide, and its type layer; the room and the hosts stay); the doctor lines glide to the
  frame's centre at their full size (408.79 to 409.39, power2.inOut: their ink block, x 260 to
  1080 and y 487 to 824, moved by (419.9, -115.5), its centre on (960, 540)), lighting from ink-2
  to ink as they go (0.3 s, linear) and growing to 1.02 about the block's centre, then settle back
  to 1 (409.39 to 412.19, sine.inOut); while scaled their layer is drawn with the frame, not
  composited, and its type laid out for the scale (128). They glide back (412.19 to 412.69) and
  the block comes back round them (412.69 to 412.99, linear), before "Easy" lights (413.11). No
  move crosses anything standing. The reading band is gone (it replaced 133's band there).
  "see a doctor" (line 3) and "get help straight away." (line 7) each get a 2 px chrome
  underline, drawn once the lines stand alone (409.39 to 409.99; 409.89 to 410.49), and again
  in `feel` (436.30 to 436.90; 437.00 to 437.60). The feel block and the full-size doctor lines
  give way to the closed block in the same wipe by lines (LEAD-ANSWERS 134): out 416.00 to 416.48,
  the question first, no rise; in 416.10 ("Your turn.") to 416.62, the stop line and the small
  doctor lines landing over their step down, each line once nothing outgoing stands within 12 px
  of it.

### The recap and the practise cards (S12; F0)

- **The recap chart** `{ 1.12, -70.8, -163.6 }`, sixteen rows: x 310 to 1609, y 150 to 687.6;
  row 33.6, column 179.2, beads r 22.4. On C: (399.6, 670.8), (578.8, 670.8), (758, 435.6),
  (937.2, 435.6), (1116.4, 368.4), (1295.6, 368.4), (1474.8, 435.6); from F♯ 201.6 higher; the
  swapped beads 3 and 4 at (758, 603.6) and (937.2, 603.6).
- **The question** (hud): one line over the chart, serif italic 56, ink, centred x 960, baseline
  116; its ring timer r 24, 16 px after the line's measured end, on its middle (y 96).
  "What stayed the same?" (447.88; x 737 to 1184), "A step or a leap?" (458.37, in the first
  one's place: the first leaves with its answer, 455.58 to 456.20, all of card 1 rising 24 px on
  power2.in as it goes, LEAD-ANSWERS 131, at full alpha for the first 40 % of its leave and then
  fading linearly, as every leave that rises in S12 and S13 does: LEAD-ANSWERS 136), "Is this "Twinkle"?"
  (470.27). The top beads of the line from F♯ end 16 px under it.
- **Card 1**: the six gap numbers, Outfit 600 48, tabular, gold, no plate, each centred between
  its two paired segments: x 489, 668, 848, 1027, 1206, 1385; baselines 587, 469, 352, 318, 285,
  318 (each 26.7 px or more from both segments). "the intervals" serif italic 64, ink, centred
  x 960, baseline 772 (39 px under the rows' foot).
- **Card 2** (LEAD-ANSWERS 131, items 3 and 5): on "first note" (456.60) and "second" (457.43) two
  hollow rings, 2.5 px chrome, their outer edge on the beads' (r 22.4), stand where the pair's
  beads will be; each fills on its note's onset (460.10, 460.85), the bead in and its ring out over
  0.2 s. No question text stands over them (FACTS 92); from the second, the chart moves (below). C at (758, 670.8) and F at
  (937.2, 502.8), plain chrome beads lit as they sound; the gap measure at x 758 from the C bead's top to y 502.8, with its hairline on to the F bead, a 10 px tick at each of the
  four row lines inside it, and its five counted rows lit as five separate cells, 2 px apart on
  screen, from x 758 to the F bead's edge (as group C's cells; 93's "no ticks" is withdrawn). From
  "second" (457.43), as the second ring lands (LEAD-ANSWERS 141, replacing 136's 460.85), the chart
  pushes in to the pair (LEAD-ANSWERS 145, replacing 141's 1.4x): to 3.0x, the pair's centre
  (847.6, 586.8) rising to (960, 484), over 1.4 s (sine.inOut, landed 458.83), so the pair fills
  59 % of the frame's height (C at (691.2, 736.0), F at (1228.8, 232.0), r 67.2; 36.8 px under the
  question's ink, 45.0 under the ring timer, 36.8 over the floor). The rings and every stroke of
  the pair come with it (the rings' 2.5 px at 7.5) and it holds there through the guess and the
  measure, which draws in place; card 2's type stands at its 1.4x sizes, attached to the pushed
  pair (its guess 19.4 x 1.4 px after the F bead's edge, "P4 · 5" and its line 13 x 1.4 px left of
  the measure's ticks; laid out again at each scale, LEAD-ANSWERS 128), from x 326.7 to 1562.7; its
  rows kept inside the chart's box on screen (cut at x 310 and 1609, faded past y 150 and 688);
  after the pair has left it comes back to 1 (470.31 to 471.31, power2.inOut), before Q3's first
  bead (471.80). The places below are at 1x; Tavi's
  "a leap?" Outfit 600 40, ink-2, x 979, baseline 517 (its middle on the F bead's centre; to
  x 1109), an `L.GUESS` underline 12 px under its baseline, its check 16 px after it (x 1125 to
  1149); "P4 · 5" Outfit 600 48, ink, right-aligned x 740, baseline 577; "like "Should auld""
  Outfit 600 30, ink-2, right-aligned x 740, baseline 623 (17 px left of the measure).
- **Card 3**: on "Is" (470.27) seven hollow rings, as card 2's, land together where the swapped
  beads will stand (LEAD-ANSWERS 136), so the chart never stands empty under the question. They
  ride the chart back from 3.0x, cut at its box's sides (x 310 and 1609) as its rows are, so the
  ones outside the box at 3.0x (the first where Merc's keep-out is) come in with it as it returns; each fills on its note's onset (471.80 to 474.80, 0.5 s apart), the bead in and its
  ring out over 0.2 s. The seven swapped beads, plain chrome with a chrome joining line while the question
  is open. On "No:" (478.42) "2 intervals changed" lands, Outfit 600 44, ink, x 340, baseline 250,
  on a plate (its ink box plus 4 px, over the row line at 250.8; "the sizes count too" likewise,
  over the line at 318: LEAD-ANSWERS 131);
  the line and its beads turn dashed (0.3 s linear), with no "?"; the tune's own beads 3 and 4
  come up behind as ghosts at (758, 435.6) and (937.2, 435.6) with their three segments. On
  "intervals" (479.04) the numbers, in chapter 4's stacking: the tune's "+7" (x 668) and "+2"
  (x 1027) Outfit 600 48, ink, baseline 748; under each the swap's, "+2" and "+7", Outfit 600 48,
  ink-2, baseline 800, over an `L.GUESS` underline at y 810 (30 px over the floor). "the sizes
  count too" serif italic 56, ink, x 340, baseline 316 (483.26).
- **The Interval Trainer card** (hud): panel x 130 to 1010, y 96 to 748. It lands whole on
  "Practise" (487.31; the panel and every line in together over 0.2 s from it, so no empty box
  shows: LEAD-ANSWERS 131, 136), its lines not yet said at ink-2, each lighting to ink as he says it (0.3 s);
  the range note and the care line, never said, stay ink-2. Text from x 170:

  | Line | Type | Baseline | Lit |
  | ---- | ---- | -------- | --- |
  | "Practise it." | Outfit 600 40, ink | 150 | 487.31 |
  | "Interval Trainer" (a 2 px chrome rule at y 272, x 170 to 970) | serif italic 96, ink | 250 | 488.60 |
  | (a two-bead glyph, the second higher, x 170 to 210, y 318 to 346) "two notes, the second always higher · sing them back" (FACTS 40) | Outfit 600 32, from x 226; ink-2, its three parts to ink at 489.91, 491.03 and 493.05 | 338 | 489.91 |
  | "FREE" | Mono 500 30, ink-2, to ink | 398 | 494.25 |
  | "mercurypitch.com/pitch-training" (underlined at y 474 from "pitch", x 616 to 943, 496.85) | Outfit 600 52, ink (x 170 to 943), its four parts as said | 458 | 494.82 |
  | "First set your voice range:" / "Settings › Singing Voice Range" | Outfit 500 30, ink-2 | 514, 548 | stays ink-2 |
  | "then tap Interval Trainer" | Outfit 600 32, ink | 594 | 497.20 |
  | "Sore, hoarse or unwell today? Just listen along." / "Sing at about speaking volume, and stop immediately" / "if anything feels uncomfortable." | Inter 30, ink-2 (to x 870) | 652, 686, 720 | stays ink-2 |

  The card reads top to bottom in the order of its steps: the address, the range, the tap. It
  has no first-visit line (FACTS 96).
- **The rest card** (hud): panel x 1034 to 1690, y 96 to 356, 24 px right of the Interval
  Trainer card. It lands whole on "Felt" (498.46; LEAD-ANSWERS 141, as the Interval Trainer card
  does), every line not yet said at ink-2, each lighting to ink as he says it (0.3 s). Text from
  x 1064: 'after "Effortful", "Uncomfortable"' / 'or "Just listen today"' (FACTS 93's condition,
  word for word: LEAD-ANSWERS 131), Outfit 500 30, ink-2, baselines 143.5 and 177.5 (its ink 26 px
  under the panel's top, level with "Practise it.": LEAD-ANSWERS 141, the card's own top padding),
  lit as said (498.89, 499.96; 501.39, 502.27); "Rest today" serif italic 72, 250, lit on "Rest"
  (503.36) (12.9 px under the eyebrow, 15 px over the next line); "Interval Trainer will be here
  when" / "your voice feels comfortable" Outfit 500 30, ink-2 until said (504.86, 506.69),
  baselines 302 and 336 (14 px over the panel's foot).
- **The Leap card** (hud): panel x 1034 to 1690, y 374 to 620, 18 px under the rest card (8 px
  over Merc's keep-out, which starts at y 628; Tavi's starts at x 1700): "For your ear · no
  singing" Outfit 500 30, ink-2, baseline 408 (13 px over the title); "Ear Lab's Leap" serif
  italic 64, ink, 475, on "Ear" (509.88; LEAD-ANSWERS 131); a two-bead glyph (beads r 8 at (1072, 521) and (1090, 509); the upper
  12.9 px from the title) and "two notes: name the interval" Outfit 600 30, ink, from x 1112,
  baseline 530; "mercurypitch.com/ear-lab," / "then tap Shape, then Leap" Outfit 600 30, ink,
  baselines 567 and 601 (14 px under the line above). No "Free:" on this card (FACTS 93).
- **The drift** (`card`): the three cards and their lines move up 14 px together over 1.2 s
  (512.79 to 513.99, sine.inOut), in composited layers; they leave up in turn 514.00 to 514.50,
  the Leap card first and by its alpha alone (LEAD-ANSWERS 100: its glyph's beads are left over
  it), the rest card and the Interval Trainer card rising 24 px on power2.in (LEAD-ANSWERS 131), at
  full alpha for the first 40 % of each leave, then fading linearly (136).

### The tease and the end card (S13, S14)

- **The column** (`L.column`, new; world): 24 rows of 22, x 300 to 660, y 250 to 778 (row lines
  and an outline, each octave's two sides, at ink 24 %, the recap's level, 1 px on screen at any
  size: LEAD-ANSWERS 131; fills as the chart's without the black-key shading: no key is named);
  three chrome beads r 14 on its centre line, x 480, at y 778, 514 and 250. The first octave is its
  lower twelve rows (y 514 to 778), in from 514.60 to 515.30 (0.7 s, power2.out; drawn in S12
  from 514.60, so the carried beads fly into it). Right of it a 2 px chrome bracket
  (vertical) at x 684 from y 778 to y 514, with "an octave · 12" Outfit 600 36, ink, x 704,
  baseline 658 (516.10). The second octave is a copy of the first (its rows and its top bead)
  that rises 264 px out of it (518.77 to 519.17, power2.out); the bracket grows to y 250 (519.17
  to 519.50) and its label switches to "2 octaves" Outfit 600 40, ink, x 704, baseline 526
  (519.57). **The middle half**: rows 6 to 17 (y 646 to 382) lit as twelve separate row bands,
  4 px apart on screen, chrome 18 % (group C's counted cells: LEAD-ANSWERS 131), not one slab, the
  row lines between them out while they are lit; the six rows at each end at 60 % of their rest. The top bead's echo ring
  reaches r 28.
- **The words beside it** (hud): the kicker "NEXT TIME" (515.44) leaves with the tease line
  (519.80 to 520.10, both rising 24 px on power2.in: LEAD-ANSWERS 131, at full alpha for the first
  40 % of the leave, then fading linearly: 136), so the end card's lockup lands on ground nothing has stood on since. The
  tease line "Books often give a voice type two octaves." Outfit 600 44, ink, x 780, baseline 330
  (to x 1610); the hook serif italic 60, ink, x 780, "Why is your comfortable middle" baseline 330
  (to x 1463) and "worth more than your highest note?" baseline 410 (to x 1546), 96 px right of
  the bracket. The hook stands whole for 1.0 s after "note?" ends (524.04 to 525.04: LEAD-ANSWERS
  131 gave the `end` sting a 1.3 s gap) and leaves up fast over the last 0.3 s of the scene
  (525.04 to 525.34), rising 24 px on power2.in, whole to 525.16 and then fading linearly
  (LEAD-ANSWERS 136); when the final voices re-time the film, the hook
  holds through that beat and still leaves over the scene's last 0.3 s.
- **The end card** (S14): the column on `x' = 1425 + 0.45 x`, `y' = 37.5 + 0.45 y`, so x 1560 to
  1722, y 150 to 388, its bracket and label gone, its row lines and outline at 24 % (20 % or more
  on the end card: LEAD-ANSWERS 131) and 1 px on screen; the lockup (`assets/brand/lockup-horizontal.svg`)
  at x 120 to 574, y 80 to 180; "mercurypitch.com/pitch-training" Outfit 600 72, ink, x 120,
  baseline 320 (x 120 to 1191); "Interval Trainer and Leap are free" Outfit 500 44, ink, x 120,
  baseline 395 (to x 777). No first-visit line. **Clear zone**: x 80 to 1100, y 460 to 880: no
  type, no drawing and no glow; only the room's floor line (y 840) runs through it, as in every
  frame with a host. F-end: the room and the column ride a 3 % push about (960, 540); the type is
  frame-fixed.

## Framings

| Framing | s | ox | oy | About | Used | What it holds (screen px) |
| ------- | - | -- | -- | ----- | ---- | ------------------------- |
| F0 | 1 | 0 | 0 | - | most shots | the world as drawn |
| F-lift | 1.2 | -184 | -104 | world (920, 520) | 14.40 to 39.90 | the cold open's rows x 224 to 1616, y 232 to 808; the line on C (320, 790), (512, 790), (704, 538), (896, 538), (1088, 466), (1280, 466), (1472, 538), r 24; from F♯ 216 higher; the "?" at (1532, 346); Merc's keep-out ends at x 210 and Tavi's starts at x 1700, both only below y 628 |
| F-tease | 0.98622 | 25.56 | 1.14 | - | 0.00 to 0.60 | frame 0 (LEAD-ANSWERS 141): this film's F0 figure on Lesson 5's last tease frame's pixels (its film at 563.45): the beads at x 439.8 + 157.8 i, the "?" at (1452.9, 342.1); fitted to the seven beads, rings and "?" on both films' renders |
| F-bead | 2.4 | -48 | -816 | world (420, 565) to screen (960, 540) | 40.45 | the first bead at the frame's centre, its own layer r 1200: the pass's sphere, by then the field |
| F-start | 1.5 | -300 | -215 | world (420, 610) to screen (330, 700) | 44.30 to 44.60 | the promise's seven beads, (330, 700) to (1770, 385), r 30; world x 200 to 1480, y 143 to 863 in frame |
| F-shape | 1.03 | -28.8 | -13.8 | world (960, 460) | 98.86 to 99.18 | a slow push (LEAD-ANSWERS 141 item 2): chapter 1's chart 3 % closer about its middle; rows x 243 to 1677, y 141 to 734; the marks' baseline 781 |
| F-two | 1.12 | -79.8 | -51.54 | world (665, 429.5) | 135.56 to 137.62 | the two bands 12 % closer, about their centre (LEAD-ANSWERS 115): band 1's first bead at (245.0, 344.7), its last at (1051.4, 168.3); the specimen's rows x 1242 to 1802, y 117 to 654 |
| F-up | 0.94 | 51.6 | 44.76 | world (860, 746) | 183.98 to 198.64 | chapter 3's pull with the slide up four (LEAD-ANSWERS 141 item 3), about the strips' middle: the rows x 315 to 1405, y 181 to 660; the letters strip 3 px lower, the numbers 3 px higher, on their frame-fixed pills |
| F-down | 1.06 | -51.6 | -44.76 | world (860, 746) | 200.09 to 201.01 | chapter 3's push with the slide down seven: the rows x 245 to 1475, y 109 to 649; the numbers' baseline 819, 21 px over the floor |
| F-swap | 1.08 | -68.8 | -65.6 | world (860, 820) | 255.11 to 255.46 | a slow zoom (LEAD-ANSWERS 124): the chart 8 % closer, its strips' foot where it was (LEAD-ANSWERS 115); rows x 234 to 1486, y 123 to 642 |
| F-gap | 1.27 | -216 | -213.3 | world (800, 790) | 257.26 to 268.63 | the gap row 27 % closer, the close shot of the two traded gaps from b22 (LEAD-ANSWERS 124, 141; 1.27, not 1.3, so its type stands inside the 54 px action-safe margin: 126): the tune's six numbers x 343 to 1359 at 61 px, the swap's two under them, the line's beads x 241 to 1460; the predict over them (§ Chapter 4) |
| F-bracket | 1.3 | -36.6 | -192 | world (122, 640) | 311.40 to 311.70 | the C-to-G bracket closer (LEAD-ANSWERS 141): the ladder's outermost count held at x 122; the ruler at x 364, y 375 to 689 (its C row at y 689); "5 letters: a fifth" and "7 semitones: perfect" from x 1237, to x 1717; "P5 · 7" to x 330, baseline 332 |
| F-settle | 1.03 | -25.2 | -13.5 | world (840, 450) | 381.20 to 382.50 | S10's slow push of 3 % about F-turn's own point (LEAD-ANSWERS 141, item 2): the guide 3 % closer, the care block frame-fixed |
| F-turn | 1.2 | -168 | -90 | world (840, 450) | 383.70 to 384.23, 396.23 to 419.84, 431.84 to 442.66 | the guide x 1032 to 1800, y 150 to 524; its lines at baselines 581, 638 and 684 |
| F-sing | 1.5 | -650 | -170 | world (1300, 340) | 389.03 to 395.43, 424.64 to 431.04 | the viewer's lines (LEAD-ANSWERS 129): the guide x 850 to 1810, y 130 to 598; its names from x 659 (23 px right of the closed block's strip); the counter's "7" to x 1798; its lines at baselines 668.5, 740.5 and 797.5; the guide and its lines 1151 x 742 (60 % of the width, 83 % of the height above the caption band) |
| F-end | 1.03 | -28.8 | -16.2 | world (960, 540) | 531.54 | a slow zoom (LEAD-ANSWERS 124: at 3 % no layer parts that you can see): the room and the column 3 % closer |

## Camera moves

Each changes framing on one curve (`s`, `ox`, `oy` together); every move is a push or a pull, so
the layers part. Outside these the camera is still. Object moves are in STORYBOARD's camera plan,
in brackets.

| Time | Move | From | To | Ease | Returns |
| ---- | ---- | ---- | -- | ---- | ------- |
| 0.60-3.60 | settle (a slow push, 1.4 %), the layers at the turn's rates | F-tease | F0 | sine.inOut | lands on the tune's seventh note (LEAD-ANSWERS 141: frame 0 on Lesson 5's pixels) |
| 12.20-14.40 | push | F0 | F-lift | power2.inOut | does not: it goes on into the bead |
| 39.90-40.45 | through the first bead | F-lift | F-bead | log scale (the bead's progress), eased in from rest over 0.12 s | does not: the bead becomes the title bead (0.55 s, LEAD-ANSWERS 141: the field holds 0.25 s to the cut) |
| 40.70 | cut | - | the title's own zoom | - | |
| 44.30 | cut | - | F-start | - | the bead in flight (§ The cuts) |
| 44.60-52.40 | pull | F-start | F0 | sine.inOut | does not: F0 is where the film lives |
| 83.39-98.86 | slow push, the layers at the turn's rates | F0 | F-shape | steady (`L.steady(15.48)`) | 99.18-103.45 (LEAD-ANSWERS 141 item 2) |
| 99.18-103.45 | slow pull, the layers at the turn's rates | F-shape | F0 | steady (`L.steady(4.27)`) | (its return, landed as the trace starts) |
| 127.56-135.56 | push, the layers at the turn's rates | F0 | F-two | steady (`L.steady(8)`) | push-and-return 1 |
| 137.62-138.82 | pull | F-two | F0 | power2.inOut | (1's return) |
| 182.63-183.98 | pull with the slide up four, the layers at the turn's rates | F0 | F-up | power2.inOut | (LEAD-ANSWERS 141 item 3: from "slide" to the slide's landing) |
| 198.64-200.09 | push with the slide down seven, the layers at the turn's rates | F-up | F-down | power2.inOut | (from the slide's travel to its landing) |
| 201.01-205.01 | slow pull, the layers at the turn's rates | F-down | F0 | steady (`L.steady(4)`) | over `line-a`, landed before "transposing" (205.68) |
| 246.51-255.11 | slow zoom | F0 | F-swap | steady (`L.steady(8.6)`) | push-and-return 2 |
| 255.46-257.26 | push, the layers at the turn's rates | F-swap | F-gap | power2.inOut | 268.63 (LEAD-ANSWERS 141: no pull at 255.15; 124's push at 264.63 moved here) |
| 268.63-269.23 | pull, the same rates | F-gap | F0 | power2.inOut | (2's return, before the lift) |
| 297.47-311.40 | push, the layers at the turn's rates | F0 | F-bracket | steady (`L.steady`) | 311.70 (LEAD-ANSWERS 141) |
| 311.70-315.25 | pull, the same rates | F-bracket | F0 | sine.inOut | (its return, before the rise on "By") |
| 374.94-381.20 | slow push, 3 %, the turn's rates | F0 | F-settle | steady (`L.steady`) | goes on into F-turn (LEAD-ANSWERS 141, item 2) |
| 382.50-383.70 | push | F-settle | F-turn | power2.inOut | by the matched cut at `recap` (442.66) |
| 384.23-389.03 | push | F-turn | F-sing | sine.inOut | 395.43-396.23 |
| 395.43-396.23 | pull | F-sing | F-turn | power2.inOut | (its return) |
| 419.84-424.64 | push | F-turn | F-sing | sine.inOut | 431.04-431.84 |
| 431.04-431.84 | pull | F-sing | F-turn | power2.inOut | (its return; F-turn to the cut) |

The turn's moves (382.50 to 431.84; LEAD-ANSWERS 129) part the room's layers at their own rates,
built in S10 and S11 (the kit's rig has one far rate): the far glows k 0.15 (1.03 at F-turn; the
kit leaves them still), the staves k 0.5 (1.1; the kit's far layer 0.25), the bokeh and the dust
the kit's near k 1.6 (1.32), and the floor k 1.5 about its horizon (1.3; the kit leaves it in
screen space with the hosts, so its line stays at y 840 and its sheen and ends spread). Each
layer's transform is carried move by move; the last pull (431.04 to 431.84) hands back the kit's
own F-turn (the staves 0.25, the glows and the floor at rest), which S12's `L.roomCut` takes over.
| 525.34-531.54 | slow zoom | F0 | F-end | sine.inOut | the film ends |

The slow moves (the kit pass, LEAD-ANSWERS 124 and 132). The room's bokeh stands 2 to 6 levels
over the ground, so under a slow move the kit's near layer (`L.SLOW_K`, 2.5) parts nothing you can
see. S6's push and its return (127.56 to 138.82) take the turn's per-layer rates, built in S6 as
S10 and S11 build them: the far glows k 0.15 (1.018 at F-two), the staves k 0.5 (1.06), the bokeh
and the dust k 1.6 (1.19), the floor k 1.5 about its horizon (1.18), the chart 1.12; at F0 every
layer is the kit's. The 8 % move to F-swap and the 3 % move to F-end are slow zooms (124 named the
first; at 3 % no rate would part the layers visibly). The other pushes part the room at the kit's
rates or the turn's.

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
  5. **The kicker** reads "FIND YOUR PITCH · LESSON 06", where Lesson 5's last frame has none
     (its render at 542.0 s, measured by the kit step).
- **The hook's type**: `L.TEASE.HOOK`, the two lines Lesson 5 ended on, at its baselines 130 and
  200.
- **Chapter cards**: `L.chapterCard(hud, { num, title, baseline: 480, tIn, tOut })` with the
  title at 140 px and the numeral at 250 px for all five; "Sing it" with no numeral at 170 px. In
  from tIn, rising 40 px (0.85 s, expo.out), its alpha linear over 0.35 s (LEAD-ANSWERS 116 and
  121: the eased fade was 95 % in by 0.22 s); out up fast from tOut (0.38 s, power3.in).
- **Title (S2)**: Lesson 4's and 5's `s02-title`: the staff (bottom line y 696, 28 px apart), the
  bead's rest (1060, 640) on the middle line, the 4 % zoom, the five chimes' notes at x 560, 760,
  960, 1160, 1360. The title in two sizes, both chrome serif italic, centred: "Intervals" 170 px,
  baseline 330, and "the distance between notes" 84 px, baseline 440 (about 870 px wide); kicker
  "LESSON 06" above (Mono 500 30, baseline 150); "Find Your Pitch" Outfit 48, baseline 510, 74 px
  over the staff's top line. Two things are this film's (LEAD-ANSWERS 104 and 107): it opens by
  shrinking the pass's own sphere onto the bead (40.70 to 41.16, the field's own curves; no flat
  disc), and at the exit only the type leaves up: the five notes stay on the staff, bobbing, and
  fade with it (43.42 to 44.02).
- **The entrances, the hops, the exit, the end card's moves**: Lesson 5's, at this film's cues (§
  Shared formulas).
- **End card (S14)**: Lesson 5's `s15-end` wipe and timing pattern, this film's words.

## The cuts

- **S1 to S2 (40.70).** The same full-frame field on both sides, the pass's sphere at r 1200
  (`L.approach.sphere`, LEAD-ANSWERS 104, at `L.field`'s values: chrome over the ground
  at 17 % at the centre falling to 8 % at the corners, Lesson 2's 75 % and 35 % at
  `L.FIELD.level` 0.23, so the frame's mean luma peaks about 40 and the field falls from the title
  with no grey flash: LEAD-ANSWERS 92; breathing 2 % from film time). No hosts
  (out by 39.95), no type (the hook's lines leave up fast 39.65 to 39.95, the statements and the
  pills fade 39.60 to 39.90; the rest of the answer under the bead's light, covered by 40.45: the
  field holds 40.45 to the cut, LEAD-ANSWERS 141). S2
  shrinks the same sphere back onto the title bead (40.70 to 41.16).
- **S2 to S3 (44.30).** The bead in flight on one curve both scenes compute from film time
  (`L.TITLE.flight`, re-aimed): lifting off its rest at 43.42 (`title` + 2.72), a cubic from the
  rest (z-mapped) through (1060, 300) and (560, 480) to (330, 700), sine.out, landing at 44.42 and
  growing from the title bead's r 22 to the first bead's r 30 (r 20 at F-start's 1.5) over its
  last 0.3 s **(provisional: the lab confirms the flight clears the fading staff)**. At 44.30 the
  chart is at P0 under F-start, rows only, at full since 43.42, their left edge feathered (§ The
  promise): they come up 43.12 to 43.42 (linear) as the title's type leaves, and the title's five
  notes stand on the staff and fade with it to 44.02, so the flight never crosses an empty frame
  (LEAD-ANSWERS 92 and 107); no hosts.
- **S3 to S4 (53.77).** F0 (the pull landed at 52.40). The chart at P0 with the line on C; the
  promise's three labels and the second start gone (53.50). Tavi at (1800, 840), 300, landed
  (53.19), turned to the frame's left; Merc at (110, 840), 300, landed with her (LEAD-ANSWERS 141:
  his stand-in from 53.50, § The recall). m-orange and Merc's stand-in (chunk s05, pass frames
  1412 to 1413) span the cut.
- **S4 to S5 (70.98, group A to B).** F0. The chart's rows at P0; the staircase on D, three stairs
  lit, the house lit, its names and letters; the heading and the four chips. Hosts at Corners. S5
  dims the stairs (their unlit blocks and the rows to 25 %, their lit blocks, rims and treads to
  10 %, the treads of stairs 2 to 4, which cross the title, to 0 under the card: LEAD-ANSWERS 121
  and 123) and hides every label from 71.13 (to 71.33).
- **S5 to S6 (110.13).** F0. The chart at P1 with the line on C, its six contour marks, "contour:
  which way", "higher" and its arrow, "one row = one semitone" and its bracket, "how far?" and the
  leap's measure. Hosts at Corners. S6 dims the drawing and hides the labels from 110.28 (to 110.48).
- **S6 to S7 (164.50).** F0. The two bands with their fourteen beads, syllables and thirteen
  numbers; chips "step" and "leap", "same"; the specimen with the leap's pair, its measure and
  the ladder C (D E F) G; the tally. Hosts at Small. S7 dims the drawing (its lines, beads and link to 10 %, the
  specimen's measure and its ticks to 0 under the card: LEAD-ANSWERS 121) and hides the labels from
  164.65 (to 164.85).
- **S7 to S8 (224.21, group B to C).** F0. The chart at P7, seventeen rows, the line on C; the
  three strips at 48 px (letters, do-re-mi, numbers); the ghost gone (it left as the line came
  home, 219.00); the names switch, "Do-re-mi" lit; "transpose" and its definition; "the names
  move with home (Lesson 4)". Hosts at Small.
- **S8 to S9 (292.83).** F0. The mix-up card, complete: five rows, two miniatures, the keys. Hosts
  at Small. S9 dims the miniatures and the keys and hides the words from 292.98 (to 293.18); from
  under the card's exit (294.70) miniature 1 comes back up, and on `o11` grows back into the chart
  at P5a, its moved line fading, while the rest leaves.
- **S9 to S10 (353.64, group C to D).** F0. The chart at P5c, thirteen rows, the octave's pair with
  its measure and two labels; the board with three rows. Hosts at Corners (grown at 348.40).
- **S10 to S11 (384.23).** F-turn on both sides (the push landed at 383.70): the guide with its
  amber path from D, the names, the two voices' lines, "Nothing listens"; on the left the closed
  block, a narrow strip: "Your turn.", the status list, the stop line and the small doctor lines
  at their first-version places. The room's layers at the turn's rates (§ Camera moves). Hosts at
  Corners. Nothing changes at the cut but the scene.
- **S11 to S12 (442.66, group D to E), a matched cut.** S11 ends at F-turn; S12 starts at F0. The
  guide's empty rows on the same screen pixels: x 1032 to 1800, y 150 to 524, thirteen rows of
  28.8; **the rows' 1 px lines at ink 24 %** (2.0:1 on the ground; their fills as before, 2.5 %),
  risen from 6 % as the marks fade (442.10 to 442.40, linear; LEAD-ANSWERS 129), and **each on one
  whole pixel row**, the same on both sides (`L.RECAP.CUT_ROWS`: y 524, 495, 466, 437, 409, 380, 351,
  322, 293, 265, 236, 207, 178, the bottom line first; LEAD-ANSWERS 133): S11 moves them there as they
  rise, S12 starts there and eases them onto its glide (rendered: median 1.98:1 in S11's last
  frame and 1.99:1 in S12's first, least 1.96 and 1.95; before, 1.82 and 1.73, least 1.46 and 1.51), so the rows carry
  visibly across the cut: S12's first frame matches them; every other mark of the turn gone by
  442.40 (they fade 442.10 to 442.40), and the doctor lines' fade (442.30 to 442.65) ending on
  the cut. The room's layers at the kit's own F-turn (§ Camera moves). Only the room changes, crossfading from
  F-turn's layers to rest over 0.3 s (`L.roomCut`). From 442.80 the rows grow from 28.8 to 33.6 px
  about their top edge while their ends move to x 310 and 1609, becoming the recap chart's upper
  thirteen rows (y 150 to 587; 1.2 s, power2.inOut), and the three rows under them fade in (to y
  688) before the line on C draws (445.01 to 445.60).
- **S12 to S13 (515.13).** The Leap card's two glyph beads in flight on one curve both scenes
  compute from film time: from (1072, 507) and (1090, 495), where the drift left them, at 514.20,
  growing from r 8 to r 14 (from 514.285, when the Leap card's title has gone; 0.215 s,
  power2.inOut), each never larger than (gap - 4) / 2, the gap their centres' distance, so they
  never touch (LEAD-ANSWERS 136: 4 px apart from 514.37, r 14 from 514.60, when the gap reaches
  32 px), and glowing (their halo full by 514.50, gone over
  the 0.3 s before they land: LEAD-ANSWERS 131), to the column's (480, 778) and (480, 514) at
  515.80 (power2.inOut), each a cubic bowed 40 px down. The column's first octave of rows comes in
  under them from 514.60 (0.7 s, power2.out) at its lines' 24 %, the same film-time curve in both
  scenes. The cards and their panels are gone by 514.50, when the beads
  are still at about x 1039, inside the Leap card's own place; they cross the Interval Trainer
  card's place after it has gone and pass no type. They start 92 px left of Merc's keep-out
  (x 1190) and above it, and move away from it. Merc at (1290, 840) since 486.88, Tavi at
  (1800, 840).
- **S13 to S14 (525.34; `end` 0.9 s later than v2.1's 524.44: LEAD-ANSWERS 131).** The column in
  flight on its shrink (525.03 to 526.23, power2.inOut) from its place to the end card's box,
  computed from film time on both sides, keeping its speed across the cut; its bracket and label
  fading (525.03 to 525.43); the hook leaving up fast (525.04 to 525.34), gone at the cut. In
  flight the column is 105 px from the lockup as its wipe starts (525.49) and 167 px from the
  address as it lands (525.89). Merc (1290, 840) and Tavi (1800, 840) at 300, both beginning their
  moves at 525.39. Until the passes' s13 and s14 chunks are rendered on this clock, S14 shows them
  0.9 s late (its tags' data-merc-lead) and S13 holds each chunk's last frame (524.50) to the cut.

## Provisional values (each confirmed in a lab still, then unmarked)

- The measured type (this file's header): the kit's `WIDTHS.md` renders every string the board
  measures and confirms its width and ink in pixels. The script's tightest, the first to check:
  7h's letter "A" at the peak of its pulse (12.2 px from bead 1); type inside its own chip,
  capsule or panel (12.3 to 13.0 px: the chips "interval" and "leap", the staircase's names, the
  pills, the feel capsules, the Leap card); the care block's lines at F0 (12.3 to 12.9 px); 11e's
  "either way" under the Uncomfortable capsule (12.8 px); the guide's "mi" and "fa" at F0
  (12.5 px); the mix-up card's lines inside a row (12.9 px: the better idea under its eyebrow; rows
  1 and 2, 15.5 and 15.9 px since 1b and 2b moved down 3 px); the kind line by the dashed
  rings (12.7 px); the Leap card's title by its glyph and eyebrow (12.9, 13.0 px).
- The bead's flight S2 to S3; the first bead's approach (1k), against Lesson 5's `kit-hook` lab.
- The lift's light (10 units up, 15 % brighter, the rows at 40 %, the hover's 5-unit bob): the
  lab shows the line reading as off the chart, at F-lift and at P7 (LEAD-ANSWERS 69).
- The gold of a lit segment against chrome (a segment 5 units wide with its glow): told from the
  chrome line by a viewer with each colour-vision deficiency (the colour gate), and from the lit
  blue beads.
- The strips at 48 px and the syllables at 30 px on a phone (LEAD-ANSWERS 47): judged on the
  component rounds' stills.
- The travelling numbers in chapter 2 (6g, 6h): each seen the whole way on its route (LEAD-ANSWERS
  77); whether it reads as one number going to its gap is judged on the kit's clip. The landing
  sweep is not affected (a move is not a landing).
