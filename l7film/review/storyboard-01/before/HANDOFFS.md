# Handoffs v1: exact frames where one scene meets the next

The last frame of scene N and the first frame of scene N+1 show every carried object on the same
pixels (within 2 px). Values marked **(provisional)** are starting values the builders on either
side confirm in a lab still; this file is then updated and the mark removed before either scene is
built further. Unmarked values follow from the formulas below and are fixed now. Times are the
board clock's (STORYBOARD, header): the scratch clock, 549.435 s, frozen in
`tools/board-cues.json`. They are orientation only, since every scene computes its times from
cues and words.

**Every number here was checked inline** with `tools/board_lib.py` (STORYBOARD § Build checks):
61 stills at 12 px, 0 failures. The numbers are not yet held as data in `tools/board-geom.py`,
which still holds Lesson 6's board (STORYBOARD § Open for the director, 6); until it does, a
number changed here is checked again the same way before a scene is built on it.

**Type boxes are measured**: `tools/board_lib.py` reads the film's own font files in
`assets/fonts/` with PIL and gives each string its advance and its own ink above and below the
baseline. Outfit 600 with tabular figures unless a line says 500 or 700; Inter 400 at its optical
size; JetBrains Mono 500 with its .18 em tracking; Instrument Serif italic. A text's extent below
("to x 1610") is its measured ink. A box runs from the string's ink top to its ink bottom.
Typographic quotes are measured as the film sets them. Rendered pixels may still differ by a
pixel: the kit's `WIDTHS.md` confirms them. **A stroke is measured to its outer edge** (Lesson 6,
call 79): an outline stroked outside its box (a pill or capsule 2 px, a chip 1.5, a panel 2, the
gold frame 3 px centred 2 px outside the column, so 3.5) is cleared from outside to its outer
edge, while type inside it measures to the box; a stroked ring to its radius plus half its stroke;
a line to half its width.

Builder groups (STORYBOARD): [A] S1 to S4, [B] S5 to S7, [C] S8 and S9, [D] S10 and S11, [E] S12
to S14.

## Shared formulas

