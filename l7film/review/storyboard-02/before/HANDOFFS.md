# Handoffs v2: exact frames where one scene meets the next

The last frame of scene N and the first frame of scene N+1 show every carried object on the same
pixels (within 2 px). Values marked **(provisional)** are starting values the builders on either
side confirm in a lab still; this file is then updated and the mark removed before either scene is
built further. Unmarked values follow from the formulas below and are fixed now. Times are the
board clock's (STORYBOARD, header): the scratch clock, 549.435 s, frozen in
`tools/board-cues.json`. They are orientation only, since every scene computes its times from
cues and words.

**Every number here is held as data in `tools/board-geom.py`** and checked by it (STORYBOARD §
Build checks): 60 stills, and 67 moves and pulses on every 60 fps frame (7,016 frames), at 12 px,
0 failures. `python3 -I tools/board-geom.py --dump <still>` prints every type box and stroke of a
still, on screen, with its size and baseline: a builder places a frame from that list, and a
number changed here is changed there first and the script run again. Every time here is an event
in `tools/board-sweep.py`. v1 of this file is in `review/storyboard-01/before/`; what changed is
the table at the top of STORYBOARD.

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
- **Matched cut.** One cut changes framing: `recap` (451.36, from F-turn). The scene after it
  starts at F0 and draws each carried object at the screen pixels the framing gave it; the room
  crossfades from the outgoing framing's layers to rest over 0.3 s (`L.roomCut`), so only the
  faint room changes at the cut. Every other cut has F0 on both sides (`act4` too: S7 has no
  push).
- **Object move.** A move in brackets on STORYBOARD's camera plan moves the object's own place;
  `s`, `ox`, `oy` and the room stay as they are.
- **World or frame.** A label that names a part of a drawing is a world label (mid layer, in the
  drawing's group): it rides every camera move and scales with it. Kickers, chapter cards, pills
  and their tags, ring timers, the hook, the two chips that define the term, Tavi's belief in
  the cold open, the shelf's words (the siren's chip, the care card of chapter 1, the key, "one
  line · three sounds", chapter 5's chip, summary and three last texts, the recap's answer), the
  workbench panel and all in it, the mix-up card, the recap's question line, the rest and
  practise cards, the turn's left block (the care card, "Nothing listens" and the listener's
  line under it, "Your siren"), the feel block and the doctor lines, and the noticing line and
  its answer are frame-fixed (`hud`) and never move with the camera.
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
  line or of their last pill's outline, centred on the line's middle. Each fades in over the
  0.2 s before its pause, draws round over the pause and fades out over the 0.2 s after it,
  linear.
