# s03-promise: build notes (group A)

State: BUILT and PROVEN (26 November), fixed (round 01), then polished (LEAD-ANSWERS 118, 27 November: the last
section). Nothing in progress.

- File: `compositions/s03-promise.html`, 9.470 s. Tags by `tools/merc-tags.py s03-promise` (m-orange-s03).
- Anchors:
  - the landing: the kit's flight, `L.cue('title', 'start', LIFT + FLY)` (film time, 0.12 s into the scene);
  - the pull: from `word('b4', 1, 'start', 0.07)` (`L.MOVES`) to `at('b4a', 'start', -1.38)`, the start of Tavi's leap: it
    lands as she enters (the board: 44.60 to 52.40, 7.8 s; here 7.79 s);
  - 3a "step or leap" and the small rise's light `word('b4', 'step')`; the big rise `word('b4', 'leap')`;
  - 3b "intervals by tunes you know" `word('b4', 'intervals')`; the four beads `word('b4', 'tunes')`, 0.12 s apart;
  - 3c "one phrase · two starting notes" `word('b4', 'one')`; the second start and both pulses `word('b4', 'two')`;
  - the exit `at('b4', 'end', 0.03)`, up fast;
  - Tavi's leap is carried from her pass's first frame (`MERC_ROOTS['m-orange-s03'].t0`, film 52.400).
- Built locally:
  1. the three labels each in its own `L.typeLayer(room, { max: 1.5 })`, the layer's div carrying alpha and the
     up-fast rise (HANDOFFS: "each in its own composited layer through the pull");
  2. 3b's four beads "light in turn": an ink light (a white disc at 85 % and an ink edge to 10 units at 22 %, up 0.15 s
     and back 0.45 s, linear), since the kit's bead lights only in a singer's colour and nothing sounds here;
  3. the second start's arrow: an `L.arrow` at HANDOFFS' (420, 586) to (420, 544), chrome, 1.5 px (the chart's own
     arrows end 26 under a bead's centre, at 40 %);
  4. each bead fades in over 0.2 s, linear, centred on the line's arrival (`segDraw` and the scene's alphas): the
     chart's `draw` fades a bead over 6 % of the length, two frames at the start of a power2.out draw.
- Proof, in `lab/s03-promise/`: `PROBE.md` 29 of 29 (the cut from S2; the landing on (330, 700), r 30; the seven places
  at F-start; each label's box as it lands against the board's; the second start; F0; the cut's last frame);
  `CLEARANCE.md` 0 failures; `CONTRAST.txt` 9 of 9; `clip-60.mp4`, `clip-30.mp4`; `measure-clip-60/summary.md`: 0
  holds, the pull's middle never under a mean change of 0.62; stills `clip-still-<t>.png`, sheets `sheet-1.png` to
  `sheet-3.png`; dense sheets `dense-landing/`, `dense-leap/`.

## Fix round (LEAD-ANSWERS 107, 108), 26 November: DONE
- The kicker "BY THE END" (108): `L.kicker` on the hud, x 120, baseline 110 (ink x 120 to 354, y 88 to 110), in from
  b4's start (44.32; 0.2 s, linear, gliding in from the left) and up fast with the labels (53.20 to 53.50).
- One left edge (108): "intervals by tunes you know" moves to world x 760 with the other two, so at every frame of
  the pull the three share one screen x; it lands at 47.94 on x 809 to 1450 (was 731), and at F0 all three start at
  760 (probe).
- The second start (108): on "two" (51.96) a full chrome bead at bead 1's size (22.5 px at the pull's scale, equal),
  three rows over bead 1, pulsed once with it; it settles to its ghost ring 52.56 to 52.96 (0.4 s, linear) and stands
  0.24 s as a ring before it leaves. The ring at 70 % and 3 px was not needed (0.4 s rule and clearances hold).
- The rows' left edge (107): feathered over 80 chart units (120 px at F-start), alpha 0.49 at 1.4x, gone by 1.3x
  (47.99), the same mask as S2's on both sides of the cut.