- Film time `T = L.scene(SID).start + t`. Anything that travels across a cut (the note in
  flight, the four dots, the grid's shrink, the dust) is drawn from `T` on both sides with GSAP's
  own easing, so it matches at the cut.
- **Framing.** `x' = s x + ox`, `y' = s y + oy` from world (F0) pixels to the screen; a push about
  the world point `(cx, cy)` to scale `s` keeping that point still has `ox = cx (1 - s)`,
  `oy = cy (1 - s)`. A change of framing moves `s`, `ox` and `oy` together on one curve. The
  room's layers follow `L.frameRig` at the turn's rates on every push and pull (KIT-HYGIENE 6):
  the far glows k 0.15, the staves 0.5, the bokeh and the dust 1.6, the floor 1.5 about its
  horizon; at F0 every layer is at rest. No move in this film is a pan. **The hosts and their
  reflections are on none of these layers**: they are screen-space (`room.top`), at every
  framing and through every move, and the floor's line stays at y 840.
- **Matched cut.** Two cuts change framing: `act4` (192.025, from F-range) and `recap` (451.36,
  from F-turn). The scene after a matched cut starts at F0 and draws each carried object at the
  screen pixels the framing gave it; the room crossfades from the outgoing framing's layers to
  rest over 0.3 s (`L.roomCut`), so only the faint room changes at the cut. Every other cut has
  the same framing on both sides.
- **Object move.** A move in brackets on STORYBOARD's camera plan moves the object's own place;
  `s`, `ox`, `oy` and the room stay as they are.
- **World or frame.** A label that names a part of a drawing is a world label (mid layer, in the
  drawing's group): it rides every camera move and scales with it. Kickers, chapter cards, pills
  and their tags, ring timers, the hook, the two chips that define the term, the shelf's words
  (the siren's chip, the care card of chapter 1, the key, "one line · three sounds", chapter 5's
  chip, summary and three last texts, the recap's answer), the workbench panel and all in it, the
  mix-up card, the recap's question line, the rest and practise cards, the turn's left block (the
  care card, "Your siren", the feel block, the doctor lines) and the noticing line and its answer
  are frame-fixed (`hud`) and never move with the camera.
- **Hosts** are in screen space (`room.top`). A host's body box is 0.53 of the shown size wide and
  0.64 of it tall, standing on its feet point (`L.mercBox`): at 240 it is x ±64, 154 tall; at 300
  ±80, 192; at 400 ±106, 256.

  | Place | Merc feet, size | Merc body | Tavi feet, size | Tavi body |
  | ----- | --------------- | --------- | --------------- | --------- |
  | Right (S1; and 490.53 to the end of S13) | (1290, 840), 300 | x 1210-1370, y 648-840 | (1800, 840), 300 | x 1720-1880, y 648-840 |
  | Corners (49.25 to 107.72; 308.20 to 489.25) | (110, 840), 300 | x 30-190, y 648-840 | (1800, 840), 300 | x 1720-1880 |
  | Small (107.72 to 308.20) | (100, 840), 240 | x 36-164, y 686-840 | (1820, 840), 240 | x 1756-1884, y 686-840 |
  | End (S14) | (1290, 840), 400 | x 1184-1396, y 584-840 | (1610, 840), 400 | x 1504-1716 |

  These are `L.HOSTS.mercRight`, `.corners`, `.small` and `.end`, unchanged from Lesson 6. In S1
  both face left, toward the column.
- **Keep-out.** No drawing, label or mark within 20 px of a host's body box, in every framing and
  through every move. A host's sound arcs reach about 40 px beyond the body on the side it faces
  at 300 and about 32 px at 240; type stays 12 px from them. The chart's and the guide's faint
  lines are the one thing that may pass behind a host: they are masked round each host in screen
  space (clear within 20 px of the body, back to full over the next 60 px).
- **The floor** is the room's, y 840, full width, with each host's reflection at 16 %, whenever a
  host is on screen. **No type within 12 px of it**: nothing of a letter below y 828, in any
  framing.
- **The margins.** All type stays inside x 120 to 1800, in every framing.
- **Entrances and moves.** One exit pair, both to the right, from `o2`'s end + 0.10 (45.305):
  Tavi slides 360 px (0.45 s, power2.in), Merc 800 px (0.60 s, power2.in), never closer than
  510 px to her. Two leaps in, Lesson 4's `leap` (crouch 0.15 s off frame, 0.43 s in the air,
  carried in from 300 px beyond the edge), both starting at `title` + 2.745 (49.25; in the air
  49.40 to 49.83, settled 50.05): Merc from the left to (110, 840), Tavi from the right to
  (1800, 840). Merc's two hops, in the silence before `b53`: (110, 840) to (700, 840) from
  `b49`'s end + 0.185 (489.25), and on to (1290, 840) from 0.65 s later (489.90; landed 490.53),
  each carried 590 px at a constant speed through its 0.41 s in the air, its apex about 120 px,
  slowing to rest over the landing's first 0.1 s; nothing is drawn below y 300 between x 0 and
  1400 while he is in the air. A size change in place eases over 0.7 s (power2.inOut) about the
  feet point: to Small on `o5` (107.72 to 108.42), back to Corners from `sing` + 0.02 (308.20 to
  308.90), to End from `end` + 0.05 (Tavi hops 190 px left).
- **Text and marks** fade in over 0.2 s from their word and out over 0.2 s unless a row says
  otherwise; **every fade shorter than 0.3 s is linear**. "Up fast" is 0.3 s: the label rises
  16 px on power3.in while its alpha falls linearly, in its own composited layer; a label's
  switch (0.25 s) eases its slides and keeps its alphas linear. No two separate labels land
  within 0.4 s. Counted pulses as STORYBOARD § Type.
- **Ring timers**: r 24 (stroke 3 px, dot r 3.5), standing 16 px after the measured end of their
  line or of their last pill's outline, centred on the line's middle. Each draws round over its
  pause and fades out over the 0.2 s after it, linear.
- **Capsules.** A pill, a chip or a feel capsule holds its type 12 px or more inside its outline:
  pills are 56 high for 32 px type, with a 24 px pad; chips are 54 high for 30 px type, with a
  14 px pad (the siren's chip 62 high for 36 px type, with a 16 px pad); feel capsules 54 high
  for 30 px type, with a 24 px pad. A capsule is its text's measured advance plus its two pads
  wide. Its baseline centres the family's ascender and descender on the capsule's middle line
  (`cap_base`). **A pill's check** is `L.pill`'s own, 22 px, centred 19.5 px outside the pill's
  left end; the board leaves that place clear wherever a pill is checked (1g, 6f, 8g, 9g).
- **Paragraphs.** Several lines of one text are one object, set with the leading given; the 12 px
  rule is between objects.
- **Moving type.** Type that moves slower than about 60 px a second (the cards' drift, any line
  leaving "up fast" in its slow start, world labels under a slow push) is drawn in its own
  composited layer and moved by a CSS transform at sub-pixel positions, never by SVG attributes.
  **World type that changes size is rasterised at its largest size**: the column's labels and the
  bracket's label at 1.3x (S1), the chart's marks at 1.1x, the guide's labels at 1.5x.
- **Captions.** Everything essential above y 896; the care card above y 864; no type below y 828.

## World (F0, `s = 1`)

### The column (`L.column`; every group)

One drawing placed by four numbers: its left edge `xL`, its width `w`, its foot `yF` and its line
pitch `h`. Its 25 lines stand at `y(n) = yF - h n`, n = 0 (the lowest note) to 24 (the highest);
its outline is x `xL` to `xL + w`, y `y(24)` to `y(0)`. Nothing on the film names a note; this
file does, for builders: n 0 is A2, n 24 is A4 (FACTS 102).

| Place | Used | xL | w | yF | h | Outline |
| ----- | ---- | -- | - | -- | - | ------- |
| C0 | S1 to S4 (Lesson 6's own place for it) | 300 | 360 | 778 | 22 | x 300-660, y 250-778 |
| P1 | S5, S6 (with its field, below) | 300 | 260 | 648 | 22 | x 300-560, y 120-648 |
| P3 | S7 | 520 | 414 | 727 | 25.3 | x 520-934, y 120-727 |
| P4 | S8 | 420 | 280 | 758 | 22 | x 420-700, y 230-758 |
| card | S8's mix-up card | 620 | 174 | 604 | 14 | x 620-794, y 268-604 |
| PR | S12 (with its field) | 300 | 260 | 668 | 22 | x 300-560, y 140-668 |

- **Frame 0's look** (0.00 to 12.97; Lesson 6's `s13-next`, `colLook`): 24 cells; the row lines
  and the outline at ink 24 %, 1 px on screen; fills ink 2.5 %; the middle half (n 6 to 18) lit as
  twelve separate row bands, chrome 18 %, 4 px apart on screen; the six rows at each end at 60 %
  of their rest. Three chrome beads r 14 on the centre line, x 480, at y 778, 514 and 250.
- **The lines look** (from 14.17, and everywhere after): 25 lines at ink 30 %, 1 px on screen;
  the outline at ink 24 %; **the band** n 6 to 18 one fill at ink 14 % between two 2 px chrome
  edges on the lines n 6 and n 18; **the ends** n 0 to 6 and n 18 to 24 the room's dark under a
  hatch (1 px chrome lines at 45 degrees, 8 px apart, 30 %). A line that lights goes to ink 50 %
  across the column for as long as its note sounds.
- **The two labels** (world; Outfit 600, ink; they keep these sizes at every place and grow only
  with the camera): right-aligned 16 px left of the column, at x `xL - 16`. "middle" 36 px,
  baseline `y(12) + 12.7`; "the ends" 30 px, baseline `y(21) + 10.6`.

  | Place | "middle" | "the ends" |
  | ----- | -------- | ---------- |
  | C0 | x 173-284, baseline 527 | x 169-284, baseline 327 |
  | C0 at F-col | 47 px, x 135-279, baseline 487 | 39 px, x 130-279, baseline 227 |
  | P1 | x 173-284, baseline 397 | x 169-284, baseline 197 |
  | P3 | x 393-504, baseline 436 | x 389-504, baseline 206 |
  | P4 | x 293-404, baseline 507 | x 289-404, baseline 307 |
  | card | 30 px, x 512-604, baseline 447 | 30 px, x 489-604, baseline 321 |
  | PR | x 173-284, baseline 417 | x 169-284, baseline 217 |

- **The bracket** (C0 only): a 2 px chrome bracket (vertical) at x 684 from y 778 to y 250, tick
  10. Its three ticks at y 778, 514 and 250 are the three beads, arrived (4.31 to 4.91: each
  slides 204 px right and shrinks from r 14 to a 10 px tick, 0.6 s, power2.inOut, 0.08 s apart,
  the foot first). Its label Outfit 600 40, ink, x 704, baseline 526: "2 octaves" (to x 876);
  "2 octaves · 24 semitones" (to x 1137; at F-col 52 px, x 825 to 1388, baseline 486); "the
  whole tune: 9 of 24 semitones" (to x 1304; at F-col x 825 to 1605).
- **A bead on a line**: centre on `y(n)` exactly. The note is r 12 at C0 (r 10 in the chart and
  on the guide); the tune's beads are below.

### The slice (`L.slice`; S1, S8, S12)

Seven beads on the lines n = 7, 7, 14, 14, 16, 16, 14 (E3 E3 B3 B3 C♯4 C♯4 B3), joined in order
by a 2.5 px amber thread, inside a gold frame: a 3 px outline centred 2 px outside the column,
from the line n 7 to the line n 16.

| Place | Beads' x (i = 0 to 6) | Beads' y (n 7, 14, 16) | r | Frame |
| ----- | --------------------- | ---------------------- | - | ----- |
| C0 | 345 + 45 i (345 to 615) | 624, 470, 426 | 9 | x 298-662, y 426-624 |
| C0 at F-col | 358.5 + 58.5 i (358.5 to 709.5) | 613.2, 413.0, 355.8 | 11.7 | x 297-771, y 356-613 |
| P4 | 455 + 35 i (455 to 665) | 604, 450, 406 | 8 | x 418-702, y 406-604 |
| card | 641.75 + 21.75 i | 506, 408, 380 | 5 | x 618-796, y 380-506 |
| PR | 332.5 + 32.5 i | 514, 360, 316 | 8 | x 298-562, y 316-514 |

- **The close** (1g, 28.30 to 29.10, power2.inOut): the frame starts on the column's whole
  outline (n 0 to 24) and its foot rises to n 7 while its top falls to n 16.
- **The count** (1g): the nine steps between n 7 and n 16 as nine cells, gold 30 %, each 2 px
  short of its two lines, lit foot to top 0.09 s apart from 30.12, easing back by 31.60.
- **The lift and the slide** (1h; Lesson 6's `L.TUNE.lift`, rigid): off 35.59 to 35.79 (6 px up,
  15 % brighter, the column's lines to 40 %); up six lines 35.85 to 36.55 (power2.inOut; 132
  world px, 171.6 on screen); rest to 36.70; back 36.70 to 37.40; down 37.40 to 37.60. At its
  top the frame is y 294 to 492 (at F-col y 184 to 442), its upper four steps inside the hatch.
- "9 of 24" (S8): Outfit 600 48, ink, right-aligned x 404, baseline 440 (x 253 to 404), with a
  2 px gold rule 8 px under its baseline. In the card it is replaced by "“Twinkle”: 9 of 24
  semitones" Outfit 600 40, x 1010, baseline 456 (to x 1520). In the recap: Outfit 600 48, x 600,
  baseline 432 (to x 1213), the gold rule under "9 of 24".

### The cold open (S1; frame 0 at F0, then F-col from 5.61 to 37.60, then F0)

Frame-fixed (`hud`) unless marked world.

- Kicker "FIND YOUR PITCH · LESSON 07" at (120, 110), to x 752, from frame 0; out 4.10 to 4.30.
- Her belief "more notes = a better singer?" Outfit 600 36, ink-2, right-aligned x 1800 (x 1330
  to 1800), baseline 596, a dashed underline 12 px under it; in 3.17, out up fast 15.85 to 16.15.
- The tune's tag "“Twinkle, Twinkle”" Outfit 600 36, ink, x 860, baseline 180 (to x 1157); in
  5.75, out up fast 34.25 to 34.55.
- The pills (Outfit 600 32, 56 high, pad 24): "Most of it" x 900 to 1084, centred y 262; "Less
  than half" x 900 to 1151, centred y 336. The check's place, x 869 to 892 at y 336, stays clear.
  The ring timer centred (1193, 336).
- Her tag "most of it?" Outfit 600 32, ink-2, dashed under, x 1102 (to x 1255), on the first
  pill's baseline; the kind line "a fair guess" takes its place (to x 1268), ink.
- "you choose where" serif italic 48, ink, x 860, baseline 410 (to x 1153); in 35.80, out up
  fast 42.10 to 42.40.
- **The chip by Merc** (a panel x 756 to 1156, y 690 to 806, 1.5 px outline, radius 12):
  "comfortable middle:" Outfit 600 36, x 776, baseline 736; "where singing feels easiest" Outfit
  600 30, x 776, baseline 780. It ends 54 px left of Merc's body and 44 px under the band's foot
  edge (y 646 at F0).
- **The hook** (carried to S2): serif italic 60, ink, centred x 960: "Why is your comfortable
  middle" baseline 130 (x 618 to 1302); "worth more than your highest note?" baseline 200 (x 577
  to 1343). Its ink ends at y 213, 37 px over the column's top.
- World, at F-col: the column x 300 to 768, y 127 to 813, 28.6 px a line; the band's edges at
  y 298 and 641; the bracket at x 799; the labels as § The column.

### The title (S2; Lessons 4 to 6's `s02-title`)

The staff (lowest line y 696, 28 px apart: 584 to 696), the bead's rest (1060, 640) on the middle
line, the 4 % zoom, the five chimes' notes at x 560, 760, 960, 1160, 1360. The hook on its S1
pixels (baselines 130 and 200). The title chrome serif italic 120, centred, baseline 360 (x 340 to
1580), "Slides, sirens and your range", in from `title` + 0.255 (46.76); "Find Your Pitch · Lesson
07" Outfit 600 48, ink, centred, baseline 460 (x 678 to 1242), in from `title` + 0.655 (47.16),
124 px over the staff's top line. The type leaves up fast from `title` + 2.425 (48.93); the
column's lines (C0, the lines look, no labels, no bracket) come up 48.93 to 49.23, linear.

### The promise (S3; the column at C0)

- Kicker "BY THE END" at (120, 110), in 50.12; out up fast 59.42 to 59.72.
- Three labels, Outfit 600 44, ink, x 760: "warm up: one gentle siren" baseline 250 (to x 1267);
  "start to find your comfortable middle" baseline 310 (to x 1493; its ink y 278 to 319, 63 px
  over the band's top edge at y 382); "voice types: what they can and can’t tell you" baseline
  370 (to x 1623). Out up fast 59.42 to 59.72.
- The note (r 12, chrome) lands on the column's centre at (480, 624), the line n 7, at 50.25;
  its glide 52.38 to 53.78 to (480, 426) and back.
- Six small outlines (2 px chrome, each 70 x 132): x 820 + 110 i to 890 + 110 i, y 590 - 22 i to
  722 - 22 i (i = 0 to 5); in 57.13 + 0.12 i; the stretch all six share, y 590 to 612, lights
  once on "can’t"; out 59.42 to 59.72.

### The recall (S4; the column at C0)

- Kicker "FROM LESSON 3" at (120, 110), in 61.61; out 72.70 to 72.90.
- The note hops from (480, 624) to (480, 470), the line n 14 (64.02 to 64.42, an arc 30 px out to
  the right, landing squash).
- **The folds** (`L.folds`, Lesson 5's): centred (1010, 470), scale 1 (its 340 px box, x 840 to
  1180, y 300 to 640), state `slit`, `vib` 1; grown from a chrome ring 65.47 to 66.37.
  Stretched (69.31 to 70.31): 1.25 times as long along their own length, front to back, which
  is the screen's height (their box y 257.5 to 682.5), strokes from 8 to 6 px; from 71.97 the
  shimmer at 27 a second of drawn time. Their label "vocal folds, from above" Outfit 600 30,
  ink-2, centred x 1010, baseline 728 (x 852 to 1168).
- The question serif italic 56, ink, centred x 960, baseline 190 (x 492 to 1428); its ring timer
  centred (1468, 170). The answer "longer and tighter: faster" serif italic 64, centred, baseline
  192 (x 672 to 1248), a switch at 69.80; out up fast 73.20 to 73.50 (in S5).

### The chart at P1 (S5, S6; `L.rangeChart`)

- **The field**: the column's 25 lines run on from x 560 to x 1640 (ink 12 %, 1 px), time left to
  right at 180 px a second from x 560. The band's fill (ink 7 %) and the ends' hatch (20 %) run
  the field's width from 80.245 (0.2 s, linear) and stay. The shelf under the chart is y 670 to
  828.
- **The opening** (73.59 to 74.79, power2.inOut): `xL` stays 300; `w` 360 to 260; `yF` 778 to
  648; the lines' right ends run from x 660 to x 1640. The note rides the line n 14 from (480,
  470) to (430, 340).
- **The siren's path** (FACTS 102): (560, 494) at 0 s, (1064, 296) at 2.8 s, (1136, 296) at
  3.2 s, (1640, 494) at 6.0 s: the lines n 7 and n 16, straight between the points. The head is
  the note (r 10): parked at (560, 494) from 79.07 as an amber ring; sweeping at `x = 560 + 180
  t`. Lit, the line is 5 px amber with a 12 px halo; settled, 4 px at 70 %.
- **Chapter 2's strokes** on the same path: the plain line as above; the lip trill 10 px wide
  dashes, one every 1/22 s of the siren's time (8.18 px along x at this place: a 5.2 px dash and
  a 3 px gap), amber; "ng" two 2.5 px amber lines offset 11 px from the path along its normal.
  The three together are 24.5 px across.
- Chapter 1's marks (world, Outfit 600 36, ink): "no steps" x 640, baseline 357 (to x 774);
  the turn's bracket 2 px chrome at x 1100 from y 296 to y 252; "turns round here" x 1124,
  baseline 274 (to x 1391); "never the whole range" x 600, baseline 197 (to x 961). All out up
  fast 98.44 to 98.74.
- The stanza (world, Outfit 600 30, ink, centred x 1100): "gentle" baseline 380; "about speaking
  volume" baseline 424; "only as high as is easy" baseline 468.
- Frame-fixed, in the shelf: the siren's chip "siren: one smooth glide, up and back down" Outfit
  600 36 in a capsule x 603 to 1317, centred y 730 (62 high); in 76.92, out up fast 86.75 to
  87.05. **The care card of chapter 1** (a panel x 440 to 1480, y 690 to 822): the leaf icon 36 px
  at (464, 712); "Sore, hoarse or unwell today? Just listen along." Outfit 700 34, ink, x 516,
  baseline 738 (to x 1241); "Lesson 3’s care lines still apply: stop if your voice feels scratchy
  or hoarse." Outfit 500 30, ink-2, x 472, baseline 794 (to x 1438). In 98.75.
- **The key** (S6; frame-fixed, in the shelf, names Outfit 600 36, on baseline 753): the "oo"
  sample a 10 px amber line x 250 to 370 at y 740, "oo" x 398, an ink tick r 11 at (466, 740);
  the lip trill's sample 20 px wide dashes (a 15.6 px dash, a 9 px gap) x 520 to 640, "lip trill"
  x 668 (to x 770); the "ng" sample two 7.5 px lines 16.5 px above and below y 740, x 830 to 950,
  "ng" x 978 (to x 1019). "one line · three sounds" Outfit 600 36, ink, x 250, baseline 692 (to
  x 602); in 145.61.
- **The workbench** (S6; frame-fixed): a panel x 1060 to 1700, y 548 to 820 (2 px outline, radius
  16, the card ground). The lips x 1090 to 1330, y 574 to 794, "brrr" Outfit 600 36, x 1380,
  baseline 700. The side view x 1090 to 1340, y 574 to 794; "soft palate:" Outfit 600 30, ink,
  x 1380, baseline 622, over "the back of the roof" and "of your mouth" at ink-2 (baselines 660
  and 698); "as in “sing”" Outfit 600 30, x 1380, baseline 772. Both drawings (6j): the lips
  x 1090 to 1330 and the side view x 1410 to 1670, y 566 to 756; "partly closed" Outfit 600 36,
  centred x 1380, baseline 800. The open question (6k): a 3 px chrome ring r 30 centred (1124,
  668) round a serif "?"; "do they help singers?" Outfit 600 40, x 1184, baseline 650 (to x 1561);
  "studies that test singers: still few" Outfit 600 30, x 1184, baseline 712 (to x 1623).
- Chapter 2's pills (frame-fixed, Outfit 600 32): "The line changes" x 640 to 928, centred y 580;
  "The same line" x 640 to 885, centred y 652; the check's place x 609 to 632; the ring timer
  centred (927, 652).

### The column alone (S7; P3)

- **The closing and the growth**: the field's lines draw back to x 560 (169.05 to 170.05), then
  `xL` 300 to 520, `w` 260 to 414, `yF` 648 to 727, `h` 22 to 25.3 (169.25 to 170.45,
  power2.inOut), the labels following.
- The range's bracket: 2 px chrome at x 962 from y 727 to y 120, with a chrome bead r 8 at each
  end. "range: lowest note to highest" Outfit 600 40, ink, x 990, baseline 380 (to x 1509); "2
  octaves: a guide, not a rule" Outfit 600 36, x 990, baseline 440 (to x 1448). Both out up fast
  180.13 to 180.43.
- The chip "range" x 990 to 1098, centred y 424; "one study · repeated recordings" Outfit 600 32,
  x 990, baseline 330 (to x 1440); "varied by several semitones" Outfit 600 36, x 990, baseline
  520 (to x 1438); the chip "illustration" x 990 to 1164, centred y 594.
- **The drift** (181.19 to 190.70): each end bead moves along x 962 among four places besides its
  own, 25.3 and 50.6 px above and below it (the top end between y 69 and y 171; the foot between
  y 676 and y 778), about one move every 1.2 s (0.5 s each, sine.inOut; the order seeded), the
  bracket stretching with them; each place it leaves keeps a 20 px chrome tick at 35 %.

### Chapter 4 (S8; the column at P4, the gauge, the trace)

- **The move to P4** (193.90 to 195.10) starts from F-range's pixels of P3 (§ The cuts).
- **The gauge** (`L.pushGauge`; world): a bar x 720 to 1420, y 120 to 144 (2 px chrome outline,
  its fill chrome 60 % from x 720). On one row above it, baseline 100: "less" Outfit 600 30, x 720
  (to x 770); "push" Outfit 600 36, centred x 1070; "more" Outfit 600 30, right-aligned x 1420.
  Under it: "illustration: the shape, not measurements" Inter 400 30, ink-2, x 720, baseline 184
  (to x 1258). The fill's length for the note n is `700 (0.12 + 0.88 ((n - 8) / 16)^2)`: 238 px
  at n 0, 84 px at n 8, 700 px at n 24.
- **The trace**: the dot for the note n at `x = 720 + 700 (0.12 + 0.88 ((n - 8) / 16)^2)`,
  `y = 758 - 22 n` (r 5, chrome), joined in order by a 3 px chrome line: (958, 758) at n 0, (804,
  582) at n 8, (958, 406) at n 16, (1420, 230) at n 24. The hairline 1 px chrome from the fill's
  end at y 144 down to the newest dot. The field's faint lines run from x 700 to x 1420.
- **The climb** (FACTS 102): the note (r 10, chrome, lit ink) on the column's centre x 560, at
  the line n from `climb` + 0.25 n for n 0 to 8, held at n 8 to + 2.75, then n 9 at + 2.75 and
  one line every 0.25 s to n 24 at + 6.5, held to + 7.0; each move a 0.02 s slide.
- "least" Outfit 600 36, ink, x 824, baseline 595 (to x 904).
- Frame-fixed: her belief "a good singer has the widest range?" Outfit 600 36, ink-2, dashed
  under, x 1040, baseline 540 (to x 1620). The study's label "one small study · quietest notes"
  Outfit 600 32, x 1040, baseline 540 (to x 1482). The pills (Outfit 600 32): "At the very
  bottom" x 1080 to 1397, centred y 560; "Higher up" x 1080 to 1269, centred y 634; the check's
  place x 1049 to 1072; the ring timer centred (1311, 634). Her tag "at the bottom?" x 1415 (to
  x 1627), on the first pill's baseline. The kind line "a fair guess: higher notes do need more
  push" Outfit 600 32, ink, x 1040 (to x 1678), on that baseline.
- **The chip left of the gauge** (frame-fixed; a panel x 150 to 690, y 62 to 178): "comfortable
  middle" and "= tessitura" Outfit 600 36, x 172, baseline 108 (to x 669); "where singing feels
  easiest" Outfit 600 30, x 172, baseline 152; a 2 px chrome tie from (690, 132) to the bar's
  left end at (720, 132).
- **The mix-up card** (frame-fixed; a panel x 290 to 1630, y 100 to 790, 2 px outline): "COMMON
  MIX-UP" Mono 30, ink-2, x 330, baseline 162; "a good singer has the widest range" serif italic
  60, ink, x 330, baseline 232 (to x 1056), a dashed underline 14 px under it; the figure: the
  column at `card` (above) with its two labels at 30 px and its slice; the trace at `x = 806 +
  434 (0.12 + 0.88 ((n - 8) / 16)^2)`, `y = 604 - 14 n` (nearest dot (858, 492), top (1240,
  268)); "least" Outfit 600 30, x 878, baseline 502; "“Twinkle”: 9 of 24 semitones" as § The
  slice; "BETTER" Mono 30, ink-2, x 330, baseline 668; "a slice, sung with ease, in your
  comfortable middle" serif italic 56, x 330, baseline 736 (to x 1339). **The shrink** (245.48 to
  246.28): the column from P4 to `card`; the trace's origin from 720 to 806, its length from 700
  to 434.

