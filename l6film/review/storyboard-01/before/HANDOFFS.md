# Handoffs v1: exact frames where one scene meets the next

The last frame of scene N and the first frame of scene N+1 show every carried object on the same
pixels (within 2 px). Values marked **(provisional)** are starting values the builders on either
side confirm in a lab still; this file is then updated and the mark removed before either scene is
built further. Unmarked values follow from the formulas below and are fixed now. Times are the
board clock's (STORYBOARD, header): the scratch clock, frozen in `tools/board-cues.json`. They are
orientation only, since every scene computes its times from cues and words.

Type widths are estimates until a lab still measures them: Outfit and Inter about 0.5 em a
character, JetBrains Mono 0.6 em plus .18 em tracking, Instrument Serif italic about 0.4 em. Every
clearance below that rests on a width says so by giving the width.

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
- **Matched cut.** Two pushes end on a cut instead of a pull: `sing-d` to `recap` (F-turn, 442.66)
  is the only one that changes framing at the cut; the cut at `sing-d` (384.23) has F-turn on both
  sides. The scene after a matched cut starts at F0 and draws each carried object at the screen
  pixels the framing gave it; the room crossfades from the outgoing framing's layers to rest over
  0.3 s (`L.roomCut`), so only the faint room changes at the cut.
- **Object move.** A move in brackets on STORYBOARD's camera plan moves the object's own
  coordinates (the tune chart's `place`); `s`, `ox`, `oy` and the room stay as they are.
- **World or frame.** A label that names a part of a drawing is a world label (mid layer, in the
  drawing's group): it rides every camera move and every object move and scales with it, so its
  size is given in the drawing's own units. Kickers, chapter cards, pills, ring timers, the hook,
  the mix-up card, the anchor board, the recap panel, the practise cards, the care block and the
  feel block are frame-fixed (`hud`) and never move with the camera.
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
  300 (Merc at (110, 840): x 229.3 at most, measured in Lesson 5) and about 32 px at 240. The
  chart's faint rows are the one thing that may pass behind a host: they are masked round each
  host in screen space (clear within 20 px of the body, back to full over the next 60 px,
  `L.TEASE.MASK`).
- **The floor** is the room's, y 840, full width, with each host's reflection at 16 %, whenever a
  host is on screen. **No type within 12 px of it**: no baseline with descenders below y 820, no
  cap top between y 828 and 852, in any framing.
- **Entrances and moves.** Two leaps, Lesson 4's `leap` (crouch 0.15 s off frame, 0.43 s in the
  air, carried in from 300 px beyond the edge): Tavi from the right, starting 1.38 s before `b4a`
  (52.39; in the air 52.54 to 52.97, settled 53.19); Merc from the left, starting 1.38 s before
  `b5` (58.65; in the air 58.80 to 59.23, settled 59.45). One exit pair: both slide 360 px outward
  over `hook` + 0.00 to + 0.45 (39.50 to 39.95, power2.in). Merc's two hops, in `break`: (110, 840)
  to (700, 840) from `break` + 0.60 (485.70), and on to (1290, 840) from 0.65 s later (486.35;
  landed 486.88), each carried 590 px through its 0.41 s in the air (power1.in); nothing is drawn
  below y 300 between x 0 and 1400 while he is in the air. A size change in place eases over 0.7 s
  (power2.inOut) about the feet point: to Small on `o6` (112.48 to 113.18), back to Corners on
  `b32`'s "octave:" (348.28 + 0.12 to + 0.82), to End from `end` + 0.05 (Tavi hops 190 px left).
- **Text and marks** fade in over 0.2 s from their word and out over 0.2 s unless a row says
  otherwise; **every fade shorter than 0.3 s is linear** (an eased short fade reads as a pop). "Up
  fast" is 0.3 s, power3.in, rising 16 px. No two separate labels land within 0.4 s (STORYBOARD §
  Type, Staging). Counted pulses as STORYBOARD § Type, each about its label's left baseline. Ring
  timers, pills, chips, tags, brackets, arrows, checks and guesses are Lesson 5's
  `assets/lib/marks.js`.
- **Plates.** A label that must sit over a stroke gets a plate: its text box plus 4 px each side,
  ground `#0d1117` at 100 %, no outline. Only two things in this film need one: the seven "≠"
  (S1) and the gap numbers of recap card 1. Everything else is placed 12 px or more from every
  stroke instead.
- **Moving type.** Type that moves slower than about 60 px a second (the promise's three labels
  on the pull, the practise cards' drift, any line leaving "up fast" in its slow start) is drawn in
  its own composited layer and moved by a CSS transform at sub-pixel positions (Lesson 5's
  `subLayer`), never by SVG attributes.
- **Captions.** Everything essential above y 896; the care block and the feel block above y 828.

## World (F0, `s = 1`)

### The tune chart

One object, `L.tuneChart` (new; the kit step builds it from Lesson 5's `L.tease`). It is drawn in
**chart units** and placed by `place = { s, dx, dy }`: `x' = s x + dx`, `y' = s y + dy`, the same
`s` both ways, so an object move never changes the line's shape. At `{ 1, 0, 0 }` the chart is
Lesson 5's tease figure, pixel for pixel.

- **Units** (Lesson 5's `L.TEASE`): bead i (0 to 6) at `X(i) = 420 + 160 i`; semitone row k (C4 =
  0) centred `Y(k) = 745 - 30 k`, 30 units tall; rows from x 340 to 1500; beads r 20. A crotchet
  is one column (160); the line's last note, a minim, is a bead like the rest.
- **Rows**: fill ink 2.5 %, the black-key rows (k = 1, 3, 6, 8, 10, 13, 15, and -2) ink 6 %; a
  1-unit line at ink 6 % under each. Rows are ground, not strokes: a label may sit on them. Which
  rows show is the scene's (`rows: [kLo, kHi]`): sixteen (0 to 15, the cold open's), nineteen (-3
  to 15, S7), ten (0 to 9, a band) or thirteen (-3 to 9, the octave).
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
- **A bead's states.** *Outline*: a 2-unit chrome `#c3ccd6` ring, r 19, Lesson 5's unlit bead
  (frame 0 only). *Chrome*: a filled chrome bead, r 20 (`L.bead`), a note of the tune. *Lit*: blue
  `#58a6ff` fill with a halo r 36 at 18 % while Merc sings it (orange `#ff7448` for Tavi), up over
  0.2 s linear on the note's onset and back to chrome over 0.3 s linear from its end, with one
  echo ring at the onset. *Ghost*: a 2-unit chrome ring at 35 %, where the line was. *Dashed*:
  `L.GUESS` (ink-2, 3 units, dash 7 6), Tavi's guess and the contrast case.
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
  | S7 visit, A to E | +7 | 217.53-217.68 | 217.68-218.08 | 218.08-218.23 |
  | S7 visit, E to C | -4 | 218.40-218.55 | 218.55-218.95 | 218.95-219.10 |
  | S8 replay, C to F♯ | +6 | 269.27-269.42 | 269.42-269.92 | 269.92-270.07 |
  | S11 the path, D to F | +3 | 418.31-418.51 | 418.51-419.11 | 419.11-419.31 |
  | S12 card 1, a copy to F♯ | +6 | 446.16-446.31 | 446.31-446.81 | 446.81-446.96 |

  In S7's first slide the line hovers, lifted, from 180.65 to 182.62 while Merc says "the line off
  the chart, and": the shadow breathes 2 units (an accent). The three quick slides (S7's visits,
  S8, S12) use 0.15 s for *off* and *settle*, both linear.