- **Capsules.** A pill, a chip or a feel capsule holds its type 12 px or more inside its outline:
  pills are 56 high for 32 px type, with a 24 px pad; chips are 54 high for 30 px type, with a
  14 px pad (the siren's chip 62 high for 36 px type, with a 16 px pad); **feel capsules are 80
  high for 48 px type, with a 36 px pad, 24 px apart**. A capsule is its text's measured advance
  plus its two pads wide. Its baseline centres the family's ascender and descender on the
  capsule's middle line (`cap_base`). **A pill's check** is `L.pill`'s own, 22 px, centred
  19.5 px outside the pill's left end; the board leaves that place clear wherever a pill is
  checked (1g, 6f, 8g, 9g).
- **Plates.** A plate is its label's measured box plus 4 px on every side, the room's ground at
  92 %, with no outline. Two labels stand on one: "turns round here" (the field's band edge
  runs under it) and "never the whole range" (the top end's hatch does). A pill, a chip and a
  panel carry their own ground.
- **Paragraphs.** Several lines of one text are one object, set with the leading given; the 12 px
  rule is between objects.
- **Moving type.** Type that moves slower than about 60 px a second (the cards' drift, any line
  leaving "up fast" in its slow start, world labels under a slow push) is drawn in its own
  composited layer and moved by a CSS transform at sub-pixel positions, never by SVG attributes.
  **World type that changes size is rasterised at its largest size**: the column's two words and
  the bracket's label at 1.3x (S1), the chart's marks at 1.1x, the guide's labels and its tag at
  1.5x.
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
| P1 | S5, S6 (with its field, below) | 360 | 220 | 648 | 22 | x 360-580, y 120-648 |
| P3 | S7 | 520 | 414 | 727 | 25.3 | x 520-934, y 120-727 |
| P4 | S8 | 420 | 280 | 758 | 22 | x 420-700, y 230-758 |
| card | S8's mix-up card | 760 | 174 | 604 | 14 | x 760-934, y 268-604 |
| bare | S9's first 1.7 s (outline only, 12 px a semitone) | 222 | 216 | 598 | 12 | x 222-438, y 310-598 |
| PR | S12 (with its field) | 360 | 220 | 668 | 22 | x 360-580, y 140-668 |

- **Frame 0's look** (0.00 to 7.36; Lesson 6's `s13-next`, `colLook`): 24 cells; the row lines
  and the outline at ink 24 %, 1 px on screen; fills ink 2.5 %; the middle half (n 6 to 18) lit as
  twelve separate row bands, chrome 18 %, 4 px apart on screen; the six rows at each end at 60 %
  of their rest. Three chrome beads r 14 on the centre line, x 480, at y 778, 514 and 250.
- **The lines look** (from 7.96, and everywhere after): 25 lines at ink 30 %, 1 px on screen;
  the outline at ink 24 %. A line that lights goes to ink 50 % across the column for as long as
  its note sounds. On "Books" (7.36 to 7.96) the twelve row bands close into the band's one
  fill and the 25 lines come up.
- **The zones are a state of the column** (`zones`):

  | State | What shows | Where |
  | ----- | ---------- | ----- |
  | full | **the band** n 6 to 18, one fill at ink 14 % between two 2 px chrome edges on the lines n 6 and n 18; **the ends** n 0 to 6 and n 18 to 24, the room's dark under a hatch (1 px chrome lines at 45 degrees, 8 px apart, 30 %; in 9.40 to 9.80 in S1); the two words | 7.96 to 37.60; from the chart's opening (74.19 to 74.49, linear, the words landing at 74.49) to the mix-up card; S12 from 453.45 |
  | dim | the band and the hatch at 25 % of full, the two words hidden | 37.60 (to 37.90, linear) to 45.90 |
  | plain | lines and outline only: no band, no edges, no hatch, no words | 49.23 to 74.19 (the title's end, S3, S4); the `bare` outline in S9 |
  | card | full, with the two words hidden | inside the mix-up card (245.48 to 258.27) |

- **The two words** (world; Outfit 600, ink; **48 px on screen** at every place, growing only
  with a slow push): right-aligned 16 px left of the column, at x `xL - 16`; "middle" on baseline
  `y(12) + 16.9`, "the ends" on baseline `y(21) + 16.9`. In S1 they are set at 36.9 px in the
  world (baselines `y(12) + 13.0` and `y(21) + 13.0`), which F-col shows at 48; they land there
  (8.55, 9.40) and hide before the pull.

  | Place | "middle" | "the ends" |
  | ----- | -------- | ---------- |
  | C0 at F-col (S1) | x 161-309, baseline 487 | x 126-309, baseline 230 |
  | P1 | x 196-344, baseline 401 | x 161-344, baseline 203 |
  | P3 | x 356-504, baseline 440 | x 321-504, baseline 213 |
  | P4 | x 256-404, baseline 511 | x 221-404, baseline 313 |
  | PR | x 196-344, baseline 421 | x 161-344, baseline 223 |

  During an object move (the opening's last 0.3 s, the growth to P3, the move to P4) they keep
  48 px and follow the column's left edge and its lines n 12 and n 21.
- **The bracket** (C0 only): a 2 px chrome bracket (vertical) at x 684 from y 778 to y 250, tick
  10. Its three ticks at y 778, 514 and 250 are the three beads, arrived (6.29 to 7.05: each
  slides 204 px right and shrinks from r 14 to a 10 px tick, 0.6 s, power2.inOut, 0.08 s apart,
  the foot first). Its label Outfit 600 40, ink, x 704, baseline 526: "2 octaves" (to x 876);
  "2 octaves · 24 semitones" from 12.97 (to x 1137; at F-col 52 px, x 855 to 1418, baseline
  486); "the whole tune: 9 of 24 semitones" from 30.12 (to x 1304; at F-col x 855 to 1635); out
  37.40 to 37.70.
- **A bead on a line**: centre on `y(n)` exactly. The note is r 12 at C0, r 10 in the chart and
  r 7 on the guide (it travels between the pair's two lines); the tune's beads are below.

### The slice (`L.slice`; S1, S8, S12)

Seven beads on the lines n = 7, 7, 14, 14, 16, 16, 14 (E3 E3 B3 B3 C♯4 C♯4 B3), at
`x = xL + (i + 1) w / 8`, joined in order by a 2.5 px amber thread, inside a gold frame: a 3 px
outline centred 2 px outside the column, from the line n 7 to the line n 16.

| Place | Beads' x (i = 0 to 6) | Beads' y (n 7, 14, 16) | r | Frame |
| ----- | --------------------- | ---------------------- | - | ----- |
| C0 | 345 + 45 i (345 to 615) | 624, 470, 426 | 9 | x 298-662, y 426-624 |
| C0 at F-col | 388.5 + 58.5 i (388.5 to 739.5) | 613.2, 413.0, 355.8 | 11.7 | x 327-801, y 356-613 |
| P4 | 455 + 35 i (455 to 665) | 604, 450, 406 | 8 | x 418-702, y 406-604 |
| card | 781.75 + 21.75 i | 506, 408, 380 | 5 | x 758-936, y 380-506 |
| PR | 387.5 + 27.5 i | 514, 360, 316 | 8 | x 358-582, y 316-514 |

- **The close** (1g, 28.10 to 28.90, power2.inOut): the frame starts on the column's whole
  outline (n 0 to 24) and its foot rises to n 7 while its top falls to n 16.
- **The count**: the nine steps between n 7 and n 16 as nine cells, gold 30 %, each 2 px short
  of its two lines, lit foot to top 0.09 s apart, easing back: from 30.12 (1g, back by 31.60),
  from 238.69 (8h), from 250.85 (8j, on the small slice).
- **The lift and the slide** (1h; Lesson 6's `L.TUNE.lift`, rigid): off 35.59 to 35.79 (6 px up,
  15 % brighter, the column's lines to 40 %); up six lines 35.85 to 36.425 (power2.inOut; 132
  world px, 171.6 on screen); **at rest 36.425 to 36.825**; back 36.825 to 37.40; down 37.40 to
  37.60. At its top the frame is y 294 to 492 (at F-col y 184 to 442), its upper four steps
  inside the hatch.
- **Its return in chapter 4** (8h): the frame draws on at P4 (237.50 to 238.10), the beads and
  the thread come up inside it (238.10 to 238.44). No number stands by it there.
- **"9 of 24" in type**, three times: the bracket's label in S1 (above); in the mix-up card, two
  lines of Outfit 600 48, ink, right-aligned x 744, "“Twinkle”:" on baseline 432 and "9 of 24
  semitones" on baseline 490 (x 364 to 744), a 2 px gold rule at y 502 under "9 of 24" (x 364
  to 514); in the recap, one line of Outfit 600 48, x 620, baseline 432 (to x 1232), the gold
  rule at y 444 under "9 of 24" (x 852 to 1003).

### The cold open (S1; frame 0 at F0, then F-col from 5.61 to 37.60, then F0)

Frame-fixed (`hud`) unless marked world.

- Kicker "FIND YOUR PITCH · LESSON 07" at (120, 110), to x 752, from frame 0; out 4.10 to 4.30.
- Her belief "more notes = a better singer?" Outfit 600 48, ink-2, x 860 to 1487, baseline 360,
  a 3 px dashed underline at y 374; in 3.17, out up fast 15.85 to 16.15. It stands where Lesson
  6's last frame held its hook.
- The tune's tag "“Twinkle, Twinkle”" Outfit 600 36, ink, x 890, baseline 180 (to x 1186); in
  5.75, out 29.80 to 30.10.
- The pills (Outfit 600 32, 56 high, pad 24): "Most of it" x 930 to 1114, centred y 262; "Less
  than half" x 930 to 1179, centred y 336. The check's place, r 11 about (910.5, 336), stays
  clear. The ring timer centred (1221, 336).
- Her tag "most of it?" Outfit 600 32, ink-2, dashed under, x 1132 (to x 1285), on the first
  pill's baseline; the kind line "a fair guess" takes its place (to x 1298), ink.
- "you choose where" serif italic 48, ink, x 890, baseline 410 (to x 1183); in 35.80, out up
  fast 42.10 to 42.40.
- **The chip by Merc** (a panel x 756 to 1156, y 690 to 806, 1.5 px outline, radius 12):
  "comfortable middle:" Outfit 600 36, x 776, baseline 736; "where singing feels easiest" Outfit
  600 30, x 776, baseline 780. It ends 54 px left of Merc's body. It is level with the column's
  foot end (y 646 to 778), so the zones are `dim` while it stands (LEAD-ANSWERS 70).
- **The hook** (carried to S2): serif italic 60, ink, centred x 960: "Why is your comfortable
  middle" baseline 130 (x 618 to 1302); "worth more than your highest note?" baseline 200 (x 577
  to 1343). Its ink ends at y 213, 37 px over the column's top.
- World, at F-col: the column x 330 to 798, y 127 to 813, 28.6 px a line; the band's edges at
  y 299 and 642; the bracket at x 829; the two words and the label as § The column.

### The title (S2; Lessons 4 to 6's `s02-title`)

The staff (lowest line y 696, 28 px apart: 584 to 696), the bead's rest (1060, 640) on the middle
line, the 4 % zoom, the five chimes' notes at x 560, 760, 960, 1160, 1360. The hook on its S1
pixels (baselines 130 and 200). The title chrome serif italic 120, centred, baseline 360 (x 340 to
1580), "Slides, sirens and your range", in from `title` + 0.255 (46.76); "Find Your Pitch · Lesson
07" Outfit 600 48, ink, centred, baseline 460 (x 678 to 1242), in from `title` + 0.655 (47.16),
124 px over the staff's top line. The type leaves up fast from `title` + 2.425 (48.93 to 49.23),
and the staff and its five notes fade over the same 0.3 s. **The column (C0, `plain`, no
bracket) comes up after them, 49.23 to 49.53, linear**: no stroke of it is ever under the type.

### The promise (S3; the column at C0, `plain`)

- Kicker "BY THE END" at (120, 110), in 50.12; out 56.80 to 57.10.
- Three labels, Outfit 600 44, ink, x 760: "warm up: one gentle siren" baseline 300 (to x 1267);
  "start to find your comfortable middle" baseline 380 (to x 1493); "voice types: what they can
  and can’t tell you" baseline 460 (to x 1623). Out up fast 59.42 to 59.72.
- The note (r 12, chrome) lands on the column's centre at (480, 624), the line n 7, at 50.25
  (one echo ring, r 12 to 24). Its glide 52.38 to 53.78: to (480, 426) and back (0.65 s, 0.1 s,
  0.65 s, sine.inOut). **Its wander** 54.50 to 56.40: up five lines to (480, 514) in 0.7 s, back
  two to (480, 558) in 0.5 s, home to (480, 624) in 0.7 s, each sine.inOut.
- Six small outlines (2 px chrome, each 70 x 132): x 820 + 110 i to 890 + 110 i, y 630 - 22 i to
  762 - 22 i (i = 0 to 5); in 57.13 + 0.12 i; the stretch all six share, y 630 to 652, lights
  once on "can’t"; out 59.42 to 59.72.

### The recall (S4; the column at C0, `plain`)

- Kicker "FROM LESSON 3" at (120, 110), in 61.61; out 72.60 to 72.90.
- The note swells once at 62.85 (1 to 1.2 to 1, 0.75 s), lights on "sing" and hops from
  (480, 624) to (480, 470), the line n 14 (64.02 to 64.42, an arc 30 px out to the right,
  landing squash); it scales 1.2 once at 70.85.
- **The folds** (`L.folds`, Lesson 5's): centred (1380, 440), scale 1 (its 340 px box, x 1210 to
  1550, y 270 to 610), state `slit`, `vib` 1; grown from a chrome ring 65.47 to 66.37.
  Stretched (69.31 to 70.61): 1.25 times as long along their own length, front to back, which
  is the screen's height (their box y 227.5 to 652.5), strokes from 8 to 6 px; from 71.97 the
  shimmer at 27 a second of drawn time. Their label "vocal folds, from above" Outfit 600 30,
  ink-2, centred x 1380, baseline 700 (x 1222 to 1538); out 73.20 to 73.40.
- The question serif italic 56, ink, centred x 960, baseline 190 (x 493 to 1427); its ring timer
  centred (1469, 170). The answer "longer and tighter: faster" serif italic 64, centred, baseline
  192 (x 673 to 1247), a switch at 69.80, ": faster" at ink-2 until 71.97; out up fast 73.20 to
  73.50 (in S5).

### The chart at P1 (S5, S6; `L.rangeChart`)

- **The field**: the column's 25 lines run on from x 580 to x 1660 (ink 12 %, 1 px), time left to
  right at 180 px a second from x 580. The band's fill (ink 7 %), its two edges and the ends'
  hatch (20 %) run the field's width from 80.245 (0.2 s, linear) and stay. The shelf under the
  chart is y 670 to 828.
- **The opening** (73.59 to 74.79, power2.inOut): `xL` 300 to 360; `w` 360 to 220; `yF` 778 to
  648; the lines' right ends run from x 660 to x 1150, 60 px short of the folds. The note rides
  from (480, 470) down to (470, 494), the line n 7 at the column's centre. The zones come up
  74.19 to 74.49 and the two words land at 74.49 (one landing). **The folds stay at (1380, 440)
  at scale 1**, easing back from 1.25 to 1 as the chart opens; they stretch to 1.25 and back
  once (74.99 to 76.59: 0.8 s each way, sine.inOut) while the note glides from (470, 494) to
  (470, 296) and back on the same curve; they fade 76.60 to 76.90, and the lines run on from
  x 1150 to x 1660 (76.90 to 77.50).
- **The siren's path** (FACTS 102): (580, 494) at 0 s, (1084, 296) at 2.8 s, (1156, 296) at
  3.2 s, (1660, 494) at 6.0 s: the lines n 7 and n 16, straight between the points. The head is
  the note (r 10): it slides from (470, 494) to (580, 494) on "low" (78.47 to 79.07) and parks
  as an amber ring; sweeping at `x = 580 + 180 t`. Lit, the line is 5 px amber with a 12 px
  halo; settled, 4 px at 70 %.
- **Chapter 2's strokes** on the same path: the plain line as above; the lip trill 10 px wide
  dashes, one every 1/22 s of the siren's time (8.18 px along x at this place: a 5.2 px dash and
  a 3 px gap), amber; "ng" two 2.5 px amber lines offset 11 px from the path along its normal.
  The three together are 24.5 px across.
- Chapter 1's marks (world, Outfit 600 36, ink): "no steps" x 660, baseline 357 (to x 794), in
  88.31; the turn's bracket 2 px chrome at x 1120 from y 296 to y 252 (89.88 to 90.28); "turns
  round here" x 1144, baseline 274 (to x 1411), **on a plate**, in 90.73; the bracket and it
  scale 1.08 about the bracket's middle (1120, 274) at 92.63. "never the whole range" x 620,
  baseline 197 (to x 981), **on a plate**, in 96.84, to the cut. "no steps" and "turns round
  here" with its bracket leave up fast one after the other, 97.85 to 98.15 and 98.00 to 98.30.
- The stanza (world, Outfit 600 30, ink, centred x 1120): "gentle" baseline 380; "about speaking
  volume" baseline 424; "only as high as is easy" baseline 468.
- Frame-fixed, in the shelf: the siren's chip "siren: one smooth glide, up and back down" Outfit
  600 36 in a capsule x 603 to 1317, centred y 730 (62 high); in 76.92, out up fast 86.75 to
  87.05. **The care card of chapter 1** (a panel x 440 to 1480, y 690 to 822, drawn 93.36 to
  93.56): the leaf icon 36 px at (464, 712); "Sore, hoarse or unwell today? Just listen along."
  Outfit 700 34, ink, x 516, baseline 738 (to x 1241), in 93.56; "Lesson 3’s care lines still
  apply: stop if your voice feels scratchy or hoarse." Outfit 500 30, ink-2, x 472, baseline 794
  (to x 1438), in 94.45. To the cut.
- **The key** (S6; frame-fixed, in the shelf; names Outfit 600 48 on baseline 757; in 108.11):
  the "oo" sample a 10 px amber line x 240 to 360 at y 740, "oo" x 388 (to x 443); the lip
  trill's sample 20 px wide dashes (a 15.6 px dash, a 9 px gap) x 500 to 620, "lip trill" x 648
  (to x 784); the "ng" sample two 6 px lines whose outer edges are 24 px apart about y 740,
  x 840 to 960, "ng" x 988 (to x 1043). No tick. A counted pulse of an entry scales its sample
  and its name 1.08 about the entry's middle. "one line · three sounds" Outfit 600 36, ink,
  x 240, baseline 692 (to x 592); in 145.61.
- **The workbench** (S6; frame-fixed; `L.workbench`): a panel with a 2 px outline, radius 16, the
  card ground, at two sizes.

  | Size | Panel | When | Holds |
  | ---- | ----- | ---- | ----- |
  | small | x 1240-1700, y 524-700 | 112.94 to 126.70; 135.30 to 149.00 | the lips x 1262-1442, y 537-687, and "brrr" Outfit 600 36, x 1480, baseline 624 (to x 1547), to 126.75; then the side view x 1262-1462, y 537-687 |
  | grown, `b13` | x 700-1700, y 220-700 | 127.50 to 134.60 | the side view x 740-1160, y 290-660; "as in “sing”" Outfit 600 44, x 1220, baseline 350 (to x 1439); "soft palate:" Outfit 600 44, ink, x 1220, baseline 470 (to x 1448), over "the back of the roof" and "of your mouth" Outfit 600 36, ink-2, baselines 524 and 568 (to x 1540) |
  | grown, `b14` | the same | 149.80 to 158.62 | the lips x 740-1140 and the side view x 1250-1660, y 290-600; "partly closed" Outfit 600 44, centred x 1200, baseline 660 (x 1072 to 1328) |
  | grown, `o7` and `b15` | the same | 158.84 to the cut | a 3 px chrome ring r 60 centred (860, 470) round a serif "?"; "do they help singers?" Outfit 600 44, x 960, baseline 450 (to x 1374); "studies that test singers: still few" Outfit 600 36, x 960, baseline 520 (to x 1486) |

  **The grow** (126.70 to 127.50, and 149.00 to 149.80; power2.inOut) moves the panel's top left
  corner from (1240, 524) to (700, 220) about its fixed lower-right corner (1700, 700), its
  content crossfading at the half-way point; the ease back (134.60 to 135.30) is the reverse.
  While it is grown **the chart is dim**: its strokes at 10 %, its lines and fills at 25 %, its
  two words and marks hidden (0.3 s, linear, with the grow's start), the camera where it was
  (F-listen in 6g, F0 in 6j and 6k). The key stays lit under the panel (its ink y 722 to 767).
  In the type inside the grown panel the panel's ground is the plate.
- Chapter 2's pills (frame-fixed, Outfit 600 32): "The line changes" x 660 to 948, centred y 580;
  "The same line" x 660 to 905, centred y 652; the check's place r 11 about (640.5, 652); the
  ring timer centred (947, 652). Out up fast 126.45 to 126.75.

### The column alone (S7; P3)

- **The closing and the growth**: the three strokes fade (169.05 to 169.35); the field's lines
  draw back to x 580 (169.05 to 170.05); then `xL` 360 to 520, `w` 220 to 414, `yF` 648 to 727,
  `h` 22 to 25.3 (169.25 to 170.45, power2.inOut), the two words following at 48 px.
- The range's bracket: 2 px chrome at x 962 from y 727 to y 120 (drawn up 174.20 to 175.40),
  with a chrome bead r 8 at each end. "range: lowest note to highest" Outfit 600 40, ink, x 990,
  baseline 380 (to x 1509), in 171.85, "lowest note" and "to highest" at ink-2 until 173.23 and
  174.20; "2 octaves: a guide, not a rule" Outfit 600 36, x 990, baseline 440 (to x 1448), in
  175.47. Both out up fast 180.13 to 180.43.
- The chip "range" x 990 to 1098, centred y 424, in 180.45; "one study · repeated recordings"
  Outfit 600 32, x 990, baseline 330 (to x 1440), in 182.76; "varied by several semitones"
  Outfit 600 36, x 990, baseline 520 (to x 1438), in 189.46; the chip "illustration" x 990 to
  1164, centred y 594, in 181.19.
- **The drift** (181.19 to 190.79): each end bead moves along x 962 among four places besides its
  own, 25.3 and 50.6 px above and below it, one visit every 1.2 s: **0.95 s of travel
  (sine.inOut) and 0.25 s of rest**. The top's offsets in order: -25.3, +25.3, -50.6, 0, +50.6,
  -25.3, +25.3, 0; the foot's: +25.3, -25.3, +50.6, 0, -50.6, +25.3, 0, 0. The bracket stretches
  with them; each place an end leaves keeps a 20 px chrome tick at 35 % (x 952 to 972). Both
  ends are home by 190.79; the ticks stay to the cut, settling to 25 % (190.79 to 191.90).

### Chapter 4 (S8; the column at P4, the gauge, the trace)

- **The move to P4** (193.90 to 195.10, power2.inOut): `xL` 520 to 420, `w` 414 to 280, `yF` 727
  to 758, `h` 25.3 to 22, the two words following at 48 px. As it arrives its 25 lines run out
  to the right, x 700 to x 1420 (194.90 to 196.10; ink 12 %, 1 px).
- **The gauge** (`L.pushGauge`; world): a bar x 720 to 1420, y 120 to 144 (2 px chrome outline,
  drawn left to right 200.60 to 201.40; its fill chrome 60 % from x 720). On one row above it,
  baseline 100, in 204.03: "less" Outfit 600 30, x 720 (to x 770); "push" Outfit 600 36, centred
  x 1070; "more" Outfit 600 30, right-aligned x 1420. Under it, with them: "illustration: the
  shape, not measurements" Inter 400 30, ink-2, x 720, baseline 188 (to x 1258). The fill's
  length for the note n is `700 (0.12 + 0.88 ((n - 8) / 16)^2)`: 238 px at n 0, 84 px at n 8,
  700 px at n 24. **A 6 px tick** (2 px chrome, y 144 to 150) hangs under the bar at the fill's
  end. Before the climb the fill shows once what it does: from 238 px to 700 px and back (207.10
  to 207.90, sine.inOut).
- **The trace**: the dot for the note n at `x = 720 + 700 (0.12 + 0.88 ((n - 8) / 16)^2)`,
  `y = 758 - 22 n` (r 5, chrome), joined in order by a 3 px chrome line: (958, 758) at n 0, (804,
  582) at n 8, (958, 406) at n 16, (1420, 230) at n 24. **The hairline** 1 px chrome rises from
  the newest dot to y 230, the field's top line, and stops: it and the tick share the fill's x
  and never cross the print (baseline 188).
- **The climb** (FACTS 102): the note (r 10, chrome, lit ink) on the column's centre x 560, at
  the line n from `climb` + 0.25 n for n 0 to 8, held at n 8 to + 2.75, then n 9 at + 2.75 and
  one line every 0.25 s to n 24 at + 6.5, held to + 7.0; each move a 0.02 s slide. It lands on
  n 0 at `climb` - 0.105 (218.00).
- "least" (world) Outfit 600 36, ink, x 824, baseline 595 (to x 904); in 236.59; it rides the
  shrink into the card.
- Frame-fixed: her belief "a good singer has the widest range?" Outfit 600 36, ink-2, a dashed
  underline at y 554, x 1040, baseline 540 (to x 1620). The study's label "one small study ·
  quietest notes" Outfit 600 32, x 1040, baseline 540 (to x 1482), "quietest notes" at ink-2
  until 204.03. The pills (Outfit 600 32): "At the very bottom" x 1080 to 1397, centred y 560;
  "Higher up" x 1080 to 1269, centred y 634; the check's place r 11 about (1060.5, 634); the ring
  timer centred (1311, 634). Her tag "at the bottom?" x 1415 (to x 1627), on the first pill's
  baseline. The kind line "a fair guess: higher notes do need more push" Outfit 600 32, ink,
  x 1040 (to x 1678), on that baseline.
- **The chip left of the gauge** (frame-fixed; a panel x 150 to 690, y 62 to 178): "comfortable
  middle" and "= tessitura" Outfit 600 36, x 172, baseline 108 (to x 669); "where singing feels
  easiest" Outfit 600 30, x 172, baseline 152; a 2 px chrome tie from (690, 132) to the bar's
  left end at (720, 132), drawn 234.80 to 235.30.
- **The mix-up card** (frame-fixed; a panel x 290 to 1630, y 100 to 790, 2 px outline, up 245.48
  to 245.78): "COMMON MIX-UP" Mono 30, ink-2, x 330, baseline 162; "a good singer has the widest
  range" serif italic 60, ink, x 330, baseline 232 (to x 1056), a 3 px dashed underline at y 246
  drawn 248.90 to 249.60; both in 246.51. The figure: the column at `card` (zones `card`) with
  its slice; the trace at `x = 946 + 434 (0.12 + 0.88 ((n - 8) / 16)^2)`, `y = 604 - 14 n`
  (nearest dot (998, 492), top (1380, 268)); "least" 36 px, x 1018, baseline 505; the tune's
  label left of the column as § The slice, in 252.34. "BETTER" Mono 30, ink-2, x 330, baseline
  668, over "a slice, sung with ease, in your comfortable middle" serif italic 56, x 330,
  baseline 736 (to x 1339), in 249.76. **The shrink** (245.48 to 246.28, power2.inOut): the
  column from P4 to `card`; the trace's origin from 720 to 946, its length from 700 to 434;
  "least" stays 36 px at 20 px right of the nearest dot. Before it, in turn: the gauge, its
  print, the chip and its tie out 244.80 to 245.10; the field's lines out 245.10 to 245.40.

### Chapter 5 (S9; `L.bands`, `L.singers`)

- **The six bands** on the wide axis, 12 px a semitone, `y(m) = 658 - 12 (m - 40)` for the MIDI
  note m (never shown): each 216 px wide, 252 px apart, with 2 px chrome sides, **its top and
  foot ends soft** (the sides and the fill, ink 2.5 %, fade out over the last 12 px: never a
  closed box).

  | Band | x | y (top to foot) | Name (centred on) | Middle bead (r 12) |
  | ---- | - | --------------- | ----------------- | ------------------ |
  | Bass | 222-438 | 370-658 | baseline 346, x 330 | (330, 514) |
  | Baritone | 474-690 | 334-622 | baseline 310, x 582 | (582, 478) |
  | Tenor | 726-942 | 274-562 | baseline 250, x 834 | (834, 418) |
  | Alto | 978-1194 | 214-502 | baseline 190, x 1086 | (1086, 358) |
  | Mezzo-soprano | 1230-1446 | 166-454 | two lines, "Mezzo-" baseline 90 and "soprano" baseline 142, each centred x 1338 | (1338, 310) |
  | Soprano | 1482-1698 | 130-418 | baseline 106, x 1590 | (1590, 274) |

  Names Outfit 600 48, ink. Her dashed "tenor?" and "alto?" (Outfit 600 36, ink-2) stand at
  Tenor's and Alto's name places, centred x 834 and x 1086 on baselines 250 and 190 (x 780 to
  888 and x 1045 to 1127); each gives way to its name (267.56, 268.14).
- **The step out** (9b): under the chapter card the card's column is re-placed, hidden, at
  `bare`; it comes up there as a chrome outline as the card clears (260.02 to 260.20, linear),
  its slice, zones, trace and words gone. Outline i (i = 0 to 5) leaves the column's box for its
  band's from 260.20 + 0.18 i (0.3 s, power2.inOut), the last landing at 261.40; the column
  fades 261.40 to 261.70. Her two tags land at 261.71.
- **A band lights** as its name lands (9c): its sides to ink for 0.75 s. Before the first, a
  light crosses the six, low to high (265.20 to 265.80).
- **The beads**: six chrome beads r 12 land at the bands' middles (270.85 to 271.15); each
  lights on its note with one echo ring (r 12 to 24, 0.5 s).
- **The soft ends stretch** (9j, 302.55 to 303.25): each band's two ends reach 8 px further and
  ease back, 0.1 s apart, low to high. **The overlaps**: for each neighbouring pair, a fill at
  ink 10 % from the left band's centre x to the right band's, from the lower band's top down to
  the higher band's foot (Bass and Baritone: x 330 to 582, y 370 to 622; and so on), in 303.32 +
  0.32 i.
- **The bands leave** for the two singers (274.25 to 274.65, with their names and the chip) and
  come back in place (300.00 to 301.00), their names in at 301.00 (0.3 s). No band stands while
  a singer's bar does.
- Frame-fixed, in the shelf: the chip "voice type: a name for a kind of voice" Outfit 600 32, ink,
  x 250, baseline 742 (to x 781). Tavi's summary "1 range · 2 comfortable middles · 2 labels"
  Outfit 600 40, centred x 960, baseline 780 (x 597 to 1323), in 295.85 at ink-2. **On one
  baseline, 742**: "a label, not a box" serif italic 56, x 250 (to x 589); "the spans overlap"
  Outfit 600 36, x 660 (to x 946); "broad bands; books draw them differently" Inter 400 30,
  ink-2, x 1020 (to x 1566).
- **The singers** (world), 18 px a semitone, `y(m) = 636 - 18 (m - 57)`: the range bar 260 px
  wide, y 150 to 636 (2 px chrome outline, fill chrome 10 %). One bar x 700 to 960 (drawn up
  274.81 to 275.41), its tags Outfit 600 36, ink, baseline 128: "Singer A" right-aligned x 822
  (x 685 to 822), "Singer B" from x 838 (to x 973). **The split** (288.30 to 289.10,
  power2.inOut): bar A to x 440 to 700, bar B to x 1220 to 1480, each tag's centre gliding to
  its bar's (x 570, x 1350). The brackets (3 px chrome outlines, 14 px right of their bars): A at
  x 714 from y 510 up to y 294; B at x 1494 from y 582 up to y 366. "could be a soprano" Outfit
  600 40, centred x 570, baseline 692 (x 401 to 739); "could be a mezzo-soprano" centred x 1350,
  baseline 692 (x 1114 to 1586).
- Frame-fixed: the pills "Yes, the same type" x 1060 to 1375, centred y 330; "Not always" x 1060
  to 1268, centred y 404; the check's place r 11 about (1040.5, 404); the ring timer centred
  (1310, 404). "where it is most comfortable" Outfit 600 40, x 1040, baseline 340 (to x 1553);
  "how it sounds" x 1040, baseline 400 (to x 1282); both out up fast 287.93 to 288.23.

### The guide and the turn (S10, S11; `L.guide`, `L.TURN`)

- **The guide** (world): 25 plain lines at `y(j) = 600 - 18 j`, j = 0 to 24 (y 600 up to y 168),
  from x 900 to x 1700, ink 10 %, 1 px on screen, drawn left to right 309.40 to 311.20; no
  outline, no band, no hatch, no names. Time runs at 133.33 px a second from x 900. A hill from
  the line j0 is (900, y(j0)), (1273.3, y(j0 + 9)), (1326.7, y(j0 + 9)), (1700, y(j0)).

  | Hill | j0 | Foot, top (F0) | At F-turn | At F-sing |
  | ---- | -- | -------------- | --------- | --------- |
  | Merc's | 2 | y 564, 402 | (840, 595.2) to y 400.8, to (1800, 595.2) | - |
  | Tavi's | 14 | y 348, 186 | (840, 336) to y 141.6 | - |
  | the viewer's | 8 | y 456, 294 | (840, 465.6) to y 271.2 | (600, 528), (1160, 285), (1240, 285), (1800, 528) |

  **Every hill is the "ng" pair**: two 2 px lines 8 px above and below the path (18 px across;
  21.6 at F-turn, 27 at F-sing). A host's pair is amber: lit behind the head (3 px with its
  halo), at rest 2 px at 50 %. The viewer's is chrome, 2 px at 80 %. **The head** is the note,
  r 7 (8.4 on screen at F-turn, 10.5 at F-sing), travelling on the path between the two lines:
  amber while a host hums, chrome in 11a and for the viewer. Merc's hill is drawn 311.39 to
  312.59; Tavi's 382.94 to 383.74; the two become the viewer's 391.25 to 391.85 (both fade as
  the chrome pair comes up six lines over Merc's).
- **The "ng" tag** (world; in 313.25, out 405.30 to 405.60): the key's sample of the pair (two
  6 px lines, outer edges 24 px apart) x 906 to 966 about y 198, and "ng" Outfit 600 48, ink,
  x 994, baseline 215. At F-turn: 58 px at (953, 176); at F-sing: 72 px at (741, 167), the
  sample x 609 to 699. It scales 1.2 about its left baseline on "sound," (342.58).
- World labels: "as in “sing”" Outfit 600 36, ink-2, x 1074, baseline 215 (343.51 to 345.00).
  The three on the hill (Outfit 600 30): "easy low note" x 940, baseline 600; "only as far as is
  easy" centred x 1300, baseline 372; "back down" x 1540, baseline 440; out up fast 353.92 to
  354.22. **The silent glide** (11a): the head, chrome, lands at (900, 564) at 344.50 and
  travels the hill 347.62 to 352.20 (its rise in 2.28 s, sine.inOut; its level top 349.90 to
  350.70; its fall in 1.5 s, sine.inOut), fading at the hill's end 352.65 to 353.40. Tavi's
  questions (Outfit 600 36, ink-2, dashed under): "hit your notes?" and "voice flips?" x 1100,
  baseline 290; two hollow chrome rings r 8 on the hill's two ends, (900, 564) and (1700, 564),
  355.21 to 359.75; "copy the slide, not the notes" Outfit 600 36, ink, x 1100, baseline 240;
  the small hill with its break in x 1330 to 1560, y 232 to 312 (a 3 px **chrome** line that
  jumps 14 px up a third of the way along its rise); "a change of register · every voice has
  them" Outfit 600 30, x 1100, baseline 352. "Merc: lower" Outfit 600 48, ink, centred x 1300,
  baseline 520, a blue dot r 6 at (1151, 503); "Tavi: an octave up" centred x 1300, baseline
  322, an orange dot at (1084, 305). "notice where it feels easiest" Outfit 600 36, centred
  x 1300, **baseline 426** (at F-sing 54 px, centred x 1200, baseline 483, 30 px under the
  hill's low line); in 393.10, out 405.34 to 405.64.
- Frame-fixed: the title "warm-up: one gentle siren" serif italic 56, ink, x 900, baseline 130
  (to x 1437); in 310.49, out up fast 340.55 to 340.85.
- **The care card** (frame-fixed; a panel x 236 to 570, y 250 to 676, 2 px outline; in 314.62):
  the leaf icon 32 px at (256, 270); the comfort line Outfit 700 36, x 256, baselines 344, 386
  and 428 ("Sore, hoarse or", "unwell today?", "Just listen along."); **six rings r 18** (2 px
  chrome) centred y 486 at x 274 + 48 i (i = 0 to 5); the stop line Outfit 700 36, x 256,
  baselines 560, 602 and 644 ("Stop immediately", "if anything feels", "uncomfortable."; to
  x 547), in 370.69. It leaves by lines 405.64 to 406.04.
- **The rings in `b31`**: ring i is an empty circle at 35 % until its condition starts; its
  outline then draws round at full chrome, clockwise from the top, over the condition's length;
  it fills chrome as the next condition starts, scaling 1.2 about its centre (0.15 s up, 0.6 s
  back) with one echo ring (2 px chrome, r 18 to 36 over 0.5 s, fading).

  | Ring | Draws round | Fills on |
  | ---- | ----------- | -------- |
  | 1 | 319.70 to 320.93 | "or" before "singing" (320.93) |
  | 2 | 320.93 to 323.61 | "if" (323.61) |
  | 3 | 323.61 to 327.77 | "if" (327.77) |
  | 4 | 327.77 to 331.01 | "if" (331.01) |
  | 5 | 331.01 to 332.86 | "if" (332.86) |
  | 6 | 332.86 to 336.57 | `b31`'s end (336.57) |

- **Under the care card** (frame-fixed, Outfit 600 36, ink, x 256, one left edge with the card's
  type): "Nothing listens" baseline 720 (to x 497), in 312.80; "listening along?" and "watch
  the line" baselines 770 and 814 (to x 510), in 336.84. Their ink ends at y 824. Out 405.34 to
  405.64.
- "Your siren" serif italic 64, ink, x 256, baseline 200 (to x 492); in 394.11, out 406.01 to
  406.31.
- **The guide is hidden** from the pull's end (406.225: its lines and the hill fade with the
  pull, 405.025 to 406.225) to 444.40, and comes back at F-turn with the viewer's hill, 444.40
  to 444.80.
- **The feel block** (frame-fixed, centred on x 960): "How did that feel?" serif italic 64, ink,
  centred, baseline 200 (x 758 to 1162), in 406.31. Four capsules, Outfit 600 48, 80 high,
  centred y 300 (y 260 to 340): "Easy" x 365 to 541, "Workable" x 565 to 847, "Effortful" x 871
  to 1128, "Uncomfortable" x 1152 to 1555; each outline draws in the 0.2 s before its word. A
  lit capsule fills as a chip (chrome 18 %, its text ink). Dashed (435.62 to 436.56): the
  "Effortful" capsule's 2 px outline as dashes, 10 on, 8 off. The line slot Outfit 500 40, ink,
  baseline 398, centred under what is lit: "enough singing for today" centred x 1353 (x 1133 to
  1574); "rest before you sing again" centred x 999 (x 772 to 1227); "one gentle siren, done"
  centred x 606, between "Easy" and "Workable" (x 412 to 800); one at a time.
- **The doctor lines at full size** (frame-fixed): Inter 400 40, four lines, each centred x 960,
  baselines 500, 560, 620 and 680 (ink y 471 to 688, x 420 to 1500): "If hoarseness or
  discomfort lasts more than a couple of weeks," / "see a doctor (a GP or an ear, nose and
  throat specialist)." / "If it’s very painful, or breathing or swallowing is hard," / "get help
  straight away." (FACTS § 3, word for word). The underlines 2 px chrome, 12 px under their
  baselines: under "see a doctor" on line 2 (x 478 to 693, y 572) and under the whole of line 4
  (x 766 to 1154, y 692), each drawn left to right over 0.6 s. **The reading line**: 2 px chrome
  at 60 %, 12 px under the baseline of the line being said, from that line's left end to the
  word being said, growing with the voice (417.08 to 433.26); it fades (0.3 s, linear) when its
  line is done, the two underlines staying. In 416.60 at ink-2; out 434.27 to 434.57.
- **The noticing line** (frame-fixed, serif italic 52, ink, x 180): "where did the glide feel
  easiest?" baseline 380 (to x 749), in 444.85; "near your comfortable middle" baseline 450 (to
  x 741), in 448.96. Both are carried across the `recap` cut and leave up fast 452.40 to 452.70.

