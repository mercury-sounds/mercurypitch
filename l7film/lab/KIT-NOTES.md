# Lesson 7's kit step: notes (kept current; resume from here)

Brief: `$S/briefs/l7-kit.md`. S = the scratchpad, P7 = `$S/l7film`. Lab pages are written in
`lab/kit-src/<name>.html` (Lesson 6's pattern; `tools/lab.mjs kit:<name>`), and each page's stills,
clips and proofs land in `lab/kit-<name>/`.

Disk (3 December): P7 was 72 MB at the start and is 115 MB at the end; this step added 43 MB, all of it `lab/`
(the room page's 41 s clip is 15 MB of that). 2.5 GB is free on the shared disk, as at the start. Budget: 400 MB.

## Status

- [x] Step 1: KIT-HYGIENE 1 to 14 (the table below).
- [x] Step 2: `L.FRAMES`, `L.MOVES`; every push and pull parts the layers (`frames.js`; `lab/kit-src/room.html`).
- [x] Step 3: the new modules, each on a lab page (the second table).
- [x] Step 4: `BUILD-GUIDE.md`.
- [x] `index.html` regenerated (`MIX=voice python3 -I tools/gen-root.py`): it loads this film's kit from
      `assets/lib/scripts.txt`. `assets/scenes.js` and the fourteen placeholders came out unchanged.
- [x] `tools/CHANGES.md`: the kit step's entry.

**Every proof number is in `lab/kit-probe/PROOFS.md`** (one row a page, written by
`python3 -I lab/kit-src/summary.py` from the files each proof wrote; its last section lists any proof older
than the page or the kit file it proves). The rows behind it: `lab/kit-probe/RESULTS.md` (every box against the
board), `lab/kit-probe/SEEK.md`, `lab/kit-<name>/CLEARANCE.md`, `lab/kit-<name>/measure-*/summary.md`,
`lab/kit-<name>/contrast.json`, `lab/kit-frame0/COMPARE.md`, `lab/kit-probe/TITLE.md`.

**The state at the hand-back.** After the last change to the kit that can alter a picture, every page's probe,
seek order, clearance and `check` were run once more on the final files (14:31 to 14:46), and the six early pages'
clips (column, slice, chart, bench, range, gauge) were rendered again; the room page's clip is from the same hour.
Nine clips are older than a kit file (PROOFS.md lists them): bands, guide, turn, cards and folds. What changed
after them changes no picture in them: the room's layers were given a compositing hint (`lesson.js`, 14:01),
`L.roomCut` reads its opacity from t alone (`frames.js`, 13:59; no clip crosses the cut), the doctor lines'
underlines lost a `data-own` attribute (`turn.js`, 14:06), `L.beliefRow` gained two options with the old
behaviour as their default (`mixup.js`, 14:06; the cards page's clips are later), the column's lines group got a
class name (`column.js`, 14:12), and the cut's rows got a second name (`recap.js`, 14:24). `hyperframes check`
on the film's root (the fourteen placeholders with this kit loaded): lint 0 errors, layout 0 errors, contrast
10 of 10.

To run a page's proofs again: `bash lab/kit-src/prove.sh <name> [probe seek clear clip check]` from P7 (each step
goes through the heavy helper; a page takes one to four minutes, most of it the clip).

## Hygiene items: where each went and what proves it

| Item | In the kit | Proved on |
| - | - | - |
| 1 `data-own` as `L.para`'s default | `marks.js` `L.para(..., { own = 'para' })` (moved from `turn.js`) | `turn`, `cards`: clearance 0 failures with each paragraph one unit |
| 2 the lit guide row | `guide.js` `gd.draw({ litRow: { j, a } })` | `guide` probe rows |
| 3 the voice-line switch | `guide.js` `gd.draw({ labels: { swap: { t, t0, to } } })` (alpha only, `L.swap`) | `guide` probe rows, clearance |
| 4 the path riding the gliding rows | `guide.js` `gd.draw({ rect })`; `recap.js` `L.RECAP.toCut(u)` gives the rect | `guide` (the rise onto the cut's rows), `cards` (the glide) |
| 5 the joined figures | `board.js` (`FIG_K` 1.1 about the top edge, the joining line); not loaded by this film | `legacy` |
| 6 the per-layer push rig | `frames.js` `L.RATES`, `L.ZOOM`, `L.frameRig(room, { rates })`, the floor about y 840; `L.SLOW_*` retired | `room`: every move's layer scales, the floor's line on y 840, each push's slowest corner; its whole clip |
| 7 the cut's lines in `L.RECAP` | `recap.js` `L.RECAP.CUT { a, rows, x0, x1 }` (`CUT_ROWS` too), `toCut`, `glide` | `guide` and `cards`: the 25 lines on the same whole rows both sides |
| 8 part lighting | `marks.js` `L.parts`, `label.parts([...])`, `L.para` lines as arrays | `turn` (the doctor lines, the reading line), `cards` (the answer, her summary) |
| 9 `data-clear-skip` on the cut's ghosts | `frames.js` `L.roomCut` | `guide`, `cards`, `room` clearance |
| 10 `L.typeLayer` lays out again | `frames.js` `typeLayer.draw(t, cam)` writes the `dx` | seek order 0 px on every page with a push and world type |
| 11 a faded line out of the paint | `lesson.js` `L.show`, `L.showDiv` (alpha, and `visibility: hidden` at 0: `display: none` would stop a hidden text measuring), used by every module; `tune.js` uses it for a line at alpha 0 | seek order 0 px on every page; `legacy` |
| 12 the ghost line's cut | `tune.js` `ghostPath`: each segment 20 units short at both ends; no mask, no clip | `legacy` |
| 13 frame 0's look | `column.js` `L.COLUMN.LOOK0`, `co.draw({ look })` | `lab/kit-frame0/COMPARE.md`: the DOM 0.00 px from Lesson 6's last tease frame; the column's pixels within 4 levels |
| 14 `L.folds` with `stretch` | `folds.js` (Lesson 5's, with `stretch`, `fastFrom`, `outlineLit`) | `folds` |

Also done from "Also found, not moved": `L.FRAMES` holds this film's eight framings only.

## Modules and their lab pages

| Module (file) | Page | Clip (60 fps) |
| - | - | - |
| `L.column` (`column.js`) | `column` | the push to F-col and the change to lines |
| `L.slice`, `L.nineOf24` (`slice.js`) | `slice` | the lift and the slide |
| `L.rangeChart`, `L.siren`, `L.keepFill` (`chart.js`) | `chart` | the siren's sweep |
| `L.key`, `L.workbench`, `L.lips`, `L.sideView`, `L.sample` (`bench.js`) | `bench` | the workbench growing |
| `L.rangeBracket` (`range.js`) | `range` | the drift |
| `L.pushGauge` (`gauge.js`) | `gauge` | the climb |
| `L.bands`, `L.singers` (`bands.js`) | `bands` | the outlines stepping out; the bar parting |
| `L.guide` (`guide.js`) | `guide` | the head between hills; the viewer's sweep at F-sing |
| `L.TURN`, `L.careCard`, `L.feelBlock` (`turn.js`) | `turn` | the six rings; the reading line |
| `L.MIXUP`, `L.mixupCard`, `L.beliefRow` (`mixup.js`); `L.RECAP`, `L.panel`, `L.glyph`, `L.restCard`, `L.practiseCard` (`recap.js`); `L.GRID`, `L.grid`, `L.lockup` (`grid.js`) | `cards` | the carry; the shrink |
| `L.folds` (`folds.js`) | `folds` | the stretch |
| `L.FRAMES`, `L.MOVES`, `L.frameRig`, `L.roomCut`, `L.typeLayer` (`frames.js`); `L.HOSTS.slideOutRight` (`hosts.js`) | `room` | the whole page: every move at its own length |
| `L.TITLE` (`lesson.js`) | none: `lab/kit-probe/TITLE.md` (numbers only) | none |
| `L.noteBead`, `L.show` (`lesson.js`); `L.plate`, `L.parts`, `L.para`, `L.termChip`, `L.hatchD` (`marks.js`) | used on the pages above | - |

## Found on the way (each is in BUILD-GUIDE.md too)

- **Seek order.** Chromium keeps a soft layer in a compositing layer of its own once it has been faded or moved
  over, so a later frame differed by 1 to 8 levels by the frames before it, with the DOM identical
  (`lab/kit-src/seekdom.mjs`). Fixed in the kit: the room's back, far, under and near layers are composited from
  the first frame (`will-change: opacity`), and `L.roomCut` sets its layers from t alone. After it, every seek
  case on every page is 0 px.
- **`L.measure`** reads ink at 8 times the size (Inter at its own size, for its optical size) and kerns as the
  page's text (`fontKerning = 'normal'`): the canvas's whole-pixel ink read "push" 12.0 px over the gauge's bar
  (12.7, the board's), and its default kerning read "Singer A" 1 px wide.
- **No new masks**: the keep-out round the hosts is a gradient a line (`L.keepFill`); the hatch is a path
  (`L.hatchD`) and a zone for the clearance tool (`data-clear-zone`); type on a pill, a chip, a term's chip, the
  workbench or a card is on its own ground (`data-plate`). The series' older masks stay (the room's staves and
  floor sheen, on every page, and the lockup's wipe on `cards`: 0 px by seek order; a host's reflection and the
  title's staff, as Lesson 6's film has them, are on no kit page), and
  so does `L.guess`'s (Lesson 6's dashed path; on no kit page: this film's dashed guesses are `L.beliefRow`'s,
  a clip path).
- **11g's merge** (group D): the two voices' labels leave in the merge's first 0.2 s, before the viewer's pair
  comes up through "Tavi: an octave up"; a cross-fade in place fails clearance.

## Where the kit differs from the board's words (for the director)

1. The bracket's three ticks are 12 px (`tools/board-geom.py`: 678 to 690); HANDOFFS' prose says 10.
2. The lip trill's key sample: five dashes of 16.4 px and four gaps of 9.5 px fill its 120 px; HANDOFFS' 15.6
   and 9 make 114.
3. The slice at rest in the hatch: its frame's top at world y 288 (176.4 on screen at F-col), six lines up and
   the lift's 6 px; HANDOFFS' y 294 (184) leaves the lift out.
4. The foot-end hatch's fade round Tavi at F-listen is one radial fade about the body's nearest corner, not a
   fade round the whole box; the lines use exact gradients.
5. The practise card's glyph: the last dot's edge is at x 302 (the board's 298 is its centre).
6. The lockup's art is 378 px wide in its 454 px box (x 124.6 to 497.4), as in Lessons 5 and 6.
7. "Her check" stands within 2.5 px of the board's r 11 circle (the check's own shape).
8. The board's `p2` ease is quadratic; the kit's `power2.inOut` is GSAP's (cubic). The ends agree; mid-move
   places differ by a few px, and the probe compares moves at their ends and at the board's stills.
9. The note's flight in stands at (927, 569) at the S1 to S2 cut, 3 px from HANDOFFS' provisional (926, 566): it
   lands on the title's bead under the title's 4 % zoom. The flight out stands at (490, 613), the board's.
10. The hosts are stand-in boxes on every page (no pass is rendered yet): the slide out to the right is proved
    by its numbers (Tavi 360 px in 0.45 s, Merc 800 px in 0.60 s, never closer than 510 px while she is on
    screen; both out of frame at 0.60 s), not by a host's pixels.
11. Frame 0 is compared with Lesson 6's scene as it stands in its project (`s13-next` seeked to its last tease
    frame), not with a frame of its final render; the bracket's label is in this film's type layer, so its
    glyph edges differ by anti-aliasing.
12. The stills are JPEGs taken by the probe in Chromium (Playwright) at each checkpoint, not `hyperframes
    snapshot` PNGs: they are looked at, and the measuring is done on the DOM. No `WIDTHS.md`: the probe's type
    rows compare every measured string's ink box with the board's.

## Left for later steps

- The hosts' passes (the Merc step) and `assets/merc/roots.js` (off in `scripts.txt`).
- `L.TITLE`'s two flights on a rendered still (group A's first lab).
- HANDOFFS § Provisional values: the colour gate, the phone-width reading of the three strokes, the plates: each
  needs a scene's still.

## Fix round 01 (brief `$S/briefs/l7-kit-fix-01.md`; LEAD-ANSWERS 108 to 119), 3 December

Backups of every file this round changed, as it stood: `$S/tmp/l7-fix01/tools-old/` (kit modules, lab pages,
tools), `$S/tmp/l7-fix01/HANDOFFS.pre-fix01.md`, `$S/tmp/l7-fix01/BUILD-GUIDE.pre-fix01.md`. The hosts' half of
the round (the shots, the queue, the joins) is in `merc/NOTES.md` § Fix round 01.

| Call | What | State |
| - | - | - |
| 109 | `bench.js`: one drawings group scales with the panel about its lower-right corner (1 + u), grown = small at twice the size (`L.BENCH.big`), strokes 3 to 4.5 px with it (`zoom`); the type comes and goes on its own once landed; new `draw` options (`lips`, `side`, `lipsR`, `brrr`, `b13`, `b14`, `q`); `b13`'s type x 1220 to 1236; `b14`: the lips come back at the side view's right, "partly closed" over the two (1232, 340). `tools/board-geom.py` holds the kit's numbers (HANDOFFS' prose is the lead's). `tools/clearance.mjs`: a plate's type against its own outline, and the drawings of an outline marked `data-outline` (the workbench) held inside it | done; bench probe 86/86, clearance 0 failures (33 own-outline rows, least 15.5 px), seek 0 px, check 0 errors 36/36 contrast, clip 1.8 to 5.2 s 0.0 s holds. The new tool on the OLD bench: 6 failures (side view 117.9 px outside, "as in “sing”" 36.6 px) |
| 111 | `hosts.js`: moves carry `lift` over `air`; `L.HOSTS.hops(at1, at2, size)` with `L.HOSTS.hopLift(size)` = 120 - 0.2016 x 0.4353 x size (93.7 px at 300); new lab page `hops` on the rendered S12 chunk (no dotted arc: its `dots` light slot is 0) | done; see below for the hops page's numbers |
| 112 | `BUILD-GUIDE.md`: the passes and `roots.js` are in, PASSES.md named, stand-in instructions gone; the skeleton builds both gates with their reflection tags and passes both boxes to `keep` | done |
| 114 | `bands.js` `L.SINGERS.SPAN` 0.5: each bracketed span filled in its bar, drawn with its bracket; measured on the 9i still: 3.35:1 (A) and 3.42:1 (B) against the bar's own fill (45 % read 2.99:1); HANDOFFS § Chapter 5 records it | done; bands probe 63/63, clearance 0, seek 0, check 0 errors 28/28 |
| 115 | `folds.js`: the strokes (and their widths) scale with the growing ring about the drawing's centre | done; folds probe 22/22 (the grow's three checks: 0 px past the ring's inner edge), clearance 0, seek 0, check 0 errors 8/8, grow clip 0 to 1.4 s 0.0 s holds |
| 116 | the key's trill sample on the path's dash (15 x 5.2 px, 14 gaps of 3 px); "turns round here" baseline 274 to 234 (HANDOFFS, `chart.js`, `board-geom.py`: its plate 12.6 px over the band's top edge); `hosts.js` comments; the guide lab's two lit-row stills dropped ("Merc: lower" cannot stand on a band: this film's guide has none) | done; chart probe 78/78, clearance 0, seek 0, check 0 errors 24/24; guide probe 61/61; board-geom.py --tight 0 failures |
| 108 | `lab/kit-frame0/`: frame 0 with the hosts against Lesson 6's draft 03 at 524.60 (`frame0.mjs`, `frame0.py`; COMPARE.md § The hosts, crops `l6-hosts.jpg`, `l7-hosts.jpg`) | done: Merc's body box (1219, 662, 1359, 847) against (1219, 662, 1358, 844), 3 px; his eyes +17.9 px right of his centre in both; Tavi's box 1 px off, her eyes -17.3 against -17.2 (left) |

The hops page (`lab/kit-src/hops.html`): clearance 0 failures, seek 0 px, check 0 errors (1 warning: the pass and its
reflection share a source, the series' pattern), clip 0 to 2 s at 60 fps, 0.0 s holds. The apex: the scene's arc
93.7 px plus the renderer's root 26.3 = 120 px at the feet; the body's top rises 139 px in the clip (frame 40, 0.667 s:
y 666 to 527; the renderer stretches him in the air). The probe's landing check was first set at 0.95, inside the
landing's settle; moved to 1.05: the rerun passes 9/9 (the feet at 700.0 and 1290.0, on y 840; the speed a constant
1282.6 px a second, 590 / 0.46). Only the probe's checks changed after the seek, clearance, check and clip runs.

Done after the table: the root's `check` (lint 0, layout 0, contrast 10/10); `lab/kit-probe/PROOFS.md` regenerated
(`python3 -I lab/kit-src/summary.py`, `hops` added to its pages): 1056 of 1056 probe rows pass. Pages this round did
not touch (column, slice, range, gauge, turn, cards, room, legacy) are listed there as older than the changed kit
files: their modules did not change, and the corrected clearance tool was not run on them (it is a stricter tool,
not a changed picture). tools/CHANGES.md has the round's entry. Nothing of the kit side is left.

## Fix round 02 (brief `$S/briefs/l7-kit-fix-02.md`; LEAD-ANSWERS 120 to 140), 3 December

Backups of every file this round changes, as it stood: `$S/tmp/l7-fix02/` (`kit-old/` the kit modules and lab
sources, `tools-old/`, HANDOFFS, BUILD-GUIDE). The hosts' half (the floor light's renders) is in `merc/NOTES.md`
§ Fix round 02.

| Call | What | State |
| - | - | - |
| 128 | the floor light: way (b); `hosts.js` L.HOSTS.floorLight on the chunk's `floor.off` frames; lab `hops`, `leaps`; `lab/kit-floor/strip.png` | done (numbers in merc/NOTES.md) |
| 129 | the hops' carry: linear over the air, ends at touchdown (`L.HOSTS.hops`) | done: hops probe, feet 257.5 a quarter in, 1439 px/s, 700 at touchdown and at 1.05 |
| 135 | hops lab first draw (`L.afterFonts(() => draw(tl.time()))`), clip re-rendered; every page's frame 0 | done: the hops clip's frame 0 drawn. The other pages: bands, folds, room, leaps from their clips at 0; column, slice, chart, bench, range, gauge, guide, turn, cards, legacy each rendered 0 to 0.05 s at 60 fps (`lab.mjs --clip --from=0 --len=0.05`, the clips deleted after): frame 0 carries the same marks as frames 1 and 2 on every page (sampled marks within 2; the 81 to 88 px that differ are the lab note's clock). Only `hops` has video, the cause of its bare frame 0 |
| 130 | b13: lips leave with "brrr", the grow carries nothing, the side view draws on grown (`bench.js` sideOn, tongueOn) | done: bench probe 94/94, seek 4 cases 0 px, clearance 0 (least 15.5 inside the panel), check 0 errors 36/36, clips 1.6+2.8 and 5.3+3.7 0.0 s holds |
| 131 | L.BENCH.PIVOT (1732, 764) from the boxes; side view 792-1192, lips 1248-1608, y 310-610; b13 type x 1204; "partly closed" 1200/660; board-geom.py, HANDOFFS § The workbench | done (same proofs as 130); board-geom.py 0 failures |
| 132 | `bands.js` ROWS: 27 rows 14 px on the 18 px pitch, 10 %; spans fill their own rows at 50 %; HANDOFFS § The singers | done: bands probe 70/70, seek 0, clearance 0, check 28/28, clips; span contrast 3.34:1 (A), 3.38:1 (B) against the unlit rows; `lab/kit-bands/rows-beside-column.png` |
| 133 | `frames.js` L.MOVES 'slow zoom to F-...', comments; lab chart, room, gauge comments; board-sweep.py names | done |
| 134 | PASSES § Placing's roots.js line (merc-passes.py), hosts.js line 61, board-geom.py's stale comment | done |
| 136 | leave on "a" 94.95-95.25 and "siren" 95.12-95.42; the hatched ends' light moved to "range." 97.195-97.945 (else a 0.59 s hold); board-sweep.py, board-geom.py 5e, HANDOFFS, chart lab | done: board-sweep 0 failures (1 hold 0.49 s), chart probe 75/75, seek 0, clearance 0, check 22/22 |
| 139 | corrected clearance on column, slice, range, gauge, turn, cards, room, legacy | done, nothing to fix: 0 failures, 0 stills, 0 errors on all eight (frames 842, 1053, 973, 1201, 1981, 2376, 2490, 242); the closest pairs "push" to the gauge's path 12.68 px (gauge, room) and "middle" to the slice 12.97 px (slice, cards) |

`lab/kit-probe/PROOFS.md` regenerated at the end (`summary.py`, which now lists `leaps`): every page's probe, seek,
clearance, clips and check pass. Its "older than" list flags proofs run before this round's four kit files
(`hosts.js`, `bench.js`, `bands.js`, `frames.js`). None needs a re-run: `frames.js` changed only `L.MOVES`' names
and comments (no code reads a move by its name); `hosts.js`' new code runs only for a chunk with a `floor` table
(the leaps' and hops', proved on `hops` and `leaps`) and its hops' carry only on `hops`; `bench.js` and `bands.js`
are drawn only by `bench` and `bands`, both re-proved. The eight pages of call 139 re-ran clearance after all four.
`lab/kit-bench/clip-1.80.mp4` is fix round 01's b13 clip, superseded by `clip-1.60.mp4`.

The stills of 9e and 9i beside the column: `lab/kit-bands/rows-beside-column.png`.

## Group A's fix pass: two kit changes (brief `$S/briefs/l7-fix-A-01.md`; LEAD-ANSWERS 150, items 2 and 5), 3 December

Made before any scene work, since groups B and C render on the same kit. Backups of both files as they stood:
`$S/tmp/l7-fixA01/kit-old/`.

| Call | What | Proof |
| - | - | - |
| 150.2 | `folds.js` L.FOLDS.SHIMMER: `rate` 18 to 6, `fast` 27 to 9 (only those two numbers, and the header). The phase still runs on unbroken across `fastFrom` (6 T, plus 3 for each second after it). The film's rule: every drawn flicker samples cleanly at 30 and 60 fps, at most 9 a second. S4 and S5 change together (both draw the folds from film time) | probe folds 22/22; `lab/kit-folds/clip-2.20.mp4` (60 fps) re-rendered, measure.py 0.0 s of holds. The gap on the row y 560, frame by frame: 6.01 Hz (FFT) before 4.6 and 8.99 Hz after, at 60 fps and on every other frame alike; its peak-to-peak 9.8 to 10.2 px in every third of a second (no beat) |
| 150.5 | `slice.js`: the gold frame now drawn under the beads (it was over them), and each bead on a ground-coloured disc `L.SLICE.KEY` (2) px past its scaled edge (`sl.el.keys`, `data-clear-skip`, its alpha the bead's), so the frame's edges on n 7 and n 16 no longer cut the four beads there in half. The thread and the run of light stay under the frame, as before; the keyline also trims 2 px of thread at each bead's edge. S1, S8 and S12 get it | probe slice 113/113 (largest 0.45 px); stills `lab/kit-slice/still-*.jpg` re-rendered and looked at: every bead whole over the frame at 7.5 (closed), 8.4 (1g), 10.0 (at rest in the hatch), 16.2 (P4) and 17.0 (PR) |

## Group B's fix pass: three kit changes (brief `$S/briefs/l7-fix-B-01.md`; LEAD-ANSWERS 151, items 1, 5 and 11), 4 December

Made before any scene work, since groups A and C render on the same kit. Backups of the three files and the lab
pages as they stood: `$S/tmp/l7-fixB01/kit-old/`.

| Call | What | Proof |
| - | - | - |
| 151.1 | `range.js` the drift's schedule only: `TOP` [25.3, 50.6, 25.3, 0, -50.6, 0, -25.3, 0], `FOOT` [25.3, 50.6, 25.3, 0, -25.3, -50.6, 0, 0], `LAG` { top: 0, foot: 0.5 } (new). Five visits move both ends the same way (up one, up two, up one, the foot down one with the top still, the foot down two with the top home), two part them (the top down two while the foot is down one: the range shrinks; the top home while the foot is down two: it grows); no visit mirrors another. Each end's ghost ticks follow its own schedule (the ticks build below both ends first, never as a symmetric ladder). The foot is home at t0 + 8.65, the top at t0 + 9.35; the settle stays at t0 + 9.6, so the last frame is as it was | `lab/kit-range/`: probe 51/51, seek 0 (3 cases), clearance 0 failures (least 12.8 px, inside its own outline), clip-5.20 0.0 s holds, check 0 errors, contrast 20/20; stills 6.00, 9.40, 12.00 and 16.00 looked at (both ends moving up together; the range shrinking with ticks above the top and below the foot; both home, eight ticks) |
| 151.5 | `marks.js` `L.plate`'s edge only: `L.PLATE.feather` 7; past the 4 px pad the plate's ground (92 %) fades to nothing over 7 px, by a horizontal `userSpaceOnUse` gradient (both ends) and a vertical gradient mask, so the hatch reads as passing behind it. A label without `feather` draws as before | `lab/kit-chart/`: probe 75/75, seek 0 (3 cases), clearance 0 failures, check 0 errors and contrast 22/22 at 2.2, 12.3, 14.6, 16, 21.5; stills 12.30 and 14.60 looked at: the hatch fades in under both plates' edges |
| 151.11 | `bench.js` `TRILL_HZ` 7.5 (was 27): the gap's shimmer and the side ticks, which now flicker at the same rate (they were at twice it, from an absolute sine) | `lab/kit-bench/`: probe 94/94, seek 0 (4 cases), clearance 0 failures (least 15.5 px), clips 1.60 and 5.30 at 60 fps with 0.0 s holds |

For the kit pass: `chart.js` `MARKS.turn` still has the old place for "turns round here" (1144/234, on a plate);
S5 now draws it at (1200, 292) with no plate and ticks on its bracket (151, item 4), and the chart lab page still
shows the old one.


## Group C's fix pass: one kit change (brief `$S/briefs/l7-fix-C-01.md`; LEAD-ANSWERS 157, items 3 and 6), 4 December

`bands.js` as it stood: `lab/s09-types/fix01/bands.js.orig`; the diff: `lab/s09-types/fix01/bands.diff`.

| Call | What | Proof |
| - | - | - |
| 157.3, 157.6 | `bands.js`: `FILL` 0.08 (was 0.025); `LIT_FILL` 0.2 (new), a lit band lights its fill, its sides stay chrome; each pair's shared rows shaded inside each band's own column at `OVERLAP` 10 %, feathered `OVER_FEATHER` 12 px (new), never across the gap (`el.overlaps[k]` is a group of two rects); `open` by default by the first 10 % of the way out (no closed box through a landed band); the names ride the top's `stretch` | the kit's `bands` lab (`lab/kit-src/bands.html`, `lab/s09-types/fix01/kit-prove.log`): probe 70/70, largest 0.45 px, 0 console messages; clearance 0 failures over 1381 frames. S3's stills at 57.9 and 58.6 re-proved after group A's last pass (`lab/s09-types/fix01/s03/t7.79.png`, `t8.49.png`): unchanged in form, as S3 reads only `SOFT` and `SIDE`. S10 (group D) draws with it: S10's frame 0 against S9's last frame, both on this kit, outside the hosts: largest 9 levels, 2 px over 8, 0 over 24; the bands and names: largest 8 levels, 0 px over 8 (`lab/s09-types/fix01/cut/`, `cut-s10/`; LEAD-ANSWERS 163) |

## Group B's fix pass 02: one kit change (brief `$S/briefs/l7-fix-B-02.md`; LEAD-ANSWERS 158, item 4), 4 December

`marks.js` as it stood: `$S/tmp/l7-fixB02/old/marks.js`; the diff: `$S/tmp/l7-fixB02/kit-marks.diff`.

| Call | What | Proof |
| - | - | - |
| 158.4 | `L.PLATE` `{ pad: 4, a: 0.80, feather: 12 }` (was `a: 0.92, feather: 7`): the ground at 80 % and the edge feathered over 12 px, so the hatch reads through its edge and no slab stands over it while the ends light | `lab/kit-src/prove.sh chart probe clear check`: probe 75/75 (largest 0.45 px), clearance 0 failures over 1382 frames, contrast 22 of 22 at 2.2, 12.3, 14.6, 16 and 21.5 (stills `lab/kit-chart/still-12.30.jpg`, `still-14.60.jpg`); S5's plate over the lit hatch (97.2 to 97.9): `lab/s05-siren/plate-ends-lit.png`, S5's contrast 19 of 19 at 17.83, 24.03, 24.43 and 24.90 |


## Lesson 7's kit pass (brief `$S/briefs/l7-kit-pass.md`; LEAD-ANSWERS 143 to 175), 4 December

The kit as it stood: `$S/l7-pre-kit/lib/`; the scenes: `$S/l7-pre-kit/compositions/`. Work, measures and
tools: `$S/l7-kitpass/`. The pass's own record: `KIT-PASS.md`; what it left for Lesson 8: `KIT-HYGIENE.md` 15 to 23.

| Item | What | Proof |
| - | - | - |
| 1a | `L.chapterCard` gains the knockout, S4's way: `card.knock(box, k)`, `card.knockEl(el, k)`, `card.cutSide(el, x, top, k)`, `card.inkBoxes()`, `card.alpha()` (marks.js): what crosses the numeral's or the title's ink box keeps `1 - k (1 - d / 6)`, the box in the card's current transform. S6 and S7 use it | lit px (luma over 40) in the title's ink, card hidden (`litcard.mjs`): S6 1,665 to 22 to 56, S7 1,536 to 2 to 31 |
| 1b | The card is no longer composited (`will-change` gone) and lays its type out again each frame (a `dx` naming its scale) | seek order mid-card 0 px on all six (was 10,150 to 29,097 px) |
| 1c | `L.typeLayer`: `text-rendering: geometricPrecision`; its matrix offsets fractional while the camera moves (its matrix 0.05 s earlier differs) and whole at rest (frames.js) | S11 push 1, "ng": largest y step 0.85 to 0.14 px; seek order mid-push 0 px |
| 1f | `L.room(root, { bokehHold: [i] })` and `room.holdBokeh()` (lesson.js; frames.js calls it after each lift): a held disc keeps its rest alpha | S11 holds 19: its own pixels at 341.19 to 341.89 largest 47 to 9 levels (its rest) |
| 1g | `L.label`'s plate (`L.plate`): the up-and-down feather is rows of the fill at the ramp's alpha (0.25 unit, crisp-edged, abutting), not a mask (marks.js) | S5 32.683 after history 1,989 px (2 levels) to 0; directly against the old kit 4,532 px by 1 level, 13 by 3 to 12 |
| 1i | `L.CHART.MARKS.turn`: "turns round here" at 1200/292, no plate, the pulse about 1120/252 (chart.js), as S5 and the board have it; `lab/kit-src/chart.html` and `lab/kit-probe/board.json` with it | `prove.sh chart probe` 75/75 (largest 0.45 px) |
| 1j | `L.lockup`'s gradient tspan carries `data-contrast-as="#58a6ff"` and `color: #58a6ff` (grid.js, the copy Lesson 7 draws; tease.js's copy the same), so the contrast check reads one colour | no pixel change; S14's contrast 20/20 |
| 1k | `L.floatStage.place`: composited with a 0.01 degree turn only while it moves, out of compositing at rest; its type laid out again when its scale changes (marks.js) | seek order (`seek-before.txt`, `seek-after.txt`) |