- **Strips** under the rows, in chart units below the lowest row's foot `yF`: the scene says which
  it shows. A *names* strip holds one label under each bead (centred on `X(i)`); a *gaps* strip
  holds one between each pair (centred on `X(i) + 80`).
- **The gap measure** (S5, S9, S12; `L.gapMeasure`): a chrome 2-unit vertical line at the lower
  bead's column, from that bead's top to the upper bead's row centre, with a 10-unit tick at each
  row line it crosses and a 1.5-unit level hairline from its top to the upper bead's edge. It
  grows from the lower bead. Its rows light chrome 18 % one by one when a row says "counted".

### The cold open (S1; chart at `{ 1, 0, 0 }`, sixteen rows, y 280 to 760)

- **Frame 0** is Lesson 5's S14 figure on its own pixels (§ Carried from Lesson 5): the rows; seven
  outline beads on C at (420, 745), (580, 745), (740, 535), (900, 535), (1060, 475), (1220, 475),
  (1380, 535); the dashed copy six rows up at (420, 565), (580, 565), (740, 355), (900, 355),
  (1060, 295), (1220, 295), (1380, 355); its "?" Outfit 600 64, ink-2, x 1430, baseline 375.
  No joining line, no arrows, no type but the kicker. Hosts at Corners.
- **The arrows** (1b): Lesson 5's seven, 1.5 px chrome at 40 %, head 8, from each bead's top
  (y - 24) to its copy's bottom (y - 180 + 26), rising 0.08 s apart from "move" (5.53), 0.4 s
  each. They stay through the lift, under the line, as the rails it slides along; from 24.12 each
  runs from a ghost bead to the moved bead above it.
- **"+6 semitones"**: Outfit 600 36, ink, x 1424, baseline 455 (about x 1424 to 1640): 24 px right
  of arrow 7 and of bead 7's path (x 1360 to 1400), 54 px under the "?". At F-lift: x 1525 to
  1784, baseline 442, 43 px.
- **The statement slot** (world, in the chart group): x 352; line A baseline 345, line B baseline
  395; Outfit 600 36. Line A holds "a different tune?" (ink-2, with an `L.GUESS` underline at
  y 356 from x 352 to 658; 10.88 to 22.92), then "no note the same" (ink, from 29.43; to x 640).
  Line B holds "every gap the same" (ink, from 37.59; to x 676). The moved line's leap, from
  (580, 565) to (740, 355), passes x 709 at line B's baseline, 33 px right of its end; bead 3's
  edge (x 720) is 62 px right of line A's longest text. At F-lift the slot is x 238, baselines 310 and 370, 43 px.
- **Pills** (hud, at F-lift): Outfit 600 32 in chrome capsules 52 high. "Some of the notes" x 680
  to 1000, centred y 650; "The gaps between the notes" x 680 to 1144, centred y 716; the ring
  timer at (1040, 650), r 18; the check outside pill 2's left end. At F-lift the line on C (later
  its ghost) runs from (512, 790) to (704, 538): x 639 at y 624 and x 549 at y 742, so 41 px or
  more left of both pills; beads 3 and 4 end at y 562, 62 px above pill 1.
- **The "≠"** (1h): Outfit 600 30 (world), ink, one on each arrow's middle, each on a plate; they
  land left to right 0.06 s apart from "Not" (28.59).
- **The hook** (hud): Lesson 5's own type and places (`L.TEASE.HOOK`): serif italic 60, ink,
  centred x 960, 'Why can you start "Twinkle, Twinkle" on any note' baseline 130 (about x 384 to
  1536) and "and it is still the same tune?" baseline 200 (about x 600 to 1320; no descenders).
  At F-lift the rows' top is y 232 and the moved line's highest beads end at y 226: 26 px under
  line 2's baseline.
- **The gold pairs** (1j): segment g of the ghost and segment g of the moved line light gold
  together, g = 1 to 6, 0.1 s apart from "gaps:" (36.98), and stay lit.
- **The first bead** (1k): the moved line's bead 1, world (420, 565), chrome; at F-lift screen
  (320, 574), r 24. On "any note" (33.51) the ghost's first bead and then (33.79) this one scale
  1.2 with an echo ring. The approach, 39.90 to 40.60 (`hook` + 0.40 to + 1.10): the bead itself,
  in its own screen layer, grows from r 24 to r 1200 in log scale, crisp to r 300 and then
  defocusing (60 px of blur by r 900), dimmed to 62 % by r 500, its place eased to the frame's
  centre; the camera reaches F-bead with it; the field (`L.field`) comes up over the last 0.25 s
  and breathes to the cut. Lesson 5's approach, on this film's bead.

### The promise (S3; chart at P0 `{ 1, 0, -135 }`, sixteen rows, y 145 to 625)

- The line on C: beads (420, 610), (580, 610), (740, 400), (900, 400), (1060, 340), (1220, 340),
  (1380, 400). The title's bead lands on bead 1 (screen (640, 600) at F-start) at 44.42 and turns
  from the title's chrome to the bead's; beads 2 to 7 and the joining line draw left to right,
  44.42 to 45.42 (power2.out), each bead fading in over 0.2 s linear as the line reaches it.
- Labels (world; Outfit 600 40, ink; each in its own composited layer through the pull): "step or
  leap" x 760, baseline 540 (to about x 1000; 91 px under beads 3 and 4, 127 px right of the
  leap); "intervals by tunes you know" x 700, baseline 250 (to about x 1240; 60 px over beads 5
  and 6); "one phrase · two starting notes" x 760, baseline 600 (to about x 1380; cap top 571,
  22 px under "step or leap"). On screen at their landings: 1164 to 1541 at y 491 (45.71); 938 to
  1676 at y 112 (47.94); 799 to 1454 at y 598 (50.86).
- **The second start** (3c): a ghost bead at (420, 520), three rows over bead 1, with a 1.5 px
  chrome arrow from (420, 586) to (420, 544), on "two" (51.96).

### The recall (S4; chart at P0; F0)

