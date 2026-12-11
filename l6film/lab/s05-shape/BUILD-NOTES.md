# s05-shape: build notes (group B)

Chapter 1, "What shape is a tune?" (STORYBOARD 5a to 5h; HANDOFFS § Chapter 1, § The cuts S4 to S5 and S5 to S6).
File: `compositions/s05-shape.html`. F0 throughout; the change of size is an object move (P0 to P1).

## Rows and anchors

| Row | What | Anchor (scene time from cues and words) |
| - | - | - |
| 5a | the staircase dims to 25 %, its names, letters, the heading and the four chips hide (0.2 s, linear) | `at('act1')` |
| 5a | card "01 The shape of a tune" | in `at('act1') + 0.22`; out `at('o4') - 0.48` (0.38 s, ended 0.1 s before the line) |
| 5b | kicker "01 · THE SHAPE OF A TUNE" | in `at('o4')`, out `at('b6', 'end')` |
| 5b | the stairs sink into the rows (0.5 s) | `at('o4')` |
| 5b | the line back on C, drawn left to right (0.8 s, sine.inOut) | `at('o4', 'start', 0.27)` |
| 5c | the chart grows P0 to P1 (1.2 s, power2.inOut) | `at('b6', 'start', 0.15)`: a short move, anchored by its start |
| 5c | the seven beads 1.2 in turn, low to high (by row, then left to right), 0.1 s apart | `word('b6', 'each')` |
| 5c | the arrow up the left margin (0.5 s) and "higher" | `word('b6', 'height')` |
| 5c | the one-row bracket and "one row = one semitone" | `word('b6', 'one')` |
| 5d | a light along the line (0.6 s) | `word('b7', 'which')` |
| 5e | each bead lit on its onset; a mark under each move as its second note sounds | `at('shape')`, `L.TUNE.onsets` |
| 5f | each mark to ink (0.3 s) and its stretch of line brightening once | `word('b8', 0)` to `word('b8', 5)` |
| 5f | "contour" | `word('b8', 'contour')` |
| 5g | the marks' pulses (1.08): the two "up", "down", the three "same" | `word('o5', 'ups')`, `'downs'`, `'repeats'` |
| 5g | the trace, from the first bead to the last, then fading 0.6 s | from `word('o5', 'a shape')` to `word('o5', 'finger')` |
| 5h | "contour" grows to "contour: which way" | `word('b9', 'which')` |
| 5h | "how far?" and the leap's measure (0.7 s), nothing on it | `word('b9', 'how')` |

## Built in the scene (not in the kit)

- **The staircase's type fades over the whole 0.2 s.** `L.stairs`'s `dim` hides its names, letters and house in the
  first fifth of the dim (0.04 s of 0.2: two frames). The scene sets their alpha itself, linear over the 0.2 s.
- **"contour: which way" is one text**: "contour" with a `tspan` for ": which way" whose fill comes up on "which".
- **The four chips as S4 leaves them**: each chip's `lit` on S4's own curve (lit while named, dim from 0.5 s after
  its word over 0.4 s), read from `b5a`'s words, so the cut matches whatever the voice does. All four are dim at the cut.
- **The draw runs again once the fonts are in** (`L.afterFonts(() => draw(tl.time()))`): the marks strip measures its
  type as it draws, and a seek to the time the timeline already stands at draws nothing.

## Standing calls

- LEAD-ANSWERS 100 (a slide that would pass a stroke): no label here slides in; every one comes in at its place.
- LEAD-ANSWERS 101 (a block whose lines land apart): "contour: which way" is one text element.

## For the clearance probe