### Chapter 5 (S9; `L.bands`, `L.singers`)

- **The six bars** on the wide axis, 12 px a semitone, `y(m) = 658 - 12 (m - 40)` for the MIDI
  note m (never shown): each 216 px wide, 2 px chrome outline, fill ink 2.5 %.

  | Band | x | y (top to foot) | Name's baseline, centred on | Middle bead (r 12) |
  | ---- | - | --------------- | --------------------------- | ------------------ |
  | Bass | 222-438 | 370-658 | 348, x 330 | (330, 514) |
  | Baritone | 474-690 | 334-622 | 312, x 582 | (582, 478) |
  | Tenor | 726-942 | 274-562 | 252, x 834 | (834, 418) |
  | Alto | 978-1194 | 214-502 | 192, x 1086 | (1086, 358) |
  | Mezzo-soprano | 1230-1446 | 166-454 | 144, x 1338 | (1338, 310) |
  | Soprano | 1482-1698 | 130-418 | 108, x 1590 | (1590, 274) |

  Names Outfit 600 36, ink. Her dashed "tenor?" and "alto?" stand at Tenor's and Alto's name
  places. The first bar comes from the card's column (260.12 to 261.12: `xL` 620 to 222, `w` 174
  to 216, the outline's top from 268 to 370 and its foot from 604 to 658), its slice, band, hatch,
  labels and trace fading over the first 0.4 s.