- **The staircase on D** (`L.stairs`, new, small: Lesson 4's drawing redrawn on this chart's
  rows). Stair n (1 to 8) rises h = 0, 2, 4, 5, 7, 9, 11, 12 rows above D4 (row 2): its tread is
  the top of row 2 + h, y = 535 - 30 h (535, 475, 415, 385, 325, 265, 205, 175); its column is 112
  wide, centred x = 500 + 120 (n - 1) (500 to 1340); the block runs down to the foot, y 611.
  Fills `#1b232d` with a 2 px chrome rim at 40 % and a 3 px chrome tread line at 70 %; lit, a 40 %
  chrome mix. Names (do re mi fa so la ti do) Outfit 600 30, ink, centred, baseline 599. Letters
  above a tread, Outfit 600 40, ink, baseline tread - 14: "E" centred over stair 2 (461), "?" then
  "F♯" centred over stair 3 (401), and "D" beside stair 1's house, right-aligned x 456, baseline
  521 (16 px left of the house). The house (Lesson 4's home mark, 56 x 52, a 3 px chrome outline at 55 %; lit, ink fill)
  stands over stair 1, do, centred x 500, y 469 to 521, its base 14 px over the tread; it comes
  with the stairs and lights on "home." (65.05).
- **The question** (hud): "In D major, which note is mi?" Outfit 600 44, ink, centred x 920,
  baseline 690 (about x 601 to 1239); its ring timer at (1284, 676). It switches to "mi = F♯"
  (serif italic 64, centred, baseline 690) at 60.45; "the names move with home" (serif italic 48,
  centred, baseline 752; no descenders) lands under it at 64.12. Both leave up fast 65.70 to 66.00.
- **The four words** (hud): "FOUR WORDS YOU'LL MEET" JetBrains Mono 500 26, tracking .18em,
  ink-2, centred x 920, baseline 676; the chips Outfit 600 44 in outlines 56 high, centred row,
  baseline 742 (y 700 to 756), 24 px apart: "interval" x 553 to 757, "step" 781 to 897, "leap" 921
  to 1037, "transpose" 1061 to 1287 **(provisional: laid out again once the fonts are in,
  `L.chipRow`)**. They leave with the scene: hidden under the chapter card from 71.13 and gone when
  the stairs sink (73.33).

### Chapter 1 (S5; chart from P0 to P1 `{ 1.2, -144, -186 }`, sixteen rows)

- **P1**: rows x 264 to 1656, y 150 to 726; row 36, column 192, beads r 24: (360, 708),
  (552, 708), (744, 456), (936, 456), (1128, 384), (1320, 384), (1512, 456). The move from P0 runs
  75.40 to 76.60 (power2.inOut).
- **"higher"** (world): a 2 px chrome arrow up the rows' left margin, x 300, from y 700 to y 172,
  with "higher" Outfit 600 30, ink-2, x 314, baseline 186 (to about x 404). **"one row = one semitone"**: a chrome
  bracket (vertical) at x 344 spanning row 10 (y 330 to 366) and the label Outfit 600 34, ink,
  x 360, baseline 360 (to about x 734; 72 px over bead 3).
- **The contour marks** (the gaps strip): a word with its glyph before it (a level dash, an arrow
  up, an arrow down; 22 px, chrome), Outfit 600 26, ink, centred on the gap, baseline 770: at
  x 456 "same", 648 "up", 840 "same", 1032 "up", 1224 "same", 1416 "down". Cap top 751, 25 px
  under the rows' foot.
- **"contour"** then **"contour: which way"**: serif italic 64, ink, x 360, baseline 262 (to
  about x 821). Its cap top, about y 218, is 32 px under "higher"'s baseline, and the arrow is
  60 px to its left; "one row = one semitone" (cap top 336) is 60 px under its descenders; bead 3's
  top (y 432) is far below.
- **The trace** (5g): an ink stroke 8 px, round, run along the joining line from bead 1 to bead 7
  with a dot r 10 at its head (the finger), 103.44 to 104.86; it fades back over 0.6 s.
- **"how far?"**: Outfit 600 44, ink, x 352, baseline 580 (to about x 528), with the leap's gap
  measure at x 552 from y 684 to y 456: 24 px between them.

### Chapter 2 (S6; two bands at 0.8, the specimen)

- **Band 1** `{ 0.8, -22, -218 }`, ten rows (0 to 9): rows x 250 to 1178, y 150 to 390; row 24,
  column 128, beads r 16: (314, 378), (442, 378), (570, 210), (698, 210), (826, 162), (954, 162),
  (1082, 210). **Band 2** `{ 0.8, -22, 122 }`, ten rows: y 490 to 730; the second line's beads
  (314, 598), (442, 598), (570, 622), (698, 622), (826, 670), (954, 670), (1082, 718). The chart
  moves from P1 to band 1's place over 112.50 to 113.70 (power2.inOut), rows 10 to 15 fading as
  it goes.
- **Syllables** (names strips): Outfit 500 26, ink-2, centred under each bead, baselines 422 and
  762: "Twin-", "kle,", "twin-", "kle,", "lit-", "tle", "star" / "How", "I", "won-", "der",
  "what", "you", "are". **Gap numbers** (gaps strips): Outfit 600 30, tabular, ink, centred on
  each gap, baselines 462 and 802: 0, +7, 0, +2, 0, -2 at x 378, 506, 634, 762, 890, 1018, and
  the move between the lines, -2, at x 1146 with a small return arrow; 0, -1, 0, -2, 0, -2 at the
  same x in band 2. The lowest type ends at y 802, 38 px over the floor.
- **The specimen** (`L.specimen`, new): ten rows of 40 (row j, C to A, centred y = 560 - 40 j),
  x 1250 to 1690, y 180 to 580, drawn like the chart's rows. Two beads, r 24, the first sung at
  x 1330 and the second at x 1450, each at its own row; no line joins them. **Its measure** is a
  dimension line of its own, right of both beads: a chrome 2 px vertical at x 1530 from the lower
  note's row centre to the upper one's, a 10 px tick at every row line between, and a 1.5 px level
  hairline from each bead's right edge to it. The rows it spans light chrome 18 % one by one when
  a row says "counted". The number stands right of it: Outfit 600 64, tabular, ink, x 1552, its
  baseline 22 px under the measure's middle. A label under the rows: Outfit 600 34, ink, x 1250,
  baseline 628. Tavi's keep-out starts at x 1736 and y 666.

  | Pair | First bead | Second bead | Measure | Number | Label | Grows out of |
  | ---- | ---------- | ----------- | ------- | ------ | ----- | ------------ |
  | the leap (6c, 6f, 6i) | C, (1330, 560) | G, (1450, 280) | y 560 to 280, seven rows | "+7", baseline 442 | "C up to G: 7 semitones" | band 1, beads 2 and 3 |
  | the tone (6g) | A, (1330, 200) | G, (1450, 280) | y 280 to 200, two rows | "-2", baseline 262 | "a tone" | band 1, beads 6 and 7 |
  | the semitone (6h, 6i) | F, (1330, 360) | E, (1450, 400) | y 400 to 360, one row | "-1", baseline 402 | "a semitone" | band 2, beads 2 and 3 |

  The upper bead's hairline passes 16 px or more over the lower bead in every pair (the semitone:
  y 360 against the E bead's top at y 376). A pair grows out of its band over 0.6 s
  (power2.inOut): copies of the two beads fly to their places and grow from r 16 to r 24, a 1.5 px
  chrome leader at 40 % staying from the gap's middle to the specimen's left edge. When its
  sentence ends, the number flies to its gap in the band's strip and shrinks from 64 to 30 px
  (0.6 s, power2.inOut: a move, not a landing).
- **"interval"** (6c): the chip (lit) Outfit 600 30, x 1250 to 1398, centred y 616, and "the
  distance between two notes" Outfit 600 28, ink, x 1414, baseline 626 (to about x 1834).
- **"How many big jumps?"** (hud): Outfit 600 44, ink, x 1250, baselines 330 ("How many") and 384
  ("big jumps?"); its ring timer at (1560, 370). It switches to "One big jump" (baseline 384) at
  137.62.
- **The ladder** (6i): tiles 32 x 30, a 1.5 px chrome outline, Outfit 600 24, ink, centred on
  x 1276 (14 px left of the first bead), one at each letter's row: "F" (y 360) and "E" (y 400) at 157.50; then "C" (560), "D"
  (480), "E" (400), "F" (360), "G" (280) at 162.12, the three between at ink-2 in an outline at
  25 % (the letters the leap passes).
- **The three words**: chip "step" x 462 to 550, centred y 548 (15 px over its beads); chip "leap"
  x 360 to 448, centred y 280 (54 px left of the leap, 63 px over beads 1 and 2); "same" Outfit
  600 26, ink, centred x 378, baseline 350 (12 px over beads 1 and 2).
- **The tally**: "1 leap · 6 steps · 6 repeats" Outfit 600 34, ink, x 1250, baseline 700 (to
  about x 1709: 27 px left of Tavi's keep-out).

### Chapter 3 (S7; chart at P0, nineteen rows, y 145 to 715)

- Lines: on C (420, 610), (580, 610), (740, 400), (900, 400), (1060, 340), (1220, 340),
  (1380, 400); on E 120 higher; on A 90 lower; the "+6" ghost 180 higher (its top beads at y 160).
- **Strips**: letters Outfit 600 30, ink, baseline 757 (cap top 736, 21 px under the rows' foot);
  gap numbers Outfit 600 30, tabular, ink, baseline 813 (bottom 813, 27 px over the floor). After
  the names switch (217.00): the letters at 24 px, ink-2, baseline 739; the do-re-mi names Outfit
  600 30, ink, baseline 773; the numbers where they were. Cap tops 722, 752 and 792: 13 px and
  19 px between the rows.
- **"+6"** (7b): the ghost of the line from F♯ with seven arrows (as S1's) and "+6" Outfit 600 36,
  ink, x 1416, baseline 322; 167.90 to 169.70.
- **Tavi's what-if** (7b): two `L.GUESS` arrows from bead 1's column, x 420: up from y 586 to
  y 500 and down from y 634 to y 680, with "?" Outfit 600 48, ink-2, x 446, baseline 556.
- **The predict** (right of the rows): "Which changes?" Outfit 600 34, ink, x 1516, baseline 650
  (to about x 1754; its foot 16 px over Tavi's keep-out); the ring timer at (1534, 694), r 18;
  pills Outfit 600 26 in capsules 44 high, x 1516 to 1695: "The letters" centred y 747 and "The
  numbers" centred y 803 (y 781 to 825, 15 px over the floor), each with a 1.5 px chrome leader
  from x 1500 to 1516 at its strip's height. Tavi's arcs reach about x 1725: 30 px.
- **"+4"** (7g): seven arrows from the ghost's beads to the line's, and "+4" Outfit 600 36, ink,
  x 1416, baseline 352.
- **"transpose"** (7j): the chip (lit) x 1516, centred y 250; "every note moved" and "by the same
  interval" Outfit 600 30, ink, x 1516, baselines 310 and 350.
- **The names switch** (7k): two chips stacked at x 1516, "Letters" centred y 747 and "Do-re-mi"
  centred y 793 (y 774 to 812), where the pills were (gone at 197.90); the lit one is the strip's.
  **"the names move with home"** and "(Lesson 4)": Outfit 600 30, ink, x 1516, baselines 430 and
  470.

### Chapter 4 (S8; chart at P4 `{ 1.1, -52, -158 }`, sixteen rows; then the mix-up card)

- **P4**: rows x 322 to 1598, y 150 to 678; row 33, column 176, beads r 22. On C: (410, 661.5),
  (586, 661.5), (762, 430.5), (938, 430.5), (1114, 364.5), (1290, 364.5), (1466, 430.5). The
  swapped copy: dashed rings r 30 round beads 1, 2, 5, 6 and 7, dashed beads r 22 at (762, 595.5)
  and (938, 595.5), a dashed joining line, and its "?" Outfit 600 64, ink-2, x 1506, baseline 452.
- **Strips**: contour marks (as S5's, 26 px) baseline 712; the tune's gap numbers Outfit 600 30,
  ink, baseline 750; the swapped copy's two numbers, "+2" at gap 2 (x 674) and "+7" at gap 4
  (x 1026), Outfit 600 30, ink-2, each over an `L.GUESS` underline, baseline 792 (underline 800).
  Cap tops 694, 729 and 771.
- **Labels** (world): "every up and down the same" Outfit 600 36, ink, x 350, baseline 230;
  "5 of 7 notes the same" baseline 285; "2 intervals changed" Outfit 600 44, ink, baseline 350
  (to about x 768; 50 px over bead 3).
- **The predict** (hud): "Is it still "Twinkle"?" Outfit 600 32, ink, x 1060, baseline 470 (to
  about x 1412: 32 px left of bead 7, 21 px from the dashed line); pill "Yes: most notes are the
  same" x 1040 to 1536, centred y 520; "a fair guess: most notes did match" Outfit 500 26, ink,
  x 1064, baseline 578; pill "No: it changes" x 1040 to 1312, centred y 626; the ring timer at
  (1352, 626). The dashed line passes x 1015 at y 494 and x 976 at y 546.
- **The mix-up card** (hud, built over `o10` to `b26`; text from x 300, miniatures x 1180 to 1640):

  | Row | Words | Type, baseline | Beside it |
  | --- | ----- | -------------- | --------- |
  | 1 | "Change every note, keep the intervals:" / "still "Twinkle"" | Outfit 600 36, ink, 210 / serif italic 48, ink, 258 | miniature 1: the ghost on C and the line on F♯, sixteen rows, the chart at `{ 0.396, 1045, 39 }`: x 1180 to 1640, y 150 to 340 |
  | 2 | "Keep five notes, swap two intervals:" / "not "Twinkle"" | the same, 380 / 428 | miniature 2: the line on C and the dashed copy, ten rows, at `{ 0.396, 1045, 180 }`: x 1180 to 1640, y 362 to 481 |
  | 3 | "not a list of notes" | Outfit 600 40, baseline 520: ink-2 with an `L.GUESS` underline and "?" until "Right." (277.31), then ink with an ink check in the "?"'s place | - |
  | 4 | "COMMON MIX-UP" / "a tune is a list of notes" / "on a piano: a row of keys to press" | Mono 500 26, ink-2, 580 / Outfit 600 36, ink-2, with an `L.GUESS` underline, 622 / Outfit 600 32, ink, 668 | eight keys, x 1180 to 1500, y 606 to 676, the seven presses numbered (a drawing, no note names) |
  | 5 | "THE BETTER IDEA" / "a tune is a pattern of intervals" | Mono 500 26, ink-2, 722 / serif italic 72, ink, 786 | - |

  Row 5's descenders end at about y 802, 38 px over the floor; the hosts are at Small.

### Chapter 5 (S9; chart at P5 `{ 1, 40, -320 }`, ten rows, then thirteen; the board)

- **P5**: rows x 380 to 1660 (120 longer than the chart's own, for the second tune's eighth
  note), y 140 to 440; on
  `b32` rows -1 to -3 fade in below, to y 530. On C: (460, 425), (620, 425), (780, 215),
  (940, 215), (1100, 155), (1260, 155), (1420, 215). "Auld Lang Syne": (460, 425), (620, 275),
  (860, 275), (940, 275), (1100, 155), (1260, 215), (1500, 275), (1580, 215).
- **The fifth** (9c, 9d): the gap measure at x 620, from y 405 to y 215. The ladder: tiles 30 x 26
  (Outfit 600 24) centred x 565 at rows C (425), D (365), E (305), F (275), G (215), each with its
  count "1" to "5" Outfit 600 24, tabular, ink-2, right-aligned x 540; "P5 · 7" Outfit 600 34,
  ink, x 500, baseline 190. "5 letters: a fifth" and "7 semitones: perfect" Outfit 600 40, ink,
  x 880, baselines 330 and 390.
- **The fourth** (9l): the gap measure at x 460, from y 405 to y 275; tiles centred x 411 at C
  (425), D (365), E (305), F (275), counts right-aligned x 388; "P4 · 5" x 400, baseline 248.
  '"Auld Lang Syne"' serif italic 48, ink, x 880, baseline 352 (cap top about y 319, 24 px under
  the beads at y 275); "4 letters · 5 semitones" Outfit 600 36, ink, x 880, baseline 404. The question before it, "wider or narrower than a fifth?"
  Outfit 600 40, ink, x 880, baseline 370 (to about x 1500), its ring timer at (1540, 356).
- **Side by side** (9m): the fourth's pair stays, (460, 425) and (620, 275), with its measure and
  "P4 · 5"; the fifth's pair comes back two columns right of where it was, (780, 425) and
  (940, 215), with its measure at x 780 and "P5 · 7" x 664, baseline 190; a 1.5 px chrome level
  line at y 275 from x 644 to x 800; a chrome bracket at x 800 from y 275 to y 215 (the two rows
  more); "the fifth: a tone wider" Outfit 600 40, ink, x 1000, baseline 255.
- **The octave** (9n): A3 at (1180, 515) and A4 at (1340, 155), r 20, chrome (lit blue and orange
  as each is sung); the gap measure at x 1180 from y 495 to y 155, twelve rows; "A3 · Merc" (a
  blue dot r 6 before it) Outfit 600 30, ink, right-aligned x 1150, baseline 525; "A4 · Tavi" (an
  orange dot) x 1372, baseline 165.
- **The anchor board** (hud; `L.board`, new): panel x 270 to 1650, y 548 to 800 (`L.panel`), its
  foot easing down as rows land (604, 664, 728, 800); heading "hear a leap: which tune starts
  that way?" Outfit 500 28, ink, x 300, baseline 584; rows Outfit 600 36, ink, baselines 644, 708
  and 772: a two-bead figure x 300 to 380 (two beads r 8 on five faint rows, lit as its interval
  sounds), the name from x 410, the label from x 800, the tune from x 980.

  | Row | Name | Label | Tune |
  | --- | ---- | ----- | ---- |
  | 1 | Perfect fifth | P5 · 7 | "twin-kle, twin-kle" |
  | 2 | Perfect fourth | P4 · 5 | "Should auld" |
  | 3 | Octave | P8 · 12 | Lesson 1's two As |

  Row 2 waits with a "?" (Outfit 600 44, ink, x 410); Tavi's "narrower?" (Outfit 600 36, ink-2,
  an `L.GUESS` underline) takes its place at 334.06, gets an ink check on "Yes." and gives way to
  the filled row at 341.24.

### The guide and the turn (S10, S11)

- **The guide** (`L.guide`, new; world): thirteen rows of 24, row j (0 to 12) centred
  y = 500 - 24 j, x 1000 to 1640, y 200 to 512; a crotchet is 80 px, so the line is 640 px for its
  4.8 s (133.3 px a second). **The path**: seven bars, each 16 high on its row, from x = 1004 +
  80 b to 72 px on (the last, a minim, 152 px), joined by 2 px risers, at rows j0 + 0, 0, 7, 7, 9,
  9, 7 (j0 = 0 from D, 3 from F). While the hosts sing: amber `#f59e0b`, fill 30 %, edges 2 px at
  70 %, a bar filling to 100 % while its note sounds. On the viewer's turn: the rows plain chrome
  (fill 2.5 % and 6 %, as the chart's), the path a dashed chrome outline (2 px, dash 7 6), no
  amber anywhere. **Names**: do, re, mi, fa, so, la, Outfit 600 24, ink, right-aligned x 988, at
  rows j0 + 0, 2, 4, 5, 7, 9; they ride the path when it slides. **The sweep**: a 3 px chrome line
  the rows' height, x = 1000 + 133.3 t.
- **The counter**: the note's number, "1" to "7", Outfit 600 24, tabular, ink, in a chrome tab
  (30 x 28, a 1.5 px outline over the ground) centred on the sweep, its foot 6 px over the rows'
  top (world y 166 to 194): it rides the sweep and switches at each note's onset, 0.6 s apart.
- **Under the guide** (world; Outfit 600; they ride the push). Every line stays inside x 1000 to
  1551, because at F-turn x 1551 is screen x 1700, where Tavi's keep-out starts (below y 628):

  | Line | Baseline (world; at F-turn) | Words |
  | ---- | --------------------------- | ----- |
  | readout, Merc | 540; 626 | a blue dot r 6, then "do = D3 · Merc" 26 px, ink, from x 1016 (to about x 1198); from 417.25 "do = F3 · Merc"; "+3 semitones" 26 px, ink-2, right-aligned x 1551 (from 417.70) |
  | readout, Tavi | 572; 671 | an orange dot, then "do = D4 · Tavi, an octave up" 26 px, ink, from x 1016 (to about x 1380); from 417.25 "do = F4 · Tavi, an octave up" |
  | nothing listens | 604; 716 | "Nothing listens" 26 px, ink, x 1000 |
  | status | 640; 766 | "Listen" x 1000, "Get ready" x 1112, "Sing with the line" x 1266 (to about x 1518), 28 px, ink-2, the current one ink |
  | resting | 676; 816 | "Resting? Just listen" 28 px, ink, x 1000 (416.80 to 430.74) |

  At F-turn the guide is x 928 to 1824, y 150 to 587; rows 33.6; the names end at x 911; the
  counter's tab stands at y 102 to 142. The type under it is 36 and 39 px on screen; its lines are 45 px
  apart (the three at 36 px) and 50 px apart (the two at 39 px), which leaves 12 px or more
  between one line's descenders and the next line's capitals. The lowest, "Resting? Just listen", has its baseline at y 816 and its
  descenders at about y 827: 13 px over the floor **(provisional: the lab measures the real
  descender; under 12 px, the five lines close up 2 world px each)**. "Resting? Just listen" is
  the same size as "Sing with the line", one line under it.
- **The care block** (hud; x 260, nothing below y 828; S10 at F0, where the guide starts at
  x 1000 and its names at x 950):

  | Line | Type | Baseline |
  | ---- | ---- | -------- |
  | "Your turn." | serif italic 110, ink | 200 |
  | "Sore, hoarse or unwell today?" (after the leaf icon at (260, 240), 36 px) / "Just listen along." | Outfit 700 36, ink, x 310 | 268, 310 |
  | "hurts or uncomfortable · unusually hoarse" / "or tired · usual notes suddenly gone · ill ·" / "talking or singing is hard work" (the longest about 616 px, to x 876) | Outfit 500 28, ink-2 | 352, 384, 416 |
  | "on the words · on do-re-mi · on "ooh"" | Outfit 600 30, ink-2, each part to ink as it is said | 458 |
  | "at about speaking volume" | Outfit 600 30, ink | 494 |
  | "Stop immediately if anything" / "feels uncomfortable." (after the halt icon) | Outfit 600 36, ink | 546, 588 |
  | the doctor lines, small, six lines: "If hoarseness or discomfort lasts more" / "than a couple of weeks, see a doctor" / "(a GP or an ear, nose and throat" / "specialist). If it's very painful, or" / "breathing or swallowing is hard, get" / "help straight away." | Inter 30, ink-2, within x 260 to 840 | 650, 684, 718, 752, 786, 820 |

  The last line has no descender below y 828. Merc's arcs reach x 229.3: 30.7 px.
- **The feel block** (hud; S11 at F-turn; x 260 to 840):

  | Line | Type | Place |
  | ---- | ---- | ----- |
  | "How did that feel?" | serif italic 64, ink | baseline 200 (in "Your turn."'s place) |
  | "Easy", "Workable" | capsules, Outfit 600 30, 44 high | y 236 to 280: x 260 to 360, 376 to 536 |
  | "Effortful", then "rest before you sing again" | capsule; Outfit 500 26, ink | y 290 to 334, x 260 to 435; the line from x 455, baseline 321 |
  | "Uncomfortable", then "enough singing for today" | capsule; Outfit 500 26, ink | y 344 to 388, x 260 to 495; the line from x 515, baseline 375 |
  | "either way: just listen to the next one" | Outfit 600 28, ink | baseline 420, with a chrome bracket (vertical) at x 246 joining the two rows above |
  | the doctor lines, full size, eight lines: "If hoarseness or discomfort" / "lasts more than a couple of" / "weeks, see a doctor (a GP or" / "an ear, nose and throat" / "specialist). If it's very" / "painful, or breathing or" / "swallowing is hard, get help" / "straight away." | Inter 40, ink | baselines 472 to 808, 48 apart |

  "see a doctor" and "get help straight away." each get a 2 px chrome underline (drawn on in the
  `rest` and `feel` holds). The last line's descenders ("g", "y") end at about y 819: 21 px over
  the floor.

### The recap and the practise cards (S12; F0)

- **The recap chart** `{ 0.8, 468, -74 }`, sixteen rows: x 740 to 1668, y 150 to 534; row 24,
  column 128, beads r 16. On C: (804, 522), (932, 522), (1060, 354), (1188, 354), (1316, 306),
  (1444, 306), (1572, 354); from F♯ 144 higher; the swapped beads 3 and 4 at (1060, 474) and
  (1188, 474). A gaps strip at baseline 574.
- **Panel** x 120 to 700, y 140 to 300 (`L.panel`); its question Outfit 600 44, ink, x 150,
  baseline 236; its ring timer at (650, 222). Answers serif italic 64, ink, x 150, baseline 380.
- **Card 1**: the six gap numbers, Outfit 600 30, tabular, gold, each on a plate, centred between
  its two paired segments: (868, 460), (996, 376), (1124, 292), (1252, 268), (1380, 244),
  (1508, 268) (baselines; each 60 px or more from both segments).
- **Card 2**: C at (1060, 522) and F at (1188, 402), plain chrome beads lit as they sound; the
  gap measure at x 1060 from y 506 to y 402; Tavi's "a leap?" Outfit 600 36, ink-2, an `L.GUESS`
  underline, x 1230, baseline 414; "P4 · 5" Outfit 600 34, ink, right-aligned x 1024, baseline
  462; "like "Should auld"" Outfit 600 28, ink-2, right-aligned x 1024, baseline 500.
- **Card 3**: the seven swapped beads, plain chrome with a chrome joining line while the question
  is open; on "No:" the line and its beads turn dashed (0.3 s linear), its "?" lands (Outfit 600
  48, ink-2, x 1606, baseline 372) and the tune's own beads 3 and 4 come up behind as ghosts at
  (1060, 354) and (1188, 354). The traded numbers: "+2" (x 996) and "+7" (x 1252) Outfit 600 30,
  ink, baseline 574, and under each the tune's own, "+7" and "+2", Outfit 600 26, ink-2, baseline
  606.
- **The Interval Trainer card** (hud): panel x 130 to 1010, top y 96, its foot easing down as rows
  land (300, 360, 492, 536, 594, 772; 0.3 s, power2.out, each ending as its row lands). Text from
  x 170:

  | Line | Type | Baseline | Lands |
  | ---- | ---- | -------- | ----- |
  | "Practise it." | Outfit 600 40, ink | 150 | 487.31 |
  | "Interval Trainer" (a 2 px chrome rule at y 272, x 170 to 970) | serif italic 96, ink | 250 | 488.60 |
  | (a two-bead glyph, the second higher, x 170 to 210) "two notes, the second higher · sing them back" | Outfit 600 32, from x 226; ink-2, its three parts to ink at 489.91, 491.03 and 493.05 | 338 | 489.91 |
  | "FREE" | Mono 500 26, ink-2 | 400 | 494.25 |
  | "mercurypitch.com/pitch-training" (underlined at y 476 from "pitch", 496.85) | Outfit 600 52, ink (about x 170 to 976) | 462 | 494.82 |
  | "then tap Interval Trainer" | Outfit 600 32, ink | 516 | 496.30 |
  | "First set your voice range: Settings › Singing Voice Range" | Outfit 500 28, ink | 574 | 497.20 |
  | "First visit? Skip the intro: × › Yes, skip" | Inter 26, ink-2 | 632 | 497.80 |
  | "Sore, hoarse or unwell today? Just listen along. Sing at about" / "speaking volume, and stop immediately if anything feels" / "uncomfortable." | Inter 26, ink-2 | 676, 710, 744 | 497.80 |

- **The rest card** (hud): panel x 1040 to 1690, y 96 to 340; text from x 1070: 'after
  "Effortful", "Uncomfortable"' / "or listening along" Outfit 500 26, ink-2, baselines 140 and
  172; "Rest today" serif italic 72, ink, 244; "Interval Trainer will be here when" / "your voice
  feels comfortable" Outfit 500 28, ink-2 until said (504.86, 506.69), baselines 286 and 318.
- **The Leap card** (hud): panel x 1040 to 1690, y 356 to 604 (24 px over Merc's keep-out, which
  starts at y 628; Tavi's starts at x 1700): "For your ear · no singing" Outfit 500 26, ink-2,
  baseline 398; "Ear Lab's Leap" serif italic 64, ink, 462; a two-bead glyph (beads r 8 at
  (1078, 506) and (1096, 494)) and "two notes: name the interval" Outfit 600 30, ink, from x 1116,
  baseline 510; "mercurypitch.com/ear-lab," / "then tap Shape, then Leap" Outfit 600 28, ink,
  baselines 552 and 586.
- **The drift** (`card`): the three cards and their lines move up 14 px together over 1.2 s
  (sine.inOut), in composited layers, ending 0.32 s before `card`'s end.

### The tease and the end card (S13, S14)

- **The column** (`L.column`, new; world): 24 rows of 22, x 860 to 1060, y 250 to 778 (row lines
  ink 6 %, fills as the chart's without the black-key shading: no key is named); three chrome
  beads r 14 on its centre line, x 960, at y 778, 514 and 250. Left of it a chrome bracket
  (vertical) at x 836 for each octave (y 778 to 514, y 514 to 250) with "12" Outfit 600 36,
  tabular, ink, right-aligned x 820, baselines 658 and 394. Right of it a bracket at x 1084 from
  y 778 to y 250 with "2 octaves" Outfit 600 40, ink, x 1104, baseline 528 (to about x 1284; Merc's
  keep-out starts at x 1190 only below y 628). **The middle half**: rows 6 to 18 (y 646 to 382) at
  ink 14 % with a 2 px chrome edge top and bottom; the six rows at each end at 40 % of their rest.
  The second octave is a copy of the first (its rows, its top bead, its bracket and "12") that
  rises 264 px out of it (518.77 to 519.37, power2.out).
- The tease line "Books often give a voice type two octaves." Outfit 600 44, ink, centred x 960,
  baseline 170; the hook serif italic 60, ink, centred, "Why is your comfortable middle" baseline
  130 and "worth more than your highest note?" baseline 200 (its descenders end at about y 214,
  22 px over the top bead).
- **The end card** (S14): the column on `x' = 1560 + 0.45 (x - 860)`, `y' = 150 + 0.45 (y - 250)`,
  so x 1560 to 1650, y 150 to 388, its brackets and numbers gone; the lockup
  (`assets/brand/lockup-horizontal.svg`) at x 120, y 80 to 180; "mercurypitch.com/pitch-training"
  Outfit 600 72, ink, x 120, baseline 320 (about x 120 to 1236); "Interval Trainer and Leap are
  free" Outfit 500 44, ink, x 120, baseline 395; "First visit? Skip the intro: × › Yes, skip"
  Inter 30, ink-2, x 120, baseline 440. **Clear zone**: x 80 to 1100, y 460 to 880, nothing drawn
  and no glow. F-end: the room and the column ride a 3 % push about (960, 540); the type is
  frame-fixed.

## Framings

| Framing | s | ox | oy | About | Used | What it holds (screen px) |
| ------- | - | -- | -- | ----- | ---- | ------------------------- |
| F0 | 1 | 0 | 0 | - | most shots | the world as drawn |
| F-lift | 1.2 | -184 | -104 | world (920, 520) | 14.40 to 39.90 | the cold open's rows x 224 to 1616, y 232 to 808; the line on C (320, 790), (512, 790), (704, 538), (896, 538), (1088, 466), (1280, 466), (1472, 538), r 24; from F♯ 216 higher; the "?" at (1532, 346); Merc's keep-out ends at x 210 and Tavi's starts at x 1700, both only below y 628 |
| F-bead | 2.4 | -48 | -816 | world (420, 565) to screen (960, 540) | 40.60 | the first bead at the frame's centre, its own layer r 1200, the field over it |
| F-start | 1.6 | -32 | -376 | world (420, 610) to screen (640, 600) | 44.30 to 44.60 | the promise's first bead at (640, 600), r 32; world x 20 to 1220, y 235 to 910 in frame |
| F-two | 1.06 | -42.8 | -28.6 | world (714, 476) | 135.56 to 137.62 | the two bands 6 % closer |
| F-turn | 1.4 | -472 | -130 | world (1180, 325) | 383.50 to 442.66 | the guide x 928 to 1824, y 150 to 587; its lines at baselines 626, 671, 716, 766 and 816 |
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
| 382.30-383.50 | push | F0 | F-turn | power2.inOut | by the matched cut at `recap` (442.66) |
| 524.44-530.64 | push | F0 | F-end | sine.inOut | the film ends |

## Carried from Lesson 5 (fixed)

- **The room**: Lesson 5's (`assets/lib/lesson.js`, `frames.js`, `hosts.js`), seeded as there.
- **Frame 0**: Lesson 5's `s14-next` figure (`L.TEASE`): the rows (k 0 to 15, x 340 to 1500,
  y 280 to 760), the seven beads at `x = 420 + 160 i`, the copy at y - 180 and its "?" at
  (1430, 375), all on the same pixels. Three things differ from that film's last tease frame, each
  on purpose (STORYBOARD § Open for the director, 1 and 2): the beads are outlines, as its 14a drew
  them before the tune (Lesson 5 left them lit blue), so this film's first sound can light them;
  the seven arrows are not up yet (they rise on `b1`, as they rose on Lesson 5's b60); and the
  hosts stand at Corners (Lesson 5 left Merc at (1290, 840), under the tune's right end).
- **The hook's type**: `L.TEASE.HOOK`, the two lines Lesson 5 ended on, at its baselines 130 and
  200.
- **Chapter cards**: `L.chapterCard(hud, { num, title, baseline: 480, tIn, tOut })`; "Sing it"
  with no numeral.
- **Title (S2)**: Lesson 4's and 5's `s02-title`: the staff (bottom line y 696, 28 px apart), the
  bead's rest (1060, 640) on the middle line, the 4 % zoom, the five chimes' notes at x 560, 760,
  960, 1160, 1360. The title in two sizes, both chrome serif italic, centred: "Intervals" 170 px,
  baseline 330, and "the distance between notes" 84 px, baseline 440 (about 870 px wide); kicker
  "LESSON 06" above; "Find Your Pitch" Outfit 48, baseline 510, 74 px over the staff's top line.
- **The entrances, the hops, the exit, the end card's moves**: Lesson 5's, at this film's cues (§
  Shared formulas).
- **End card (S14)**: Lesson 5's `s15-end` wipe and timing pattern, this film's words.

## The cuts

- **S1 to S2 (40.70).** The same full-frame field on both sides (`L.field`: chrome over the ground
  at 75 % at the centre falling to 35 % at the corners, breathing 2 % from film time). No hosts
  (out by 39.95), no type (the hook's lines leave up fast 39.95 to 40.25). S2 shrinks the field
  back into the title bead.
- **S2 to S3 (44.30).** The bead in flight on one curve both scenes compute from film time
  (`L.TITLE.flight`, re-aimed): lifting off its rest at 43.42 (`title` + 2.72), a cubic from the
  rest (z-mapped) through (1060, 300) and (780, 420) to (640, 600), sine.out, landing at 44.42 and
  growing from the title bead's r 22 to the first bead's r 32 (r 20 at F-start's 1.6) over its
  last 0.3 s **(provisional: the lab confirms the flight clears the fading staff)**. At 44.30 the
  chart is at P0 under F-start, rows only, fading up since 43.42 with the staff's fade; no hosts.
- **S3 to S4 (53.77).** F0 (the pull landed at 52.40). The chart at P0 with the line on C; the
  promise's three labels and the second start gone (53.00). Tavi at (1800, 840), 300, landed
  (53.19); Merc not yet in. m-orange spans the cut.
- **S4 to S5 (70.98, group A to B).** F0. The chart's rows at P0; the staircase on D, three stairs
  lit, the house lit, its names and letters; the heading and the four chips. Hosts at Corners. S5
  dims the stairs to 25 % and hides every label from 71.13 (to 71.33).
- **S5 to S6 (110.13).** F0. The chart at P1 with the line on C, its six contour marks, "contour:
  which way", "higher" and its arrow, "one row = one semitone" and its bracket, "how far?" and the
  leap's measure. Hosts at Corners. S6 dims the drawing and hides the labels from 110.28 (to 110.48).
- **S6 to S7 (164.50).** F0. The two bands with their fourteen beads, syllables and thirteen
  numbers; chips "step" and "leap", "same"; the specimen with the leap's pair and the ladder C (D
  E F) G; the tally. Hosts at Small. S7 dims the drawing and hides the labels from 164.65 (to 164.85).
- **S7 to S8 (224.21, group B to C).** F0. The chart at P0, nineteen rows, the line on C; the
  three strips (letters small, do-re-mi, numbers); the ghost gone (it left as the line came home,
  219.10); the names switch, "Do-re-mi" lit; "transpose" and its definition; "the names move with
  home (Lesson 4)". Hosts at Small.
- **S8 to S9 (292.83).** F0. The mix-up card, complete: five rows, two miniatures, the keys. Hosts
  at Small. S9 dims the miniatures and the keys and hides the words from 292.98 (to 293.18); on `o11`
  miniature 1 grows back into the chart at P5, its moved line fading, while the rest leaves.
- **S9 to S10 (353.64, group C to D).** F0. The chart at P5, thirteen rows, the octave's pair with
  its measure and two labels; the board with three rows. Hosts at Corners (grown at 348.40).
- **S10 to S11 (384.23).** F-turn on both sides (the push landed at 383.50): the guide with its
  amber path from D, the names, the readout, "Nothing listens", the status row; on the left
  "Your turn.", the stop line and the small doctor lines. Hosts at Corners. Nothing changes at the
  cut but the scene.
- **S11 to S12 (442.66, group D to E), a matched cut.** S11 ends at F-turn; S12 starts at F0. The
  guide's empty rows on the same screen pixels: x 928 to 1824, y 150 to 587, thirteen rows of
  33.6; every other mark of the turn gone by 442.30, and the doctor lines' fade (442.30 to 442.65)
  ending on the cut. Only the room changes, crossfading from F-turn's
  layers to rest over 0.3 s (`L.roomCut`). From 442.80 the rows shrink to 0.714 and slide to the
  recap chart's lower thirteen rows (x 740 to 1380, y 222 to 534; 1.2 s, power2.inOut); the
  three rows above fade in and the rows widen to x 1668 as the line on C draws (445.01 to 445.60).
- **S12 to S13 (515.13).** The Leap card's two glyph beads in flight on one curve both scenes
  compute from film time: from (1078, 506) and (1096, 494), 14 px higher after the drift, at
  514.20, growing from r 8 to r 14, to the column's (960, 778) and (960, 514) at 515.80
  (power2.inOut), each a cubic bowed 40 px left. Both paths stay left of x 1100, 90 px from
  Merc's keep-out, and pass over nothing: the cards and their panels are gone by 514.90, when the
  beads are still right of x 1030, outside the Interval Trainer card's place (to x 1010). Merc at
  (1290, 840) since 486.88, Tavi at (1800, 840).
- **S13 to S14 (524.44).** The column in flight on its shrink (524.13 to 525.33, power2.inOut)
  from its place to the end card's box, computed from film time on both sides; its brackets and
  numbers fading (524.13 to 524.53); the hook gone (524.00). Merc (1290, 840) and Tavi
  (1800, 840) at 300, both beginning their moves at 524.49.

## Provisional values (each confirmed in a lab still, then unmarked)

- Every clearance above that rests on a type width (the estimates in this file's header), above
  all: the hook's two lines over the moved line's top beads at F-lift (26 px); "every gap the
  same" beside the leap (33 px); "+6 semitones" beside bead 7's path (24 px); S7's pills and
  "Which changes?" beside Tavi (30 and 16 px); S8's predict beside the dashed line and bead 7 (21
  and 32 px); the tally beside Tavi's keep-out (27 px); the status row at F-turn.
- The four chips' layout (S4); the bead's flight S2 to S3; the first bead's approach (1k), against
  Lesson 5's `kit-hook` lab.
- The lift's shadow (35 %, 8 units of blur, 14 units of offset) and the rows' dim (55 %): the lab
  shows the line reading as off the chart, at F-lift and at P0.
- The gold of a lit segment against chrome (a segment 5 units wide with its glow): told from the
  chrome line by a viewer with each colour-vision deficiency (the colour gate), and from the lit
  blue beads.
