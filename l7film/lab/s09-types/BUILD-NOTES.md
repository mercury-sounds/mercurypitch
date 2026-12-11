# s09-types: build notes

`compositions/s09-types.html`, 49.76 s (258.27 to 308.03), F0 throughout (no camera move). Kit: L.room,
L.typeLayer (1.08, S8's last raster), L.mixupCard, L.rangeChart, L.slice, L.pushGauge, L.nineOf24 (S8's last
frame), L.chapterCard, L.bands (the step out, the bands, names, beads, rings, stretch and overlaps), L.singers,
L.beliefRow, L.label, L.floatStage, L.pill, L.ringTimer, L.mercGate. Hosts at Small, 240 (PASSES s09); static
tags added and written by `merc-tags.py s09-types`.

The six outlines are the kit's `L.bands` with `L.BANDS.stepOut` (the director's correction to LEAD-ANSWERS 148:
S3's hard-edged boxes are not copied): each leaves the column's box as a closed 2 px outline (`out` 0) and opens to
its soft ends as it lands (`open` by `out`), never a closed box once it stands.

## Fix pass 02, the last (critic C-02; LEAD-ANSWERS 166), 4 December

The scene before it: `fix01/s09-types.html.fix01`; the board files before it: `fix01/*.fix01`. No kit change.

