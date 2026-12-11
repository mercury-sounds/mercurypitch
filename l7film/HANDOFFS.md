# Handoffs v2.1: exact frames where one scene meets the next

The last frame of scene N and the first frame of scene N+1 show every carried object on the same
pixels (within 2 px). Values marked **(provisional)** are starting values the builders on either
side confirm in a lab still; this file is then updated and the mark removed before either scene is
built further. Unmarked values follow from the formulas below and are fixed now. Times are the
board clock's (STORYBOARD, header): the scratch clock, 549.435 s, frozen in
`tools/board-cues.json`. They are orientation only, since every scene computes its times from
cues and words.

**Every number here is held as data in `tools/board-geom.py`** and checked by it (STORYBOARD §
Build checks): 61 stills, and 68 moves and pulses on every 60 fps frame (7,992 frames), at 12 px,
0 failures. `python3 -I tools/board-geom.py --dump <still>` prints every type box and stroke of a
still, on screen, with its size and baseline: a builder places a frame from that list, and a
number changed here is changed there first and the script run again. Every time here is an event
in `tools/board-sweep.py`. v1 of this file is in `review/storyboard-01/before/` and v2 in
`review/storyboard-02/before/`; what changed in each round is in the two tables at the top of
STORYBOARD (v2.1: LEAD-ANSWERS 82 to 96).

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
  horizon; at F0 every layer is at rest. S11 holds the bokeh's disc 19 (x 1295, y 395, r 21, behind
  the hill's apex on F-turn) at its rest alpha while the rig lifts the others (`L.room(root,
  { bokehHold: [19] })`; the kit pass, LEAD-ANSWERS 164, 168, 170). No move in this film is a pan. **The hosts and their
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
  practise cards, the turn's kicker "NOTHING LISTENS" and its left block (the care card, the
  listener's line under it, "Your siren"), the feel block and the doctor lines, and the noticing line and
  its answer are frame-fixed (`hud`) and never move with the camera.
- **Hosts** are in screen space (`room.top`). A host's body box is 0.53 of the shown size wide and
  0.64 of it tall, standing on its feet point (`L.mercBox`): at 240 it is x ±64, 154 tall; at 300
  ±80, 192; at 400 ±106, 256.

  | Place | Merc feet, size | Merc body | Tavi feet, size | Tavi body |
  | ----- | --------------- | --------- | --------------- | --------- |
  | Right (S1; and 490.43 to the end of S13) | (1290, 840), 300 | x 1210-1370, y 648-840 | (1800, 840), 300 | x 1720-1880, y 648-840 |
  | Corners (49.25 to 107.72; 308.20 to 489.25) | (110, 840), 300 | x 30-190, y 648-840 | (1800, 840), 300 | x 1720-1880 |
  | Small (107.72 to 308.20) | (100, 840), 240 | x 36-164, y 686-840 | (1820, 840), 240 | x 1756-1884, y 686-840 |
  | End (S14) | (1290, 840), 400 | x 1184-1396, y 584-840 | (1610, 840), 400 | x 1504-1716 |

  These are `L.HOSTS.mercRight`, `.corners`, `.small` and `.end`, unchanged from Lesson 6. At
  frame 0 they face as Lesson 6's last frame leaves them: Tavi left, toward the column, and Merc
  right, to her (LEAD-ANSWERS 101).
- **Keep-out.** No drawing, label or mark within 20 px of a host's body box, in every framing and
  through every move. A host's sound arcs reach about 40 px beyond the body on the side it faces
  at 300 and about 32 px at 240; type stays 12 px from them. The chart's and the guide's faint
  lines are the one thing that may pass behind a host: they are masked round each host in screen
  space (clear within 20 px of the body, back to full over the next 60 px). **The field's hatch is
  masked the same way**: at F-listen a 36 x 8 px corner of the foot end's hatch falls in Tavi's
  keep-out (LEAD-ANSWERS 92).
- **The floor** is the room's, y 840, full width, with each host's reflection at 16 %, whenever a
  host is on screen. **No type within 12 px of it**: nothing of a letter below y 828, in any
  framing.
- **The margins.** All type stays inside x 120 to 1800, in every framing.
- **Entrances and moves.** One exit pair, both to the right, from `o2`'s end + 0.10 (45.305):
  Tavi slides 360 px (0.45 s, power2.in), Merc 800 px (0.60 s, power2.in), never closer than
  510 px to her. Each leans first (S1's, LEAD-ANSWERS 150, item 12): skewed about the floor line,
  back 5 degrees over the 0.15 s before the slide (45.155 to 45.305, sine.out), then into the move,
  to 6 degrees forward over its first 0.25 s (power2.out); the reflection leans the other way. Two leaps in, Lesson 4's `leap` (crouch 0.15 s off frame, 0.43 s in the air,
  carried in from 300 px beyond the edge), both starting at `title` + 2.745 (49.25; in the air
  49.40 to 49.83, settled 50.05): Merc from the left to (110, 840), Tavi from the right to
  (1800, 840). Merc's two hops, in the silence before `b53`: (110, 840) to (700, 840) from
  `b49`'s end + 0.185 (489.25), and on to (1290, 840) from 0.65 s later (489.90; landed 490.43),
  each carried 590 px at a constant speed through its 0.41 s in the air, its apex about 120 px,
  stopping at touchdown (LEAD-ANSWERS 129); nothing is drawn below y 300 between x 0 and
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
  high for 48 px type, with a 36 px pad, 24 px apart** (S11's are 96 high for 56 px type: LEAD-ANSWERS 164). A capsule is its text's measured advance
  plus its two pads wide. Its baseline centres the family's ascender and descender on the
  capsule's middle line (`cap_base`). **A pill's check** is `L.pill`'s own, 22 px, centred
  19.5 px outside the pill's left end; the board leaves that place clear wherever a pill is
  checked (1g, 6f, 8g, 9g).
- **Plates.** A plate is its label's measured box plus 4 px on every side, the room's ground at
  80 %, with no outline, and past that pad an edge feathered to nothing over 12 px (`L.PLATE`;
  LEAD-ANSWERS 151, item 5, and 158, item 4), so the hatch reads as passing behind it. The feather
  is the fill's gradient across and rows of it at the ramp's alpha up and down, with no mask, so a
  plate draws the same whatever was rendered before it (the kit pass, LEAD-ANSWERS 165, 168). One label stands on one,
  over the top end's hatch: "never the whole range" ("turns round here" stands inside the band
  with no plate, LEAD-ANSWERS 151, item 4). A pill, a chip and a
  panel carry their own ground.
- **Paragraphs.** Several lines of one text are one object, set with the leading given; the 12 px
  rule is between objects.
- **Moving type.** Type that moves slower than about 60 px a second (any line
  leaving "up fast" in its slow start, world labels under a slow zoom) is drawn in its own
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
| bare | S9's first 1.7 s: the `card` place, its outline only | 760 | 174 | 604 | 14 | x 760-934, y 268-604 |
| PR | S12 (with its field) | 360 | 220 | 668 | 22 | x 360-580, y 140-668 |

- **Frame 0's look** (0.00 to 7.36; Lesson 6's `s13-next`, `colLook`): 24 cells; the row lines
  and the outline at ink 24 %, 1 px on screen; fills ink 2.5 %; the middle half (n 6 to 18) lit as
  twelve separate row bands, chrome 18 %, 4 px apart on screen; the six rows at each end at 60 %
  of their rest. Three chrome beads r 14 on the centre line, x 480, at y 778, 514 and 250.
- **The lines look** (from 7.96, and everywhere after): 25 lines at ink 30 %, 1 px on screen;
  the outline at ink 24 %. A line that lights goes to ink 50 % across the column for as long as
  its note sounds. On "Books" (7.36 to 7.96) the twelve row bands close into the band's one
  fill and the 25 lines come up: **a close, not a crossfade** (LEAD-ANSWERS 150, item 13): the
  bands stay whole while the gaps between them travel out into the band's two chrome edges (the
  middle seam closes in place), their chrome 18 % turning to the band's ink 14 %.
- **Group A's levels** (LEAD-ANSWERS 150, items 4 and 9): in S1 a line the tune lights (1f) goes
  to ink 70 %, not 50 %; the plain column standing alone (S2 from 48.93, S3, S4 until the folds
  grow) has its lines at ink 40 %, back to the board's 30 % with the folds' grow (65.47 to
  66.37), and the recall's light up its lines (62.85) goes to ink 70 %.
- **The zones are a state of the column** (`zones`):

  | State | What shows | Where |
  | ----- | ---------- | ----- |
  | full | **the band** n 6 to 18, one fill at ink 14 % between two 2 px chrome edges on the lines n 6 and n 18; **the ends** n 0 to 6 and n 18 to 24, the room's dark under a hatch (1 px chrome lines at 45 degrees, 8 px apart, 30 %; in 13.71 to 14.11 in S1); the two words | 7.96 to 38.95 (the two words hidden from 37.60: they cannot ride the pull); from the chart's opening (74.19 to 74.49, linear, the words landing at 74.49) to the mix-up card; S12 from 453.45 |
  | dim | the band and the hatch at 25 % of full, the two words hidden | 38.95 (to 39.25, linear, as the chip lands) to 45.90 |
  | plain | lines and outline only: no band, no edges, no hatch, no words | 48.93 to 74.19 (the title's end, S3, S4: the lines from 48.93, the outline from 49.23); the `bare` outline in S9 |
  | card | full, with the two words hidden | inside the mix-up card (245.48 to 258.27) |

- **The two words** (world; Outfit 600, ink; **48 px on screen** at every place, growing only
  with a slow zoom): right-aligned 16 px left of the column, at x `xL - 16`; "middle" on baseline
  `y(12) + 16.9`, "the ends" on baseline `y(21) + 16.9`. In S1 they are set at 36.9 px in the
  world (baselines `y(12) + 13.0` and `y(21) + 13.0`), which F-col shows at 48; they land there
  after "alto,", on the span's words, "middle" on "octaves," and "the ends" on "semitones." (12.01,
  13.71; LEAD-ANSWERS 150, item 11: neither inside "a voice type, such as tenor or alto,"), and
  hide as the pull starts (37.60 to 37.90).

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
  37.40 to 37.70. **On "voice type,"** (LEAD-ANSWERS 152, 1) the whole bracket and "2 octaves"
  light once: a light runs up the bracket from its foot (8.105 to 9.005, linear; ink over its
  chrome, below a front with a soft edge 4 % of its length; each tick lights as the front passes
  it), "2 octaves" pulses 1.2 about its left baseline on "type," (9.005 to 9.755; 52 px on screen,
  so the board's counted pulse), and the light runs back down from the top on "tenor" (9.98 to
  10.83, linear), out before the ticks light (11.05).
  **At rest and lit** (LEAD-ANSWERS 156, 3): frame 0 is Lesson 6's, at full. As `b1` ends the
  bracket eases to its rest, its halves and ticks at stroke 60 % (7.09 to 7.39, sine.inOut: after
  the push has landed at 5.61, before the light at 8.105, in no camera move). A stroke that lights
  goes to full ink with a halo under it (an ink copy 3 px wide, blurred 1.2, at 55 % of its light:
  about 4 px on screen at F-col): the run on "voice type," (its lit part), the ticks (11.05), the
  halves (11.62, 12.01) and both halves on "twenty-four" (31.46).
- **A bead on a line**: centre on `y(n)` exactly. The note is r 12 at C0, r 10 in the chart and
  r 5 on the guide (it travels between the pair's two lines, 2 px clear of each); the tune's beads are below.

### The slice (`L.slice`; S1, S8, S12)

Seven beads on the lines n = 7, 7, 14, 14, 16, 16, 14 (E3 E3 B3 B3 C♯4 C♯4 B3), at
`x = xL + (i + 1) w / 8`, joined in order by a 2.5 px amber thread, inside a gold frame: a 3 px
outline centred 2 px outside the column, from the line n 7 to the line n 16. Each bead is drawn
over the frame on a 2 px keyline in the ground colour (`L.SLICE.KEY`; LEAD-ANSWERS 150, item 5), so
the frame's edges on n 7 and n 16 cut none of the four beads on them.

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
  of its two lines, lit foot to top, easing back: in 1g from 30.12, 0.16 s apart, each up in
  0.15 s, the ninth from 31.40, before "twenty-four" (back 31.56 to 32.16; S1's own count,
  LEAD-ANSWERS 150, item 10); 0.09 s apart from 238.69 (8h) and from 250.85 (8j, on the small
  slice).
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
  than half" x 930 to 1179, centred y 336. The check's place, r 11 about (902, 336), the kit's (x0 - 2 - 12 - 14; LEAD-ANSWERS 146),
  stays clear. The ring timer centred (1221, 336).
- Her tag "most of it?" Outfit 600 32, ink-2, dashed under, x 1132 (to x 1285), on the first
  pill's baseline; the kind line "a fair guess" takes its place (to x 1298), ink.
- "you choose where" serif italic 48, ink, x 890, baseline 410 (to x 1183); in 35.80, out with
  the bracket's label, 37.40 to 37.70 (alpha alone, linear; LEAD-ANSWERS 150, item 7).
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
line, the 4 % zoom, the five notes at x 560, 760, 960, 1160, 1360. The hook on its S1
pixels (baselines 130 and 200). The title chrome serif italic 120, centred, baseline 360 (x 340 to
1580), "Slides, sirens and your range", in from `title` + 0.255 (46.76); "Find Your Pitch · Lesson
07" Outfit 600 48, ink, centred, baseline 460 (x 678 to 1242), in from `title` + 0.655 (47.16),
124 px over the staff's top line. **The five notes** (LEAD-ANSWERS 150, item 1) stand at alpha 0
until their hops, which start after the cut (46.555 + 0.09 k) and take 0.3 s; each lands on one
of the sting's five chimes (46.855 + 0.09 k, 46.855 to 47.215: the sting is made to fit the
picture, LEAD-ANSWERS 152, 3); each ripple runs from its note's landing, and the bead at rest moves
from the kit's ripple to these over 0.3 s from its landing (46.90). S2's first frame holds only
the hook and the note in flight. The type leaves up fast from `title` + 2.425 (48.93 to 49.23),
and the staff and its five notes fade over the same 0.3 s. **The column (C0, `plain`, no
bracket) comes up as the type leaves** (LEAD-ANSWERS 150, item 4): its lines foot to top from
48.93, 0.02 s a line, each over 0.3 s, linear, to ink 40 % (all up by 49.71); the lines under the
title's ink and 12 px round it (n 18 to 24, y 250 to 382) start only once it has gone (49.29 on),
and its outline comes up 49.23 to 49.53: no stroke of it is ever under the type.

### The promise (S3; the column at C0, `plain`)

- Kicker "BY THE END" at (120, 110), in 50.12; out 56.80 to 57.10.
- Three labels, Outfit 600 44, x 760: "warm up: one gentle siren" baseline 300 (to x 1267);
  "start to find your comfortable middle" baseline 380 (to x 1493); "voice types: what they can
  and can’t tell you" baseline 460 (to x 1623). The first two land at ink-2 with the kicker (50.22
  and 50.32: LEAD-ANSWERS 156, 2) and each lights to ink as it is said (51.51, 54.03; 0.3 s,
  linear, and stays lit); the third lands lit on "voice" (57.13), as the kicker has left, so that
  at most 20 words stand. Out up fast 59.42 to 59.72.
- The note (r 12, chrome) lands on the column's centre at (480, 624), the line n 7, at 50.25
  (one echo ring, r 12 to 24). Its glide 52.38 to 53.78: to (480, 426) and back (0.65 s, 0.1 s,
  0.65 s, sine.inOut). **Its wander** 54.50 to 56.40: up five lines to (480, 514) in 0.7 s, back
  two to (480, 558) in 0.5 s, home to (480, 624) in 0.7 s, each sine.inOut.
- Six small outlines, each 70 x 132, drawn as chapter 5's bands **open** (LEAD-ANSWERS 150, item
  3): two 2 px chrome sides and a fill at ink 8 % (S3's own, not `L.BANDS.FILL`: LEAD-ANSWERS
  156, 4), both fading out over each end's last 12 px (`L.BANDS.SOFT`), no top or foot edge, never
  a box: x 820 + 110 i to 890 + 110 i, y 630 - 22 i to 762 - 22 i (i = 0 to 5); in 57.13 + 0.12 i;
  the stretch all six share, y 630 to 652, lights once on "can’t" as a **feathered wash** (chrome,
  30 % at the light's peak, smoothstepped over 10 px across each of its edges, y 625 to 657, and
  softened with each band's own ends: no hard edge); out 59.42 to 59.72.
- The column's lines at ink 40 % (LEAD-ANSWERS 150, item 4), as S2 leaves them.

### The recall (S4; the column at C0, `plain`)

- Kicker "FROM LESSON 3" at (120, 110), in 61.61; out 72.60 to 72.90.
- The note swells once at 62.85 (1 to 1.2 to 1, 0.75 s) while the column's 25 lines light with
  it, foot to top (0.03 s a line, each to ink 50 % and back); it lights on "sing" and hops from
  (480, 624) to (480, 470), the line n 14 (64.02 to 64.42, an arc 30 px out to the right,
  landing squash); it scales 1.2 once at 70.85, and the folds' outline lights with it (0.75 s).
- **The folds** (`L.folds`, Lesson 5's): centred (1380, 440), scale 1 (its 340 px box, x 1210 to
  1550, y 270 to 610), state `slit`, `vib` 1; their ring (r 20, 2 px) comes up at ink-2 on "3:"
  (62.37 to 62.62, LEAD-ANSWERS 150, item 4) and they grow from it, chrome, 65.47 to 66.37.
  Stretched (69.31 to 70.61): 1.25 times as long along their own length, front to back, which
  is the screen's height (their box y 227.5 to 652.5), strokes from 8 to 6 px; from 71.97 the
  shimmer at 9 a second of drawn time (6 before; LEAD-ANSWERS 150, item 2: every drawn flicker
  samples cleanly at 30 and 60 fps, at most 9 a second). Their label "vocal folds, from above" Outfit 600 30,
  ink-2, centred x 1380, baseline 700 (x 1222 to 1538); out 73.20 to 73.40.
- The question serif italic 56, centred x 960, baseline 190 (x 493 to 1427); its ring timer
  centred (1469, 170). It lands at ink-2 0.15 s after "3:" (62.52, 0.2 s; LEAD-ANSWERS 156, 2) and
  lights to ink word by word from "higher" (64.02), each word as it is said (0.3 s, linear, and
  stays lit): "A higher note:" with "higher" (the kit pass, LEAD-ANSWERS 159), "what" (65.06), then "are" (65.17), "your" (65.30), "vocal" (65.47),
  "folds" (65.75) and "doing?" (66.50). The answer "longer and tighter: faster" serif italic 64, centred, baseline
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
  88.31; the turn's bracket 2 px chrome at x 1120 from y 296 to y 252 (89.88 to 90.28), with a 10 px
  chrome tick across each end (x 1115 to 1125); "turns round here" x 1200, baseline 292 (to
  x 1467), **inside the band, no plate**: 12 px under the band's top edge and clear over the
  falling line (LEAD-ANSWERS 151, item 4), in 90.73; the bracket and it scale 1.08 about the
  bracket's top on the band's edge (1120, 252) at 92.63, so the label scales away from the edge. "never the whole range" x 620, baseline 197 (to x 981),
  **on a plate** (feathered), in 96.84 (on "whole"), to the cut. Before it, "no steps"
  and "turns round here" with its bracket leave up fast one after the other, on Merc's "a" (94.95 to
  95.25) and "siren" (95.12 to 95.42; LEAD-ANSWERS 136): gone 1.42 s before "never the whole range"
  lands, so it never stands on the hatch's row with them. Both hatched ends then light once, together,
  on "range." (97.195 to 97.945), not on "never": with the marks gone before it, that light is what
  moves in the silence after "range." (97.85 to 98.44), which their leaving used to fill.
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
  | small | x 1240-1700, y 542-718 (S6 draws the whole workbench 18 px under the kit's y 524-700 while it is small: 12 px clear of the band's lower edge at F-listen, y 529; LEAD-ANSWERS 151, item 8) | 112.94 to 126.70; 135.96 to 149.00 | the lips x 1262-1442, y 555-705, and "brrr" Outfit 600 36, x 1480, baseline 642 (to x 1547), to 126.75; then the side view alone, centred in the panel, x 1370-1570, y 555-705 (LEAD-ANSWERS 151, item 9) |
  | grown, `b13` | x 700-1700, y 220-700 | 127.50 to 135.30 | the side view x 792-1192, y 310-610 (the small one at twice its size about (1732, 764): LEAD-ANSWERS 109, 131), drawn on as the panel grows, scaling with it: its outline 126.70 to 127.50, its inner lines 127.50 to 128.90 (LEAD-ANSWERS 151, item 2; 158); "as in “sing”" Outfit 600 44, x 1204, baseline 350 (to x 1423); "soft palate:" Outfit 600 44, ink, x 1204, baseline 470 (to x 1432), over "the back of the roof" and "of your mouth" Outfit 600 36, ink-2, baselines 524 and 568 (to x 1524): 12 px right of the side view's box |
  | grown, `b14` | the same | 149.80 to 158.94 (leaving from 158.74) | the side view x 792-1192, in its place, and the lips back at its right, x 1248-1608, y 310-610: the pair centred in the panel (LEAD-ANSWERS 131); "partly closed" Outfit 600 44, centred x 1200, baseline 660 (x 1072 to 1328), under the two |
  | grown, `o7` and `b15` | the same | 158.84 to the cut | a 3 px chrome ring r 90 centred (880, 460) round a serif "?"; "do they help singers?" Outfit 600 64, x 1010, baseline 450 (to x 1613); "studies that test singers: still few" Outfit 600 36, x 1010, baseline 530 (to x 1536) |

  **The grow** (126.70 to 127.50, and 149.00 to 149.80; power2.inOut) moves the panel's top left
  corner from (1240, 542) to (700, 220), its lower-right corner from (1700, 718) to (1700, 700)
  (the kit's grow about its fixed corner (1700, 700), the whole workbench 18 (1 - u) px lower), its
  drawings scaling with it as one group (to twice their size, strokes 3 to 4.5 px) about (1732, 764), the point that
  centres `b14`'s pair in the grown panel (twice the pair's small centre (1466, 612) less the panel's centre (1200,
  460); LEAD-ANSWERS 131), the type coming and going on its own once the panel has landed (LEAD-ANSWERS 109). In
  `b13` the lips leave with "brrr" by 126.75 and the side view draws on in the group as the panel grows, outline first
  (LEAD-ANSWERS 151, item 2), so the panel never stands empty. The ease back (135.30 to 135.96, the panel's type leaving
  as it starts) is the reverse, the side view in the group coming to the small panel's centre (108 px right of its kit
  place, in the group's own px), and the chart comes up from dim 135.50 to 135.80. In `b14`'s grow the side view leaves
  that centre in the grow's first 0.5 s, and the lips come in at its right after it (149.50 to 149.80). On every
  frame of the three moves the drawings' boxes stay inside the panel (each edge's margin is linear in the scale: 13
  to 30 px small, 90 to 92 px grown). `siren-ng`'s head starts at x 584 at F-listen, left
  of the panel at every size.
  While it is grown **the chart is dim**: its strokes at 0 (LEAD-ANSWERS 158: dimmed, a piece showed beside the panel), its lines and fills at 25 %, its
  two words and marks hidden (0.3 s, linear, with the grow's start; under card 03 the grown panel is hidden whole), the camera where it was
  (F-listen in 6g, F0 in 6j and 6k). The key stays lit under the panel (its ink y 722 to 767).
  In the type inside the grown panel the panel's ground is the plate.
- Chapter 2's pills (frame-fixed, Outfit 600 32): "The line changes" x 660 to 948, centred y 580;
  "The same line" x 660 to 905, centred y 652; the check's place r 11 about (640.5, 652); the
  ring timer centred (947, 652). Out up fast 126.45 to 126.75.

### The column alone (S7; P3)

- **The closing and the growth**: the three strokes fade (169.05 to 169.35); the field's lines
  draw back to x 580 (169.05 to 170.05); on "reach?" (170.91) the column's top line and its
  outline light once; then `xL` 360 to 520, `w` 220 to 414, `yF` 648 to 727,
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
  (sine.inOut) and 0.25 s of rest**, the foot's visits 0.5 s after the top's (LEAD-ANSWERS 151,
  item 1). The top's offsets in order (+ down): +25.3, +50.6, +25.3, 0, -50.6, 0, -25.3, 0; the
  foot's: +25.3, +50.6, +25.3, 0, -25.3, -50.6, 0, 0. In five visits both ends move the same way
  (the range slides two lines down and home, then up), in two they part (it shrinks, then grows),
  never as mirror images. The bracket stretches with them; each place an end leaves keeps a 20 px
  chrome tick at 35 % (x 952 to 972), the ticks building below both ends first (the first above
  one at 187.19). The foot is home by 189.84 and the top by 190.54; the ticks stay to the cut,
  settling to 25 % (190.79 to 191.90).

### Chapter 4 (S8; the column at P4, the gauge, the trace)

- **The move to P4** (193.90 to 195.10, power2.inOut): `xL` 520 to 420, `w` 414 to 280, `yF` 727
  to 758, `h` 25.3 to 22, the two words following at 48 px. As it arrives its 25 lines run out
  to the right, x 700 to x 1420 (194.90 to 196.10; ink 12 %, 1 px).
- **The gauge** (`L.pushGauge`; world): a bar x 720 to 1420, y 120 to 144 (a 2 px chrome
  outline **stroked inside the box**, no pixel of it above y 120 or below y 144: LEAD-ANSWERS 90;
  drawn left to right 200.60 to 201.40; its fill chrome 60 % from x 720). On one row above it,
  baseline 100, in 204.03: "less" Outfit 600 30, x 720 (to x 770); "push" Outfit 600 36, centred
  x 1070; "more" Outfit 600 30, right-aligned x 1420. Under it, **in 201.40, as the bar
  finishes**: "illustration: the shape, not measurements" Inter 400 30, ink-2, x 720, baseline 188
  (to x 1258). The fill's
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
- Frame-fixed, inside the field (x 700 to 1420) and each on `L.plate` (its ink box plus 4 px,
  the ground at 80 %, feathered 12 px), so the field's lines stop behind it (LEAD-ANSWERS 157,
  item 8): her belief "a good singer has the widest range?" Outfit 600 36, ink-2, x 760, baseline
  531 (to x 1340), a dashed underline at y 545 (rows 543 to 546), 12 px clear of the line n 9 (row 559) edge to edge, 15 px centre to centre, word by word
  from 196.48. The study's label "one small study · quietest notes" Outfit 600 48, ink, x 740,
  baseline 534 (to x 1403), word by word: "one small" 199.68, "study" 200.12, "· quietest"
  204.03, "notes" 204.80. The pills (Outfit 600 32): "At the very bottom" x 1080 to 1397, centred y 560;
  "Higher up" x 1080 to 1269, centred y 634; the check's place r 11 about (1060.5, 634); the ring
  timer centred (1311, 634). Her tag "at the bottom?" x 1415 (to x 1627), on the first pill's
  baseline. The kind line Outfit 600 32, ink, right of the trace in two lines on their plates,
  x 940, 22 px over and under that baseline: "a fair guess:" (228.66, to x 1115) and "higher notes
  do need more push" (228.99, to x 1397).
- **The chip left of the gauge** (frame-fixed; a panel x 150 to 690, y 62 to 178): "comfortable
  middle" and "= tessitura" Outfit 600 36, x 172, baseline 108 (to x 669); "where singing feels
  easiest" Outfit 600 30, x 172, baseline 152; a 2 px chrome tie from (690, 132) to the bar's
  left end at (720, 132), drawn 234.80 to 235.30.
- **The mix-up card** (frame-fixed; a panel x 290 to 1420, y 100 to 790, 2 px outline, up 245.48
  to 245.78: it fits what it holds, 40 px past the trace's end; LEAD-ANSWERS 157, item 8): "COMMON
  MIX-UP" Mono 30, ink-2, x 330, baseline 162, "COMMON" in 247.92 (lit once), "MIX-UP" in 248.38;
  "a good singer has the widest range" serif italic 60, ink, x 330, baseline 232 (to x 1056), word
  by word 245.48 to 247.06, a 3 px dashed underline at y 246 drawn 247.06 to 249.62. Under the
  trace its push axis (world): a 2 px chrome line y 628 from x 946 to 1380 with an arrowhead
  (10 x 12 px) at its right end, and "push" Outfit 600 30, ink-2, right-aligned at x 1380, baseline
  670, both up 246.28 to 246.58. The figure: the column at `card` (zones `card`) with
  its slice; the trace at `x = 946 + 434 (0.12 + 0.88 ((n - 8) / 16)^2)`, `y = 604 - 14 n`
  (nearest dot (998, 492), top (1380, 268)); "least" 36 px, x 1018, baseline 505; the tune's
  label left of the column as § The slice, in 252.34. "BETTER" Mono 30, ink-2, x 330, baseline
  668, over "a slice, sung with ease, in your comfortable middle" serif italic 56, x 330,
  baseline 736 (to x 1339), in 249.76; its five parts light from ink-2 in 0.15 s: "a slice,"
  253.82, " sung" 255.38, " with ease," 255.78, " in your" 256.66, " comfortable middle" 257.00. **The shrink** (245.48 to 246.28, power2.inOut): the
  column from P4 to `card`; the trace's origin from 720 to 946, its length from 700 to 434;
  "least" stays 36 px at 20 px right of the nearest dot. Before it, in turn: the gauge, its
  print, the chip and its tie out 244.80 to 245.10; the field's lines out 245.10 to 245.40.

### Chapter 5 (S9; `L.bands`, `L.singers`)

- **The six bands** on the wide axis, 12 px a semitone, `y(m) = 658 - 12 (m - 40)` for the MIDI
  note m (never shown): each 216 px wide, 252 px apart, with 2 px chrome sides, **its top and
  foot ends soft** (the sides and the fill, ink 8 %, fade out over the last 12 px: never a
  closed box; LEAD-ANSWERS 157, item 3). A band lights by its fill, from 8 % to 20 %; its sides stay
  chrome (157, item 6).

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
- **The step out** (9b): the card's column never moves. Under the chapter card its dim trace,
  slice and zones fade (259.30 to 259.60); it comes up bare where it stands, at `bare` (x 760
  to 934, y 268 to 604), under the leaving card (259.85 to 260.03, linear, out of the title's ink
  while the card is over 40 %; 157, item 1), at the bands' own resting look: a 2 px chrome
  outline (`B.SIDE`, `C.chrome`) over the 8 % fill (`B.FILL`), so the frame holds an object as
  the card clears (166, item 1). The column's own dim outline (ink 24 %) goes as it comes up.
  Outline i leaves the column's box for its band's, changing from 174 x 336 to 216 x 288 as it
  goes, from 260.20 + 0.18 r(i) (0.4 s, power2.inOut), r = (1, 3, 5, 4, 2, 0): **the farthest
  first**, Soprano, Bass, Mezzo-soprano, Baritone, Alto, Tenor, so a moving outline only
  crosses places still empty and no side crosses a band that has landed (the nearest a moving
  side comes to a landed band's is the 36 px gap; 166, item 3). Each fades in over its first
  0.12 s and opens its soft ends within the first tenth of its way; the last, Tenor, lands at
  261.50. The bare column gives way to Tenor's outline as it comes in on it (261.10 to 261.22).
  Her two tags land at 261.71, their dashes drawn to 262.51.
- **A band lights** as its name lands (9c): its fill to 20 % for 0.75 s. Before, the six fills
  light in turn on "Voice" (262.64 + 0.13 i) and together on "voice:" (264.62), and a light
  crosses the six, low to high (265.20 to 265.80). "soprano", Mezzo-soprano's second line, lands
  at 269.35, when its fill lights again.
- **The beads**: six chrome beads r 12 land at the bands' middles (270.85 to 271.15); each
  lights on its note with one echo ring (r 12 to 24, 0.5 s).
- **The soft ends stretch** (9j, 302.55 to 303.55): each band's two ends reach 24 px further and
  ease back (0.25 s out, 0.15 s held, 0.45 s back), 0.1 s apart, low to high, the names riding
  the tops. **The overlap** (166, item 2; the shaded overlaps of 157 are gone): on "overlap."
  (303.92) one 2 px chrome line draws across the six at D4 (midi 62) on the bands' scale,
  `y = B.foot(0) - 12 (62 - 40)` = 394, x 222 to 1698, linear, 0.586 s (to 304.51): 0.1 s a
  band. D4 lies inside all six (FACTS 41: they share C4 to E4; Bass reaches E4 at y 370,
  Soprano starts at C4, y 418). Band i's fill lights as the line reaches its left side,
  303.92 + 0.1 i (20 %, 0.2 s up, 0.8 s down). No note name. The line leaves linearly on
  "yours." (307.05 to 307.45), so S9's last frame has none.
- **The bands leave** for the two singers (274.35 to 274.85, linear; their names, beads and the
  chip first, 274.35 to 274.65) as the bar draws up from 274.45, and come back in place as the
  bars leave, a cross-fade (300.00 to 300.60, linear), their names in at 300.85 (0.3 s). The two
  overlap in time so the frame never empties (157, item 1); no band stands still while a singer's
  bar does.
- Frame-fixed, in the shelf: the chip "voice type: a name for a kind of voice" Outfit 600 32, ink,
  x 250, baseline 742 (to x 781). Tavi's summary "1 range · 2 comfortable middles · 2 labels"
  Outfit 600 40, centred x 960, baseline 780 (x 597 to 1323), in 295.85 at ink-2. **On one
  baseline, 742**: "a label, not a box" serif italic 56, x 250 (to x 589); "the spans overlap"
  Outfit 600 36, x 660 (to x 946); "broad bands; books draw them differently" Inter 400 30,
  ink-2, x 1020 (to x 1566).
- **The singers** (world), 18 px a semitone, `y(m) = 636 - 18 (m - 57)`: a singer's bar is 260 px
  wide, y 150 to 636 (2 px chrome outline; it lights by its outline, never its fill). **It draws its
  semitone rows as the column draws its own** (LEAD-ANSWERS 132): 27 bands, one a semitone on its 18 px
  pitch, 14 px tall and 4 px apart (2 px in from the outline at the top and foot), chrome at 10 %, so
  one range reads as a range; they come up with the bar as it draws up. **The two stand together as one bar 520 px wide**, x 700 to 1220, with no seam (drawn up
  274.45 to 275.05), its tags (in 274.81) Outfit 600 36, ink, baseline 128, over its two halves: "Singer A"
  centred x 830 (x 761 to 899), "Singer B" centred x 1090 (x 1022 to 1158). **It parts down its
  middle** (288.30 to 289.10, power2.inOut): bar A from x 700 to 960 to x 440 to 700, bar B from
  x 960 to 1220 to x 1220 to 1480, each tag riding its bar (to x 570, x 1350), each half keeping its
  rows. The brackets (3 px chrome outlines, 14 px right of their bars): A at
  x 714 from y 510 up to y 294; B at x 1494 from y 582 up to y 366. Each bracketed span also fills its
  own rows inside its bar (A rows 7 to 18, y 296 to 508; B rows 3 to 14, y 368 to 580), drawn up with
  its bracket: chrome at 50 % over the rows' 10 %, so the two spans' heights compare at a glance
  (LEAD-ANSWERS 114, 132; measured on the room at 9i against the unlit rows, 3.34:1 (A) and 3.38:1 (B),
  the faintest span row 3.32:1, over the 3:1 a graphical object needs). "could be a soprano" Outfit
  600 40, centred x 570, baseline 692 (x 401 to 739); "could be a mezzo-soprano" centred x 1350,
  baseline 692 (x 1114 to 1586), each word by word. **The one bar's range bracket** (157, item 5):
  a 3 px chrome line at x 686 (14 px left of the bar) from y 636 up to y 150, 8 px ticks toward
  the bar at both ends, drawn up 275.25 to 275.93; "same range" Outfit 600 40, ink-2,
  right-aligned at x 666, baseline 407, "same" in 275.63 and "range" in 275.93, when the bracket,
  the words, the bar's edges and its rows light once; both leave up fast 287.93 to 288.23. Singer
  B lights to A's lit level (291.55 to 292.85): its outline to ink and its rows to 50 % (157,
  item 6). The losing pill's words go to ink-2 with its outline (280.70; S8's at 225.43).
- Frame-fixed: the pills "Yes, the same type" x 1280 to 1595, centred y 330; "Not always" x 1280
  to 1488, centred y 404; the check's place r 11 about (1260.5, 404); the ring timer centred
  (1530, 404). "where it is most comfortable" Outfit 600 40, x 1260, baseline 340 (to x 1773);
  "how it sounds" x 1260, baseline 400 (to x 1502); both out up fast 287.93 to 288.23.

### The guide and the turn (S10, S11; `L.guide`, `L.TURN`)

- **The guide** (world): 25 plain lines at `y(j) = 600 - 18 j`, j = 0 to 24 (y 600 up to y 168),
  from x 900 to x 1700, ink 10 %, 1 px on screen, drawn in lit (30 %) left to right under the
  chapter card, 309.00 to 309.78 (a line that crosses the title's ink shown only as the title is
  not, S4's way), at rest from the title (310.49 to 311.09); no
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
  r 5 (6 on screen at F-turn, 7.5 at F-sing), travelling on the path between the two lines, 2 px
  clear of each: amber while a host hums, chrome in 11a and for the viewer. **Between hills it
  never travels** (LEAD-ANSWERS 89): it comes up at a hill's start and fades at a hill's end,
  0.3 s, linear.

  | Hill | The head comes up | Travels | Fades |
  | ---- | ----------------- | ------- | ----- |
  | Merc's, as it draws (10b) | (900, 564), 311.09 to 311.39 | 311.39 to 312.59, drawing the pair | (1700, 564), 312.59 to 312.89 |
  | Merc's, the silent glide (11a) | (900, 564), 344.50 to 345.10, chrome | 347.62 to 352.20 | (1700, 564), pulses on 352.65 and 353.15, fades 353.55 to 353.75 |
  | Merc's model (11e) | (900, 564), 374.41 to 374.91, amber | 376.14 to 382.14 | (1700, 564), 382.14 to 382.44 |
  | Tavi's model (11f) | (900, 348), 384.26 to 384.56, amber | 384.925 to 390.925 | (1700, 348), 390.925 to 391.225 |
  | the viewer's (11g to 11i) | (900, 456), 391.55 to 391.85, chrome | 397.025 to 403.025 | at rest on (1700, 456), 403.025 to 405.025, shrinking from r 7.5 to 4 on screen |
 Merc's hill is drawn 311.39 to
  312.59; Tavi's 382.94 to 383.74; the two become the viewer's 391.25 to 391.85 (both fade as
  the chrome pair comes up six lines over Merc's).
- **The "ng" tag** (world; in 313.25, out 405.30 to 405.60): the key's sample of the pair (two
  6 px lines, outer edges 24 px apart) x 906 to 966 about y 198, and "ng" Outfit 600 48, ink,
  x 994, baseline 215, on a plate (`L.plate`: the lines pass behind it). With the push to F-sing
  (391.85 to 393.05) the tag moves down 70 (baseline 285, the sample about y 268), so at F-sing
  it stands on its own line under "Your siren". At F-turn: 58 px at (953, 176); at F-sing: 72 px
  at (741, 272), its ink y 234 to 288, the sample x 609 to 699 about y 246. It scales 1.2 about its left baseline on "sound," (342.58).
- World labels: "as in “sing”" Outfit 600 36, ink-2, x 1074, baseline 215 (343.51 to 345.00).
  The three on the hill (Outfit 600 30): "easy low note" x 940, baseline 600 (in at ink-2 on "on",
  345.73; to ink on "easy", 346.17 to 346.32); "only as far as is
  easy" centred x 1300, baseline 372; "back down" x 1540, baseline 440; out up fast in turn:
  "easy low note" 352.65 to 352.95, "only as far as is easy" 353.30 to 353.60, "back down" 353.92
  to 354.22. **The silent glide** (11a): the head, chrome, lands at (900, 564) at 344.50 and
  travels the hill 347.62 to 352.20 (its rise in 2.28 s, sine.inOut; its level top 349.90 to
  350.70; its fall in 1.5 s, sine.inOut), pulsing at the hill's end on "speaking" (352.65) and
  "volume." (353.15), fading 353.55 to 353.75. No light travels Merc's hill in 11a to 11c but
  on "slides," (358.00): amber travels a path only where the board has it (LEAD-ANSWERS 164). On
  "have" (354.49 to 355.19) the guide's 25 lines light once, ink 10 % to 36 % and back (0.15 s up,
  0.1 s, 0.45 s down): the rows of the notes she asks about (LEAD-ANSWERS 170). Tavi's
  questions (Outfit 600 36, ink-2, dashed under): "hit your notes?" and "voice flips?" x 1100,
  baseline 290 ("voice flips?" in at ink-2 on "my", 361.09, its dashes drawn 361.39 to 361.87,
  ink on "flips", 361.87 to 362.02); two hollow chrome rings r 8 on the hill's two ends, (900, 564) and (1700, 564),
  355.21 to 359.75; "copy the slide, not the notes" Outfit 600 36, ink, x 1100, baseline 352,
  under its question (LEAD-ANSWERS 164), out with it 360.56 to 360.86;
  the small hill with its break in x 1330 to 1560, y 232 to 312 (a 3 px **chrome** line that
  jumps 14 px up a third of the way along its rise); "a change of register · every voice has
  them" Outfit 600 30, x 1100, baseline 352. "Merc: lower" Outfit 600 48, ink, centred x 1300,
  baseline 520, a blue dot r 6 at (1151, 503); "Tavi: an octave up" centred x 1300, baseline
  322, an orange dot at (1084, 305); both out 391.10 to 391.30, before the pairs pass them. "notice where it feels easiest" Outfit 600 36, centred
  x 1300, **baseline 426** (at F-sing 54 px, centred x 1200, baseline 483; in the world its
  baseline is 30 px above the hill's low line, inside the arch); in 393.10, out 405.34 to 405.64.
- Frame-fixed: the title "warm-up: one gentle siren" serif italic 56, ink, x 900, baseline 130
  (to x 1437); in by parts at ink-2, each lit to ink as said: "warm-up:" in 309.90 to 310.15, ink
  310.49 to 310.59; " one gentle siren" in 310.49 to 310.74, ink 311.59 to 311.69; out up fast
  340.55 to 340.85.
- **The care card** (frame-fixed; a panel x 236 to 570, y 250 to 676, 2 px outline; in 314.62):
  the leaf icon 32 px at (256, 270); the comfort line Outfit 700 36, x 256, baselines 344, 386
  and 428 ("Sore, hoarse or", "unwell today?", "Just listen along."); **six rings r 18** (2 px
  chrome) centred y 486 at x 274 + 48 i (i = 0 to 5); the stop line Outfit 700 36, x 256,
  baselines 560, 602 and 644 ("Stop immediately", "if anything feels", "uncomfortable."; to
  x 547), in 370.69. It leaves by lines 405.64 to 406.04.
- **The rings in `b31`**: ring i is an empty circle at 35 % until its condition starts; its
  outline then draws round at full chrome, clockwise from the top, over the condition's length;
  it fills chrome as the next condition starts, scaling 1.2 about its centre (0.15 s up, 0.6 s
  back) with one echo ring (2 px chrome, r 18 to 28 over 0.5 s, fading: it stops short of the next ring,
  whose edge is 30 px from this one's centre, and of the card's edge).

  | Ring | Draws round | Fills on |
  | ---- | ----------- | -------- |
  | 1 | 319.70 to 320.93 | "or" before "singing" (320.93) |
  | 2 | 320.93 to 323.61 | "if" (323.61) |
  | 3 | 323.61 to 327.77 | "if" (327.77) |
  | 4 | 327.77 to 331.01 | "if" (331.01) |
  | 5 | 331.01 to 332.86 | "if" (332.86) |
  | 6 | 332.86 to 336.57 | `b31`'s end (336.57) |

- **The section's kicker** (frame-fixed): "NOTHING LISTENS" Mono 30, ink-2, at (120, 110), to
  x 471; in 312.80, through the turn, the feel block and the noticing line; out up fast 450.90
  to 451.20 (LEAD-ANSWERS 86).
- **Under the care card** (frame-fixed, Outfit 600 36, ink, x 256, the card's left edge): the
  listener's line, "listening along?" and "watch the line", baselines 770 and 814 (to x 510),
  in 336.84. Its ink ends at y 824. Out 405.34 to 405.64.
- "Your siren" serif italic 64, ink, x 256, baseline 200 (to x 492); in 394.11 at ink-2, to ink with "And" (395.95 to 396.10), out 406.01 to
  406.31.
- **The guide is hidden** from the pull's end (406.225: its lines and the hill fade with the
  pull, 405.025 to 406.225) to 444.30. Its lines come back at F-turn, lit, as the feel block
  leaves (444.30 to 444.60), and go to rest 445.00 to 445.60; the viewer's hill comes back once
  the block is gone, 444.60 to 445.00.
- **The feel block** (frame-fixed, centred on x 960; 100 px lower than v2: LEAD-ANSWERS 92):
  "How did that feel?" serif italic 64, ink, centred, baseline 300 (x 758 to 1162), in 406.31 to 406.71 (linear) at ink-2, to ink 406.73 to 406.88.
  Four capsules, Outfit 600 56, 96 high (pad 36, 24 apart; LEAD-ANSWERS 164), centred y 400 (y 352
  to 448): "Easy" x 296 to 488, "Workable" x 512 to 830, "Effortful" x 854 to 1141,
  "Uncomfortable" x 1165 to 1624; each outline draws in the 0.2 s before its word. In `feel`
  (410.10 to 412.47) a soft light passes over the four, left to right: 640 px wide at 800 px/s
  along the row, the gaps between capsules skipped; each outline lights and its capsule fills
  to chrome 18 % by the share of it the light covers, and back. A
  lit capsule fills as a chip (chrome 18 %, its text ink); a capsule's outline "lights once" to
  ink and back (0.15 s, 0.6 s). **No capsule is ever dashed** (LEAD-ANSWERS 93). The line slot
  Outfit 500 48, ink, baseline 504 (ink y 469 to 513: 15 px or more clear of the capsules,
  through their pulses), centred under what is lit: "enough singing for today" centred x 1395
  (x 1132 to 1658); "rest before you sing again" centred x 998 (x 727 to 1268); "one gentle
  siren, done" centred x 563, between "Easy" and "Workable" (x 330 to 796); one at a time: 413.71 (at ink-2, lit part by part from 413.92) to 434.57;
  437.91 to 441.00; 441.62 to 444.60.
- **The doctor lines at full size** (frame-fixed): Inter 400 40, four lines, each centred x 960,
  baselines 600, 660, 720 and 780 (ink y 571 to 788, x 420 to 1500): "If hoarseness or
  discomfort lasts more than a couple of weeks," / "see a doctor (a GP or an ear, nose and
  throat specialist)." / "If it’s very painful, or breathing or swallowing is hard," / "get help
  straight away." (FACTS § 3, word for word). **The reading line** (LEAD-ANSWERS 87): 2 px chrome
  at 60 %, 12 px under a line's baseline (y 612, 672, 732, 792), growing from the line's left end
  to its right end **linear in time from the line's first word to its last**, whatever the voice
  does between them:

  | Line | x | From | To |
  | ---- | - | ---- | -- |
  | 1 | 420 to 1500 | "If" (416.86) | the end of "weeks," (420.83) |
  | 2 | 478 to 1442 | "see" (421.29) | the end of "specialist)." (426.58) |
  | 3 | 512 to 1408 | "If" (427.31) | the end of "hard," (431.43) |
  | 4 | 766 to 1154 | "get" (431.93) | the end of "away." (433.25) |

  Between two lines the finished line's reading line wipes away, left to right, until the next line's first word
  (0.46 s, 0.73 s, 0.50 s). **Where a phrase is underlined the reading line becomes the
  underline**: its stretch under "see a doctor" (x 478 to 693, y 672) and the whole of line 4's
  (x 766 to 1154, y 792) go to full chrome as it passes and stay; no second stroke is drawn in
  that row. In 416.60 at ink-2; out 434.27 to 434.57.
- **The noticing line** (frame-fixed, serif italic 52, ink, x 180): "where did the glide feel
  easiest?" baseline 380 (to x 749), in 444.85; "near your comfortable middle" baseline 450 (to
  x 741), in 448.96. Both are carried across the `recap` cut and leave up fast 451.67 to 451.97.

### The recap and the cards (S12)

- Kicker "QUICK CHECK" at (120, 110), in on "Quick" (451.83; 0.1 s, sliding 18 px right over
  0.45 s) while the two carried lines are still leaving (LEAD-ANSWERS 172, item 3; 174, item 4); out
  in the break.
- The question line (frame-fixed, centred x 960, baseline 110): "What does a siren look like?"
  serif italic 56 (x 688 to 1232; ring timer centred (1274, 90)); "the best singers have the
  widest range?" serif italic 52, ink-2, a dashed underline at y 124 (x 609 to 1311; ring timer
  (1352, 91)); "Same range: the same voice type?" serif italic 56 (x 629 to 1291; ring timer
  (1333, 90)).
- **The recap chart at PR**: the column as § The column (it forms 453.45 to 454.05, zones full,
  its two words landing at 453.45 and leaving 472.96 to 473.16, as question 2's answer lands whole); its field x 580 to 1660 as P1's. The hill (card 1): (580,
  514), (1084, 316), (1156, 316), (1660, 514), a 4 px amber line, drawn 458.12 to 460.10. The
  answer, serif italic 56, ink, baseline 750, one line centred x 960 (x 739 to 1181) landing in
  two parts: "a smooth hill" from x 739 (458.56), "· no steps" from x 1010 (460.37); out 462.00
  to 462.30. Question 2's answer in the same place (LEAD-ANSWERS 172, item 6): "not really · only a
  slice", serif italic 56, centred x 960, baseline 750, "not really" in 469.76, "· only a slice" in
  472.96 at ink-2, "slice" lit to ink 473.46 to 473.61; out with the belief, 474.725 to 475.025.
- The slice at PR and its label as § The slice (469.76 to 475.03).
- Card 3: chapter 5's one bar, 520 px wide, x 700 to 1220, y 150 to 636 (drawn up 475.15 to
  475.75 in a box the field's strokes have left, x 688 to 1232, 474.98 to 475.13, while the rest of
  the chart fades, 474.98 to 475.73: LEAD-ANSWERS 162); it parts down its middle (485.10 to
  485.90): bar A from x 700 to 960 to x 380 to 640, bar B from x 960 to 1220 to x 1280 to 1540; brackets at x 654 (y 510 to 294) and x 1554 (y 582 to 366). Her
  guess "not always?" Outfit 600 36, ink-2, a dashed underline at y 706, centred x 960, baseline
  692 (x 864 to 1056); its check r 11 centred (1083, 680).
- **The rest card** (a panel x 1034 to 1690, y 96 to 388, its place from 501.25; LEAD-ANSWERS 172,
  item 2): it lands in 490.69 at 1.5 times in the free frame, left of the hosts (the panel x 110 to
  1094, y 228 to 666; its type x 152, baselines 309, 366, 486, 567 and 624, all whole pixels), and
  moves to its place 500.61 to 501.25 (power2.inOut, scale and place together): at rest there before
  the practise card's panel draws. Measured at its place: "after “Effortful”, “Uncomfortable”"
  and "or listening along" Outfit 600 30, x 1062, baselines 150 and 188; "Rest today" serif italic
  72, x 1062, baseline 268, a 2 px chrome rule under it at y 286 (x 1062 to 1322, drawn 496.63
  to 497.03); "The Vocal Range Test will be here when" and "your voice feels comfortable" Outfit
  500 30, x 1062, baselines 322 and 360 (to x 1577). Its outline lights once at 495.05.
- **The practise card** (a panel x 130 to 1010, y 96 to 820, drawn 501.25 to 501.85), all from
  x 162: "Felt easy or workable?" Outfit 600 30, baseline 150; "Practise it." Outfit 600 36,
  baseline 200; "Vocal Range Test" serif italic 96, baseline 296 (to x 717); a 2 px chrome rule
  at y 330, x 162 to 980 (drawn 504.32 to 504.92); the glyph in x 162 to 298, y 360 to 400 (a
  hill 50 px wide and 24 high from x 162; a level bar x 222 to 252; five dots r 4 at x 262 +
  9 i, y 380), and after it "glide · hold · sing back five notes" Outfit 600 36, x 322, baseline
  390 (to x 827); "mercurypitch.com/vocal-range-test" Outfit 600 48, baseline 470 (to x 946), a
  2 px chrome underline 10 px under it, drawn under each part as it is said (524.37 to 528.38, ending
  with "test.": LEAD-ANSWERS 172, item 8); "free, in your browser" Outfit
  600 30, baseline 524; the notes Outfit 500 30, ink-2, baselines 592, 634 and 676 ("it scores
  the five notes and the hold", "the span: today’s measurement, not a score", "a broad
  voice-type guide: a label, not a box"); the comfort line Outfit 500 30, baseline 766 ("Sore,
  hoarse or unwell today? Just listen along.", to x 780). Its outline lights once at 503.80.
- **The cards stand still** until they leave (the drift is gone: LEAD-ANSWERS 173; 174, item 5;
  `card` holds, the hosts idle). They leave up from `card` + 1.255 (529.95), the rest card first,
  0.1 s apart, each rising 24 px, its lines and rules fading ahead of its outline; the practise
  card's type and its glyph go down to 20 % by 530.15 and out by 530.35, its rules ahead of them
  (under 12 % from 530.145, while the outline is still a mark; LEAD-ANSWERS 174, item 3). At rest a card is no composited layer, so each frame paints it from time alone;
  while it moves it is composited with a 0.01 degree turn added, which Chromium rasters at its own
  origin whatever frame came before (LEAD-ANSWERS 174, item 1).

### The tease and the end card (S13, S14; `L.grid`)

- **The grid** (world): eight beat columns 70 px wide, x 200 to 760, y 300 to 620 (outline and
  column lines at ink 24 %, 1 px; the line between the two bars, at x 480, 2 px chrome 50 %). The
  beats' centres x 235 + 70 k (k = 0 to 7). Numbers "1 2 3 4 1 2 3 4" Outfit 600 48, ink, centred
  on the beats, baseline 366, in with the claps, in turn (531.35 to 532.11, 0.08 s apart). Claps: chrome beads r 14 at y 450 on
  k = 0, 2, 4, 6. The dashed row: 3 px dashed ink-2 rings r 14 at y 550 on k = 1, 3, 5, 7, and
  "?" Outfit 600 48, ink-2, x 784, baseline 567 (535.29).
- The words beside it (frame-fixed, x 840): kicker "NEXT TIME" at (120, 110); the tease line
  Outfit 600 44, ink, baselines 330 and 390 ("Same song, same speed.", "Only the claps move.");
  Lesson 8's hook serif italic 60, its figures Outfit 600 (LEAD-ANSWERS 172, item 7), its words landing at ink-2 and lit to ink as said, baselines 300, 380 and 460 ("Why does the same song",
  "feel different when you clap", "on 2 and 4 instead of 1 and 3?"; its ink to x 1521; the gap before "1" as wide as the line's other word gaps: LEAD-ANSWERS 174, item 2). The hook stands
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
| F-listen | 1.1 | -54 | -38.4 | world (540, 384) | 125.035 to 142.26 | the chart 10 % closer: the column x 342 to 584, the field to x 1772, y 94 to 674; the path (584, 505), (1138, 287), (1218, 287), (1772, 505); the three strokes 27 px across; "the ends" 53 px from x 123. The key and the workbench are frame-fixed: the path's lower edge is 32 px over the small panel's top at its right edge. The foot end's hatch is masked in Tavi's keep-out (a 36 x 8 px corner) |
| F-climb | 1.08 | -64 | -39.52 | world (800, 494) | 225.105 to 226.54 | the column x 390 to 692, y 209 to 779; the gauge's bar x 714 to 1470, y 90 to 116, its words' baseline 68, its print's 164; the trace's nearest dot (804, 589), its top (1470, 209); "the ends" 52 px from x 174. The pills and her tag are frame-fixed, 78 px or more right of the trace |
| F-turn | 1.2 | -240 | -81.6 | world (1200, 408) | 342.31 to 391.85, 406.225 to 451.36 | the guide x 840 to 1800, its 25 lines at y 638.4 - 21.6 j (y 638 up to y 120); the three hills as § The guide; world labels at 1.2 of their sizes ("Merc: lower" 58 px, baseline 542; the "ng" tag 58 px at (953, 176)) |
| F-sing | 1.5 | -750 | -156 | world (1500, 312) | 393.05 to 405.025 | the guide x 600 to 1800, y 96 to 744, 27 px a line; the viewer's hill (600, 528), (1160, 285), (1240, 285), (1800, 528), its pair 27 px across; "notice where it feels easiest" 54 px, centred x 1200, baseline 483; the "ng" tag 72 px at (741, 272), on its own line under "Your siren" (LEAD-ANSWERS 164). The care card, the two lines under it and "Your siren" are frame-fixed, left of x 570 |
| F-end | 1.03 | -28.8 | -16.2 | world (960, 540) | 549.435 | a slow zoom: the room and the grid 3 % closer |

## Camera moves

Each changes framing on one curve (`s`, `ox`, `oy` together); every move is a push or a pull, so
the layers part at the turn's rates. Outside these the camera is still. Object moves are in
STORYBOARD's camera plan, in brackets. Anchors are the cues and words a builder keys to. **No
label lands inside any of the moves of 1.2 to 1.4 s**, and none under a slow zoom
(`tools/board-sweep.py` fails on the first).

| Time | Move | From | To | Ease | Anchor | Returns |
| ---- | ---- | ---- | -- | ---- | ------ | ------- |
| 4.31-5.61 | push | F0 | F-col | power2.inOut | from `b1`'s first word, 1.3 s | 37.60 |
| 37.60-38.80 | pull | F-col | F0 | power2.inOut | from the slice's set-down (`b4`, "sits." + 0.40), 1.2 s | (its return) |
| 46.505 | cut | - | the title's own zoom | - | `title` | - |
| 50.105 | cut | - | F0 | - | `b5` | - |
| 80.445-86.445 | slow zoom | F0 | F-siren | `L.steady(6)` | `siren`, its whole length | 86.75 |
| 86.75-87.95 | pull | F-siren | F0 | power2.inOut | from `o4`'s first word, 1.2 s | (its return) |
| 119.035-125.035 | slow zoom | F0 | F-listen | `L.steady(6)` | `siren-trill`, its whole length | 142.26 |
| 142.26-143.46 | pull | F-listen | F0 | power2.inOut | from `o6`'s first word, 1.2 s | (its return) |
| 218.105-225.105 | slow zoom | F0 | F-climb | `L.steady(7)` | `climb`, its whole length | 226.54 |
| 226.54-227.74 | pull | F-climb | F0 | power2.inOut | from "near" in `b20`, 1.2 s | (its return) |
| 340.91-342.31 | push | F0 | F-turn | power2.inOut | from `b34`'s first word, 1.4 s | matched cut at 451.36 |
| 391.85-393.05 | push | F-turn | F-sing | power2.inOut | from `b38`'s first word + 0.60 (the merge done), 1.2 s | 405.025 |
| 405.025-406.225 | pull | F-sing | F-turn | power2.inOut | from `turn`'s end, 1.2 s | (its return) |
| 543.235-549.435 | slow zoom | F0 | F-end | sine.inOut | `end`, its whole length | the film ends |

A long move runs between the anchors of the stretch it carries (a siren, the climb); a short one
keeps its board length from its start. The three slow zooms each run over a sound of fixed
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
  (1800, 840), 300, Tavi turned left, to the column, and Merc turned right, to her (LEAD-ANSWERS 101). **Three things differ from that frame**, each on purpose:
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
  **What crosses the title's ink goes to 0 under it**, S4's way, from the kit (the kit pass,
  LEAD-ANSWERS 148, 157, 161, 173): `card.knock(box, k)` is what a thing with that box keeps, 0 where
  it crosses the numeral's or the title's ink box with a 6 px soft edge, measured in the card's
  current transform; `card.knockEl(el, k)` applies it to an element's alpha, `card.cutSide(el, x,
  top, k)` cuts a vertical side by a dash round the crossing. `k` is how much goes: S6 and S7 pass
  their hide until the card leaves, then 2.5 times the card's alpha. Lit px (luma over 40) inside
  the title's ink with the card hidden: S6 22 to 56, S7 2 to 31, from cut to arrival (were up to
  1,665 and 1,536).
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
  alpha; nothing else of S1 is on screen from 46.40 (the hosts are out by 45.905; the chip, the
  bracket and the column fade 45.50 to 45.90; the gold frame, the thread and six beads hold until
  the note has lifted out of them and fade 46.10 to 46.40 (LEAD-ANSWERS 150, item 4); the column's
  two words have been hidden since 37.90). **The note in flight** on one
  curve both scenes compute from film time (`L.TITLE.arrive`): from the tune's first bead at
  (345, 624), r 9, **chrome from the moment it lifts** at `hook`'s start + 0.395 (46.00), a cubic
  through (560, 430) and (900, 520) to the title bead's rest (1060, 640), sine.out, landing at
  46.90, growing from r 9 to the title bead's r 22 over its last 0.3 s. At the cut it is at
  (926, 566) by the board's curve (confirmed: rendered at (926.7, 568.1), r 8.9, well under the hook's ink and 8.8 px over the
  staff's top line as it fades in; `lab/s02-title/clip-still-0.00.png`, LEAD-ANSWERS 146). S2's staff fades in from the cut (0.3 s); no hosts.
- **S2 to S3 (50.105).** F0 on the S3 side. **The note in flight back** on one curve from film
  time (`L.TITLE.flight`, re-aimed): lifting off its rest (1060, 640) at `title` + 2.745 (49.25),
  a cubic through (900, 420) and (600, 480) to the column's centre on the line n 7, (480, 624),
  sine.out, landing at 50.25, shrinking from r 22 to r 12 over its last 0.3 s. At the cut it is
  at (490, 613) (confirmed: rendered at (489.1, 612.5), r 16.8; `lab/s03-promise/clip-still-0.00.png`,
  LEAD-ANSWERS 146). The column at C0, `plain`, at
  full since 49.71 (its lines at ink 40 %), with no words and no bracket. Both hosts landed (settled 50.05): Merc (110,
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
  shelf. Hosts at Corners. From the cut S6 dims the drawing and hides every label, linearly over
  0.1 s (to 105.965); card 02's alpha starts at 106.015, the cut + 0.15 (LEAD-ANSWERS 158).
- **S6 to S7 (167.195, `act3` - 0.15).** F0. The chart at P1, dim under the grown workbench,
  its three strokes at 0 (LEAD-ANSWERS 158, item 6); the key with "one line · three sounds"; the workbench panel
  grown (x 700 to 1700, y 220 to 700) with the open question (the "?" in its ring and two
  lines). Hosts at Small. S7 hides the grown panel whole under card 03 (its left edge would
  cross the title) and hides the key's labels from the cut, linearly over 0.1 s (to 167.295);
  the key dims from 167.345, as card 03's alpha starts (LEAD-ANSWERS 158); from 169.05 the panel, the
  key and its summary leave from hidden and the chart comes back up as its field closes.
- **S7 to S8 (192.025, `act4` - 0.15; group B to C), a plain cut.** F0 on both sides. The column
  at P3 on the same pixels (x 520 to 934, y 120 to 727) with its two words; the bracket at
  x 962 with both end beads home (y 120 and y 727) and its eight ghost ticks; the chip "range",
  the study's label, "varied by several semitones" and the chip "illustration". Hosts at Small.
  S8 hides its labels, the column's two words and what crosses the title's ink linearly over
  0.12 s from the cut (192.025 to 192.145), and dims the drawing from 192.175, when the card comes
  in (157, item 2); from 193.90 the column moves to P4.
- **S8 to S9 (258.27, `act5` - 0.15).** F0. The mix-up card, complete (§ Chapter 4). Hosts at
  Small. S9 hides the card's words, panel and tune label and what crosses the title's ink
  linearly over 0.12 s from the cut (258.27 to 258.39), and dims the figure from 258.42, when the
  card comes in; under the chapter card the dim trace, its axis and the slice fade (259.30 to
  259.60). The column does not move: its outline comes up at the card's place from 259.85.
- **S9 to S10 (308.03, `sing` - 0.15; group C to D).** F0. The six bands with their names, no
  overlap shading and no D4 line (gone by 307.45); the shelf's three texts on baseline 742. No singer's bar. Hosts at
  Small; S10 grows them to 300 at Corners from 308.20. S10 dims from the cut; what crosses the
  card's title ink (fills included), the names and the shelf go linearly 308.03 to 308.13, Tenor
  and Alto whole, strokes included (LEAD-ANSWERS 170); the card from 308.18. Its guide's lines draw under the card from 309.00, whole as it clears
  (309.78); the other four bands leave with it (309.40 to 309.78). S10 draws no overlap shading from its
  frame 0 (LEAD-ANSWERS 166).
- **S10 to S11 (340.89, `b34`).** F0 on both sides (the push starts at 340.91). The guide's 25
  lines; Merc's hill from j 2 as the amber pair, at rest; the "ng" tag at (994, 215); the care
  card with the comfort line and six filled rings; the listener's two lines under it; the
  kicker "NOTHING LISTENS". The title is gone (340.85). Hosts at Corners. Nothing changes at the cut but
  the scene.
- **S11 to S12 (451.36, `recap` - 0.15; group D to E), the matched cut.** S11 ends at F-turn; S12
  starts at F0. The guide's 25 lines on the same screen pixels: x 840 to 1800, **each on one whole
  pixel row**, the same on both sides (`L.RECAP.CUT_ROWS`, the foot first: y 638, 617, 595, 574,
  552, 530, 509, 487, 466, 444, 422, 401, 379, 358, 336, 314, 293, 271, 250, 228, 206, 185, 163,
  142, 120), **at ink 24 %** (2.0:1 on the ground), risen from 10 % as the hill fades (450.70 to
  451.20, linear; the kicker "NOTHING LISTENS" leaves with it, 450.90 to 451.20): S11 moves them there as they rise, S12 starts there and eases them onto its
  glide. **The noticing line and its answer are frame-fixed and stand on the same pixels on both
  sides** (x 180, baselines 380 and 450, at full alpha); S12 takes them out up fast 451.67 to
  451.97, before the gliding lines' left ends come within 12 px of them (x 762 at 452.01; x 778 at 451.97), and lands its kicker on "Quick" at 451.83 while they are still leaving, so something outside the hosts reads at luma 95 or more on every frame (LEAD-ANSWERS 174, item 4). Every other mark of the turn is gone by 451.20. Only the room changes, crossfading
  from F-turn's layers to rest over 0.3 s. From 451.50 the lines glide to the recap chart's
  field (1.2 s, power2.inOut): their ends from x 840 and 1800 to x 580 and 1660, their rows from
  the 25 above to `y = 668 - 22 n`, their alpha holding the cut's 24 % until the column forms (453.45 to 454.05), then the field's 12 %
  (LEAD-ANSWERS 172, item 3); they pass where
  the two lines of type stood once the type has gone. The column forms at x 360 to 580 after the type has gone
  (453.45 to 454.05). Hosts at Corners.
- **S12 to S13 (530.545, `next` - 0.15).** Four of the practise card's five glyph dots in flight
  on one curve both scenes compute from film time (`L.GRID.carry`, with 14 (1 - u) px added down in
  both): from (262 + 9 i, 380), i = 0 to 3, the glyph's own dots on the card standing still, at
  `card` + 1.305 (530.00), to the grid's claps at (235, 450),
  (375, 450), (515, 450) and (655, 450) at 531.35 (power2.inOut), each a cubic bowed 40 px down,
  growing from r 4 toward r 14 from 530.20, each never larger than half its gap to its neighbour
  less 2 px, so they never touch (r 14 once they are 32 px apart), and glowing (their halo full by
  530.40, gone over the 0.3 s before they land). The fifth dot fades with the card. The grid's
  outline and lines come in under them from 530.15 (0.12 s, power2.out) at 24 %, while the cards
  leave, the same film-time curve in both scenes (LEAD-ANSWERS 172, item 3); each card's panel fill goes first
  (gone at layer alpha 2/3: the practise card's by 530.15), and the practise card's type and glyph stand at
  20 % by 530.15 (its rules lower), so no line crosses its type above 20 % (LEAD-ANSWERS 174, item 3).
  The cards are gone by 530.35. Merc at (1290, 840) since 490.43, Tavi at
  (1800, 840): the dots start about 900 px left of Merc's keep-out and never come within 500 px of it.
- **S13 to S14 (543.235, `end`).** The grid in flight on its shrink (`end` - 0.31 to + 0.89,
  542.925 to 544.125, power2.inOut) from its place to the end card's box (`x' = 1380 + 0.45 x`,
  `y' = 15 + 0.45 y`), computed from film time on both sides, keeping its speed across the cut;
  its "?" fading (542.925 to 543.325) and its numbers with the shrink (542.925 to
  543.535, gone before it brings them within 12 px of its lines); the end card's lockup mid-wipe (542.935 to 543.435, top left, from film time on both sides, so
  the frame never empties: LEAD-ANSWERS 157, item 1); Lesson 8's hook leaving up fast (542.935
  to 543.235), gone at the cut. Merc (1290, 840) and Tavi (1800, 840) at 300, both beginning their
  moves at 543.285.

