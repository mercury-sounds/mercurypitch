# s04-recall: build notes

File: `compositions/s04-recall.html`. F0, static; hosts at Corners; the folds drawn from film time
(`T = T0 + t`, `fastFrom = T0 + word('b7', 'faster')`), which S5 must use too.

| Row | What | Anchor |
| - | - | - |
| 4a | card 01 "What a siren does" | tIn `act1` - 0.10 (59.79), tOut `b6` - 0.48 (61.11) |
| 4a | column dim (0.3 s), back up (0.3 s) | tIn; `b6` - 0.09 (61.50) |
| 4b | kicker "FROM LESSON 3"; out up fast | `b6` "From"; `b7` end - 0.07 (72.60) |
| 4b | the note swells, lines light 0.03 s apart | `b6` "when" - 0.48 (62.85) |
| 4b | the note lights; hops to n 14 (0.4 s, 30 px arc right, landing squash L.bead4.squash) | "sing"; "higher" |
| 4b | the question; the folds grow (0.9 s); their label | "what"; "vocal"; "doing?" |
| 4c | ring timer after the question | `q0` |
| 4d | stretch 1.3 s power2.inOut; switch to the answer (L.swap) | "Stretched"; "longer" |
| 4d | note 1.2 and the folds' outline light | `b7` "they" - 0.33 (70.85) |
| 4d | ": faster" lights (0.3 s); shimmer to 9 a second (6 before; fix pass 01, it was 27) | "faster." |

Built locally: what crosses the card's ink goes to 0. The card's two ink boxes are measured once (L.measure,
at its laid-out x) and moved each frame by the card's own CSS transform (read from its layer: rise, breathing,
exit, about (960, 420)); each line's `lineA` falls to 0 inside them with a 6 px soft edge, times the card's alpha.
The outline's right side (x 660) crosses the title's "W" (ink from x 637): it gets a dash gap there, which the
kit's outline has no option for. The note dims with the lines (to 25 %).

Proofs: `draft-30fps.mp4` (voice), `clip-still-*.jpg`; `clip-still-13.40.png` (the last frame) has the note at
(479.5, 469.6) r 12.1 (HANDOFFS (480, 470)). measure.py 0.2 s of holds. clearance 0 failures. Seek order 0 px
(13.41 after 1.0, 8.3). Contrast: 1 flag, the card's title at 1.14:1, which is the audit reading its gradient
fill; measured from the pixels it stands at 15.3:1 (glyph luminance 0.807 on 0.006).

## Fix pass 01 (LEAD-ANSWERS 150, items 2 and 4): progress

- The folds' ring comes up at ink-2 on "3:" (62.37, 0.25 s linear) and its stroke mixes to chrome as it grows on
  "vocal". The shimmer is the kit's: 6 a second, 9 from "faster.".
- The column's lines at 40 % (plain alone), easing to the board's 30 % over 0.9 s from "vocal"; the recall run's
  lit lines at 70 %. Measured on stills: 41 levels over the ground at 0.00, 31 at 10.00 and 13.40.
- Rendered `draft-30fps.mp4` (00:23) with stills. The 60 fps last 3 s was cut off by the 00:24 restart and is
  rendered again whole by `$S/tmp/l7-fixA01/work/run-all.sh`.
- Results (4 December): `clip-last3-60fps.mp4` (scene 10.43 to 13.43, 180 frames). The folds' gap on row 560,
  frame by frame (`shimmer-gap-60fps.png`, `.tsv`): 6.01 Hz (FFT) before "faster." and 9.01 Hz after; on every
  other frame (30 fps) 6.00 and 9.00 Hz; its peak-to-peak 10.1 to 10.4 px in every third of a second at 60 fps
  (9.6 to 10.4 at 30), so no beat.
- The cut, S4's last frame (13.4167, `clip-still-13.4167.png`) against S5's first (`fix01-s05-first-frame-73.17.png`,
  rendered on the changed kit outside group B's lab): the note (479.4, 469.4) and (479.4, 469.5) r 11.9; the
  column's tiles do not differ; the answer's ink box identical, centroid 1.25 px apart; the folds' strokes move
  by the shimmer's own 13 ms (2.05 px at the ends, from the formula), and fitted they differ from that by 0.6 px.
  `fix01-cut-s04-last-s05-first.jpg`. (lab.mjs's still at 13.4167 came out empty, a seek past the clip's last
  frame; the frame was taken by number.)
- The ring at 2.70 (`fix01-sheet.jpg`). measure.py: draft 0.3 s of holds, longest 0.1 s; the 60 fps clip 0.1 s.
  clearance 0 failures. Seek order 0 px (2.70; 13.41). merc-tags 0 stale.

## Fix pass 02 (LEAD-ANSWERS 156, 2; brief `$S/briefs/l7-fix-A-02.md`), 4 December

- The question lands at ink-2 at `QIN` = "3:" + 0.15 (62.52, 0.2 s; the ring comes up on the word) and lights word
  by word from "what" (65.06): `q.parts(QPARTS)`, each part lit over 0.3 s, linear, from its word in `QAT`, and
  stays lit. **A reading:** "A higher note:" lights with "what", since call 156 says "from 'what'". By the series'
  rule alone it would light on "higher" (64.02), as the note hops; the flip is `QAT[0] = HIGHER`.
- Levels (`type-levels.py`, 99th percentile luma per word box): 62.40 nothing yet (the question lands at 62.52);
  62.94 and 63.00 every word 180 to 182 (ink-2); 65.20 "A higher note:" and "what" 209, "are" 188; 65.44 to "are"
  233 to 241, "your" 207; 65.64 "vocal" 215; 65.91 "folds" 214; 66.21 all but "doing?" 240 to 242; 66.57 "doing?"
  196; 66.94 all 240 to 242 (pass 01: 241 to 243 from 65.26). hyperframes check at 3.20 and 7.20: 17 of 17
  contrast samples pass, 0 errors.
- Proofs: `draft-30fps.mp4`; `clip-still-2.66` (62.40), `3.20`, `3.26` (63.00), `5.46` (65.20), `7.20.png`;
  `fix02-question-dim-and-lit.jpg` (two frames, and the question at 62.94 to 66.94).
- measure.py 0.2 s of holds (0.4 s per 30 s), longest 0.1 s. clearance 0 failures (810 frames). Seek order 0 px
  (5.6 after 3, 12; 3.3 after 6.9, 0.5). merc-tags 0 stale. clock-lint silent.
- Removed as superseded: pass 01's stills 3.20, 4.43 and 6.50 (.jpg) and 4.43 (.png), `sheet-clip-stills.jpg`.
  Backup: `$S/tmp/l7-fixA01/scenes-old/s04-recall.fix02pre.html`.