### The recap and the cards (S12)

- Kicker "QUICK CHECK" at (120, 110), in 451.83; out in the break.
- The question line (frame-fixed, centred x 960, baseline 110): "What does a siren look like?"
  serif italic 56 (x 688 to 1232; ring timer centred (1274, 90)); "the best singers have the
  widest range?" serif italic 52, ink-2, a dashed underline at y 124 (x 609 to 1311; ring timer
  (1352, 91)); "Same range: the same voice type?" serif italic 56 (x 629 to 1291; ring timer
  (1333, 90)).
- **The recap chart at PR**: the column as § The column (it forms 453.45 to 454.05, zones full,
  its two words landing at 453.45); its field x 580 to 1660 as P1's. The hill (card 1): (580,
  514), (1084, 316), (1156, 316), (1660, 514), a 4 px amber line, drawn 458.12 to 460.10. The
  answer, serif italic 56, ink, baseline 750, one line centred x 960 (x 739 to 1181) landing in
  two parts: "a smooth hill" from x 739 (458.56), "· no steps" from x 1010 (460.37); out 462.00
  to 462.30.
- The slice at PR and its label as § The slice (469.76 to 475.03).
- Card 3: the bar x 830 to 1090, y 150 to 636 (the singers' drawing; drawn up 475.40 to 476.00,
  after the chart has faded, 474.98 to 475.38); the split (485.10 to 485.90): bar A to x 380 to
  640, bar B to x 1280 to 1540; brackets at x 654 (y 510 to 294) and x 1554 (y 582 to 366). Her
  guess "not always?" Outfit 600 36, ink-2, a dashed underline at y 706, centred x 960, baseline
  692 (x 864 to 1056); its check r 11 centred (1083, 680).