- **The overlaps**: for each neighbouring pair, a fill at ink 10 % from the left bar's centre x to
  the right bar's, from the lower bar's top down to the higher bar's foot (Bass and Baritone: x 330
  to 582, y 370 to 622; and so on), in 303.32 + 0.16 i.
- **Small** (9e to 9j): the six bars at 0.37 about their box's top left, moved to x 222 to 768,
  y 250 to 445, outlines at 60 %, no names.
- Frame-fixed, in the shelf: the chip "voice type: a name for a kind of voice" Outfit 600 32, ink,
  x 250, baseline 742 (to x 781). Tavi's summary "1 range · 2 comfortable middles · 2 labels"
  Outfit 600 40, centred x 960, baseline 772 (x 597 to 1323). "a label, not a box" serif italic
  56, x 250, baseline 744 (to x 590); "the spans overlap" Outfit 600 32, x 660, baseline 742 (to
  x 914); "broad bands; books draw them differently" Inter 400 30, ink-2, x 1000, baseline 742
  (to x 1546).
- **The singers** (world), 18 px a semitone, `y(m) = 636 - 18 (m - 57)`: the range bar 200 px
  wide, y 150 to 636 (2 px chrome outline, fill chrome 10 %). One bar x 1030 to 1230, its tags
  Outfit 600 36, ink, baseline 128: "Singer A" right-aligned x 1114, "Singer B" from x 1146. Split
  (288.19 to 288.99): bar A to x 760 to 960, bar B to x 1300 to 1500, each tag centred over its
  bar (x 860, x 1400). The brackets (3 px chrome outlines, 14 px right of their bars): A at x 974
  from y 510 up to y 294; B at x 1514 from y 582 up to y 366. "could be a soprano" Outfit 600 36,
  centred x 860, baseline 690; "could be a mezzo-soprano" centred x 1400, baseline 690 (x 1187 to
  1613). Small (9j): the two bars at 0.3, x 240 to 300 and x 330 to 390, y 130 to 250.
