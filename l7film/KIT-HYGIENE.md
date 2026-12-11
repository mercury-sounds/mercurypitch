# Kit hygiene: what Lesson 7's first step moves into the kit

Written by Lesson 6's kit pass (`KIT-PASS.md`, group 3). Each item is a local build, or a fix done in the scenes,
that pays off only in the next film and carries risk for this one, so this film keeps it where it is. Line numbers
are this film's files as the kit pass left them (27 November). S = the scratchpad, P = its `l6film`.

For every item, the proof is the kit pass's own: the regression stills (`$S/l6-kit-pass/bin/stills.sh` and
`bin/regress.py`: the kit's change must leave every scene that does not opt in pixel for pixel), the seek-order
check (`bin/seek.sh`: one late frame direct, and after two earlier frames, 0 pixels), the scene's probe, the
clearance tool (0 failures), contrast, and 60 fps clips through measure.py. Lesson 7 keeps this film's scenes only
as reference, so a kit change there proves itself on the kit labs (`lab/kit-src/`) and on the first scene that
uses it.

## 1. `data-own` as `L.para`'s default (LEAD-ANSWERS 96, 101, 128)
- Touches: `assets/lib/turn.js` 103 to 106 (`L.para` makes `g.para` with no `data-own`); the scenes that set it by
  hand on a block whose lines land apart (grep `data-own` in `compositions/`, S10 and S11 most).
- Change: `L.para(parent, lines, { own = 'para' })` sets `data-own` on its group unless `own: null`.
- Prove: `tools/clearance.mjs` lists the same pairs as before on every scene that already sets it, and no new pair
  is skipped that the probe should see (a block of separate labels must still be paired).

