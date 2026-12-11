# s04-recall: build notes (group A)

State: BUILT and PROVEN (26 November). Nothing in progress. Its last frame is group B's first: checked against
`compositions/s05-shape.html` as it stood on 26 November (`PROBE.md`, 87 of 87 marks).

- File: `compositions/s04-recall.html`, 17.210 s. Tags by `tools/merc-tags.py s04-recall` (m-orange-s04, m-blue-s04).
- Anchors:
  - 4a the kicker `0` (the cut); the line fades `word('b4a', 'From')`; the stairs rise at the later of
    `word('b4a', 'Lesson', 'start', 0.18)` and 0.1 s after the line has gone (0.43 s after the kicker); "D" and the home
    mark `word('b4a', 'D')`; the question `word('b4a', 'which')`; the "?" `word('b4a', 'mee')`;
  - 4b the ring `at('q0')` to its end; Merc's leap from his pass's first frame (`MERC_ROOTS['m-blue-s04'].t0`, film
    58.667): landed 59.247, the ring closes 59.68;
  - 4c "?" to "F♯" and the third stair `word('b5', 'F')`; the answer at the later of `word('b5', 'sharp', 'start', 0.05)`
    and 0.40 s after it; `'Doh'`, `'ray'`, `'mee'`, `'names'`, `'home'` for their rows; the kicker out `at('b5', 'end')`;
    the answer's lines up fast `at('b5', 'end', 0.12)`;
  - 4d the heading `word('b5a', 'Four')`; the chips on `'interval'`, `'step'`, `'leap'`, `'transpose'`.
- Built locally, or not as written (numbers in the hand-back):
  1. "F♯" comes in at its place, with no slide (`L.swap`'s alpha only): from 12 px below it stood 5.5 px from the third
     stair's rim (clearance probe, "motion");
  2. the chips pulse 1.06 as they land, not 1.08: at 1.08 the probe reads the heading 11.7 px from each chip's outline
     (the board: 12.4); at 1.06, 12.4;
  3. the chips stand lit (ink) for 0.5 s as they are named and are dim by the cut, as `L.chip` draws them by default
     and as S5 opens;
  4. on "mee" the third stair's rim and tread light to ink and back (0.7 s); its fill stays at the kit's 40 % mix,
     where "mi" stands at about 4.9:1 (computed from the two fills; `check` passes it) and a brighter fill would take it under 4.5:1;
  5. so that 4a does not hold while its speaker is off screen: the home mark's outline is drawn on over 0.5 s, the
     question rises 12 px into place over 0.4 s (its own composited layer), and the "?" breathes from its landing to
     its answer. measure.py before: holds 2.0 s, longest 0.5 s (55.77 to 56.27); after: 1.4 s, longest 0.3 s.
- Proof, in `lab/s04-recall/`: `PROBE.md` 31 of 31; `CLEARANCE.md` 0 failures, 13 pairs from 12.0 to 13.0 px, all the
  board's own tight ones (the names in their stairs, "D", the "?", the heading over the chips); `CONTRAST.txt` 68 of 68
  and 17 of 17; `clip-60.mp4`, `clip-30.mp4`; `measure-clip-60/summary.md`; stills `clip-still-<t>.png`, sheets
  `sheet-1.png` to `sheet-4.png`; dense sheets `dense-leap/`, `dense-switch/`.

## Film fix round F-01, side A (LEAD-ANSWERS 141), 27 November

The round's status for S1 to S7 is in `lab/s01-cold-open/BUILD-NOTES.md`. Here:
- **Item 4 (53.9): the staircase grows from the line's place as the line goes.** `LINE_OUT = RISE` (on "Lesson" +
  0.18, 54.20), over 0.4 s, linear: the line stands at full to the rise and fades while the stairs rise out of its rows
  (it faded 53.79 to 54.09, and the chart stood empty to 54.20). The rise is unchanged, 0.43 s after the kicker.
- **Item 6: Merc on screen through b4a.** From the cut his stand-in (S3 brought him in by 53.19): `-m-blue-stand`
  (chunk s05, to pass frame 1544) and `-m-blue-stand2` (chunk s06, from the frame the two chunks share), then his pass
  itself (`-m-blue`, now hand-timed from pass frame 31 at 59.70, its leap no longer shown) fading in over the stand-in
  in 0.1 s on the best-matched idle pair (j 1590 / m 31: alpha mean 1.78). Its talk (b9's) runs 53.72 to 57.73 under
  b4a (53.77 to 57.53). The chunks' switch stands at the first tag's end, so on either frame grid (the film's falls
  0.8 / 60 s off a lab render's) one gate shows: a first render had a one-frame gap there on the lab's grid (fixed;
  the probe now counts every 1/120 s: no frame with no Merc, none with two).
- The stairs' names wait for the line to be gone (0.1 s, linear, from 54.60): "do" and "re" stand where the fading line
  runs (y 610) and came 9 px from it (clearance's first run: 3 failures); from "mi" on they are later anyway.
- Proof: probe 40/40 (the ring timer at HANDOFFS' (1238, 675) since the kit pass; the line's fade; Merc at his corner
  at five times; the three gates' opacities; every 1/120 s from the cut to his pass, no frame without him and none with
  two). Clearance 0 failures (13 pairs at 12 to 13 px, the stairs' names and the chips' heading, as before). Contrast
  54/54 at 0.6, 1.2, 4.5, 9.5, 16.5. measure.py, fresh whole-scene clips: 60 fps 1.0 s of holds (1.7 per 30 s),
  longest 0.3 (before 1.4, 2.4 per 30 s, 0.3); 30 fps 0.7 s (1.2), longest 0.2 (before 1.5). Rendered crops across the
  switches: `$S/a-f01fix/crop-s04-merc-switch.png` (4.37 to 4.40: Merc's ink constant, 0.22 mean change at the
  chunks' frame; 5.90 to 6.03: the fade within his own motion). Cuts: S3 to S4 0.59 mean (0.42 outside the hosts'
  corners), S4 to S5 0.62 (0.50). Stills `$S/a-f01fix/labs/s04-recall/`, sheet `$S/a-f01fix/sheet-s04.jpg`.