The chapter card is marked `data-clear-skip`: it is full-frame type over the drawing dimmed to 25 %, by the board's
own design, and the probe otherwise fails it against the staircase's tread lines (17.5 % alpha). The run before the
mark is `CLEARANCE-unmarked.md` (5 failures, all the card's); with it `CLEARANCE.md` reads 0 failures.

## Proof (all in this folder)

State, 26 November: built and proven; nothing open. Checks at their last run: clock-lint silent, host tags current,
root `check` 0 errors (`root-check.log`), `tools/clearance.mjs` 0 failures, probe 30 of 30.

- `PROBE.md` (30 of 30): first and last frames against HANDOFFS, the move's landing, the marks' landings, no bead lit
  outside the tune. `CUTS.md`: both cuts inside the group, 0.000 px. `CUTS-PIXELS.md`, `cut-*.png`: the cuts on
  rendered frames. `probe.mjs`, `cuts-b.py`, `sheet-b.py`, `render-b.sh`, `cut-b.sh`: the group's lab scripts.
- `clip-60fps.mp4` (whole, 60 fps, sound), `clip-30fps.mp4` (the 30 fps draft, sound), `clip-60-grow.mp4` (P0 to P1),
  `clip-60-sung.mp4` (the marks landing), `clip-60-trace.mp4`; `measure-*/summary.md` for each. Holds: 1.6 s in
  39.2 s (1.2 s per 30 s), the longest 0.4 s (scene 7.9 s, inside b6 between "MercuryPitch's:" and "each").
- `clip-still-<t>.png` and `sheet-clip.jpg` (from the 60 fps clip, the hosts on their frames); `still-<t>.png` and
  `sheet-stills.jpg` (snapshots at the exact times: 0.00 is the first frame, 39.15 the last).
- `CLEARANCE.md`, `CLEARANCE-unmarked.md`, `check-a.log` (contrast and layout at 0.1, 11.5, 20, 27.6 and 38.9 s: 47
  of 47, 0 issues).

## To run again

```bash
bash lab/s05-shape/render-b.sh s05-shape     # the whole scene, 60 fps, with sound, and its stills
bash lab/s05-shape/cut-b.sh s05-shape        # the windows, and measure.py on each
$S/bin/heavy node lab/s05-shape/probe.mjs    # all three scenes and the cuts
$S/bin/heavy node tools/clearance.mjs s05-shape
```

## Fix round (LEAD-ANSWERS 111 to 116), 27 November: DONE

State: done and proven (01:35 UTC); nothing in progress. Brief: `$S/briefs/l6-fix-B-01.md`. Everything below was made
after the last code change. This section supersedes the rows above where they differ. Backups of everything this round
changed: `$S/l6-pre-B-fix/`. The previous round's clips, clip stills, measure folders, sheets, CLEARANCE and contrast
logs are in `lab/<scene>/pre-fix/`; this round's frame-exact stills and sheets in `lab/<scene>/fix/`.

- Changed: the three scenes; the kit's `L.SPECIMEN.travel` only (an optional duration, default unchanged: seven frames
  of S6 and S7 byte-identical before and after, `lab/s06-far/fix/kit-before/`, `kit-after/`); `tools/board-geom.py`,
  `tools/board-sweep.py`, HANDOFFS, STORYBOARD (rows 5a to 7l, § Camera plan, § Type's chapter cards as a standing
  rule, § Build checks), all logged in `tools/CHANGES.md` (27 November, group B's builder); the group's lab scripts
  (`probe.mjs`, `render-b.sh`, `cut-b.sh`; new: `fix-run.sh`, `fix-snap.sh`, `fix-times.sh`, `fix-crops.py`,
  `fix-holds.py` in `lab/s05-shape/`, `seekorder.mjs` and `cmp.py` in `lab/s07-slide/fix/`).
- Checks, all three scenes: probe 31/31, 80/80, 87/87 (both cuts inside the group 0.000 px, `CUTS.md`);
  `tools/clearance.mjs` 0 failures (`CLEARANCE.md`); contrast 19/19, 84/84, 92/92 (`fix/check-contrast.log`); the root
  check 0 errors (`lab/s05-shape/fix/ROOT-CHECK.txt`); clock-lint silent; merc-tags 0 stale; `board-geom.py` 0 failures
  (62 stills), `board-sweep.py` 0 failures (194 landings, closest 0.40 s); `CUTS-PIXELS.md` (rendered cuts S4 to S5,
  S5 to S6, S6 to S7 and S7 to S8: in the carried drawing's box 0.001 %, 0.007 %, 0.006 %, 0.012 % of pixels change by
  24 or more).
- Clips: `clip-60fps.mp4` (whole, sound) and `clip-30fps.mp4` (its every second frame, the samples a 30 fps render
  takes), the windows `clip-60-<name>.mp4`, each with `measure-<clip>/`; `clip-still-<t>.png` and `fix/sheet-clip.jpg`.

### S5's calls
- 113, the rows' sweep: on "chart" (5.84 scene, 76.82 film), as P1 lands, a chrome light (14 %) runs up the sixteen
  rows, one row 0.1 s after the next, each up 0.25 s and back 0.5 s, over by 8.09 (EACH is 8.53). A group in the
  chart's units under the line (`row-sweep`): fills, ground to the probe. `fix/sweep/` (5.6 to 8.4 every 0.2 s),
  `fix/sheet-sweep.jpg`, `clip-60-sweep.mp4`.
- 113, the stretches: on "from" (25.35) the six stretches brighten to ink in turn, 0.237 s apart (the run's length is
  "from" to the end of "next", over six), each up 0.15 s and back 0.4 s; measured on the stills, each stretch's ink
  goes 202 to 223-234 in turn (`fix/stretch/`, `fix/sheet-stretch.png`, `clip-60-stretch.mp4`).
- 114, the card: the rows and the staircase's blocks at 25 %, its rims and treads at 10 % (the kit dims the drawing to
  25 %; the scene takes the strokes on to 10 %); the rows come back with the sink on `o4`. Probe: 0.10, 0.10, 0.25,
  0.25. `fix/card/` (0.4, 1.2, 2.0), `fix/sheet-card.jpg`.
