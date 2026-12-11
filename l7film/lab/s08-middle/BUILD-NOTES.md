# s08-middle: build notes

`compositions/s08-middle.html`, 66.245 s (192.025 to 258.27), F0 throughout but for signature 3. Kit:
L.room, L.frameRig, L.typeLayer (two: 1 and 1.08), L.rangeChart, L.rangeBracket, L.slice, L.pushGauge, L.noteBead,
L.mixupCard, L.nineOf24, L.chapterCard, L.chip, L.label, L.beliefRow, L.floatStage, L.pill, L.ringTimer,
L.termChip, L.mercGate. Hosts at Small, 240 (PASSES s08), static tags written by `merc-tags.py s08-middle`.

## The gauge fix (LEAD-ANSWERS 178), 11 December

The scene did not change; the kit did. `assets/lib/gauge.js`'s `L.GAUGE.climb` held n 8 for 1.0 s, so from n 9 on
every move came 0.25 s late (n 9 at 3.00 s, A4 at 6.75 s). It now follows FACTS 102: n 8 held to 2.75 s, n 9 leaves at
2.75 s, n 24 at 6.5 s. In S8 the newest dot, the climbing note and the gauge's fill move from 2.75 s into the climb
(220.855) on; nothing before it, and nothing at its end (225.105), changed. Work and crops: `$S/l7-fix-gauge/`.
Every render and clip in this folder older than this entry (`draft-30fps*.mp4`, `climb-60fps.mp4`, the stills)
shows the climb late from 220.855 on, and so do the measures in § Proofs taken from them (the climb's single-frame
events, 27.37 to 32.87).

The probe (`checks.js`), at 0.0, 4.133, 12.417, 20.7, 26.08, 28.983, 33.5, 37.267, 45.55, 53.817, 62.1, 66.233:

