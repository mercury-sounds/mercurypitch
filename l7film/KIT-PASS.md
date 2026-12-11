# Lesson 7's kit pass (brief `$S/briefs/l7-kit-pass.md`), 4 December

Kept current as the pass goes, so it can resume from here. S = the scratchpad, P = `$S/l7film`.
Work files: `$S/l7-kitpass/` (baseline, after, crops, logs). Kit and scene backups: `$S/l7-pre-kit/`.

## Status (resume from the first unticked line)

- [x] Read: the common brief, LEAD-ANSWERS 143 to 175 (only what each sends to the kit pass), BUILD-GUIDE
      § Proving a scene, KIT-NOTES, CHANGES' newest entry.
- [x] This file, the sorted list (below).
- [x] Baseline: 14 scenes x (8 spread stills + first and last frame) through `tools/lab.mjs`, before any change:
      `$S/l7-kitpass/base/<scene>/<t>.png` (140 stills, 127 MB; times in `$S/l7-kitpass/times.txt`; script
      `stills.sh`, compare `cmp.py`). A second render of S6 and S11 matched it to 0 px (the snapshot is deterministic).
- [x] Backups: `$S/l7-pre-kit/lib/` (the kit), `compositions/` (all fourteen scenes), `kit-src/`, `projs/` (S8 to S14's
      lab projects, which `lab.mjs` rewrites).
- [x] Group 1 items, one by one (the table's Status column).
- [x] After: the same stills, compared; every difference explained with a crop (140 stills, 66 differ; Log).
- [x] Checks on every touched scene; the film's checks once (Log).
- [x] Group 2: docs and board tools.
- [x] Group 3: `KIT-HYGIENE.md`, Lesson 8's first step (items 15 to 23).
- [x] `tools/CHANGES.md` entry (2026-12-11); hand back.

## The sorted list

### 1. On screen now

| # | Item (calls) | What the pass does | Status |
| - | - | - | - |
| 1a | Chapter cards: the knockout (148, 157, 161, 173) | One kit option for "what crosses the title's ink goes to 0": S4's way (only the crossing part, 6 px soft edge, moves with the card's transform). S6 and S7 move onto it. Proof: lit px inside each card's title box from cut to arrival | done (12:20) |
| 1b | Chapter cards: seek order mid-card (157, 161, 173, 175) | The card layer's `will-change: transform` (`L.chapterCard`, marks.js) weighed against E's `settle()`; seek order at 0 px mid-card on every card | done (12:20) |
| 1c | `L.typeLayer` while the camera moves (159, 163) | Fractional while moving, whole at rest (S6's local code); the right edge's 0.85 px alternation under S11's pushes; every scene whose world type rides a camera move, proven, seek order mid-move | done (frames.js; Log) |
| 1d | Weak lights (161) | S6's nose arrow (2.1 to 3.8 levels) and S5's hill lights (4.5 to 6.0) raised to the other lights' level; measured rise | done (Log; crops `1d-*.jpg`) |
| 1e | S4 "A higher note:" lights on "higher" (159) | `QAT[0] = HIGHER` in s04 | done |
| 1f | The room's disc behind the hill's apex (164, 168, 170) | `L.ROOM.BOKEH[19]` (1295, 395, r 21) at 341.39 to 341.79: move it or mask; prove S8 to S11 | done: held at rest in S11 (Log) |
| 1g | `L.plate`'s feather and seek history (165, 168) | Deterministic (S8 13.2: 5611 px; S11 20.40: 328 px) | done: the feather's mask replaced by rows (Log, after the restart) |
| 1h | The hosts' end moves (143, 148) | Compare `L.HOSTS.endMoves` with Lesson 6's; say what differs before any change | done: no change (Log) |
| 1i | `chart.js` `MARKS.turn` (158) | To S5's place (1200/292, pulse about 1120/252) so the chart lab page agrees | done (chart.js, lab/kit-src/chart.html, board.json; probe 75/75) |
| 1j | The end card's lockup (169) | The gradient tspan marked for the contrast check | done (grid.js, the lockup Lesson 7 draws, and tease.js's copy; `data-contrast-as`; S14 contrast 20/20) |
| 1k | Seek order on every scene (175) | Frames inside moves, direct vs after t - 0.1 and t - 1/60, before and after; `floatStage.place`'s pure `translate3d` | done (Log; S7's bead rims open) |