## 2. Group D's lit guide row (S10, S11)
- Touches: `compositions/s10-sing.html` 141 to 142 (`doRow`, an amber rect inserted under the path), its draw near
  282; `compositions/s11-your-turn.html` 159 and 336 to 337 (`doRow` at `G.ROWS.y(doJ)`); `assets/lib/guide.js`
  (`L.guide`'s draw has no lit row).
- Change: `gd.draw({ litRow: { j, a } })` in `L.guide`, drawn under the path at the amber fill.
- Prove: S10's and S11's stills at 10g, 11b and 11g unchanged; the probe's do-row rows.

## 3. Group D's voice-line switch (S11)
- Touches: `compositions/s11-your-turn.html` 66 (`SWAPF`), 330 to 334 (`gd.lines.mercA/B`, `taviA/B` by
  `L.swap`, alpha only, call 100); `assets/lib/guide.js` (`lines`).
- Change: `gd.draw({ lines: { swap: { t0 } } })` with the swap's alpha-only rule inside the kit.
- Prove: S11's switch frames (`L.swap`: old out 0.12 s, new in 0.13 s, call 85) identical; clearance 0.

## 4. Group D's path riding the gliding rows (S10)
- Touches: `compositions/s10-sing.html` 258 and the lines after it (the path's group mapped from the guide's place
  onto the rows' rect while they glide, 357.25 to 358.45); `assets/lib/guide.js` (`path`).
- Change: `gd.draw({ rect })` maps the path with the rows when a rect is given.
- Prove: S10's glide frames (60 fps) pixel for pixel; the S9 to S10 handoff (0, 0).

## 5. S9's figures in `board.js` (S9, S10)
- Touches: `compositions/s09-names.html` 256 and `compositions/s10-sing.html` 153 to 161 (`FIG_K` 1.1, each pair's
  beads joined by their line, scaled about the figures' top edge); `assets/lib/board.js` (`L.board`'s figures).
- Change: the joined two-bead figure at 1.1 as `L.board`'s own (124's "two beads joined by their line").
- Prove: `tools/board-geom.py` (9f to 10b stills); the S9 to S10 cut; S9's and S10's probes.

## 6. The per-layer push rig (S6, S10, S11; LEAD-ANSWERS 132)
- Touches: `compositions/s10-sing.html` 96 to 127 (`K_TURN`, `layerRig`), `compositions/s11-your-turn.html` 118 to
  150 (`K_TURN`, `K_REST`, `layerRig`), and, from this kit pass, `compositions/s06-far.html` 95 to 126 and 221
  (`K_TWO`, `layerRig`, `layers.apply`); `assets/lib/frames.js` 189 to 330 (`L.frameRig`: one far rate, the
  floor in screen space, the back glows still; `L.SLOW_K`).
- Change: `L.frameRig(room, { rates: { back, far, under, near, floor } })`, the floor scaling about
  `L.ROOM.FLOOR_Y`, each layer carried move by move; `L.SLOW_K` retired or kept as one rate set. The finding that
  sends it: the room's bokeh stands 2 to 6 levels over the ground, so a near rate alone parts nothing you can see;
  the staves and the floor's sheen are what show the push.
- Prove: the room kit lab (`lab/kit-src/room.html`) for every move; every slow move's 60 fps clip; the hosts'
  reflections stay with the hosts (they are the passes', not the floor's).

## 7. Group E's `CUT_LINE_A` in `L.RECAP` (S12)
- Touches: `compositions/s12-recap.html` 200 to 206 (`CUT_LINE_A` 0.24, `ROW_LINE_A`, `CUT_LINE_PX`) and 370 to
  385 (the glide of the cut's lines); `compositions/s11-your-turn.html` 90 (`ROW_LINE_CUT` 0.24);
  `assets/lib/recap.js` (`L.RECAP`, which now holds `CUT_ROWS`, the kit pass's whole pixel rows).
- Change: `L.RECAP.CUT = { a: 0.24, rows: CUT_ROWS }`, read by both sides of the matched cut.
- Prove: S11's last frame and S12's first (`$S/l6-kit-pass/bin/rowcon.py`: every line on one pixel row, 2.0:1).

## 8. Group E's tspan part lighting (S12)
- Touches: `compositions/s12-recap.html` 247 to 256 (`split`: one text's parts as tspans, ink-2 to ink as said).
- Change: `L.label(...).parts([...])` or `L.para` lines with parts, lit by `{ parts: (i) => k }`.
- Prove: S12's 12h card stills; the probe's "one text" rows; contrast at the cards.

## 9. `data-clear-skip` on `L.roomCut`'s ghost layers
- Touches: `assets/lib/frames.js` 140 to 160 (`L.roomCut` builds `ghost.far`, `ghost.under`, `ghost.near` with no
  skip mark); `compositions/s12-recap.html` 183 (sets it by hand).
- Change: the kit marks them, and S12's line goes.
- Prove: clearance on S12 lists the same pairs.

## 10. `L.typeLayer` laying text out again after a scale change (LEAD-ANSWERS 128, 131)
- Touches: `assets/lib/frames.js` 337 to 360 (`L.typeLayer`: a `will-change` layer rastered at `max`);
  `compositions/s10-sing.html` 236 to 240, `compositions/s11-your-turn.html` 292 to 296, `compositions/s12-recap.html`
  436 (a `dx` under 0.01 px naming the camera's scale, so Chromium lays the type out again).
- Change: `typeLayer.draw(t, cam)` writes that `dx` itself.
- Prove: seek order on every scene with a push and world type (S1, S6, S8, S10, S11, S12): 0 pixels.

## 11. A faded line going out of the paint in the kit (LEAD-ANSWERS 120)
- Touches: `assets/lib/tune.js` 376 to 470 (`ch.draw`: a line at alpha 0 keeps its last paths); the scenes' own
  versions: `compositions/s07-slide.html` 260 (the ghost), `compositions/s08-swap.html` 336 to 340 (`paint`,
  `unpaint`), `compositions/s01-cold-open.html` 212 to 217 (the kit pass: the ghost and the copy), and the like in
  S9 to S13.
- Change: `ch.draw` sets `display: none` on a line's group (and its run, trace and dot) while its alpha is 0.
- Prove: seek order on every scene, the S8 case of this pass included (46.00 after 16.10 and 32.20: its DOM differs
  only in paths under a line already out of the paint).

## 12. Whether S1's ghost-line cut becomes `L.TUNE`'s default (LEAD-ANSWERS 110, 118)
- Touches: `compositions/s01-cold-open.html` 104 to 122 (the cut) and 218 to 221 (the first disc's pulse);
  `assets/lib/tune.js` 262 to 300 (the line's segment group `gSeg`).
- Change: a ghost-style line's segments stop at its rings' outer edge (r 20), either by shortening each segment by
  the ring's radius at both ends (no clip at all) or by the clip path S1 uses.
- **Not a mask.** The kit pass found S1's mask made the beads' and rings' edges depend on the frames rendered before
  (34.59 after 24.21: 4553 px, 187 by 16 or more, largest 37; the DOM identical), and a clip path cut the same
  discs with 0 px by seek order. Shortened segments are the safer default.
- Prove: every scene with a ghost (S1, S7, S8 and others: grep `style: 'ghost'`) has its rings clear of its line on
  a still, and seek order 0.

## Also found, not moved
- `assets/lib/frames.js` `L.FRAMES` keeps the kit's first `F-two` and `F-swap` (1.06 each); the scenes use 1.12
  (S6, call 115) and 1.08 (S8). Nothing reads the kit's two, but the next film should not inherit them.
- `lab/kit-src/coldopen.html` 90: the drawing under the bead's light still fades on the clock (0.3 s, linear); S1
  fades it on the approach's `lift(t)` (call 104). The header now says so.
- Chromium leaves 1 to 4 levels on a few pixels by seek order in some scenes (S3 at 8.05 over the whole frame by 1,
  S10 26.00, S7 59.00, S6 46.21, S2 3.06), with the DOM identical: its own raster, and it changes from run to run.

## Added after the kit pass (LEAD-ANSWERS 142)
- The per-layer push rig now has local copies in S1, S5, S6 and S7 as well as S10 and S11; the
  `dx` re-layout of world text is in S1, S5 and S7 too. One kit module would replace all of them.

## Added by Lesson 7's board (LEAD-ANSWERS 49)

## 13. Frame 0's column look into `L.column` (Lesson 7, S1)
- Touches: Lesson 6's `compositions/s13-next.html` (`colLook`: the lit middle as twelve row
  bands, the lines at 24 %, the two ends at 60 %); `assets/lib` `L.column`.
- Change: that look becomes one of `L.column`'s states, so that Lesson 7's frame 0 draws it from
  the kit and changes from it to the board's lines, band and hatch (STORYBOARD 1a to 1c).
- Prove: Lesson 7's frame 0 against Lesson 6's last tease frame (its final render), pixel for
  pixel where the board says they match (HANDOFFS § Carried from Lesson 6).

## 14. Lesson 5's `L.folds` back in the kit, with a `stretch` state (Lesson 7, S4)
- Touches: `l5film/assets/lib/folds.js` (read only), copied into this kit.
- Change: a `stretch` state: the folds a quarter longer front to back, their strokes from 8 to
  6 px, the shimmer half as fast again (STORYBOARD 4b and 4d).
- Prove: a lab page with the closed, shimmering and stretched states; seek order 0.

## Lesson 8's first step (from Lesson 7's kit pass, `KIT-PASS.md`)

Local builds that could move into the kit. Each carries risk for Lesson 7 and pays off only in the
next film, so the kit pass left them where they are. Line numbers are as the kit pass left the files.
Every move is proven the same way unless it says otherwise: the scene's stills before and after
through `tools/lab.mjs` at 0 px (or each difference explained), `tools/seek-order.mjs` on frames
inside the moves, the probe, `tools/clearance.mjs` and the kit page's `lab/kit-src/prove.sh`.

## 15. The six outlines (LEAD-ANSWERS 148)
- Touches: `compositions/s03-promise.html` (`OUTL` 63, `outlines` 72, S3's maker), its copy in
  `compositions/s09-types.html` (the six step out of the card's column; `L.BANDS.stepOut`,
  `assets/lib/bands.js` 70); `assets/lib/bands.js`.
- Change: one kit maker for the six outlines, used by S3 and by S9's bands.
- Prove: S3 and S9's stills 0 px; seek order at S9 260.12 to 262.42.

## 16. The hook as one unit, an `L.TITLE` maker (146, 148)
- Touches: `compositions/s02-title.html` 84 to 86 (`hookF`, `hookG`, the lines by `L.label`),
  `compositions/s13-next.html` 109, 110, 180 (`hookF`, `L.para`); `assets/lib/lesson.js` `L.TITLE`
  (12 to 14, `TITLE.build` about 740).
- Change: `L.TITLE.hook(hud, ...)` draws the hook as one unit in its float layer (S1's hold, S2's
  arrival, S13's tease), so both ends of the film read one definition.
- Prove: S2 and S13 stills; S1's last frame against S2's first, and S13's hook against Lesson 6's
  last tease frame (HANDOFFS § Carried from Lesson 6).

## 17. The workbench's pieces, a tick's scale, a kicker at full, the note leaving the slice (148)
- Touches: `assets/lib/bench.js` (`L.workbench`; S6 136, S7 100): an up-fast exit for its pieces;
  `compositions/s01-cold-open.html` 221 (`co.el.ticks[2]` scaled by hand about `TICK`); the kicker
  standing at full (`L.kicker`, `assets/lib/marks.js` about 459, `draw` with no `tOut`; S3 117);
  the note leaving the slice (`compositions/s01-cold-open.html` 81, 234; `assets/lib/slice.js`).
- Change: `L.workbench(...).leave(t, t0, { upFast })`, `L.column` ticks with a `scale`, `L.kicker`
  holding at full, `L.slice` handing its bead to the note.
- Prove: S1, S3, S6, S7 stills; seek order inside each exit.

## 18. The step-out's 0.12 s fade-in in `L.bands` (157)
- Touches: `assets/lib/bands.js` 19, 70 (`L.BANDS.stepOut`, `B.STEP`); S9's own fade
  (`compositions/s09-types.html` 250: "over 0.12 s from the cut").
- Change: `stepOut` returns the outline's alpha with its way (0 to 1 over its first 0.12 s).
- Prove: S9's stills at 259.85 to 261.70; the bands' kit page.

## 19. Group D's local builds (163, 168)
- Touches, S10 (`compositions/s10-sing.html`) and S11 (`compositions/s11-your-turn.html`):
  - a light gliding a pair: `glider` (S10 75, S11 175);
  - the glints: S11 208, 209, 341 to 353 (`glintSt`, `glint`, through the small hill's break);
  - the ring wave: the care card's rings (S10 164 to 167, `ringBase`, `ringHead`; S11 263, 264);
  - a lit pair fading after its sound, and the feel light's band (S11's feel block, `FEELS` 87);
  - the reading line wiping: S11 427 to 429 (`TU.reading`, the finished line's line wiping left to
    right until the next begins);
  - the row cut round a card: S10 209 (the rows whole as the card clears, soft edge);
  - a tag's sample moving with its plate: S10 42 (`SOUND`), S11 36 (`SING`), 255 (`tagSample`).
- Change: each into the module it draws on (`L.guide`, `L.care`, `L.turn`/`TU`, `L.plate`).
- Prove: S10 and S11 stills; seek order inside each; the guide's and the care card's kit pages.

## 20. Group E's local builds (169, 173, 175)
- Touches, S12 (`compositions/s12-recap.html`) and S13 (`compositions/s13-next.html`):
  - `settle()` with its turn: S12 340, 533; S13 139, 184. The kit pass made `L.floatStage.place`
    do the same (composited with a 0.01 degree turn only while it moves): `settle()` is now
    redundant and can go, proven by S12 and S13's stills at 0 px and their seek order;
  - `pass`/`passOf`: S12 194, 195 (S11 416 has its own `pass`); `runOf`: S12 191, S13 96;
  - `flat()`, `band` (S12 169, S13 77), `rise` (S12 222, S13 125), `ringAt` (S13 129);
  - the landing squash (S13 164, `L.bead4.squash`), the numbers landing in turn (S13 40, `NUMK`);
  - a card's lines fading ahead of its outline (S12 513 to 515);
  - the pulse by attribute, `q2G` (S6 191 to 195: a gradient glow by attribute, not a CSS scale);
  - `GR.carry`'s start: S12 148 and S13 36 each add `14 (1 - u)` to the carried points' y, so it
    belongs in `L.GRID.carry` (`assets/lib/grid.js`);
  - a card's type alpha apart from its layer alpha: `pracType` (S12 151, 517).
- Change: into `assets/lib/recap.js`, `grid.js`, `motion.js` (the small timing helpers) and
  `L.floatStage` (settle).
- Prove: S12, S13 stills; S11's last frame against S12's first; seek order inside each.

## 21. Group E's proof tools into `P/tools` (175)
- Touches: `$S/e-jobs/` `movetest.mjs` (seek order inside moves), `lightrise.py`, `lightruns.py`,
  `litcuts.sh`, `litdips.py`, `brightest.py`, `inkgaps.py`, `leavepos.py`, `pngdiff.py`,
  `nochecks.js`; and the kit pass's own (`$S/l7-kitpass/`): `seek-all.sh` with `seek-cases.txt`
  (every scene's moves, direct against after t - 0.1 and t - 1/60), `scan.mjs` (every card, type
  and float layer's windows of movement), `litcard.mjs` (lit px inside a card's ink),
  `lightoff.mjs` (a light against the same frame with it switched off), `disc.mjs`, `cmp.py`.
- Change: each with a usage line and the film's paths, into `tools/`, listed in BUILD-GUIDE
  § Proving a scene.
- Prove: each run once against a scene and the numbers matched to the kit pass's.

## 22. `clearance.mjs`'s two blind spots (175)
- Touches: `tools/clearance.mjs` 133 (a text counts as visible by its CSS opacity and its layers',
  not its SVG `opacity` attribute or `visibility` set by `L.show`) and 264 (a plate's outline is its
  child marked `data-outline`, else its largest stroked child, which once the outline is under 12 %
  is the wrong one).
- Change: the effective alpha through SVG attributes too; the outline only by `data-outline`, and
  every plate marks it.
- Prove: the tool on every scene, the same failures (0) and the pairs that changed listed.

## 23. Found by the kit pass
- The cards' knockout is now the kit's (`card.knock`, `card.knockEl`, `card.cutSide`,
  `card.inkBoxes`, `assets/lib/marks.js`): S6 and S7 use it; S4 (its own knockout), S8 227 to 270,
  S9 215 to 250 and S10 (the bands, 19) keep local copies of the same way. Moving them changes no
  pixel by design; prove each card's lit px (`litcard.mjs`) and the stills at 0 px.
- `L.typeLayer` now does what S6 243, S8 130, S10 69 and S11 171, 467 do by hand (fractional while
  the camera moves, whole pixels at rest; geometric text): their local code can go, proven by their
  stills and the per-frame position (`inktrack.mjs`).
- Seek order: S7's two range beads (`L.chromeBall`s in room.mid, x 954 to 963, y 118 to 128 and 719
  to 728) differ by 18 px (at most 23 levels) at 12.4, 12.7 and 13.1 with the frames before, the DOM
  equal; present before the kit pass. Find the cause (a gradient disc's partial raster) with a kit
  page of two static chrome balls under a moving neighbour.
- `L.plate`'s feather (LEAD-ANSWERS 165, 168) is no longer a mask (the kit pass): rows of the fill at the ramp's
  alpha, crisp-edged. Any other mask in the kit over something that is painted again in part can differ by a level
  or two with seek history the same way (BUILD-GUIDE § No new masks lists the series' older ones); prove each on
  a frame where a neighbour inside its box changes.
- `L.lockup` has two copies: `tease.js` (Lesson 6's, not in Lesson 7's `scripts.txt`) and `grid.js` (Lesson 7's,
  "as it was"). The kit pass marked "Pitch" for the contrast check in both; the first fix went into the unloaded
  one and S14's check kept failing until `grid.js` was marked. Keep one `L.lockup` (in `tease.js` or a `brand.js`),
  loaded by every film that draws the end card.