- 116, "how far?": Outfit 600 41 from x 359. Rendered (`fix/card/still-38.90.png`): its ink x 361 to 521, on the same
  left edge (361) as "contour" and "one row = one semitone"; 25 px of clear ground to the measure's ticks (ink from
  x 547). Contrast 11.0:1. S6 draws it the same, so the cut is unchanged (0.000 px).

### Measure (60 fps, whole): 1.6 s of holds (1.2 s per 30 s), longest 0.4 s, before; now 1.4 s (1.1 s per 30 s), longest 0.2 s
30 fps: 1.7 s (1.3), longest 0.4, before; 1.7 s (1.3), longest 0.2, now. Every hold that remains (`fix-holds.py`):
0.00 (0.1 s, the cut, in the gap after `b5a`), 8.10 (0.2 s, Merc "MercuryPitch's:"), 22.50 (0.2 s, Merc "same,"),
23.80 ("down."), 25.80 ("each"), 26.40 and 26.70 ("next": the thin stretches' brightening is under measure.py's
threshold where it falls), 34.60 (the gap after `o5`), 35.90 ("says"), 36.30 ("which"), 36.90 ("way."), 38.70 (the
gap after `b9`), each 0.1 s unless given.

## Polish pass (LEAD-ANSWERS 121), 27 November: DONE

State: done and proven (02:55 UTC); nothing in progress. Brief: `$S/briefs/l6-polish-B-02.md`. Backups of everything
this round changed: `$S/l6-pre-B-polish/`. This section supersedes the rows above where they differ. The fix round's
clips, clip stills and measure folders are in `lab/<scene>/pre-polish/` (and its `CUTS-PIXELS.md`, `cut-*.png`); this
round's stills in `lab/<scene>/polish/`. S7's half, and the list for the kit pass, are in `lab/s07-slide/BUILD-NOTES.md`.

- **S5's card.** The three lit blocks' fills (the block and its light) drop with the dim (0.2 s, linear) from the kit's
  25 % to their rims' 10 %. The treads that cross the title's ink (stairs 2, 3 and 4: y 475 and 415 through "The", at
  its foot and its x-height, and y 385 through the "h" of "shape") go to 0 with the dim, stand at 0 under the card and
  come back to 10 % on the card's out (1.87 to 2.25, 0.38 s, power3.in), before the sink on o4. The rims stay at 10 %,
  the unlit blocks and the rows at 25 %. Measured (`polish/CARD-LEVELS.md`, luma over the ground): stair 3's lit
  fill +21 (the median) before, +10 now; stair 2's +18, now +7; stair 4's tread across "shape" +17, now +7 (what is
  left there is its rim's top edge, at the rims' 10 %); stairs 2 and 3's treads 0; the rims +4 to 5, as before.
  Stills `polish/card/still-0.40.png`, `-1.20.png`, `-2.00.png` (snapshots), `polish/card-clip/` (the same times from
  the 60 fps render), `polish/sheet-card.jpg` (the fix round's above this round's, plain and levels x4); S6's three,
  unchanged and byte-identical to the fix round's, `lab/s06-far/polish/card/` and `polish/sheet-card-s06.jpg` (its
  tune line +18, +23 at 0.4: it stays, LEAD-ANSWERS 121).