### 2. Docs and board tools now

HANDOFFS, STORYBOARD, BUILD-GUIDE and the board tools catch up with what group 1 changes, by exact
replacement, every number from the scenes and tools as they stand. Done: BUILD-GUIDE (the type layer; the float
layer and the card; `L.chapterCard`'s knockout in the marks.js table; `L.room(root, { floor, bokehHold })`),
HANDOFFS (the card's knockout; "A higher note:" from "higher" (64.02); S11's held disc; the plates, 80 %, 12 px, rows
without a mask, twice), STORYBOARD rows 4b, 5f and 6g. The board tools need no change: `board-geom.py` and
`board-sweep.py` already put the turn at 1200/292 and its pulse about (1120, 252); both 0 failures.

### 3. Later, not in this pass (to `KIT-HYGIENE.md`, Lesson 8's first step)

- the six outlines (S3's maker, S9's copy) (148);
- the hook as one unit, an `L.TITLE` maker (146, 148);
- an up-fast exit for the workbench's pieces, a tick's scale, a kicker standing at full, the note leaving the
  slice (148);
- the step-out's 0.12 s fade-in in `L.bands` (157);
- D's local builds (163, 168): a light gliding a pair, the glints, the ring wave, a lit pair fading after its
  sound, the feel light's band, the reading line wiping, the row cut round a card, a tag's sample moving with
  its plate;
- E's local builds (169, 173, 175): `settle()` with its turn, `pass`/`passOf`, `flat()`, `band`, `runOf`,
  `rise`, `ringAt`, the landing squash, the numbers landing in turn, a card's lines fading ahead of its
  outline, the pulse by attribute (`q2G`), `GR.carry`'s start (S12 and S13 each add 14 (1 - u)), a card's
  type alpha apart from its layer alpha (`pracType`);
- E's proof tools in `$S/e-jobs` into `P/tools` (175);
- `clearance.mjs`'s two blind spots (175).

Not this pass: `floorOff` in `merc-shots.py --final` (141, 148): the final run's.

## Log
- 11:40 Baseline stills done (140). Seek order before any change, 63 cases inside moves (`$S/l7-kitpass/seek-cases.txt`,
  results `seek-before.txt`; t direct against t after t - 0.1 and t - 1/60, `tools/seek-order.mjs`): every card
  fails (S4, S6 to S10: 10,150 to 29,097 px), every `floatStage` move tested in S1 to S4 and S7 to S11 fails (586 to
  25,053 px), S8 29.0 (the climb's zoom) 175 px; the type layers mid-push pass (S1, S5, S6, S11: 0 px); S12, S13,
  S14 pass (E's `settle()`). The moves were found by `scan.mjs` (`scan-before.txt`: every card, type and float layer's
  windows of movement, every 1/30 s).
- 1h (end moves): `L.HOSTS.endMoves` is byte for byte Lesson 6's kit function (L.LEAP 0.15 / 0.43, `L.carry`'s 0.1 s
  settle). What differs is Lesson 6's S14 only: it overrode Tavi's carry with the hop's timing (L.HOP 0.12 / 0.41)
  because Lesson 6's final pass made her landing a `hop` (its LEAD-ANSWERS 136 item 6). Lesson 7's pass is a
  `celebrate` (merc/PASSES.md: 543.285, air 543.435 to 543.865 = L.LEAP), so the kit's timing is right for it. No
  change; if the final passes make it a `hop`, S14 takes L.HOP as Lesson 6's did.
- 1b (card layer), tested on S4 with a temporary switch in `L.chapterCard` (`cardtest.mjs`): as built 24,447 /
  27,378 px at 0.4 / 1.0; E's turn added, composited (`settle()`'s way): 27,473 / 26,074 (a scaled layer: the turn
  does not help); no `will-change`: 5,189 / 1,762; no `will-change` and the type laid out again every frame (a dx
  that names the scale, as `L.typeLayer` does): 0 / 0. The title's ink centroid steps by whole pixels in the same
  frames as built and without the hint (154.33 to 153.21 at 0.467 both ways): the composited card was never
  sub-pixel. Decision: the card drops `will-change` and lays its type out again each frame.