- Proof: `PROBE.md` 38 of 38; `CLEARANCE.md` 0 failures; `CONTRAST.txt` 14 of 14 (the kicker at each time);
  `clip-60.mp4`, `clip-30.mp4` (fresh); measure.py 0 holds; stills `clip-still-<t>.png`; sheets `sheet-fix-1.png`,
  `sheet-fix-2.png`. `board-geom.py` and `board-sweep.py` 0 failures with the kicker (194 landings; it lands 1.39 s
  before "step or leap").

## Polish pass (LEAD-ANSWERS 118), 27 November: DONE
- **The second start's arrow** stops 8 px short of each bead. Its ends sit TU.R x the beads' pulse + 8 + 0.75 (the
  shaft's round cap) from each bead's centre, set every frame (`arrowAt`), so the gap holds through both beads'
  1.2 pulse on "two". At rest it runs from (420, 581.25) to (420, 548.75) (was 586 to 544), and at the pulse's
  peak from 577.25 to 552.75. It grows from its head's own length (8 cos 0.5), so the head never reaches back
  past its tail. Nothing else in the beat changed.
- Measured (`polish/arrow-gaps.json` from `lab/s01-cold-open/polish/s3-arrow.js`: the arrow's paths' box plus its cap,
  against each bead's core circle, every frame 51.95 to 52.78): to bead 1, 8.00 to 8.03 px on every frame; to
  the second start, 31.9 px as the arrow starts (51.967), closing to 8.00 by 52.27 and 8.00 from there (8.00 at
  52.60). Crops: `polish/crops-51.96-52.15-52.60.png` (from the clip, 3x) and `polish/sheet-arrow.png`
  (frame-exact, 51.95 to 52.60).
- Proof: `CLEARANCE.md` 0 failures (569 frames); `CONTRAST.txt` 14 of 14; `clip-60.mp4`, `clip-30.mp4` (00:58);
  measure.py 0 holds; stills `clip-still-<t>.png` (0.00, 7.66, 7.75, 7.85, 8.00, 8.30, 8.50, last). The cut S3 to
  S4: 0.44 mean, 101 largest, as round 02 (`lab/s01-cold-open/CUTS.md`).

## Film fix round F-01, side A (LEAD-ANSWERS 141), 27 November

The round's status for S1 to S7 is in `lab/s01-cold-open/BUILD-NOTES.md`. Here:
- **Item 4 (44.0): the line grows from the title's bead as it lands.** `DRAW_AT = 0`: the line and beads 2 to 7 draw
  from the cut (44.30 to 45.30, power2.out), not from the landing (44.42). At 44.30 the flying bead stands 16.9 px from
  bead 1's place with r 23.8 on screen, so the line's root is under it (`L.TITLE.flight`; earlier than about 44.28 the
  root would show outside the bead). Each bead still fades in as the line reaches it (never before the cut). Drawn
  share: 23 % as the bead lands (44.42), 64 % by 44.70 (it was 0 and 48 %).
- **Item 6: Merc in by 53.5.** His pass (m-blue) starts at 58.67 and may not change, so two hand-timed tags of his own
  pass (`data-merc-manual`, on `tools/merc-tags.py`'s arithmetic at 30 fps): `-m-blue-lead`, m-blue-s04 from its first
  frame at 52.40 (his own leap, with Tavi's, from the left; landed 53.19), and `-m-blue-stand` from 53.50, his stand-in
  (pass frame j at film (j + 201) / 30: b9's idle, talk and idle, chunk s05), fading in over the leap's pass in 0.1 s
  on the frame pair that matches best (k 33 / j 1404: alpha mean 1.23 of 255; two frames of one pass differ by 0.05 to
  0.8). Rendered crops across the switch: `$S/a-f01fix/crop-s03-merc-switch.png` (no pop).
- Proof: probe 45 of 45 (the arrow's want is HANDOFFS' 548.75 to 581.25 of LEAD-ANSWERS 118, which the polish left
  unchecked; new rows: the line from the cut, Merc's leap with hers, in by 53.19, the switch's opacities). Clearance 0
  failures, 0 pairs listed. measure.py 0 holds at 60 and 30 fps (before: 0). Stills `$S/a-f01fix/labs/s03-promise/`,
  sheet `$S/a-f01fix/sheet-s03.jpg`.
