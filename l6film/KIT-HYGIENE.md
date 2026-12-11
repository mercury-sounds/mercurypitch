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