- **The rest card** (a panel x 1034 to 1690, y 96 to 388): "after “Effortful”, “Uncomfortable”"
  and "or listening along" Outfit 600 30, x 1062, baselines 150 and 188; "Rest today" serif italic
  72, x 1062, baseline 268, a 2 px chrome rule under it at y 286 (x 1062 to 1322, drawn 496.63
  to 497.03); "The Vocal Range Test will be here when" and "your voice feels comfortable" Outfit
  500 30, x 1062, baselines 322 and 360 (to x 1577). Its outline lights once at 495.05.
- **The practise card** (a panel x 130 to 1010, y 96 to 820, drawn 501.25 to 501.85), all from
  x 162: "Felt easy or workable?" Outfit 600 30, baseline 150; "Practise it." Outfit 600 36,
  baseline 200; "Vocal Range Test" serif italic 96, baseline 296 (to x 717); a 2 px chrome rule
  at y 330, x 162 to 980 (drawn 504.60 to 505.20); the glyph in x 162 to 298, y 360 to 400 (a
  hill 50 px wide and 24 high from x 162; a level bar x 222 to 252; five dots r 4 at x 262 +
  9 i, y 380), and after it "glide · hold · sing back five notes" Outfit 600 36, x 322, baseline
  390 (to x 827); "mercurypitch.com/vocal-range-test" Outfit 600 48, baseline 470 (to x 946), a
  2 px chrome underline 10 px under it (drawn 524.35 to 528.66); "free, in your browser" Outfit
  600 30, baseline 524; the notes Outfit 500 30, ink-2, baselines 592, 634 and 676 ("it scores
  the five notes and the hold", "the span: today’s measurement, not a score", "a broad
  voice-type guide: a label, not a box"); the comfort line Outfit 500 30, baseline 766 ("Sore,
  hoarse or unwell today? Just listen along.", to x 780). Its outline lights once at 503.80.
- **The drift** (`card` + 0.005 to + 1.205): both cards rise 14 px (sine.inOut); they leave up
  from `card` + 1.255 (529.95), the rest card first, 0.1 s apart, each rising 24 px.

### The tease and the end card (S13, S14; `L.grid`)

- **The grid** (world): eight beat columns 70 px wide, x 200 to 760, y 300 to 620 (outline and
  column lines at ink 24 %, 1 px; the line between the two bars, at x 480, 2 px chrome 50 %). The
  beats' centres x 235 + 70 k (k = 0 to 7). Numbers "1 2 3 4 1 2 3 4" Outfit 600 48, ink, centred
  on the beats, baseline 366, in with the claps (531.35). Claps: chrome beads r 14 at y 450 on
  k = 0, 2, 4, 6. The dashed row: 3 px dashed ink-2 rings r 14 at y 550 on k = 1, 3, 5, 7, and
  "?" Outfit 600 48, ink-2, x 784, baseline 567 (535.29).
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
| F-col | 1.3 | -60 | -198 | world (200, 660) | 5.61 to 37.60 | the column x 330 to 798, y 127 to 813, 28.6 px a line; the band's edges y 299 and 642; the bracket x 829; its label from x 855, baseline 486, 52 px; the two words at 48 px, x 126 and 161 to 309, baselines 230 and 487; the tune's beads x 388.5 + 58.5 i at y 613, 413 and 356, r 11.7. The hosts are in screen space: Merc's keep-out is x 1190 to 1390 and Tavi's x 1700 to 1900, from y 628 down, as at F0 |
| F-siren | 1.06 | -45.6 | -23.04 | world (760, 384) | 86.445 to 86.75 | the chart 6 % closer: the column x 336 to 569, the field to x 1714, y 104 to 664; the hill (569, 501), (1103, 291), (1180, 291), (1714, 501); "the ends" 51 px from x 125 |
| F-listen | 1.1 | -54 | -38.4 | world (540, 384) | 125.035 to 142.26 | the chart 10 % closer: the column x 342 to 584, the field to x 1772, y 94 to 674; the path (584, 505), (1138, 287), (1218, 287), (1772, 505); the three strokes 27 px across; "the ends" 53 px from x 123. The key and the workbench are frame-fixed: the path's lower edge is 32 px over the small panel's top at its right edge |
| F-climb | 1.08 | -64 | -39.52 | world (800, 494) | 225.105 to 226.54 | the column x 390 to 692, y 209 to 779; the gauge's bar x 714 to 1470, y 90 to 116, its words' baseline 68, its print's 164; the trace's nearest dot (804, 589), its top (1470, 209); "the ends" 52 px from x 174. The pills and her tag are frame-fixed, 78 px or more right of the trace |
| F-turn | 1.2 | -240 | -81.6 | world (1200, 408) | 342.31 to 391.85, 406.225 to 451.36 | the guide x 840 to 1800, its 25 lines at y 638.4 - 21.6 j (y 638 up to y 120); the three hills as § The guide; world labels at 1.2 of their sizes ("Merc: lower" 58 px, baseline 542; the "ng" tag 58 px at (953, 176)) |
| F-sing | 1.5 | -750 | -156 | world (1500, 312) | 393.05 to 405.025 | the guide x 600 to 1800, y 96 to 744, 27 px a line; the viewer's hill (600, 528), (1160, 285), (1240, 285), (1800, 528), its pair 27 px across; "notice where it feels easiest" 54 px, centred x 1200, baseline 483; the "ng" tag 72 px at (741, 167). The care card, the two lines under it and "Your siren" are frame-fixed, left of x 570 |
| F-end | 1.03 | -28.8 | -16.2 | world (960, 540) | 549.435 | a slow zoom: the room and the grid 3 % closer |

## Camera moves

Each changes framing on one curve (`s`, `ox`, `oy` together); every move is a push or a pull, so
the layers part at the turn's rates. Outside these the camera is still. Object moves are in
STORYBOARD's camera plan, in brackets. Anchors are the cues and words a builder keys to. **No
label lands inside any of the moves of 1.2 to 1.4 s**, and none under a slow push
(`tools/board-sweep.py` fails on the first).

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
| 218.105-225.105 | slow push | F0 | F-climb | `L.steady(7)` | `climb`, its whole length | 226.54 |
| 226.54-227.74 | pull | F-climb | F0 | power2.inOut | from "near" in `b20`, 1.2 s | (its return) |
| 340.91-342.31 | push | F0 | F-turn | power2.inOut | from `b34`'s first word, 1.4 s | matched cut at 451.36 |
| 391.85-393.05 | push | F-turn | F-sing | power2.inOut | from `b38`'s first word + 0.60 (the merge done), 1.2 s | 405.025 |
| 405.025-406.225 | pull | F-sing | F-turn | power2.inOut | from `turn`'s end, 1.2 s | (its return) |
| 543.235-549.435 | slow zoom | F0 | F-end | sine.inOut | `end`, its whole length | the film ends |

A long move runs between the anchors of the stretch it carries (a siren, the climb); a short one
keeps its board length from its start. The three slow pushes each run over a sound of fixed
length, so the final voices do not re-time them. F-sing is held from 393.05 to the window's last
frame: no move starts inside `turn`.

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
     baselines 330 and 410). Here Tavi asks her own question first: her belief lands in that
     place at 3.17 (x 860, baseline 360, 48 px), and the hook lands at 42.50 top centre, where it
     is level with nothing on the column.
  2. **The kicker** "FIND YOUR PITCH · LESSON 07" stands at (120, 110), where Lesson 6's frame
     has none.
  3. **The hosts idle.** Lesson 6's Tavi is at the end of her line.
  The picture was placed from Lesson 6's draft 03; if its final S12 to S14 move a pixel, frame 0
  follows them (LEAD-ANSWERS 41). The kit step's `lab/kit-frame0/COMPARE.md` measures this film's frame 0 against Lesson 6's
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
  bracket and the column fade 45.50 to 45.90; the gold frame, the thread and six beads 45.80 to
  46.10; the column's two words have been hidden since 37.90). **The note in flight** on one
  curve both scenes compute from film time (`L.TITLE.arrive`): from the tune's first bead at
  (345, 624), r 9, **chrome from the moment it lifts** at `hook`'s start + 0.395 (46.00), a cubic
  through (560, 430) and (900, 520) to the title bead's rest (1060, 640), sine.out, landing at
  46.90, growing from r 9 to the title bead's r 22 over its last 0.3 s. At the cut it is at
  (926, 566) by the board's curve **(provisional: the lab confirms the curve clears the hook's
  second line, whose ink ends at y 213, and the staff's top line as it fades in; the board's
  check has it 39 px clear)**. S2's staff fades in from the cut (0.3 s); no hosts.