- **1, the blink as card 05 clears.** The bare column is drawn here at the bands' own resting look: a 2 px chrome
  outline (`B.SIDE`, `C.chrome`) over the 8 % fill (`B.FILL`) on the column's box, up with the bare look (259.85 to
  260.03, linear) and out of the title's ink while the card is over 40 % (`1 - cA`); the chart column's dim outline
  (ink 24 %, 1 px: luma 65 to 70, the critic's 2:1) goes as it comes up. It stands until Tenor's outline, the last,
  comes in on it (261.10 to 261.22). Side luma 204 (the critic's resting chrome, about 200): 11.3:1 against the
  ground, 9.6:1 against its own fill (probe at 1.80). The step-out still starts at 260.20 (see the proofs).
- **2, "overlap".** The shading is gone (`overlaps: () => 0`). On "overlap." (303.92) one 2 px chrome line draws at
  D4 (`B.foot(0) - 12 (62 - B.LO[0])` = y 394) from x 222 to 1698, linear over 0.586 s, 0.1 s a band; band i's
  fill lights as it reaches its left side (303.92 + 0.1 i, `L.light` 0.2 up, 0.8 down); it leaves linearly on
  "yours." (307.05 to 307.45). FACTS 41: the six share midi 60 to 64 (C4 to E4); D4 is 62, y 394, inside Bass
  (top 370, E4) and Soprano (foot 418, C4) and every band between. 10.8:1 over the ground, 8.3:1 over a lit fill.
- **3, the step-out.** Its order is the scene's own (`RANK` = 1, 3, 5, 4, 2, 0: Soprano, Bass, Mezzo-soprano,
  Baritone, Alto, Tenor), the kit's timing (0.4 s, 0.18 s apart, power2.inOut). On the geometry at 60 fps from
  260.20 to 261.80: low to high had 44 frames with a moving side inside a landed band (260.97 to 261.43, the
  critic's); farthest first has 0, and no moving side comes nearer a landed band's side than the 36 px gap.

Proofs (all rendered after the last edit to the scene, 06:04):

- **The 60 fps clip** `step-60fps.mp4` (scene 1.5 to 4.0, film 259.77 to 262.27; `measure-step60/`: no hold, no
  single-frame event). Stills `fix02/step-260.03.png` (the bare column up as the card clears), `-260.50`, `-261.00`,
  `-261.30`.
- **Lit pixels** (gray over 32, the chart box x 200 to 1720, y 40 to 700) on all 36 frames from 259.80 to 260.40:
  34.7k under the leaving card, the least 33.0k at 259.97 (95 % of the card's level), then 64.3k to 65.7k from 260.02
  (the bare column with its fill) and up to 123k as the outlines spread. No dip, so the step-out keeps 260.20
  (166, item 1's second step was not needed). The critic read 5.7k for 12 frames.
- **Crossings** (the clip, every frame 260.90 to 261.50, 36 frames, 133 landed-band checks: a column of pixels
  over 110 on a quarter of a landed band's inner rows): 0. The same test finds a band's own side (1.0).
- **The D4 line** (`clip-still-45.63.png` 303.9, before it; `-46.03` 304.3, drawn to x 1180, Bass to Tenor lit;
  `-46.53` 304.8, whole, Soprano lit; `-49.33` 307.6, gone; `clip-still-last.png`, 308.003, the last frame: no line,
  no shading). Its pixel rows are 393 and 394 at x 456, 960 and 1464 (y 394, 2 px). The bands as drawn at 304.8
  (the probe, `checks-fix02.js`), top and foot against FACTS 41 by `y(m) = 658 - 12 (m - 40)`: Bass 370 to 658
  (E4, E2), Baritone 334 to 622 (G4, G2), Tenor 274 to 562 (C5, C3), Alto 214 to 502 (F5, F3), Mezzo-soprano 166
  to 454 (A5, A3), Soprano 130 to 418 (C6, C4): all six as FACTS 41, and y 394 (D4) inside each.
- **The C-to-D cut** (the probe, PNG, both after the last edits: S9 at 06:04, S10 at 06:00; `fix02/cut-s09/t49.75.png`
  against `fix02/cut-s10/t0.00.png`, S10 rendered here, not edited): outside the hosts largest 9 levels, 3 px over 8,
  0 over 24; the bands and names largest 9, 1 px over 8; the D4 row largest 6. S10 no longer draws the overlaps
  (its `bd.draw` passes none).
- **Drafts** `draft-30fps.mp4` (06:10) and parts. The critic's masked holds: 4.4 s of short samples in 49.7 s, no run
  of 0.4 s or more, the longest 0.2 s. measure.py (`measure-draft/`): 1.0 s (0.6 s per 30 s), longest 0.1 s. The card
  stills (`clip-still-0.00` to `-0.30`, `-43.23`) are taken again from this draft.
- **Checks**: clearance 2995 frames, 0 failures, 0 pairs under 13 px. Contrast 35/35 at 1.80, 2.90, 46.03, 46.53,
  49.33; the bare outline's side (luma 204) 11.3:1 against the ground, the D4 line 10.8:1 (8.3:1 over a lit fill).
  Seek order 0 px at 1.83 (260.10, after 0.5, 1.5, 1.8), 2.83 (261.10), 46.03 (304.30), 49.33 (307.60). clock-lint
  silent; `merc-tags.py s09-types --check` 0 problems; board-sweep and board-geom 0 failures; root check passed,
  0 errors (S9's warnings: the host pair's duplicate media, the file's length, 433 lines).
- The first fix pass's cut frames (`fix01/cut/`, `fix01/cut-s10/`) and its overlaps still are superseded and deleted.

## Fix pass 01 (critic C-01; LEAD-ANSWERS 157), 4 December

The scene as it stood: `lab/s09-types/fix01/s09-types.html.orig`; `bands.js` as it stood: `fix01/bands.js.orig`,
the diff `fix01/bands.diff` (KIT-NOTES, CHANGES). What changed, by item:

- **1, the empty dips.** The bare column comes up from 259.85 (to 260.03) under the leaving card (out 259.64 to
  260.02). The bands leave 274.35 to 274.85 (linear), their names, beads and the chip first (to 274.65, so no name
  meets the bar), as the bar draws up from 274.45 (to 275.05). In 9j the tags, the two labels and the summary leave
  first (299.73 to 300.03); then the two bars with their brackets cross-fade out in place as the six bands
  cross-fade in, 300.00 to 300.60, linear, no transform; the names come back on "type" (300.85).
- **2, the card.** From the cut the card's words, panel and the tune's label hide linearly over 0.12 s (258.27 to
  258.39); the trace's arc, its axis, the band's fill, the rows' fills and the column's lines crossing the title's
  ink go to 0 (S4's knockout from the cut, then at 2.5 times the card's alpha). Card 05 from 258.42.
- **3, the bands** (`bands.js`): fill 8 % (lit 20 %), the shared rows shaded inside each band's own column at 10 %,
  feathered 12 px, never across the gap; an outline opens its soft ends in the first tenth of its way out, so no
  closed box flies through a band that has landed; the stretch is 24 px (`24 * L.env(t, STRETCH + 0.1 i, 0.25, 0.15,
  0.45)`), the names riding it; the overlaps pair by pair, 0.36 s apart (303.32 to 305.12).
- **4, holds.** Every light linear (`L.light`), each tied to a word (rows 9a to 9j name them): the six fills in turn
  on "Voice", together on "voice:", each band's fill with its name; the bar's rows scanned up from "Teachers" to
  "most"; the rows on "range.", "comfortable", "sounds.", "One", "labels"; the chip, "where it is most comfortable",
  "how it sounds", both "could be" labels and the shelf's three texts word by word.
- **5.** A chrome range bracket up the bar's left side (x 686, y 150 to 636, 3 px, 8 px ticks), drawn from "have" to
  "range." (275.25 to 275.93), and "same range" left of it (Outfit 40, ink-2, right-aligned at x 666, baseline 407)
  word by word, "same" (275.63) and "range" (275.93), when the bracket, the words, the bar's edges and rows light
  once. Both leave with the two labels (287.93 to 288.23).
- **6.** Singer B's bar lights to A's lit level (outline to ink, rows to 50 %; 291.55 to 292.85); the bands light
  their fill, not their sides; the losing pill's words go to ink-2 (`textA` 0.714) with its outline.
- **7.** S6's type-layer code (no camera moves here: whole pixels throughout).
- **8.** The mix-up card as S8 leaves it: panel to x 1420, the axis and "push".
- **The C-to-D cut** (LEAD-ANSWERS 163): S10 draws "a label, not a box" whole, and an italic split in parts renders a
  few glyph pixels differently (188 px over 24 levels, largest 64, in "label, not a box"). Once its last part is in
  (302.39) the parts give way to one whole run (`lastWhole`), during the word's own arrival.

Proofs (the scene as it stands, unless named):

- **Dips** (`draft-30fps.mp4`, every frame, the chart box x 200 to 1720, y 40 to 700; the ink above gray 28 in
  thousands, and the pixels over gray 30):
  - 259.80 to 260.40: the card's ink falls from 3932 to 108 by 260.04 as the bare column (108, its outline alone)
    has come up under it; it stands until the outlines step out (260.24 on: 204, 318, 604, 1032).
  - 274.30 to 275.00: 8139 (the bands, names, beads, chip) to 2465 at 274.80, the least, then 3139 at 275.00 (the
    bar and its tags): never under 79 % of the bar's own level. Pixels over 30: 388k to 182k (274.67) to 218k.
    Before: about 110 lit pixels for 5 frames.
  - 299.90 to 300.80: 12396 to 4464 at 300.57, the least, then 4703 settled: never under 95 % of the end's level;
    pixels over 30 never under 214k. Before: 7 empty frames.
- **Cards**: `clip-still-0.00.png`, `-0.05`, `-0.15`, `-0.30`: at + 0.15 the card's words are gone and the arc is
  cut where it crosses the title; at + 0.3 the title reads clean.
- **9j**: `clip-still-43.23.png` (301.5: the six bands back, "a label," arriving) and the last frame
  `fix01/cut/s09/t49.75.png` (after the whole-run swap; the draft's `clip-still-49.74.png` is from before it).
- **Holds, the critic's method** on the draft: 4.4 s of short samples in 49.7 s, **no run of 0.4 s or more**, the
  longest 0.2 s. **measure.py** (`measure-draft/`): 1.0 s (0.6 s per 30 s; the critic read 4.6 s, 2.8 s per 30 s),
  longest 0.1 s; the 0.4 s at 291.77 is gone. The draft is from before the whole-run swap, which changes only
  those glyph pixels.
- **The cuts on current frames** (`probe.mjs`, the scene alone, PNG; outside the hosts' corners): S8's last frame
  (66.24) against S9's frame 0: largest 11 levels, 3 px over 8, 0 over 24. S9's last frame (49.75) against S10's
  frame 0 (`fix01/cut-s10/t0.00.png`, rendered here, S10 not edited): largest 9 levels, 2 px over 8, 0 over 24; the
  bands and names alone: largest 8, 0 px over 8. No band parameter differs between S9's call and S10's.
- **Stills** (`fix01/stills/`, the probe): `t18.23.png` (the range bracket and "same range"), `t22.60.png` (the
  losing pill at ink-2), `t34.30.png` (Singer B lit to A's level), `t46.00.png` (the overlaps shading in turn).
- **Contrast** (`hyperframes check`): 36/36 at 4.03, 12.63, 18.23 ("same range"), 21.23, 29.23; 61/61 at 36.63,
  40.73, 43.23, 49.23, 49.74.
- **Clearance**: 2995 frames, 0 failures, 0 still pairs under 13 px.
- **Seek order**: 0 px at 1.9, 16.5, 18.23, 36.63, 42.3 (the cross-fade), 44.6 (stretch and overlaps), 49.74.
- `clock-lint.py`: silent. `merc-tags.py s09-types --check`: 4 tags, 0 stale, 0 problems. **Root check**: no error
  in S9 (warnings: the host pair's duplicate media, the file's length, 412 lines).
- `still-0.00.png` and `still-49.74.png` are made again on the final scene (05:41), so the S8-to-S9 and C-to-D
  handoffs read current frames. The first build's other stills, its step-out clip and its measure are deleted; the
  proofs above this section describe the first build.

## Rows and their anchors

| Row | What | Anchor (film time) |
| --- | --- | --- |
| 9a | card 05; the figure dims, its words, "least", the tune's label and the panel hide (0.2 s) | `at('act5', -0.1)` 258.32; out `at('o12', -0.48)` 259.64 |
| 9a | under the card the dim trace, slice and zones fade (0.3 s) | `at('o12', -0.82)` 259.30 |
| 9b | the column comes up bare where it stands (0.18 s, linear); its lines fall from the dim 25 % to 0 with it | `at('o12', -0.1)` 260.02 |
| 9b | the six step out, low to high, 0.18 s apart, 0.4 s each, power2.inOut (`L.BANDS.stepOut`) | `at('o12', +0.08)` 260.20 |
| 9b | the column fades behind them (0.3 s) | "or" - 0.1 = 261.40 |
| 9b | her two dashed tags, together | "alto?" 261.71 |
| 9c | the chip in the shelf | "names" 263.50 |
| 9c | a light crosses the six, 0.08 s apart (0.2 s each, linear) | "bass" - 0.57 = 265.20 |
| 9c | each band lit 0.75 s (`L.light` 0.15 up, 0.6 back) and its name on its word; Tenor and Alto by `L.swap`'s alphas from her tags | "bass" 265.77, "baritone" 266.52, "tenor" 267.56, "alto" 268.14, "metso-soprano" 268.85, "soprano" 270.05 |
| 9d | the six beads land (0.3 s) | `at('band-notes', -0.34)` 270.85 |
| 9d | each lit while its note sounds (0.5 s, 0.06 s ramps), one echo ring | `at('band-notes', +0.5 i)` 271.19 to 273.69 |
| 9e | the bands, names, beads and chip leave (0.4 s, power2.in) | `at('band-notes', 'end', +0.06)` 274.25 |
| 9e | the one bar draws up (0.6 s, power2.out); its tags | "singers" 274.81; "same" 275.63 |
| 9e | its top and foot edges light once (local lines) | "range." 275.93 |
| 9e | the two pills, 1.08 once | "Same" 276.90; "type?" 277.75 |
| 9f | ring timer | `predict3` 278.48, its length |
| 9g | the check; the first pill dims; both leave up fast | "Not" 280.70; "always" end + 0.09 = 281.90 |
| 9g | "where it is most comfortable"; the bar's outline lights once (long); "how it sounds" | "where" 284.02; "comfortable" 285.42; "how" 286.67 |
| 9g | both leave up fast | `at('b26', 'end')` 287.93 |
| 9h | the bar parts (0.8 s, power2.inOut) | `at('b27', +0.125)` 288.30 |
| 9h | Singer A's bracket (0.6 s); its label | "up" 289.49; "could" 290.37 |
| 9h | Singer B's outline lights once (`L.envA` 0.2, 0.15, 0.4: 291.55 to 292.30) | "The" - 0.70 = 291.55 |
| 9h | Singer B's bracket; its label | "lower" 292.94; "could" (second) 294.01 |
| 9i | the summary, whole, at ink-2 | `at('o13', -0.17)` 295.85 |
| 9i | "1 range" lit, the edges light once; "2 comfortable middles", the brackets light once; "2 labels", the labels 1.08 once | "One" 296.04; "two" 297.30; "two" (second) 298.64 |
| 9j | the singers, their tags, brackets, labels and the summary leave up fast; the bands come back (1.0 s, power2.out), their names at 301.00 (0.3 s) | "Yes." + 0.27 = 300.00 |
| 9j | "a label, not a box" | "label," 301.44 |
| 9j | each band's ends reach 8 px and ease back, 0.1 s apart | "box:" end 302.55 |
| 9j | the overlaps shade, pair by pair (0.32 s each) | "spans" + 0.32 k, 303.32 |
| 9j | "the spans overlap"; the small print | "overlap." 303.92; "range" 305.30 |
| 9j | the names dim to ink-2 and back (`L.lit`); the bands' soft ends light once (`L.lit`, to 307.75) | "name" 306.69; "yours." 307.05 |

## Built here (the kit might offer it)

- **S8's last frame, rebuilt**: the mix-up card complete, from the same makers in S8's order and drawn with S8's
  end values (the column at `card` with its words hidden, the trace at x 946, 434 px, r 3.5, "least", the small
  slice, both rows, the tune's label), on a 1.08 type layer as S8's, `will-change: auto` as S8's.
- **The card's ink knockout**: S8's copy of S4's code for the column's lines, sides, band edges and hatch; for the
  trace's dots and segments, the slice, "least", the tune's label and the rows, S4's formula on each one's own box
  (a dot or a segment is its own piece, as S4's lines are; the slice and each text go as one piece). No mask: a mask
  fails seek order.
- **The dim of the slice**: `L.slice` has no `dim`; its alpha goes to 25 % with the figure's dim, as the column's
  lines (the column's strokes go to 10 %).
- **The bare column's lines**: as the outline comes up (260.02 to 260.20) the lines' alpha falls straight from the
  dim 25 % to 0 (`linesA` divided by the kit's dim factor), so nothing brightens as the dim lifts.
- **The bar's top and foot edges lit** (9e "range.", 9i "One"): two 2 px ink lines over each half's top and foot,
  riding the parting (`L.singers` lights its whole outline only).
- **The brackets lit** (9i "two"): their strokes and end ticks to ink once (`sg.el.brackets` and the tick path after
  each).
- **The labels with "2 labels"**: each scales 1.08 once about its own centre (no light: they already stand at ink).
- **The bands' leave and return**: `bands(i).a`, the names and beads with them; the beads do not come back
  (HANDOFFS § The cuts: the six bands, names and overlaps at 308.03).
- **The step out's first frame**: each outline fades in over its first 0.12 s out of the column (linear, `bands(i).a`).
  The kit shows a band at full alpha on its first frame, on top of the column's own outline, and the 60 fps clip read
  that as a jump at 260.20 (0.20 % of pixels). With the fade, the clip has no event.
- **The swap's ease**: the bands come back from 300.00 to 301.00 with `power2.in`, not `power2.out`. They stay under
  12 % (ground) until the singers' labels have left. With `power2.out`, "could be a soprano" crossed Bass's side
  (clearance -1.0 px at 41.952).

## Proofs

- **Handoff S8 to S9** (S8's `lab/s08-middle/still-66.23.png` against `still-0.00.png`): the card and its figure
  differ by at most 19 levels, with 1 px over 16 (dust); outside the hosts, 28 px over 16, scattered (dust). The
  hosts differ by up to 62 levels at their edges: the two passes' frames at the cut. No shift. Plain cut, F0 both
  sides.
- **Last frame** (`still-49.74.png`) against HANDOFFS § S9 to S10: the six bands with their names, five shaded
  overlaps, the shelf's three texts on baseline 742, no singer's bar, hosts at Small.
- **Stills** (all looked at): 0, 0.5, 1.2, 2.0, 2.3, 3.5, 5.3, 7.6, 11.9, 13.5, 16.2, 17.9, 19.7, 21.0, 26.4, 28.9,
  31.0, 32.4, 33.6, 36.3, 37.9, 39.3, 40.7, 42.9, 44.5, 46.0, 47.2, 48.6, 49.74 (`still-<t>.png`). From the
  clips: `clip-still-1.95.png` (the bare column), `clip-still-2.30.png` (the step out), `clip-still-41.95.png`
  (the swap), and 0, 0.5, 13.5, 30.5, 49.74.
- **Clip** (the step out at 60 fps): `stepout-60fps.mp4`, scene 1.5 to 4.0 (film 259.77 to 262.27).
- **Contrast**: 21/21 at 5.3, 11.9, 17.9, 21.0, 28.9; 34/34 at 33.6, 37.0, 40.7, 47.2, 49.74 (WCAG AA).
- **Clearance**: 2995 frames, 0 failures, 0 still pairs under 12 px, 0 pairs from 12 to 13 px; the pills' type
  inside its own outline, least 12.4 px.
- **Seek order**: 0 px at 2.1, 2.4, 3.6, 16.5, 30.5, 42.5 and 49.74. 3432 px at 42.0, none by 16 or more, largest
  6 levels: the summary's float layer as it leaves. Mid-card at 0.3 (after 0.1, 0.2): 18742 px, largest 96, from
  the kit's chapter-card layer (as in S8 and S4).
- **measure.py, draft** (`draft-30fps.mp4`, 49.77 s, 30 fps, aac 48 kHz, voice only; parts `-part1.mp4` 0 to 25.0
  and `-part2.mp4` 25.0 to the end): holds 4.6 s (2.8 s per 30 s), longest 0.4 s, final hold 0.1 s. The only hold of
  0.3 s or more is 291.77 to 292.17, in the pause between b27's "soprano." and "The", where Singer B's outline
  light is held. Pops at 20.333, 25.067 and 29.600 (0.04 % of pixels each) are the hosts' frames. Loudness -19.9 LUFS
  integrated.
- **measure.py, the 60 fps clip**: no holds, no single-frame events.
- **Root check**: 0 errors, 0 warnings, 14/14 text checks pass. `merc-tags.py s09-types --check`: 4 tags, 0 stale,
  0 problems (the check's duplicate-media notice is the reflection tags, as in S8). `clock-lint.py`: silent.

## Could not be built as written

1. **Type under card 05 goes as whole pieces** (S8's way): it affects 0.2 s (258.32 to 258.52), while that type is
   leaving anyway.
2. **Seek order mid-card**: the kit's card layer (above).

## Open questions

- **The swap's ease** (`power2.in` instead of an ease out). I recommend keeping it: the singers clear, then the bands
  return, and the 300.00 to 301.00 timing stands.
- **The step out's 0.12 s fade-in per outline.** I recommend the kit take it into `L.bands`: a band should not
  appear at full alpha on top of the column's outline.

## HANDOFFS provisional values confirmed here

- The bands' soft ends (12 px) and the overlaps at ink 10 %: six spans that do not read as boxes, and five shaded
  stretches told apart from the bands' own fills (`still-47.20.png`, `still-49.74.png`).
- "Mezzo-soprano" over its band (14.3 px on the board): clearance lists no pair under 13 px.

## Disk

`lab/s09-types/` is 28 MB after the last fix pass (`fix01/`: the originals and S3's and the probe's stills;
`fix02/`: the cut frames and the step clip's stills). The group in all is 65 MB.