- 28.983 (2.903 s into the climb) now reads n 9: the fill's end, the tick, the top dot (9) and the hair at 806.41
  (n 8's 804.00 before). Every other row reads as before the fix, line for line.
- **The five "top dot (24) cx" rows** (call 177) failed alike before and after the fix: the probe was wrong, not the
  picture. It asked for the newest dot on the fill's end at any time the fill was shown. At 20.7 the trace is not in
  yet (its group hidden, its dots never placed: NaN); at 45.55 the fill is back at its least on "least" (8h, 236.59)
  while the trace stays whole; at 53.817, 62.1 and 66.233 the gauge has left (8j, 244.80) and the trace is shrinking
  into the card (1405.54, then 1380). The row is now asked only while the fill follows the climb, from the trace's
  fade-in to "least" in b21. Rows now: 29 ok, 1 FAIL.
- **The one FAIL left**, "frames 220.105-220.855 not least" (one frame, 220.1217 at 806.41), is § Could not be built
  as written, 2: unchanged by the fix. The fill follows the line the note has reached, and the note slides onto n 8
  from 220.105 to 220.125 (FACTS 102's 0.02 s slide; the sound reaches F3 at 220.125 too). The row keeps the board's
  220.105 (STORYBOARD § Build checks, the climb); left for the director.

## Fix pass 02, the last (LEAD-ANSWERS 166), 4 December

Nothing in S8 changed. Its draft is rendered again after its last edit (05:30): `draft-30fps.mp4` (06:14), its parts
and stills (`clip-still-0.00` to `-0.30`, `-66.23`). The critic's masked holds: 6.7 s of short samples in 66.2 s, no run
of 0.4 s or more, the longest 0.3 s; measure.py (`measure-draft/`) 0.7 s (0.3 s per 30 s), longest 0.2 s. Clearance
(05:36, after the last edit): 0 failures. The first fix pass's cut frames in `lab/s09-types/fix01/cut/` are deleted;
the cuts on current frames are in S9's notes.

## Fix pass 01 (critic C-01; LEAD-ANSWERS 157), 4 December

The scene as it stood: `lab/s09-types/fix01/s08-middle.html.orig`. What changed, by item:

- **2, the card.** From the cut S7's labels, the column's two words and every mark crossing the title's ink hide
  linearly over 0.12 s (192.025 to 192.145): the column's lines and sides by S4's knockout at `P(t, 0, 0.12)` until the
  card leaves, then at 2.5 times the card's alpha; the band's fill, the rows' fills and the band's edges are in the
  knockout too. Card 04's alpha starts at 192.175 (the cut + 0.15). Stills: `clip-still-0.00.png`, `-0.05`, `-0.15`,
  `-0.30` (the draft's frames): at + 0.05 the labels are half gone, at + 0.15 they are gone and the title is starting,
  nothing crosses its ink.
- **4, holds.** The study's label is 48 px inside the field (x 740 to 1403, baseline 534), word by word; a light runs
  along the field's 25 lines (a gradient over 25 rects, `runLines`, 0.8 s) on "untrained" (201.88), "voices" (202.70),
  "sang" (203.43), "push" (209.88) and "need" (236.17). Every light is linear (`L.light`, 0.2 s up), each tied to a
  word (the board's 8b to 8j rows name them): the column's middle band, its upper end, its top and foot lines, a
  spread from the middle to both ends, the word pulses on "middle" and "the ends", and in the card each part of the
  second row with the small column. Her belief, the study, the kind line and both card rows come word by word.
- **7, zoom type.** S6's type-layer code on both layers: drawn twice at `extra` 1.0002 while the camera moves,
  whole pixels at rest (`cam.matrix` at t against t - 0.05). The kit's `will-change` is back (no `auto`).
- **8.** Her belief (x 760, baseline 531, to x 1340), the study's label and the kind line (two lines at x 940, 22 px
  over and under the first pill's baseline) each stand on `L.plate` (the ground at 80 %, feathered 12 px: group B's
  158.4). The belief's own row draws the words; its plate is an `L.plate` with its text hidden. Its underline is at
  y 545 (rows 543 to 546), the line n 9 at row 559: 12 px clear edge to edge, 15 px centre to centre (`fix01/t6.90.png`
  x 1390). No phrase past x 1420 (the study ends 1403, the kind line 1397, the belief 1340). The mix-up card's
  panel is x 290 to 1420 (40 px past the axis's end); the trace keeps a 2 px chrome push axis (x 946 to 1380, y 628,
  an arrowhead) and "push" (Outfit 30, ink-2, right-aligned at 1380, baseline 670), up from 246.28. The wink is not
  touched.

Proofs (the scene as it stands, unless named):

- **Holds, the critic's method** (`review/critic-scenes-B-02/work/holds.py`, the hosts' corners masked, on the fresh
  draft `draft-30fps.mp4`): 6.7 s of short samples in 66.2 s, **no run of 0.4 s or more** (inside speech or out); the
  longest 0.3 s (237.22, 238.42, 246.72). Before this pass: 32.7 s.
- **measure.py** on the draft (`measure-draft/`): holds 0.7 s (0.3 s per 30 s; the critic read 5.6 s, 2.5 s per 30 s), longest 0.2 s, no final hold;
  the 0.4 s at 203.53 inside "sang their" is gone. On the
  60 fps climb (`climb-60fps.mp4`, 216.525 to 228.025; `measure-climb60/`): 0.1 s. The draft and its parts
  (`draft-30fps-part1.mp4` 0 to 33.2, `-part2.mp4`) were rendered before the belief moved up 2 px (533 to 531).
- **Zoom type** ("the ends" tracked on every frame of `climb-60fps.mp4`, `fix01-the-ends-track.csv`): over the zoom
  (218.105 to 225.105, 417 frames) its centroid goes 29.0 px left and 15.9 px up in steps of at most 0.45 px a frame,
  never a whole-pixel step, 2 frames without movement (the ease's ends). On 40 lossless probe frames (27.975 to 28.625)
  x moves -0.04 px a frame with a 0.08 px wobble (Chromium's glyph positioning), y smooth. At rest the type is on
  whole pixels: one 0.56 px settle at 225.14 (0.04 s after the landing) and a 0.46 px release at 226.54 as the pull
  starts, as S6's code does.
- **Plates' contrast** (`L.PLATE` at 80 %, feathered 12 px, group B's 158.4; the probe's PNGs, glyph cores against
  the ground under them): the belief (ink-2, 36 px) 8.9:1 (`fix01/t6.90.png`), the study's label (ink, 48 px) 16.0:1
  (`t13.20.png`), the kind line 16.1:1 both lines (`t37.60.png`); the study while the field's runs pass behind it
  (202.2 to 202.6 and 210.1 to 210.5) at least 10.8:1 against the ground's 98th percentile.
- **Contrast** (`hyperframes check`): 44/44 at 6.9, 13.2, 23.0, 25.0, 37.6; 63/63 at 43.5, 47.975, 54.5, 60.0, 66.23.
- **Clearance**: 3989 frames, 0 failures, 0 still pairs under 12 px; 12 to 13 px: "push" against the gauge's path
  12.7 px (26.147), "middle" against the slice's rect 12.9 px (52.129).
- **Seek order**: 0 px at 0.2 (after 0.1, 0.15), 6.9, 33.0, 35.0 (the pull, after 33.5 and 34.0, with the kit's
  `will-change` back), 37.6, 53.5, 60, 66.23; at 13.2 (after 8, 12) 5611 px by at most 1 level (the study's
  plate), 0 by 16.
- **The cuts**: group B's S7 last frame (`lab/s07-range/still-24.82.png`, 04:52) against `still-0.00.png` (made
  now): largest 19 levels, 0 px over 24 outside the hosts. S8's last frame against S9's frame 0 (the probe, PNG):
  largest 11, 0 over 24; as snapshots (`still-66.23.png`, S9's `still-0.00.png`): 1 px over 24 (a dust mote).
- `clock-lint.py`: silent. `merc-tags.py s08-middle --check`: 4 tags, 0 stale, 0 problems. The board tools: 0
  failures each. **Root check**: no error in S8 or S9 (their warnings: the host pair's duplicate media, as every
  scene's, and the file's length, 444 lines); 55/55 text checks; one layout error elsewhere, S12's "Practise it."
  at 506.32 to 507.24.
- The first build's stills and clips that this pass superseded are deleted; the proofs above this section describe
  the first build.

## Rows and their anchors

| Row | What | Anchor (film time) |
| --- | --- | --- |
| 8a | card 04; the drawing dims and S7's labels hide (0.2 s) | `at('act4', -0.1)` 192.075; out `at('o10', -0.48)` 193.395; the drawing up `at('o10', -0.09)` 193.785 |
| 8b | the column to P4 (1.2 s, power2.inOut); its lines run out to x 1420 (1.2 s) | "Why" 193.90; +1.0 194.90 |
| 8b | her belief, dashed | "good" 196.58 |
| 8b | top and foot lines light once | "widest" 197.80 (and 241.38, o11's "widest") |
| 8c | her belief leaves up fast | `at('b19')` 199.21 |
| 8c | the study's label | "small" 199.68; "quietest notes" lights on "quietest" 204.03 |
| 8c | the empty bar draws (0.8 s); its print at its end | "adults" - 0.3 = 200.60; 201.40 |
| 8c | the gauge's three words | "quietest" 204.03 ("push" at ink-2 until "push") |
| 8c | a light runs up the column's lines | "pitches" 205.38 (`L.COLUMN.runLit`, 0.05 s a line) |
| 8c | the fill grows in (0.3 s), runs its length and back (0.8 s) | "Where" - 0.73 = 207.10 |
| 8c | the bar's left end lights once; "push" lights | "least" 209.47; "push" 209.88 |
| 8c | the study's label leaves up fast | "breath" end + 0.03 = 210.90 |
| 8c | the pills, each 1.08 once | "very" 211.68; "higher" 213.35 |
| 8d | ring timer | `predict2` 214.485, its length |
| 8e | her tag "at the bottom?" | o10a "At" 216.71 |
| 8f | the note lands on n 0; the climb (`L.GAUGE.climb`), the zoom F0 to F-climb, `L.steady(7)` | `at('climb', -0.105)` 218.00; `climb` 218.105 to 225.105 |
| 8g | the second pill's check, the first dims | "Higher" 225.43 |
| 8g | a light runs up the trace (0.7 s); the note leaves | "up" 225.88 |
| 8g | the pull to F0 (1.2 s, power2.inOut) | "near" 226.54 |
| 8g | the pills, the ring and her tag leave up fast, in turn 0.075 s apart | "pitch" end 227.95 |
| 8g | the kind line | "push" 228.66; leaves up fast on b21's first word 232.20 |
| 8g | the nearest dot 1.2 once | "least" 229.36 |
| 8g | the top dot and the full bar light once | "top" 231.41 |
| 8h | the term's chip; its tie (0.5 s); "= tessitura" lights | "comfortable" 233.06; "a" - 0.44 = 234.80; "tessitoora" 239.42 |
| 8h | "least"; the fill back to its least (0.6 s) | "least" 236.59 |
| 8h | the gold frame draws (0.6 s), then the beads; the count | "Singers" - 0.54 = 237.50; "call" 238.69 |
| 8h | the gold frame lights once | `at('b21', 'end', -0.03)` 240.28 |
| 8i | the top and foot lines light once; the gold frame once | o11 "widest" 241.38; "best" 243.43 |
| 8j | the gauge, its print, the chip and its tie leave (0.3 s); the faint lines 0.3 s later | "Right" end 244.80; 245.10 |
| 8j | the panel up (0.3 s), then the shrink into the card (0.8 s, power2.inOut) | "good" 245.48 |
| 8j | the first row; its dashes (0.7 s); the eyebrow lights | "widest" 246.51; "mix-up" end 248.90; "common" 247.92 |
| 8j | the second row at ink-2, lit part by part | "better" 249.76; "slice" 253.82, "sung" 255.38, "in" 256.66 |
| 8j | the small slice's count; the tune's label; the small gold frame lights | "idea" end 250.85; "Twinkle" 252.34; "voice" end 254.95 |

## Built here (the kit might offer it)

- **The card's ink knockout** (LEAD-ANSWERS 148, S4's way, S4's code copied): the card's two ink boxes measured once
  (`L.measure`), moved each frame by the card layer's own `translate(0, dy) scale(s)` about (960, 420); each column
  line's alpha `1 - cA (1 - d / 6)` by its distance d to the boxes; the two sides cut by a dash gap; the band's edges
  and the hatch by their own extents (S4's column had neither). The bracket's line is drawn from its foot up, so its
  gap is measured from the foot. **Type under the card** (the column's two words, S7's chips and labels as they
  leave): S4's formula on each text's own box, so a crossing text goes as one piece, never only its crossing part. A
  mask would hide only the crossing part, but it fails seek order (the tool's own note: a mask keeps the raster of
  the frames before it); I built one and took it out. All of that type is leaving over the same 0.2 s
  (192.075 to 192.275), so the difference lasts 0.2 s.
- **Two type layers** (max 1, then 1.08): S7 rasters its world type at 1 and the climb's zoom needs 1.08. The
  column's type group moves to the 1.08 layer at 192.735, midway through the card, while the dim hides the words.
  Both layers have `will-change: auto` (set on the kit's `typeLayer.div` from the scene): with the kit's
  `will-change: transform`, a frame of the pull rendered after the F-climb frames kept the larger raster
  (seek order 35.0 after 33.5, 34.0: 9180 px, largest 110); without it, 0 px.
- The bar's left end lit (a path over the kit's outline), the full bar's light on "top." (its strokes to ink, its
  fill up by half), the trace's light running up it, the nearest dot's 1.2 pulse, the fill's 0.3 s grow-in before
  its demo, and "push" at ink-2 until it is said: all local, on the gauge's elements (`pg.el`).
- The term chip's tie: a local 2 px chrome line (690 to 720, y 132), drawn on in 0.5 s.

## Added motions tied to words (holds inside speech; not on the board, S5's way)

- On "sang" (`word('b19', 'sang')`, 203.425) the gauge's empty bar lights once (`L.lit`, the board's "lights once":
  its stroke to ink). Still: `clip-still-11.60.png`. **It does not clear the measured hold**: measure.py still reads
  0.4 s at 203.53 to 203.93 inside "sang their". measure.py judges holds at 320 px wide, where the bar's 2 px stroke
  going from chrome to ink (35 levels) changes by at most 12 to 13 levels a sample (`motion.csv` 11.6 to 11.9: 12, 13,
  9, 9), under its 16-level floor. Nothing on screen then is thick enough for a light to register (see the open
  questions).
- On "towards" (`word('b20', 'towards')`, 230.835) a light runs up the trace from the nearest dot to the top dot
  (0.5 s, `L.lit` on each dot and segment), into the top's own light on "top." (231.41): it breaks a 0.3 s hold
  inside "towards" (230.82 to 231.12). Still: `clip-still-39.10.png`.

The other holds of 0.3 s or more stand in pauses: 195.93 to 196.23 (o10, between "more?" and "Doesn't") and
240.43 to 240.73 (between b21's "tessitoora." and o11's "Then").

## Proofs

- **Handoff S7 to S8** (S7's `lab/s07-range/still-24.81.png` against `still-0.00.png`): the drawing differs by at
  most 19 levels, by region: the column's words 9 px over 8 levels, the column 24 px, the labels 7 px, the bracket
  0; no shift (dust and antialiasing). Plain cut, F0 both sides.
- **Raster change** (the column's type to the 1.08 layer at 192.735, under the card and the dim): `still-0.70.png`
  against `still-0.73.png` over the drawing: 0 px differ.
- **F-climb landed** (`probe.mjs` at 33.5 with `checks.js`; HANDOFFS § F-climb): column x 389.6 to 692.0 (390,
  692), top 208.88 (209), foot 779.12 (779); bar x 713.6 to 1469.6 (714, 1470), y 90.08 to 116.0 (90, 116);
  nearest dot (804.32, 589.04) ((804, 589)); top dot (1469.6, 208.88) ((1470, 209)); "the ends" left 174.23, 17.28
  px clear of the column. All within 0.5 px.
- **The climb** (every 60 fps frame of 218.105 to 225.105): 420 frames, 25 notes seen; the fill's end, its tick,
  the top dot and the hair 0.00 px apart on every frame; the hair's top 0.00 px off the top line. The zoom's
  slowest frame corner, past `L.steady`'s 0.3 s ramps: 10.41 px/s (fastest 15.07); under 8 px/s for 0.42 s in all,
  all of it inside the two ramps; 0 on its last frame (33.08), where it lands.
- **Clip for the director** (8e to 8g, the pull included): `climb-60fps.mp4`, scene 24.5 to 36.0 (film 216.525 to
  228.025); stills `clip-still-26.00.png` (the climb starting), `clip-still-33.08.png` (F-climb),
  `clip-still-35.75.png` (F0 again).
- **Contrast** (`hyperframes check`): 35/35 at 6.0, 12.5, 23.0, 25.0, 37.0; 45/45 at 43.5, 47.975, 50.0, 60.0,
  66.23 (WCAG AA).
- **Clearance**: 3989 frames, 0 failures, 0 still pairs under 12 px; listed 12 to 13 px: "push" against the
  gauge's path 12.7 px (26.147), "middle" against the gold frame 13.0 px (45.483); type inside its own pill, least
  12.4 px.
- **Seek order**: 0 px at 1.9, 33.0, 35.0 (the pull, after 33.5 and 34.0), 53.5, 60, 66.23, 11.6 and 39.1 (the
  two lights); 25 px at 36.0, largest 1 level (the pills' float layer as it leaves). Mid-card: 0.2 (after 0.1, 0.15)
  25975 px, largest 43; 0.75 (after 0.5, 0.7) 27931 px, largest 89: the kit's chapter-card layer (below).
- `merc-tags.py s08-middle --check`: 4 tags, 0 stale, 0 problems. `clock-lint.py`: silent.
- **measure.py, draft** (`draft-30fps.mp4`, 66.27 s, 30 fps, aac 48 kHz, voice only; parts `draft-30fps-part1.mp4`
  0 to 33.2 and `-part2.mp4` 33.2 to the end): holds 5.6 s (2.5 s per 30 s), longest 0.4 s, final hold none. The
  holds of 0.3 s or more: 195.93 (0.3, a pause), 203.53 (0.4, inside "sang their", above), 240.43 (0.3, a pause);
  the 0.3 s inside "towards" is gone. 20 single-frame events, all inside the climb (27.37 to 32.87): the note's steps,
  a line every 0.25 s. Loudness -21.1 LUFS integrated (voice only).
- **measure.py, the 60 fps clip** (`climb-60fps.mp4`, 11.5 s): holds 0.2 s (0.5 s per 30 s), longest 0.1 s; jumps
  every 0.25 s from 1.85 (the note's steps) and pops at 4.600 and 7.083 (the note lit while it sounds). The climb clip
  is from before the two added lights, which fall outside it (203.43 and 230.84).
- **Root check** (`hyperframes check`, the whole project): 0 errors, 0 warnings, 14/14 text checks pass.

## Could not be built as written (with numbers)

1. **The zoom's slowest corner** is under 8 px/s for 0.42 s, all of it inside the 0.3 s ramps of `L.steady(7)`,
   which the board names. Past the ramps it never goes under 10.41 px/s.
2. **One frame of the climb off its least note**: at 220.1217 the fill ends at 806.41 against the least's 804
   (2.4 px, one 60 fps frame). This is the kit's 0.02 s slide between notes (`G.SLIDE`).
3. **Type under card 04 goes as whole pieces**, not only its crossing part: a mask would hide only the crossing part,
   but it fails seek order. It affects 0.2 s (192.075 to 192.275), while that type is leaving anyway.
4. **The hold inside "sang their"** (0.4 s, measured): above.
5. **Seek order mid-card** (0.2: 25975 px, largest 43; 0.75: 27931 px, largest 89): the kit's chapter-card layer.
   S4's card shows the same (0.35 after 0.2 and 0.3: 27316 px, largest 113). Every frame after the card reads 0 px.

## Open questions

- **The card's seek order (the kit).** I recommend that the kit's `chapterCard` layer drop its `will-change`, as this
  scene's two type layers did (9180 px went to 0). Until then it is harmless in a sequential render.
- **The hold inside "sang their"** (203.53 to 203.93). I recommend accepting the bar's light: a viewer sees it, and
  it is under measure.py's floor only because the stroke is 2 px. If the director wants a measured motion there, the
  only things on screen thick enough to register are type, so "quietest notes" would have to start lighting on
  "sang" (0.6 s before the board's "quietest").
- **The added "towards" light** (not on the board). I recommend keeping it: it is the board's own trace light, run
  from the least to the top as the line says "towards the top".
- **Type inside its own pill**: least 12.4 px, against HANDOFFS' provisional 12.6 to 13.0. It is the kit's pill, and
  above 12. I recommend confirming 12.4 as the measured value.

## HANDOFFS provisional values confirmed here

- "push" over the gauge's bar: **12.7 px** (clearance, 26.147; `clip-still-26.00.png`).
- "middle" beside the gold frame at P4: **13.0 px** (clearance, 45.483), against 12.5 on the board.
- The trace at F-climb: the hairline from the newest dot to the field's top line reads at 1 px, with the 6 px tick
  under the bar (`clip-still-26.00.png`, `climb-60fps.mp4`; the hair's top 0.00 px off the line on every frame).

## Disk

`lab/s08-middle/` is 37 MB after the last fix pass (the draft and its parts, the climb clip, the stills, the
measures, `fix01/`). The group in all is 65 MB (S9's folder 28 MB).