- **Probe** 34/34 (two new: the lit blocks at 10 % through the card; the crossing treads at 0 while the card stands and
  at 10 % as it has gone), S6 80/80, S7 89/89; the cuts inside the group 0.000 px (`CUTS.md`).
- **Checks:** `tools/clearance.mjs` 0 failures, S5 and S7 (`CLEARANCE.md`); contrast 17/17 S5 at 0.4, 1.2, 2.0, 6.2,
  26.0, 38.9, and 58/58 S7 (`polish/check-contrast.log`); the root check 0 errors, 15 warnings as before, contrast
  48/48 (`polish/ROOT-CHECK.txt`); clock-lint silent; merc-tags `--check` 8 tags, 0 stale, 0 problems.
- **Cuts** (`CUTS-PIXELS.md`, rendered, in the carried drawing's box, pixels changed by 24 or more): S4 to S5
  0.001 %, S5 to S6 0.007 %, S6 to S7 0.006 %, S7 to S8 0.012 %, each with the same mean and largest change as the
  fix round's: unchanged.
- **Clips:** `clip-60fps.mp4` (whole, sound), `clip-30fps.mp4`, the windows `clip-60-<name>.mp4`, each with
  `measure-<clip>/`; `clip-still-<t>.png`. Holds, 60 fps: 1.4 s (1.1 s per 30 s), longest 0.2 s, the same list as the
  fix round's; 30 fps 1.7 s (1.3), longest 0.2.
- Lab scripts, new: `polish-run.sh` (snaps render plus4 cuts clear contrast root), `polish-card.py` (what crosses a
  card's title), `polish-sheet.py`; `probe.mjs` updated for the new levels.

## Film fix round F-01, side A (LEAD-ANSWERS 141 item 2), 27 November

The round's status for S1 to S7 is in `lab/s01-cold-open/BUILD-NOTES.md`. Here, the still centre from 83 to 99:
- **A slow push of 3 %** (F0 to F-shape, 1.03 about world (960, 460), the chart's middle) over "Listen again" to the end
  of "its contour." (83.39 to 98.86, `L.steady`), and **its slow return** over o5 from "So" to "a shape" (99.18 to
  103.45, `L.steady`), landed as the trace starts, so the cut to S6 stays F0. Both at the turn's layer rates (S6's
  rig, copied): at F-shape the far glows 1.0045, the staves 1.015, the chart 1.03, the bokeh and dust 1.048, the floor
  1.045 about its horizon. The world's type is laid out again at each scale (a dx naming it, 128).
- **Corner speed:** the push's steady part moves the worst corner 2.2 to 2.3 px/s, under call 115's 8 px/s: 2 to 3 %
  over 15.5 s cannot reach it (8 px/s would need the push over 4 s). The return: 8.4 to 8.6 px/s. Reported, not met.
- **On screen:** rows x 243 to 1677, y 141 to 734 at F-shape; the marks' baseline 781 (59 px over the floor); no hud
  type stands during the moves (the kicker left at 83.09).
- **Proof:** probe 39 of 39 + the camera rows (`lab/s05-shape/PROBE.md`; the probe's own file `probe.mjs` also took
  the kit pass's ring places for S6 (1430, 479) and S7 (1760, 633), and S7's slides read in world units). Clearance 0
  failures (the stairs' names at 12.0 px at frame 0, listed as before). Seek order: 20.0, 30.0, 35.0 direct and after
  two other frames: 0 px (`$S/a-f01fix/seek/SEEK.md`). measure.py (fresh whole-scene clips): 60 fps 1.3 s of holds
  (1.0 per 30 s), longest 0.2 (before, the kit pass: 1.4, 1.1 per 30 s, 0.2); 30 fps 1.3 s (1.0 per 30 s), longest 0.2
  (before 1.8). Five 0.1 s holds remain inside the push (21.3 to 26.7 s scene time): 2 px/s moves edges under 16
  levels in some 0.1 s. Stills `$S/a-f01fix/labs/s05-shape/clip-still-<t>.png`.