- 12:20 Applied: `marks.js` (`$S/l7-kitpass/patch-marks.py`, from the backup): `L.floatStage.place` composited with
  a 0.01 degree turn only while it moves, out of compositing at rest; `L.chapterCard` uncomposited, type laid out
  again each frame, and the knockout option (`card.knock`, `knockEl`, `cutSide`, `inkBoxes`, `alpha`). S6 and S7
  moved onto it (backups `$S/l7-pre-kit/compositions/`). Cards: seek order 0 px at 0.25, 0.4, 1.0 and 1.6 on all six
  (`seek-cards-after.txt`). Lit px (luma > 40) inside the title's ink boxes, the card hidden (`litcard.mjs`):
  before (`litcard-before.txt`) S6 1,665 / 1,215 / 1,230 / 799 at 0.1 / 0.2 / 0.3 / 0.4 and 939 at 1.7, S7 1,536 /
  1,132 / 1,135 / 757 and 874; after (`litcard-after-67.txt`) S6 22 to 56, S7 2 to 31, every frame 0.1 to 1.75
  (S4 66 to 90 after 0.3, S8 5 to 34, S9 18 to 42, S10 11 to 28: unchanged scenes).
- 1c applied (frames.js, `patch-frames.py`): `L.typeLayer` lays its type out with `text-rendering: geometricPrecision`
  always, matrix offsets fractional while the camera moves (its matrix 0.05 s earlier differs) and whole at rest. S11
  push 1 "ng": before one 0.846 px y step at the rest snap (1.417); after no step over 0.14 px. The x residual wanders
  0.2 to 0.38 px in every variant tried (Chromium's glyph placement): reported, not fixed. Rest frames: S6 30.0 differs
  by 799 px (largest 61, anti-aliasing), S11 20.0 0 px. "Geometric only while moving" was tried and rejected (a 0.566
  px step at the move's start). 1e (S4 QAT), 1i (MARKS.turn, chart lab page, board.json regenerated, kit probe chart
  75/75 largest 0.45 px), 1j (`data-contrast-as="#58a6ff"` on the lockup's tspan, no pixel change) applied.
- 1g: the original cases rerun as they were run (S11's batch `4.95,0,20 12.66,13.5,5 20.4,30,0`; S8 `0.2,0.1,0.15
  6.9,0,5 13.2,8,12`), on the kit as found (`oldproj`, the backups) and as changed: 0 px every case, both kits. S8's
  build notes measured 5611 px "with the kit's `will-change` back", a kit state since changed. Not reproduced; the
  plate is not changed (a change would move every plate's pixels with no fault to fix). Cases kept in the 1k rerun.
- 1f: `L.room(root, { bokehHold: [i] })` (lesson.js) holds a disc at its rest alpha while the rig lifts the layer;
  `room.holdBokeh()` called by frames.js after each lift. S11 passes `bokehHold: [19]`. Moving the disc would change
  all fourteen rooms at rest; a mask keeps raster across seeks. Disc 19's own pixels (frame vs the disc hidden,
  `disc.mjs`) at scene 0.30 to 1.00 (film 341.19 to 341.89): before largest 12 rising to 47 levels (0.70 to 0.73),
  sum 8.2k to 44.7k; after largest 8 to 9 every frame (its rest), sum 5.6k to 9.0k (`disc-before-s11.txt`,
  `disc-after-s11.txt`). Only S11's lifted frames change.
- 1k, mid-pass (`seek-mid.txt`, after the cards and `floatStage` fix): still failing S7 12.7 / 13.1 (341 / 18 px), S8
  29.0 (175 px, as before), S11 105.5 / 109.3 (1453 / 2939 px), S14 3.0 (1587 px by at most 4, new: was 0; to check
  in the rerun). S7 12.7 and S11 105.5, 109.3 are float labels pulsing by scale alone (uncomposited, `scale(1.03 to
  1.19)`): Chrome keeps SVG type at the scale it was laid out at. `floatStage.place` now lays its type out again
  whenever the scale changes (a `dx` naming the scale on each text, removed at scale 1; the card's way): S11 105.5 and
  109.3 0 px. S7 12.4, 12.7, 13.1: 18 px by at most 23 at the rims of the range's two beads (x 954 to 963, y 118 to
  128 and 719 to 728; `L.chromeBall`s in room.mid, static, DOM equal): present before the pass (inside the before
  boxes), not the floats; open.
- 1d: measured as a light's own pixels: each frame while lit against the same frame with the light switched off in
  the scene's source (`lightoff.mjs`, `lightoff.sh`, `lightoff-s06.sh`; before from the backups), grey levels over the
  strokes (the critic's lights.py mask: brighter than 50, grown 10 px) in the critic's box, peak frame; and over the
  strokes in the light's own box (where it changes 8 or more). S5's light (local `light()`): an 8 px core of amber
  mixed 55 % toward ink over a 20 px amber halo at 32 % (was 5 px amber over 17 px at 18 %): the runs ("no",
  "siren", "turn,", the stanza's "about") 2.3 to 3.2 -> 5.9 to 8.2 over the hill's box, 13.8 to 19.0 -> 39.9 to 45.2
  over their own; the stanza's "gentle" 0.8 -> 2.1 (own 19.4 -> 46.9); the level top's three ("turned",
  "inside", "only") 0.4 to 0.6 -> 1.0 to 1.4 (a 90 px part of a 1080 px box; own 28.4 to 29.2 -> 66.0 to 67.5).
  S6's nose: the trace's halo at 90 % (was 45 %) and, while a light runs, the arrow at full and 2.2 times its width:
  2.6 / 2.6 / 4.1 -> 8.9 / 8.9 / 8.9 ("through", "sound", "sound's way out"). The same measure on S6's lights that
  passed: the contact 9.8, the tongue's trace 5.1 (the critic's: 7.8 and 21.2 with its stroke change). Crops (before
  left, after right): `$S/l7-kitpass/crops/1d-s06-nose-29.237.jpg`, `1d-s05-hill-26.177.jpg`.
- S14 3.0's 1587 px (seek-mid) is the first case of a fresh run, on the old kit too (`oldproj`: 1587 px first, 0 px
  when the same case runs again; the new kit 0 / 0): not the pass's; the lockup's wipe mask on a cold page.
- 12:40 After stills and seek order after (`after/`, `seek-after.txt`) started. Both had finished before the container
  restart (after/: 140 stills, 10 a scene; seek-after.txt: all 64 cases; typeframes both): not rerun.
- 1k after (`seek-after.txt`, the same 64 cases): every case 0 px but S7 12.7 and 13.1 (18 px, the range beads' rims,
  open, above). Per scene, cases / differing before (largest) / after: S1 5 / 3 (7,197) / 0; S2 3 / 3 (15,782) / 0;
  S3 3 / 3 (11,737) / 0; S4 7 / 7 (27,378) / 0; S5 3 / 0 / 0; S6 5 / 3 (28,383) / 0; S7 5 / 5 (27,948) / 2 (18);
  S8 9 / 8 (29,097) / 0; S9 6 / 6 (18,265) / 0; S10 5 / 5 (13,864) / 0; S11 6 / 2 (9,502) / 0; S12, S13, S14 0 / 0.
- 1c per frame (`typeframes.mjs`, every L.typeLayer's offset every 1/60 s, the old kit via `KP_ROOT=oldproj` against
  the new; `typeframes-before.txt`, `-after.txt`): S1, S6, S8, S11 were already fractional while moving and whole at
  rest through their local code, and are unchanged (S1 147 of 149 moving frames fractional, 2641 of 2641 rest
  frames whole; S6 430/432, 3245/3247; S8 489/491, 3480/3483; S11 227/230, 6393/6398); S5 changes: before a 0.402 px
  step at 13.333 (a rest frame mid-move, 1526 of 1529 whole), after 1511 of 1531 rest frames whole (the other 20 in the
  ease's last 0.05 s, still drawn as moving, within 0.001 px of whole) and the largest step where a move starts or
  ends 0.001 px; S2 (the title's zoom) fractional on all 215 frames, both; S7, S9, S10's
  layers never move. The steps of 0.40 to 0.48 px at S6 19.217, S8 34.533, S11 50.967 are the rest's rounding where a
  move starts, the same before and after.
- After the restart (11 December): the after stills compared (`cmp-after.txt`: 140 stills, 65 differ); the 75 that
  match were deleted after their pixel hashes were kept (`hashes.txt`); crops of the 65 in `crops/regress/` (before,
  after, the difference scaled to its largest). Each class tested on Chromium frames reached directly and after the
  earlier stills of the set, on the old kit (`KP_ROOT=oldproj`) and the new (`hist.mjs`, `/dev/shm`): S5's last frame
  (32.683) differed by 1,989 px (at most 2 levels) at "never the whole range"'s plate in the new kit after history,
  not directly and not on the old kit: 1g's fault, the plate's feather mask painted again in part (the type layer
  now lays its type out every frame). Fix (marks.js `L.label`'s plate): no mask; the up-and-down ramp is rows of the
  fill at the ramp's alpha, 0.25 unit each, crisp-edged, abutting at 0.01 unit, running 2 units past each end where
  the fill is 0. S5 32.683 after history: 0 px. Against the old kit, directly: 4,655 px, 4,532 of them by 1 level,
  13 by 3 to 12 (glyph edge pixels of "middle" and "volume" on their plates). Moving the mask to the plate's own box
  was tried first: worse (5,459 px by up to 12 directly, still 3,036 px with history). The plates' scenes (S5, S6,
  S8, S10, S11) are rendered again into `after2/`.
- Clearance (`clearance.sh`, all fourteen; reports in `$S/l7-kitpass/clearance/`, the scenes' own restored in
  `lab/<id>/`): 0 failures in every scene.
- after2 (S5, S6, S8, S10, S11 rendered again after 1g's rows; `cmp-after2.txt`, hashes appended to `hashes.txt`,
  crops `crops/regress2/`): 50 stills, 23 equal to the base (deleted), 27 differ. Changes against after1, all 1g:
  S6 0.0 (S5's last frame carried over) and S5 32.683: the same 4,655 px (4,532 by 1 level, 110 by 2, 13 by 3 to 12
  at glyph edges on the plates); S5 26.567, 30.65: the lights (1d) plus the plates; S8 12.417 (19,478 px, at most 2)
  and 37.267 (13,555, at most 3): the plates' feathers; S10 6.167 to 32.85 (1,892 to 2,351 px, 1 or 2 levels, the
  plate behind "ng", and 6 edge pixels of its "g" up to 13 at 6.167); S11 0 to 62.133 (1,892 to 10,073 px, mostly 1
  level; at 6.9 one pixel row of "easy low note" (y 630) and the stems at x 1056 and 1090, 35 px by 16 to 56; at
  48.333 the edges of "octave up", 5 px by 16 to 50). Each was tested directly and after its earlier stills on both
  kits (`hist.mjs`): the old kit directly against the new directly gives the same counts as base against after2, and
  each kit's own direct and history frames are equal (S11 48.333's old kit differed by 328 px with history: the
  1g fault the rows remove). So these are deterministic changes of the plate fix, not history: the feather drawn as
  rows instead of a mask (1 to 3 levels), and the text over a plate rasterised again without the mask under it (a
  pixel row or edge pixels, the glyphs' geometry unchanged). The after1 stills of these scenes were superseded and
  deleted (their hashes are kept); `base2/`'s S6 0.0 (an old-kit render equal to the base's hash) is kept as its base.
  The final comparison: 140 stills, 66 differ (after1's 39 outside these scenes, after2's 27).
- S14's ten stills (the lockup's "Pitch", 1,283 to 1,579 px, at most 4 levels): S14 rendered again today through
  the same snapshot, once on the old kit (`KP_ROOT`-style project on `$S/l7-pre-kit/`) and once on the new: the two
  are equal to 0 px on all ten and equal to after1's hashes; neither equals the base. Not the pass's (1j's
  `data-contrast-as` and `color` change nothing drawn): the base's S14 was drawn differently on 4 December.
- Seek order again on the plates' scenes after 1g's rows (`seek-after2.txt`): S5, S6, S8, S10, S11's 28 cases and
  1g's own two (S8 13.2 after 8 and 12, was 5,611 px; S11 20.4 after 30 and 0, was 328 px): all 30 at 0 px.
- Film checks: clock-lint silent on all fourteen; `merc-tags.py <id> --check` 4 tags, 0 stale, 0 problems on all
  fourteen; `board-geom.py --tight` 64 stills, 72 moves and pulses, 0 failures (least 12.0 px); `board-sweep.py`
  141 landings, 0 failures. Root check, clips (restarted once for the seven windows after S4 0), probes, contrast:
  running.
- Clips (`clips.sh`, 30 fps, each changed window; the first run and its restart each stopped after one window
  because the lab render read the loop's input: fixed with `< /dev/null`, the other six then ran; the scenes' own
  clips restored and checked byte for byte). The critic's holds (hosts masked), total / runs of 0.4 s or more
  inside a line: S4 0 +2 0.1 s / 0; S4 4.0 +2 1.0 s / 0.7 s (64.64 to 65.34 in b6, "note, what are your"); S5 15.0
  +16 2.0 s of 15.9 / 0; S6 0 +2 0.1 / 0; S6 28.5 +1.5 0.0 / 0; S6 46.0 +3 0.2 / 0; S7 0 +2 0.1 / 0; S11 0 +1.8
  0.3 / 0. No final hold anywhere. measure.py (hosts in): at most 0.4 s inside the film, longest 0.1 s in every
  window. S4's run checked on the old kit (the same clip from `oldproj`): 1.0 s in all and 0.6 s at 64.64 to
  65.24, so the run was there before; 1e makes it 0.1 s longer (before, "A higher note:" lit with "what" from 65.06
  and the two together passed the threshold at 65.24; now it lit at 64.02). Not fixed: the line holds still
  between "higher" and "what" with the hosts masked; the hosts move through it.
- Root check: 0 errors, 0 warnings, 1 info (S13's practise card's two lines at 530.17, as before); contrast 55/55.
- Probe (`probe-all.sh`, `lab/s08-middle/probe.mjs` on all fourteen at the regression times; `probe.txt`): no page
  error; each scene one console 404 (a resource the probe's server does not serve); S8's `checks.js` 53 rows, 10
  ok, 5 FAIL ("top dot (24) cx" at times that are not its fill's), S9's 10 rows of values. S8 and S9 run on the
  old kit give the same output line for line (`probe-old-s08.txt`, `-s09.txt`): none of it is the pass's.
- Contrast (`contrast.sh`, `hyperframes check lab/<id>/proj` at five settled times; `contrast.txt`): S4 25/25, S5
  40/40, S6 47/47, S7 30/30, S8 64/64, S10 34/34, S11 46/46 pass; each 0 errors, 1 or 2 lint warnings of the lab
  project. S14 failed: "Pitch" still 1.2:1 at all five. 1j had marked tease.js's lockup, which Lesson 7 does not
  load: the lockup it draws is grid.js's copy (`scripts.txt`). Marked there the same way (grid.js backed up in
  `$S/l7-pre-kit/lib/`); S14 again: 20/20 pass, 0 errors, 1 lint warning (`duplicate_media_discovery_risk`, the
  lab project's two host videos); S14's ten stills again equal after1's hashes (no pixel change).
- Kit probe (`lab/kit-src/prove.sh chart probe`, the plate changed): 75/75, largest 0.45 px, 0 console messages.
- Clearance is not run again after 1g's rows or the lockup's mark: `clearance.mjs` takes fill-only rects as ground (the
  rows are fill-only rects inside the plate's own box), and a CSS colour on a tspan moves nothing. The fourteen
  clearance runs above stand.
- Cleanup: S8 to S14's lab projects restored from `$S/l7-pre-kit/projs/` (byte for byte; S1 to S7 had none, and
  the pass left none); the scenes' own clips restored and checked; `/dev/shm/kitpass-*` cleared; the pass's
  `clips-masked.csv` (holds.py writes it to the working directory) removed from P; `$S/l7-kitpass/` 137 MB
  (the base and after stills that differ, their crops, logs, hashes, tools). KIT-HYGIENE gains the two `L.lockup`
  copies under 23. Pass finished; handed back.
