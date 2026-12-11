# s02-title: build notes (group A)

State: BUILT and PROVEN (26 November), fixed (round 01), then polished (LEAD-ANSWERS 118, 27 November: the last
section). Nothing in progress.

- File: `compositions/s02-title.html`, 3.600 s. All of S2 is the kit's `L.TITLE.build(room)`, drawn from film time; the
  scene adds the room at F-start, the dust and the chart's rows at P0 (`L.TITLE.rowsA`). No hosts, no tags.
- Anchors: all from the `title` cue, inside the kit (the chimes, the type in at + 0.26, the exit at + 2.42, the lift at
  + 2.72, the flight 1.0 s). The scene types no time.
- Nothing built locally.
- Proof, in `lab/s02-title/`: `PROBE.md` 15 of 15 (the field closing into the bead on its rest, the type at its
  baselines, the rows 0, 0.5, 1 over + 2.42 to + 2.72, and the provisional value: on its way down the bead crosses a
  staff line only where the staff's alpha is 0.006 or less, and no line of type at all); `CLEARANCE.md` 0 failures;
  `CONTRAST.txt` 8 of 8; `clip-60.mp4`, `clip-30.mp4`; `measure-clip-60/summary.md`: 0 holds; stills
  `clip-still-<t>.png`, sheets `sheet-1.png`, `sheet-2.png`.
- Cuts: S1 to S2 in `lab/s01-cold-open/PROBE.md` (the field, 3 of 3 marks) and `CUTS.md` (mean change 0.18, largest
  4); S2 to S3 in `lab/s03-promise/PROBE.md` (the bead 0 px apart at film 44.30).
- Noted: HANDOFFS § Carried says the subtitle is "about 870 px wide"; by the font and as rendered it is 787 px
  (`board_lib` measures 786.6). Nothing depends on it.

## Fix round (LEAD-ANSWERS 104, 107, 110), 26 November: DONE
- The opening (104): the kit's flat field disc is off; the scene shrinks `L.approach.sphere`, the same body S1 grew
  into the field, from r 1200 at the frame's centre onto the title bead's rest over 0.46 s (the radius on
  power2.out, the place on power3.out, the kit's own curves for its field), handing back to the chart's bead below
  r 30; the title's bead takes over the next frame 0.00 px away. Its radius falls on every frame; its alpha is 1.
  No flat disc, no flip to chrome: `sheet-fix-open.png`.
- The exit (107): only the type leaves up; the five notes keep their bob on the staff and fade with it, 43.42 to
  44.02 (probe: 1.00 at + 2.59, 0.50 at + 3.02, 0 at + 3.32); the rows' left edge is feathered over 120 px on screen
  (x 210 to 330, 80 chart units) while the framing is tighter than 1.3x: `sheet-fix-exit.png`.
- Notes 3 and 4 (110): they hop in under the shrinking sphere (painted over them) and come out from behind its edge
  at 0.27 to 0.30 (three frames; note 3's head about 4 px from it at 0.30), clear from 0.317:
  `dense-notes-34.png` (frame-exact crops, 0.200 to 0.383). Not changed: the sphere's curve is the kit's field's.
- Built locally: the opening's use of the sphere, the notes' exit and the rows' feather (all three in the scene).
- Proof: `PROBE.md` 23 of 23; `CLEARANCE.md` 0 failures; `CONTRAST.txt` 8 of 8; `clip-60.mp4`, `clip-30.mp4`;
  measure.py 0 holds, one single-frame "jump" at 2.533 s (mean 0.72, 0.45 % of pixels): the kit's type exit taking
  its first whole-pixel step up, not this round's; stills `clip-still-<t>.png` 0.00 to 3.58. The pass into S2's
  first second: `lab/s01-cold-open/clip-pass-s1-s2-60.mp4` and `LUMA-PASS.txt`.

## Polish pass (LEAD-ANSWERS 118), 27 November: DONE
- **Notes 3 and 4** (118, withdrawing 117's first bullet) hop once the sphere has cleared them: from title + 0.30
  (41.00) and + 0.39 (41.09, the chimes' own step), landing 41.30 and 41.39 instead of on their chimes (40.93,
  41.02). Each is the kit's hop (0.3 s, its alpha in over the first 0.09 s) with its bob and its exit, drawn by the
  scene (`noteAt`). Its arc rises 23 px over its place, not 36 (the control point 80 up, not 110). "Find Your
  Pitch" is in by then (from 40.96), and on the kit's arc note 3's stem came 7.3 px under it at 41.22
  (`tools/clearance.mjs`, 1 failure). Now 0 failures. Notes 1, 2 and 5 are the kit's, on their chimes.
- Their gaps to the sphere (`polish/notes-gaps.json`, from `lab/s01-cold-open/polish/s2-notes.js`: each note's
  ink box against the sphere's circle, or the bead's once it has handed over). Note 3: at least 58.7 px. Note 4: at
  least 16.2 px, at 41.167, against the landed bead r 22.7 (the kit's hop path passes the bead's rest).
  Frame-exact stills: `polish/s02-title-<t>.jpg`, scene 0.250 to 0.350 (film 40.95 to 41.05) and 0.367 to 0.700.
  Sheets: `polish/sheet-notes-40.95-41.05.png` (the sphere shrinking alone; note 3 from 41.017),
  `polish/sheet-notes-41.07-41.40.png`.
- **Open, for the owner**: their staff ripples stay on their chimes (the kit's `L.TITLE.disp` keys every note's
  ripple to its chime, under the sphere then), so notes 3 and 4 land without one. Moving them would mean changing
  `L.TITLE` (the kit) or drawing the staff, every note and the bead from S2's own displacement. Not done.
- **The opening** draws the kit's changed sphere (`L.approach.sphere`, LEAD-ANSWERS 118: see
  `lab/s01-cold-open/BUILD-NOTES.md`). It opens on the field (r 1200, no specular), and the crisp specular comes
  back as it shrinks under r 1200, whole from r 900. The cut S1 to S2: 0.23 mean, 4 largest (`CUTS.md`).
- Proof: `CLEARANCE.md` 0 failures (217 frames); `CONTRAST.txt` 8 of 8; `clip-60.mp4`, `clip-30.mp4` (01:12);
  measure.py 0 holds, single-frame jumps at 2.500 and 2.533 s (the kit's type exit, as before); stills
  `clip-still-<t>.png` 0.00 to 0.60 and the last.

## Lead, LEAD-ANSWERS 119 (27 November): notes 3 and 4 back on their chimes
- The polish's later hops (41.00 and 41.09, landing 41.30 and 41.39) put notes 3 and 4 0.37 s after
  their ripples and the series' title chimes. The scene is back to the fix round's file
  (`$S/l6-pre-A-polish/s02-title.html`), so the notes hop as the kit draws them, on their chimes
  (40.93, 41.02). The two frames where the sphere's edge uncovers them stand, as in 117. Every other
  part of the polish stays, including the sphere's new specular, which comes from the kit. The
  polish's version is `$S/l6-pre-A-polish/s02-title.polish-late-notes.html`, and its clips and
  clearance are in `polish/late-notes/`.
- Proof: `CLEARANCE.md` 0 failures (217 frames, none under 13 px); `clip-60.mp4` and
  `clip-30.mp4` fresh (01:24, 01:26); clock-lint silent. The cuts are unchanged: S2's first frame
  hides notes 3 and 4 in both versions, and they leave with the others.