## Provisional values (each confirmed in a lab still, then unmarked)

- The measured type (this file's header): the kit's `WIDTHS.md` renders every string the board
  measures and confirms its width and ink in pixels. The first to check are the tightest
  (`board-geom.py --tight`): "middle" beside the gold frame, at P4 and again at PR (12.5 px; the
  recap's "9 of 24" label is 36 px clear of it); type inside its own pill (12.6 to 13.0 px); "push" over the
  gauge's bar (12.7 px); the chips "range" and "illustration" (12.9 px); "Mezzo-soprano" over
  its band (14.3 px). The margins: "the ends" starts at x 123 at F-listen, x 125 at F-siren and
  x 126 at F-col, each inside x 120 by measure; a push that grows (below) is checked again.
- The two flights of the note (S1 to S2, S2 to S3) and where each stands at its cut: confirmed
  within 2.2 px (group A's labs; LEAD-ANSWERS 146).
- The slice's lift (6 px up, 15 % brighter, the column's lines at 40 %): the lab shows it reading
  as off the column at F-col, and at rest in the hatch for its 0.4 s.
- The gold frame against the amber beads inside it and the chrome round it; amber against the lit
  band's fill: told apart by a viewer with each colour-vision deficiency (the colour gate).
- The three strokes at P1 and at F-listen (the dashes 8.2 and 9 px a period, the pair 11 px off
  the path), and the pair on the guide (two 2 px lines 8 px off the path; 2.4 and 9.6 px at
  F-turn): the component round's stills at a phone's width say whether they read. If the chart's
  do not, the push at `siren-trill` goes from 10 % to 12 % only if `board-geom.py` passes with
  F-listen at 1.12 about a point that keeps "the ends" inside x 120; if the guide's do not, the
  pair's lines go to 3 px, 9 px off the path, the head staying r 5.
- The plate under "never the whole range": ground at 80 % with its edge feathered over 12 px past
  its pad, so the hatch reads as passing behind, not as cut, also while the ends light
  (LEAD-ANSWERS 151, item 5).
- The drift's order and its ghost ticks (S7): the lab shows it reading as a range that moves, not
  as a wobble or a breathing, with 0.25 s rests (LEAD-ANSWERS 151, item 1: the new schedule).
- The trace at F-climb: whether the hairline from the newest dot to the field's top line reads at
  1 px, with the 6 px tick under the bar.
- The bands' soft ends (12 px) and their fill at ink 8 % (lit 20 %): confirmed (LEAD-ANSWERS
  166). The overlaps' shading was rejected; the D4 line across the six replaces it (166, item 2).
- The care card's rings: an outline drawing round over 1.2 to 4.2 s reads as "this one is being
  read", and the fill with its echo ring (to r 28) as "done"; none reads as a tick.
- The reading line under the doctor lines: running linear in time, it reads as a place-keeper
  and leaves the two underlined phrases marked behind it.
- The one 520 px bar of 9e and 12e: it reads as one range that two singers share, and its
  parting down the middle as "two singers", before any label says so.
- The feel block 100 px lower, and 6k's "?" at r 90: the component round's stills say whether
  either frame still reads as empty (STORYBOARD § Open for the director, 1).
- The passing lights in `feel` and `notice`, and the head's slow fade in the window's last 2.0 s:
  each must register on `measure.py` (STORYBOARD § Build checks).
- The four dots' flight S12 to S13.