- **S2 to S3 (50.105).** F0 on the S3 side. **The note in flight back** on one curve from film
  time (`L.TITLE.flight`, re-aimed): lifting off its rest (1060, 640) at `title` + 2.745 (49.25),
  a cubic through (900, 420) and (600, 480) to the column's centre on the line n 7, (480, 624),
  sine.out, landing at 50.25, shrinking from r 22 to r 12 over its last 0.3 s. At the cut it is
  at (490, 613) **(provisional: the lab confirms the flight)**. The column at C0, `plain`, at
  full since 49.53, with no words and no bracket. Both hosts landed (settled 50.05): Merc (110,
  840), Tavi (1800, 840), 300; m-blue and m-orange span the cut. The title's type, its staff and
  its notes are gone by 49.23.
- **S3 to S4 (59.74, `act1` - 0.15).** F0. The column at C0, `plain`; the note at rest at
  (480, 624); the kicker gone (57.10), the three labels and the six outlines gone (59.72). Hosts
  at Corners. S4 dims the column (its lines to 25 %, its outline to 10 %, what crosses the
  title's ink to 0) from 59.79.
- **S4 to S5 (73.17, `o3`; group A to B).** F0. The column at C0, `plain`; the note at (480,
  470), the line n 14; the folds stretched at (1380, 440) (box x 1210 to 1550, y 227.5 to 652.5)
  with their label (baseline 700); the answer "longer and tighter: faster" (baseline 192), which
  S5 takes out up fast from 73.20, the label fading with it. The kicker is gone (72.90). Hosts
  at Corners. Nothing changes at the cut but the scene.
- **S5 to S6 (105.865, `act2` - 0.15).** F0. The chart at P1 with the plain hill (4 px amber at
  70 %), the band's fill and the ends' hatch across the field, the column's two words, "never
  the whole range" on its plate, the stanza's three lines, the care card of chapter 1 in the
  shelf. Hosts at Corners. S6 dims the drawing and hides every label from 105.915 (to 106.115).
- **S6 to S7 (167.195, `act3` - 0.15).** F0. The chart at P1, dim under the grown workbench,
  with three strokes on one path; the key with "one line · three sounds"; the workbench panel
  grown (x 700 to 1700, y 220 to 700) with the open question (the "?" in its ring and two
  lines). Hosts at Small. S7 dims and hides the rest from 167.245; from 169.05 the panel, the
  key and its summary leave from hidden and the chart comes back up as its field closes.
- **S7 to S8 (192.025, `act4` - 0.15; group B to C), a plain cut.** F0 on both sides. The column
  at P3 on the same pixels (x 520 to 934, y 120 to 727) with its two words; the bracket at
  x 962 with both end beads home (y 120 and y 727) and its eight ghost ticks; the chip "range",
  the study's label, "varied by several semitones" and the chip "illustration". Hosts at Small.
  S8 dims the drawing and hides its labels from 192.075; from 193.90 the column moves to P4.
- **S8 to S9 (258.27, `act5` - 0.15).** F0. The mix-up card, complete (§ Chapter 4). Hosts at
  Small. S9 dims the card's figure and hides its words from 258.32; under the chapter card the
  panel and rows leave from hidden and the column is re-placed at `bare`, where it comes up
  from 260.02.
- **S9 to S10 (308.03, `sing` - 0.15; group C to D).** F0. The six bands with their names and
  five shaded overlaps; the shelf's three texts on baseline 742. No singer's bar. Hosts at
  Small; S10 grows them to 300 at Corners from 308.20. S10 dims and hides from 308.08, and its
  guide's lines draw from 309.40.
- **S10 to S11 (340.89, `b34`).** F0 on both sides (the push starts at 340.91). The guide's 25
  lines; Merc's hill from j 2 as the amber pair, at rest; the "ng" tag at (994, 215); the care
  card with the comfort line and six filled rings; "Nothing listens" and the listener's two
  lines under it. The title is gone (340.85). Hosts at Corners. Nothing changes at the cut but
  the scene.
- **S11 to S12 (451.36, `recap` - 0.15; group D to E), the matched cut.** S11 ends at F-turn; S12
  starts at F0. The guide's 25 lines on the same screen pixels: x 840 to 1800, **each on one whole
  pixel row**, the same on both sides (`L.RECAP.CUT_ROWS`, the foot first: y 638, 617, 595, 574,
  552, 530, 509, 487, 466, 444, 422, 401, 379, 358, 336, 314, 293, 271, 250, 228, 206, 185, 163,
  142, 120), **at ink 24 %** (2.0:1 on the ground), risen from 10 % as the hill fades (450.70 to
  451.20, linear): S11 moves them there as they rise, S12 starts there and eases them onto its
  glide. **The noticing line and its answer are frame-fixed and stand on the same pixels on both
  sides** (x 180, baselines 380 and 450, at full alpha); S12 takes them out up fast 452.40 to
  452.70. Every other mark of the turn is gone by 451.20. Only the room changes, crossfading
  from F-turn's layers to rest over 0.3 s. From 451.40 the lines glide to the recap chart's
  field (1.2 s, power2.inOut): their ends from x 840 and 1800 to x 580 and 1660, their rows from
  the 25 above to `y = 668 - 22 n`, their alpha from 24 % to the field's 12 %; they pass behind
  the two lines of type as ground. The column forms at x 360 to 580 after the type has gone
  (453.45 to 454.05). Hosts at Corners.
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
  measures and confirms its width and ink in pixels. The first to check are the tightest
  (`board-geom.py --tight`): "middle" beside the gold frame at P4, and the recap's "9 of 24"
  label beside it at PR (12.5 px); type inside its own pill (12.6 to 13.0 px); "push" over the
  gauge's bar (12.7 px); the chips "range" and "illustration" (12.9 px); "Mezzo-soprano" over
  its band (14.3 px). The margins: "the ends" starts at x 123 at F-listen, x 125 at F-siren and
  x 126 at F-col, each inside x 120 by measure; a push that grows (below) is checked again.
- The two flights of the note (S1 to S2, S2 to S3) and where each stands at its cut.
- The slice's lift (6 px up, 15 % brighter, the column's lines at 40 %): the lab shows it reading
  as off the column at F-col, and at rest in the hatch for its 0.4 s.