- Frame-fixed: the pills "Yes, the same type" x 1300 to 1615, centred y 330; "Not always" x 1300
  to 1508, centred y 404; the check's place x 1269 to 1292; the ring timer centred (1550, 404).
  "where it is most comfortable" Outfit 600 36, x 1290, baseline 340 (to x 1752); "how it sounds"
  x 1290, baseline 400.

### The guide and the turn (S10, S11; `L.guide`, `L.TURN`)

- **The guide** (world): 25 plain lines at `y(j) = 600 - 18 j`, j = 0 to 24 (y 600 up to y 168),
  from x 900 to x 1700, ink 10 %, 1 px on screen; no outline, no band, no hatch, no names. Time
  runs at 133.33 px a second from x 900. A hill from the line j0 is (900, y(j0)), (1273.3,
  y(j0 + 9)), (1326.7, y(j0 + 9)), (1700, y(j0)).

  | Hill | j0 | Foot, top (F0) | At F-turn | At F-sing |
  | ---- | -- | -------------- | --------- | --------- |
  | Merc's | 2 | y 564, 402 | (840, 595.2) to y 400.8, to (1800, 595.2) | - |
  | Tavi's | 14 | y 348, 186 | (840, 336) to y 141.6 | - |
  | the viewer's | 8 | y 456, 294 | (840, 465.6) to y 271.2 | (600, 528), (1160, 285), (1240, 285), (1800, 528) |

  A host's path is amber: lit behind the head, 5 px with its halo; at rest 4 px at 50 %. The
  viewer's is a 2 px chrome outline, dash 7 6. The head is the note, r 10 (12 on screen at F-turn,
  15 at F-sing).
- World labels: "Nothing listens" Outfit 600 30, ink, x 900, baseline 640; "listening along?
  watch the line" Outfit 600 32, x 1150, baseline 640 (to x 1582). The three on the hill (Outfit
  600 30): "easy low note" x 940, baseline 596; "only as far as is easy" centred x 1300, baseline
  376; "back down" x 1540, baseline 440. Tavi's questions (Outfit 600 36, ink-2, dashed under):
  "hit your notes?" and "voice flips?" x 920, baseline 260; "copy the slide, not the notes" Outfit
  600 36, ink, x 920, baseline 210 (to x 1368); the small hill with its break in x 1150 to 1450,
  y 190 to 290 (a 3 px amber line that jumps 14 px up a third of the way along its rise); "a change
  of register · every voice has them" Outfit 600 30, x 920, baseline 330 (to x 1490). "Merc:
  lower" Outfit 600 48, ink, centred x 1300, baseline 520 (x 1173 to 1427), a blue dot r 6 at
  (1151, 503); "Tavi: an octave up" centred x 1300, baseline 322 (x 1106 to 1494), an orange dot
  at (1084, 305). "notice where it feels easiest" Outfit 600 36, centred x 1300, baseline 420
  (at F-sing 54 px, centred x 1200, baseline 474).
- Frame-fixed: the title "warm-up: one gentle siren" serif italic 56, ink, x 900, baseline 130
  (to x 1437), and after it the "ng" sample (two 7.5 px lines, x 1480 to 1540, round y 116) and
  "ng" Outfit 600 36, x 1568, baseline 130; out up fast 340.55 to 340.85.
- **The care card** (frame-fixed; a panel x 236 to 570, y 250 to 640, 2 px outline): the leaf icon
  32 px at (256, 270); the comfort line Outfit 700 36, x 256, baselines 344, 386 and 428 ("Sore,
  hoarse or", "unwell today?", "Just listen along."); six rings r 7 (2 px chrome, filled chrome
  when said) centred y 468 at x 263 + 30 i; the stop line Outfit 700 36, x 256, baselines 530, 572
  and 614 ("Stop immediately", "if anything feels", "uncomfortable."; to x 547). It leaves by
  lines 405.64 to 406.04.
- "Your siren" serif italic 64, ink, x 256, baseline 200 (to x 492); in 394.11; it switches to
  "How did that feel?" (x 262, baseline 200, to x 669) at 405.64.
- **The feel block** (frame-fixed): capsules Outfit 600 30, 54 high, pad 24: "Easy" x 262 to 375
  and "Workable" x 391 to 570, centred y 262; "Effortful" x 262 to 426, centred y 326;
  "Uncomfortable" x 262 to 517, centred y 390. A lit capsule fills as a chip (chrome 18 %, its
  text ink). Tavi's "effortful?" Outfit 600 30, ink-2, dashed under, x 444 (to x 572), on the
  third capsule's baseline. The line slot Outfit 500 30, ink, x 262, baseline 458: "enough singing
  for today", "rest before you sing again", "one gentle siren, done", one at a time.
- **The doctor lines at full size** (frame-fixed): Inter 400 40, seven lines, x 262, baselines 516
  to 816, 50 apart (ink y 487 to 824, to x 823): "If hoarseness or discomfort lasts" / "more than
  a couple of weeks," / "see a doctor (a GP or an ear," / "nose and throat specialist)." / "If
  it’s very painful, or breathing" / "or swallowing is hard," / "get help straight away." (FACTS
  § 3, word for word). The underlines 2 px chrome, 12 px under their baselines: under "see a
  doctor" on line 3 and under "get help straight away." on line 7, each drawn left to right over
  0.6 s. In 416.60; out 434.27 to 434.57.
- The noticing line (frame-fixed, serif italic 52, ink, centred x 1320): "where did the glide
  feel easiest?" baseline 540 (x 1035 to 1605); "near your comfortable middle" baseline 606
  (x 1039 to 1601).

### The recap and the cards (S12)

- Kicker "QUICK CHECK" at (120, 110), in 451.83; out in the break.
- The question line (frame-fixed, centred x 960, baseline 104): "What does a siren look like?"
  serif italic 56 (x 687 to 1233; ring timer centred (1273, 84)); "the best singers have the
  widest range?" serif italic 52, ink-2, dashed under (x 608 to 1312; ring timer (1352, 86));
  "Same range: the same voice type?" serif italic 56 (x 628 to 1292; ring timer (1332, 84)).
- **The recap chart at PR**: the column as § The column; its field x 560 to 1640 as P1's. The hill
  (card 1): (560, 514), (1064, 316), (1136, 316), (1640, 514), a 4 px amber line, drawn 458.12 to
  460.10. "a smooth hill · no steps" serif italic 56, ink, centred x 960, baseline 750 (x 739 to
  1181).
- Card 3: the bar x 660 to 860, y 150 to 636 (the singers' drawing); bar B slides to x 1060 to
  1260 (485.30 to 486.10); brackets at x 874 (y 510 to 294) and x 1274 (y 582 to 366). Her guess
  "not always?" Outfit 600 36, ink-2, dashed under, right-aligned x 630, baseline 400 (x 438 to
  630); its check r 11 centred (411, 388).
- **The rest card** (a panel x 1034 to 1690, y 96 to 388): "after “Effortful”, “Uncomfortable”"
  and "or listening along" Outfit 600 30, x 1062, baselines 150 and 188; "Rest today" serif italic
  72, x 1062, baseline 268; "The Vocal Range Test will be here when" and "your voice feels
  comfortable" Outfit 500 30, x 1062, baselines 322 and 360 (to x 1577).
- **The practise card** (a panel x 130 to 1010, y 96 to 820), all from x 162: "Felt easy or
  workable?" Outfit 600 30, baseline 150; "Practise it." Outfit 600 36, baseline 200; "Vocal
  Range Test" serif italic 96, baseline 296 (to x 717); a 2 px chrome rule at y 330, x 162 to 980;
  the glyph in x 162 to 298, y 360 to 400 (a hill 50 px wide and 24 high from x 162; a level bar
  x 222 to 252; five dots r 4 at x 262 + 9 i, y 380), and after it "glide · hold · sing back five
  notes" Outfit 600 36, x 322, baseline 390 (to x 827); "mercurypitch.com/vocal-range-test" Outfit
  600 48, baseline 470 (to x 946), a 2 px chrome underline 10 px under it; "free, in your browser"
  Outfit 600 30, baseline 524; the notes Outfit 500 30, ink-2, baselines 592, 634 and 676 ("it
  scores the five notes and the hold", "the span: today’s measurement, not a score", "a broad
  voice-type guide: a label, not a box"); the comfort line Outfit 500 30, baseline 766 ("Sore,
  hoarse or unwell today? Just listen along.", to x 780).
- **The drift** (`card` + 0.005 to + 1.205): both cards rise 14 px (sine.inOut); they leave up
  from `card` + 1.255 (529.95), the rest card first, 0.1 s apart, each rising 24 px.

### The tease and the end card (S13, S14; `L.grid`)

- **The grid** (world): eight beat columns 70 px wide, x 200 to 760, y 300 to 620 (outline and
  column lines at ink 24 %, 1 px; the line between the two bars, at x 480, 2 px chrome 50 %). The
  beats' centres x 235 + 70 k (k = 0 to 7). Numbers "1 2 3 4 1 2 3 4" Outfit 600 48, ink, centred
  on the beats, baseline 366. Claps: chrome beads r 14 at y 450 on k = 0, 2, 4, 6. The dashed
  row: 3 px dashed ink-2 rings r 14 at y 550 on k = 1, 3, 5, 7, and "?" Outfit 600 48, ink-2,
  x 784, baseline 567.
- The words beside it (frame-fixed, x 840): kicker "NEXT TIME" at (120, 110); the tease line
  Outfit 600 44, ink, baselines 330 and 390 ("Same song, same speed.", "Only the claps move.");
  Lesson 8's hook serif italic 60, ink, baselines 300, 380 and 460 ("Why does the same song",
  "feel different when you clap", "on 2 and 4 instead of 1 and 3?"; to x 1464). The hook stands
  whole from `o15`'s end for 1.0 s and leaves up fast over the scene's last 0.3 s, rising 24 px.
- **The end card** (S14): the grid on `x' = 1380 + 0.45 x`, `y' = 15 + 0.45 y`, so x 1470 to
  1722, y 150 to 294, its "?" and numbers gone, its lines at 24 %; the lockup
  (`assets/brand/lockup-horizontal.svg`) at x 120 to 574, y 80 to 180; "mercurypitch.com/vocal-
  range-test" Outfit 600 64, ink, x 120, baseline 320 (to x 1165); "The Vocal Range Test is free,
  in your browser" Outfit 500 44, ink, x 120, baseline 395 (to x 984). No first-visit line.
  **Clear zone**: x 80 to 1100, y 460 to 880: no type, no drawing and no glow; only the room's
  floor line runs through it. F-end: the room and the grid ride a 3 % zoom about (960, 540); the
  type is frame-fixed.

## Framings

| Framing | s | ox | oy | About | Used | What it holds (screen px) |
| ------- | - | -- | -- | ----- | ---- | ------------------------- |
| F0 | 1 | 0 | 0 | - | most shots | the world as drawn |
| F-col | 1.3 | -90 | -198 | world (300, 660) | 5.61 to 37.60 | the column x 300 to 768, y 127 to 813, 28.6 px a line; the band's edges y 298 and 641; the bracket x 799; its label from x 825, baseline 486, 52 px; the column's labels to x 279 (from x 130); the tune's beads x 358.5 + 58.5 i at y 613, 413 and 356, r 11.7. Merc's keep-out is x 1190 to 1390 and Tavi's from x 1700, both only below y 628 |
| F-siren | 1.06 | -58.2 | -23.04 | world (970, 384) | 86.445 to 86.75 | the chart 6 % closer: the column x 260 to 535, the field to x 1680, y 104 to 664; the hill (535, 501), (1070, 291), (1146, 291), (1680, 501); "the ends" from x 121 |
| F-listen | 1.1 | -64 | -38.4 | world (640, 384) | 125.035 to 142.26 | the chart 10 % closer: the column x 266 to 552, the field to x 1740, y 94 to 674; the path (552, 505), (1106, 287), (1186, 287), (1740, 505); the three strokes 27 px across; "the ends" from x 122. The shelf's key and the workbench are frame-fixed: the path's end stands 43 px over the panel's top |
| F-range | 1.09 | -86.4 | -38.16 | world (960, 424) | 188.33 to 192.025 | the column x 480.4 to 931.7, y 92.6 to 754.3, 27.58 px a line; the bracket x 962.2; its labels from x 992.7 at 1.09 of their sizes; the farthest ghost ticks y 37 and y 810; "the ends" from x 338 |
| F-climb | 1.08 | -64 | -39.52 | world (800, 494) | 225.105 to 225.41 | the column x 390 to 692, y 209 to 779; the gauge's bar x 714 to 1470, y 90 to 116, its words' baseline 68; the trace's nearest dot (804, 589), its top (1470, 209); "the ends" from x 248. The pills and her tag are frame-fixed, 78 px or more right of the trace |
| F-singers | 1.08 | -90.4 | -31.44 | world (1130, 393) | 295.80 to 296.03 | bar A x 730 to 946, bar B x 1314 to 1530, y 131 to 655; the tags' baseline 107; the two labels' baseline 714 (to x 1651); the small bands x 149 to 739 |
| F-turn | 1.2 | -240 | -81.6 | world (1200, 408) | 342.31 to 391.25, 405.025 to 451.36 | the guide x 840 to 1800, its 25 lines at y 638.4 - 21.6 j (y 638 up to y 120); the three hills as § The guide; world labels at 1.2 of their sizes ("Merc: lower" 58 px, baseline 542; "Nothing listens" 36 px at (840, 686)) |
| F-sing | 1.5 | -750 | -156 | world (1500, 312) | 392.45 to 403.025 | the guide x 600 to 1800, y 96 to 744, 27 px a line; the viewer's hill (600, 528), (1160, 285), (1240, 285), (1800, 528); "notice where it feels easiest" 54 px, centred x 1200, baseline 474; "Nothing listens" 45 px at (600, 804); "listening along? watch the line" 48 px from x 975, baseline 804 (to x 1623); the care card's panel ends at x 570, 15 px left of the parked head |
| F-end | 1.03 | -28.8 | -16.2 | world (960, 540) | 549.435 | a slow zoom: the room and the grid 3 % closer |

## Camera moves

Each changes framing on one curve (`s`, `ox`, `oy` together); every move is a push or a pull, so
the layers part at the turn's rates. Outside these the camera is still. Object moves are in
STORYBOARD's camera plan, in brackets. Anchors are the cues and words a builder keys to.

| Time | Move | From | To | Ease | Anchor | Returns |
| ---- | ---- | ---- | -- | ---- | ------ | ------- |
| 4.31-5.61 | push | F0 | F-col | power2.inOut | from `b1`'s first word, 1.3 s | 37.60 |
| 37.60-38.80 | pull | F-col | F0 | power2.inOut | from the slice's set-down (`b4`, "sits." + 0.40), 1.2 s | (its return) |
| 46.505 | cut | - | the title's own zoom | - | `title` | - |
| 50.105 | cut | - | F0 | - | `b5` | - |
| 80.445-86.445 | slow push | F0 | F-siren | `L.steady(6)` | `siren`, its whole length | 86.75 |
| 86.75-87.95 | pull | F-siren | F0 | power2.inOut | from `o4`'s first word, 1.2 s | (its return) |
| 119.035-125.035 | slow push | F0 | F-listen | `L.steady(6)` | `siren-trill`, its whole length | 142.26 |
| 142.26-143.46 | pull | F-listen | F0 | power2.inOut | from `o6`'s first word, 1.2 s | (its return) |
| 180.13-188.33 | slow push | F0 | F-range | `L.steady(8.2)` | from `b17`'s first word to 0.18 s before its second "range" | matched cut at 192.025 |
| 218.105-225.105 | slow push | F0 | F-climb | `L.steady(7)` | `climb`, its whole length | 225.41 |
| 225.41-226.61 | pull | F-climb | F0 | power2.inOut | from `b20`'s first word, 1.2 s | (its return) |
| 288.20-295.80 | slow push | F0 | F-singers | `L.steady(7.6)` | `b27`, its whole length | 296.03 |
| 296.03-297.23 | pull | F-singers | F0 | power2.inOut | from `o13`'s first word, 1.2 s | (its return) |
| 340.91-342.31 | push | F0 | F-turn | power2.inOut | from `b34`'s first word, 1.4 s | matched cut at 451.36 |
| 391.25-392.45 | push | F-turn | F-sing | power2.inOut | from `b38`'s first word, 1.2 s | 403.025 |
| 403.025-405.025 | slow pull | F-sing | F-turn | sine.inOut | `turn` + 6.0, to its end | (its return) |
| 543.235-549.435 | slow zoom | F0 | F-end | sine.inOut | `end`, its whole length | the film ends |

A long move runs between the anchors of the stretch it carries (a siren, the climb, a line); a
short one keeps its board length from its start. When the final voices re-time the film, the
slow push at `b17` and the one at `b27` take their stretches' new lengths: each stays over 8 px a
second at its slowest corner while it lasts under 11.8 s (`b17`'s, 8.2 s on this clock) and 8.8 s
(`b27`'s, 7.6 s); longer than that, its scale goes up in proportion and its still at the larger
framing is checked again.

## Carried from Lesson 6 (fixed)

- **The room**: Lesson 6's (`assets/lib/lesson.js`, `frames.js`, `hosts.js`), seeded as there.
- **Frame 0**: Lesson 6's `s13-next` picture at the last frame where its hook stands whole and
  its column is at rest (its `SHRINK0` less one frame; on its draft 03, 524.60:
  `review/storyboard-00/l6-draft03-tease-524.60.jpg`). On the same pixels by the same code
  (`L.column` at C0, with that scene's `colLook`): the column x 300 to 660, y 250 to 778; its
  twelve lit row bands and its ends at 60 %; the three chrome beads at (480, 778), (480, 514) and
  (480, 250); the bracket at x 684 and "2 octaves" at (704, 526); Merc at (1290, 840) and Tavi at
  (1800, 840), 300, both turned left. **Three things differ from that frame**, each on purpose:
  1. **The hook is not in type.** Lesson 6's frame carries it right of the column (x 780,
     baselines 330 and 410). Here Tavi asks her own question first, and the hook lands at 42.50
     top centre, where it is level with nothing on the column.
  2. **The kicker** "FIND YOUR PITCH · LESSON 07" stands at (120, 110), where Lesson 6's frame
     has none.
  3. **The hosts idle.** Lesson 6's Tavi is at the end of her line.
  The kit step's `lab/kit-frame0/COMPARE.md` measures this film's frame 0 against Lesson 6's
  final render at that frame: the column's lines, the beads, the bracket and the label within
  1 px; the hosts' boxes within 2 px.
- **Chapter cards**: `L.chapterCard(hud, { num, title, baseline: 480, tIn, tOut })` with the
  title at 140 px and the numeral at 250 px for all five; "Sing it" with no numeral at 170 px.
  `tIn` is the cut + 0.05 s (the mark - 0.10); `tOut` is the chapter's first line - 0.48 s. In
  rising 40 px (0.85 s, expo.out), its alpha linear over 0.35 s; out up fast (0.38 s, power3.in).
- **Title (S2)**: Lessons 4 to 6's `s02-title`, with this film's words and the carried hook
  (§ The title). This film's own: the note arrives in flight from the cold open's slice and
  leaves in flight to the column (§ The cuts).
- **The leaps, the hops, the end card's moves**: Lesson 6's, at this film's cues (§ Shared
  formulas). The exit is this film's: both to the right.
- **End card (S14)**: Lesson 6's `s14-end` wipe and timing pattern, this film's words and its
  grid in the column's place.

## The cuts

- **S1 to S2 (46.505).** F0 on the S1 side. **The hook on the same pixels both sides**: serif
  italic 60, ink, centred x 960, baselines 130 and 200 (x 618 to 1302 and x 577 to 1343), at full
  alpha; nothing else of S1 is on screen from 46.10 (the hosts are out by 45.905; the chip, the
  labels, the bracket and the column fade 45.50 to 45.90; the gold frame, the thread and six
  beads 45.80 to 46.10). **The note in flight** on one curve both scenes compute from film time
  (`L.TITLE.arrive`): from the tune's first bead at (345, 624), r 9, lifting at `hook`'s start +
  0.395 (46.00), a cubic through (560, 430) and (900, 520) to the title bead's rest (1060, 640),
  sine.out, landing at 46.90, amber to chrome over its first 0.4 s, growing from r 9 to the title
  bead's r 22 over its last 0.3 s. At the cut it is at about (926, 566) **(provisional: the lab
  confirms the curve clears the hook's second line, whose ink ends at y 213, and the staff's top
  line as it fades in)**. S2's staff fades in from the cut (0.3 s); no hosts.
- **S2 to S3 (50.105).** F0 on the S3 side. **The note in flight back** on one curve from film
  time (`L.TITLE.flight`, re-aimed): lifting off its rest (1060, 640) at `title` + 2.745 (49.25),
  a cubic through (900, 420) and (600, 480) to the column's centre on the line n 7, (480, 624),
  sine.out, landing at 50.25, shrinking from r 22 to r 12 over its last 0.3 s. At the cut it is
  at about (490, 613) **(provisional: the lab confirms the flight clears the fading staff)**. The
  column at C0 in the lines look, at full since 49.23, with its band and hatch and without its
  labels or bracket. Both hosts landed (settled 50.05): Merc (110, 840), Tavi (1800, 840), 300;
  m-blue and m-orange span the cut. The title's type is gone by 49.23, its notes and staff by
  49.83.
- **S3 to S4 (59.74, `act1` - 0.15).** F0. The column at C0 (lines look, band, hatch, no labels);
  the note at rest at (480, 624); the kicker, the three labels and the six outlines gone (59.72).
  Hosts at Corners. S4 dims the column (its lines and fills to 25 %, its edges and hatch to
  10 %, what crosses the title's ink to 0) from 59.79.
- **S4 to S5 (73.17, `o3`; group A to B).** F0. The column at C0; the note at (480, 470), the
  line n 14; the folds stretched (box y 257.5 to 682.5) with their label; the answer "longer and
  tighter: faster" (baseline 192), which S5 takes out up fast from 73.20. The kicker is gone
  (72.90). Hosts at Corners. Nothing changes at the cut but the scene.
- **S5 to S6 (105.865, `act2` - 0.15).** F0. The chart at P1 with the plain hill (4 px amber at
  70 %), the band's fill and the ends' hatch across the field, the column's two labels, the
  stanza's three lines, the care card of chapter 1 in the shelf. Hosts at Corners. S6 dims the
  drawing and hides every label from 105.915 (to 106.115).
- **S6 to S7 (167.195, `act3` - 0.15).** F0. The chart at P1 with three strokes on one path; the
  column's labels; the key with "one line · three sounds"; the workbench panel with the open
  question (the "?" in its ring and two lines). Hosts at Small. S7 dims and hides from 167.245.
- **S7 to S8 (192.025, `act4` - 0.15; group B to C), a matched cut.** S7 ends at F-range; S8
  starts at F0. The column on the same screen pixels: x 480.4 to 931.7, y 92.6 to 754.3, its 25
  lines at `y = 754.3 - 27.58 n`; the bracket at x 962.2 with its two end beads where the drift
  left them (the drift ends at 190.70 with both ends on their own lines: y 92.6 and y 754.3) and
  its ghost ticks; the column's two labels at 39 and 33 px ("the ends" from x 338); the chip
  "range", the study's label, "varied by several semitones" and the chip "illustration" at 1.09
  of their sizes from x 992.7. Only the room changes, crossfading from F-range's layers to rest
  over 0.3 s (`L.roomCut`). Hosts at Small. S8 dims the drawing and hides its labels from 192.075;
  from 193.90 the column moves from those pixels to P4 (1.2 s, power2.inOut), its labels back to
  36 and 30 px as they come out of hiding.
- **S8 to S9 (258.27, `act5` - 0.15).** F0. The mix-up card, complete (§ Chapter 4). Hosts at
  Small. S9 dims the card's figure and hides its words from 258.32; from the card's exit (260.02)
  the panel and rows leave from hidden and the small column grows into the first bar (260.12).
- **S9 to S10 (308.03, `sing` - 0.15; group C to D).** F0. The six bars with their names and
  five shaded overlaps; the two small bars upper left; the shelf's three texts. Hosts at Small;
  S10 grows them to 300 at Corners from 308.20. S10 dims and hides from 308.08.
- **S10 to S11 (340.89, `b34`).** F0 on both sides (the push starts at 340.91). The guide's 25
  lines; Merc's hill from j 2, amber, at rest; "Nothing listens" and "listening along? watch the
  line" under it; the care card with the comfort line and six filled marks. The title and its
  "ng" tag are gone (340.85). Hosts at Corners. Nothing changes at the cut but the scene.
- **S11 to S12 (451.36, `recap` - 0.15; group D to E), a matched cut.** S11 ends at F-turn; S12
  starts at F0. The guide's 25 lines on the same screen pixels: x 840 to 1800, **each on one whole
  pixel row**, the same on both sides (`L.RECAP.CUT_ROWS`, the foot first: y 638, 617, 595, 574,
  552, 530, 509, 487, 466, 444, 422, 401, 379, 358, 336, 314, 293, 271, 250, 228, 206, 185, 163,
  142, 120), **at ink 24 %** (2.0:1 on the ground), risen from 10 % as the marks fade (450.90 to
  451.20, linear): S11 moves them there as they rise, S12 starts there and eases them onto its
  glide. Every other mark of the turn is gone by 451.20 (the noticing line, its answer, the
  dashed hill). Only the room changes, crossfading from F-turn's layers to rest over 0.3 s. From
  451.50 the lines glide to the recap chart's field (1.2 s, power2.inOut): their ends from x 840
  and 1800 to x 560 and 1640, their rows from the 25 above to `y = 668 - 22 n`, their alpha from
  24 % to the field's 12 %, while the column forms at x 300 to 560 (452.10 to 452.70). Hosts at
  Corners.
- **S12 to S13 (530.545, `next` - 0.15).** Four of the practise card's five glyph dots in flight
  on one curve both scenes compute from film time (`L.GRID.carry`): from (262 + 9 i, 366), i = 0
  to 3, where the drift left them, at `card` + 1.305 (530.00), to the grid's claps at (235, 450),
  (375, 450), (515, 450) and (655, 450) at 531.35 (power2.inOut), each a cubic bowed 40 px down,
  growing from r 4 toward r 14 from 530.20, each never larger than half its gap to its neighbour
  less 2 px, so they never touch (r 14 once they are 32 px apart), and glowing (their halo full by
  530.40, gone over the 0.3 s before they land). The fifth dot fades with the card. The grid's
  outline and lines come in under them from 530.20 (0.8 s, power2.out) at 24 %, the same film-time
  curve in both scenes. The cards are gone by 530.35. Merc at (1290, 840) since 490.53, Tavi at
  (1800, 840): the dots start about 900 px left of Merc's keep-out and never come within 500 px of it.
- **S13 to S14 (543.235, `end`).** The grid in flight on its shrink (`end` - 0.31 to + 0.89,
  542.925 to 544.125, power2.inOut) from its place to the end card's box (`x' = 1380 + 0.45 x`,
  `y' = 15 + 0.45 y`), computed from film time on both sides, keeping its speed across the cut;
  its numbers and its "?" fading (542.925 to 543.325); Lesson 8's hook leaving up fast (542.935
  to 543.235), gone at the cut. Merc (1290, 840) and Tavi (1800, 840) at 300, both beginning their
  moves at 543.285.

## Provisional values (each confirmed in a lab still, then unmarked)

- The measured type (this file's header): the kit's `WIDTHS.md` renders every string the board
  measures and confirms its width and ink in pixels. The first to check are the tightest: "middle"
  and "9 of 24" beside the gold frame (12.5 px); type inside its own pill (12.6 to 13.0 px); "push"
  over the gauge's bar (12.7 px); "partly closed" inside the workbench (12.7 px); the chips
  "range" and "illustration" (12.9 px).
- The two flights of the note (S1 to S2, S2 to S3) and where each stands at its cut.
- The slice's lift (6 px up, 15 % brighter, the column's lines at 40 %): the lab shows it reading
  as off the column at F-col.
- The gold frame against the amber beads inside it and the chrome round it; amber against the lit
  band's fill: told apart by a viewer with each colour-vision deficiency (the colour gate).
- The three strokes at P1 and at F-listen (the dashes 8.2 and 9 px a period, the pair 11 px off
  the path): the component round's stills at a phone's width say whether they read, or whether
  the push at `siren-trill` goes from 10 % to 12 % (its still at 1.12 about (640, 384) keeps "the
  ends" at x 120.7).
- The drift's order and its ghost ticks (S7): seeded; the lab shows it reading as a range that
  moves, not as a wobble.
- The trace at F-climb: whether the hairline from the gauge's fill to the newest dot reads at 1 px.
- The overlaps' fill at ink 10 % over six outlines: the lab shows five shaded stretches told from
  the bars' own fills.
- The passing lights in `feel` and `notice`, and the slow pull in the window's last 2.0 s: each
  must register on `measure.py` (STORYBOARD § Build checks, Holds).
- The four dots' flight S12 to S13.