- The gold frame against the amber beads inside it and the chrome round it; amber against the lit
  band's fill: told apart by a viewer with each colour-vision deficiency (the colour gate).
- The three strokes at P1 and at F-listen (the dashes 8.2 and 9 px a period, the pair 11 px off
  the path), and the pair on the guide (two 2 px lines 8 px off the path; 2.4 and 9.6 px at
  F-turn): the component round's stills at a phone's width say whether they read. If the chart's
  do not, the push at `siren-trill` goes from 10 % to 12 % only if `board-geom.py` passes with
  F-listen at 1.12 about a point that keeps "the ends" inside x 120; if the guide's do not, the
  pair's lines go to 3 px, 9 px off the path, and the head to r 7.5.
- The plates under "turns round here" and "never the whole range": ground at 92 %, so the band's
  edge and the hatch read as passing behind, not as cut.
- The drift's order and its ghost ticks (S7): the lab shows it reading as a range that moves, not
  as a wobble, with 0.25 s rests.
- The trace at F-climb: whether the hairline from the newest dot to the field's top line reads at
  1 px, with the 6 px tick under the bar.
- The bands' soft ends (12 px) and the overlaps' fill at ink 10 %: the lab shows six spans that
  do not read as boxes, and five shaded stretches told from the bands' own fills.
- The care card's rings: an outline drawing round over 1.2 to 4.2 s reads as "this one is being
  read", and the fill with its echo ring as "done"; none reads as a tick.
- The reading line under the doctor lines: it reads as a place-keeper and does not pull the eye
  from the two underlined phrases.
- The passing lights in `feel` and `notice`, and the head's slow fade in the window's last 2.0 s:
  each must register on `measure.py` (STORYBOARD § Build checks).
- The four dots' flight S12 to S13.
