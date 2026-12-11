# Probe: s01-cold-open

Written by `lab/s01-cold-open/probe.mjs` from `lab/s01-cold-open/probe-checks.js` (Chromium with the film's fonts; scenes loaded: s01-cold-open, s02-title). Each row is a scene seeked to a scene time, a value read from the DOM in screen px after every layer's transform, and the HANDOFFS or board value it must match within the tolerance (2 px unless given).

**82 of 82 pass.**

| At | Check | Measured | Wanted | Tol | Pass |
| - | - | - | - | - | - |
| 0 | frame 0: the seven chrome beads on L.TEASE.BEADS at F-tease (x 439.8 + 157.8 i): worst centre error (px) | 0 | 0 | 0.05 | yes |
| 0 | ... their radius (20 at F-tease) | 19.72 | 19.72 | 0.05 | yes |
| 0 | ... the rows x 340 to 1500, y 280 to 760 at F-tease | 360.9, 1504.9, 277.3, 750.7 | 360.9, 1504.9, 277.3, 750.7 | 2 | yes |
| 0 | ... the dashed copy six rows up (y - 180): worst centre error (px) | 0 | 0 | 0.05 | yes |
| 0 | ... its "?" at x 1430, baseline 375, 64 px, ink-2, at F-tease | 1435.9, 371.0, 63.1 rgb(168, 179, 191) | 1435.9, 371.0, 63.1 rgb(168, 179, 191) | 2 | yes |
| 0 | ... the kicker at (120, 110), whole (its layer at 1, not gliding) | FIND YOUR PITCH · LESSON 06 120.0, 110.0 1 translate3d(0px, 0px, 0px) | FIND YOUR PITCH · LESSON 06 120.0, 110.0 1 translate3d(0px, 0px, 0px) | 2 | yes |
| 0 | ... no joining line, no arrows, no hook, no ghost, no bead lit | 0 0 0 0 0 | 0 0 0 0 0 | 2 | yes |
| 0 | ... nothing half in: every drawn group at 1 (the line's beads, the copy, the "?", the rows) | 1 1 1 1 | 1 1 1 1 | 2 | yes |
| 0 | ... at F-tease (s, ox, oy) | 0.98622, 25.6, 1.1 | 0.98622, 25.6, 1.1 | 2 | yes |
| 3.6 | the settle lands on the tune's seventh note: F0, and the beads on L.TEASE.BEADS (worst error, px) | 1.0, 0.0, 0.0; 0.00 | 1.0, 0.0, 0.0; 0.00 | 2 | yes |
| 0 | ... the hosts at Corners: Merc x 30 to 190, Tavi x 1720 to 1880, y 648 to 840 | 30.5, 189.5, 1720.5, 1879.5, 648.0, 840.0 | 30.5, 189.5, 1720.5, 1879.5, 648.0, 840.0 | 2 | yes |
| 0.8 | line-c, 0.2 s into note 1: its bead lit blue, full; the beads after it not lit | 1.00 0.00 | 1.00 0.00 | 2 | yes |
| 2.3 | line-c, 0.2 s into note 4: its bead lit blue, full; the beads after it not lit | 1.00 0.00 | 1.00 0.00 | 2 | yes |
| 3.8 | line-c, 0.2 s into note 7: its bead lit blue, full; the beads after it not lit | 1.00 0.00 | 1.00 0.00 | 2 | yes |
| 1.6 | ... the line arrives on bead 3 on its onset (two stretches drawn whole, the third not started) | 110000 | 110000 | 2 | yes |
| 4.95 | ... the line whole (six stretches), every bead back to chrome | 6 0 | 6 0 | 2 | yes |
| 7.37 | the seven arrows from each bead's top (y - 24) to its copy's foot (y - 154): worst error (px) | 0 | 0 | 0.5 | yes |
| 7.37 | "+6 semitones" x 1424 to 1638, baseline 455 (Outfit 600 36) | 1424.0, 1637.6, 455.0, 36.0 | 1424, 1638, 455, 36 | 2 | yes |
| 11.82 | "a different tune?" x 352 to 621, baseline 345; its dashed underline at y 356 | 352.0, 620.6, 345.0, 356.0 | 352, 621, 345, 356 | 2 | yes |
| 11.82 | ... the copy's "?" at the peak of its pulse (1.2 about its left baseline) | 1.2000 | 1.2000 | 2 | yes |
| 14.76 | the push lands on F-lift (s, ox, oy) | 1.2, -184.0, -104.0 | 1.2, -184.0, -104.0 | 2 | yes |
| 14.76 | ... before "What" (the board: 0.35 s) | 1.11 | >= 0.3 | 2 | yes |
| 12.56 | the push to F-lift: the layers part. A corner mark's travel on the far, mid and near layers (px), and the far and near layers' slide against the chart | far 53, mid 211, near 338; far 159, near 127 | three different travels (a push or a pull, not a zoom) | 2 | yes |
| 13.66 | ... at its middle the bokeh and the staves are lifted (their alpha; 0.2 and 0.25 at rest) | 0.67 0.56 | > 0.2, > 0.25 | 2 | yes |
| 14.96 | at F-lift: the line on C (320, 790) to (1472, 538), r 24: worst centre error (px) | 0 | 0 | 0.5 | yes |
| 14.96 | ... the rows x 224 to 1616, y 232 to 808 | 224.0, 1616.0, 232.0, 808.0 | 224.0, 1616.0, 232.0, 808.0 | 2 | yes |
| 14.96 | ... the "?" at (1532, 346) | 1532.0, 346.0 | 1532.0, 346.0 | 2 | yes |
| 14.96 | ... "+6 semitones" x 1525 to 1781, baseline 442, 43 px (its layer rastered at 1.2x: scale 1) | 1524.8, 1781.1, 442.0, 43.2 x 1.0000 | 1525, 1781, 442, 43 x 1.0000 | 2 | yes |
| 14.96 | ... her guess at x 238, baseline 310 | 238.4, 310.0 | 238.4, 310.0 | 2 | yes |
| 23.01 | the pills: 1 x 680 to 986 centred y 646, 2 x 680 to 1131 centred y 716; the ring at (1026, 646), r 24 (the kit pass) | 680.0, 986.4, 646.0, 680.0, 1131.0, 716.0, 1026.4, 646.0 | 680, 986, 646, 680, 1131, 716, 1026, 646 | 2 | yes |
| 23.01 | ... in the predict: no bead lit, the ring half round | 0 0.5000 1 | 0 0.5000 1 | 2 | yes |
| 24.01 | LEAD-ANSWERS 106: the ring's pause ends on the lift's start (s between them) | 0 | 0 | 0.001 | yes |
| 24.21 | ... the spent ring fades over 0.2 s, linear, from there (film 24.01 to 24.21): its alpha half way, and at its end | 0.50 0.00 | 0.50 0.00 | 2 | yes |
| 19.6 | on "notes," the seven beads at the peak of their pulse (1.2 about their centres) | 1.2000 1.2000 1.2000 1.2000 1.2000 1.2000 1.2000 | 1.2000 1.2000 1.2000 1.2000 1.2000 1.2000 1.2000 | 2 | yes |
| 20.85 | on "gaps" the six stretches of line at ink (the peak of their light) | 1 1 1 1 1 1 | 1 1 1 1 1 1 | 2 | yes |
| 24.01 | the lift: no line is spoken and no tune sounds in it (cues that overlap it) | none | none | 2 | yes |
| 25.41 | ... and the tune from F sharp starts only after the line has landed (s after) | 0.1 | > 0 | 2 | yes |
| 24.01 | the lift, every 1/60 s (85 frames): the seven centres keep their offsets (worst, px) | 0 | 0 | 0.01 | yes |
| 24.01 | ... no bead lit, none scaled | 0 0 | 0 0 | 2 | yes |
| 24.26 | the off's end: risen 10 units (12 px at F-lift), 15 % brighter, the rows at 40 %, the ghost in | 12.00 1.15 0.40 1 | 12.00 1.15 0.40 1 | 2 | yes |
| 24.14 | ... half way off: the light, the rows' dim and the ghost linear | 1.075 0.70 0.50 | 1.075 0.70 0.50 | 2 | yes |
| 25.41 | landed: six rows up, 216 px on screen | 216 | 216 | 0.05 | yes |
| 25.41 | ... exactly into the dashed copy: worst distance from the copy's seven centres (px) | 0 | 0 | 0.05 | yes |
| 25.41 | ... the light gone (no filter), the rows back, the dashed outlines gone, the copy's "?" still there | 1 1 0 1 | 1 1 0 1 | 2 | yes |
| 25.41 | ... the guess gone before the line travels (it fades 0.2 s from the lift's start) | 0 | 0 | 0.001 | yes |
| 27.71 | line-fs, 0.2 s into note 5: its bead lit, the ghost's not (it has no light) | 1.00 0 | 1.00 0 | 2 | yes |
| 29.54 | "+6 semitones" leaves up fast from line-fs's end + 0.03, over 0.3 s (film 29.54 to 29.84): after the last note's end (29.51), gone before "Not" (29.88) (s to spare) | 0.03 0.04 | >= 0, >= 0 | 2 | yes |
| 29.88 | ... as the first "≠" starts in, its layer is at 0: no "≠" ever stands beside it | 0 0.00 | 0 0.00 | 2 | yes |
| 31.4 | the seven "≠" each on its arrow's middle, on a plate: worst offset (px) | 0.11 | 0 | 3 | yes |
| 31.4 | ... 36 px at F-lift, each plate under its text | 36.0 7 | 36.0 7 | 2 | yes |
| 31.4 | "no note the same" at x 238, baseline 310, 43 px | 238.4, 310.0, 43.2 | 238.4, 310.0, 43.2 | 2 | yes |
| 36.25 | the hook: line 1 x 424 to 1497, baseline 130; line 2 x 661 to 1260, baseline 200 (serif italic 60) | 426.4, 1494.7, 130.0, 661.4, 1261.1, 200.0 | 424, 1497, 130, 661, 1260, 200 | 2 | yes |
| 36.25 | ... "+6 semitones" and the copy's "?" gone | 0 0 | 0 0 | 2 | yes |
| 29.69 | "+6 semitones" up fast, half way: alpha linear, its rise 1 px (power3.in), a CSS move on its own layer | 0.5 -1.00 | 0.5 -1.00 | 2 | yes |
| 35.03 | on "any" the ghost's first bead at 1.2, the moved line's not yet | 1.2000 1 | 1.2000 1 | 2 | yes |
| 38.5 | the check draws on from "gaps" (film 38.20, 0.3 s); as it lands (film 38.50) no stretch is gold yet | 0.30 s; 0.00 0.00 0.00 0.00 0.00 0.00 | 0.00 0.00 0.00 0.00 0.00 0.00 | 0.30 s; 0.00 0.00 0.00 0.00 0.00 0.00 | 0.00 0.00 0.00 0.00 0.00 0.00 | 2 | yes |
| 38.7 | ... 0.2 s on: pair 1 gold, pair 2 half, pair 3 starting (0.1 s apart, 0.2 s each, linear), the same on both lines | 1.00 0.50 0.00 0.00 0.00 0.00 | 1.00 0.50 0.00 0.00 0.00 0.00 | 1.00 0.50 0.00 0.00 0.00 0.00 | 1.00 0.50 0.00 0.00 0.00 0.00 | 2 | yes |
| 39.2 | ... all six pairs gold 0.7 s after the check (film 39.20) | 1.00 1.00 1.00 1.00 1.00 1.00 | 1.00 1.00 1.00 1.00 1.00 1.00 | 1.00 1.00 1.00 1.00 1.00 1.00 | 1.00 1.00 1.00 1.00 1.00 1.00 | 2 | yes |
| 39.68 | the six gold pairs: every stretch of the ghost and of the moved line gold | 111111 111111 | 111111 111111 | 2 | yes |
| 39.68 | "every gap the same" at x 238, baseline 370, ending x 618 | 238.4, 370.0, 618.2 | 238, 370, 618 | 2 | yes |
| 39.68 | pill 2 checked (its ink 12 px or more from the outline's outer edge, x 678), pill 1's stroke dimmed | 12.0 0.280 | >= 12, 0.280 | 2 | yes |
| 38.2 | the answer is complete (film 39.28: the last pair gold, "every gap the same" in) and stands before anything leaves (s) | 1.86 | >= 1.5 | 2 | yes |
| 41.29 | hook + 0.25: the statements and the pills half gone (linear); the ring long gone; the chart and the "≠" whole | 0.50 0.50 0.00 1 1 | 0.50 0.50 0.00 1 1 | 2 | yes |
| 41.43 | as the camera starts: the statements, the pills, the ring gone; the hook 5/6 gone | 0 0 0 0.17 | 0 0 0 0.17 | 2 | yes |
| 41.49 | the hosts slid 360 px outward, out of frame (Merc's body right edge, Tavi's left) | -170.5, 2080.5 | < 0, > 1920 | 2 | yes |
| 41.43 | the approach: the bead's radius every 1/60 s, r 24 to 1200: least and largest growth a frame | 24.0 to 1200; 1.008 to 1.250 | every frame grows | 2 | yes |
| 41.43 | ... its measure of the frame's brightening (lift, 0 to 1) every 1/60 s: first and last; the least step; the least and largest step from 0.2 s on (an even rate is 1/33 = 0.030 over the 0.55 s pass) | 0.000 to 1.000; 0.0000; 0.0299 to 0.0490 | never falls; from 0.2 s on, 0.015 to 0.060 (half to twice the even rate) | 2 | yes |
| 41.45 | the first frame: the farthest any corner mark travels on any layer (px), the next two frames' steps, and the bead's radius | 5.76, 17.85, 30.58; r 24.20 | <= 6 px | 2 | yes |
| 41.55 | ... the bokeh's and the staves' lift eases in over the same 0.12 s (their alpha one frame in, half way, at its end; rest 0.2 and 0.25) | 0.218 0.251; 0.600 0.625; 1.000 1.000 | from rest, rising | 2 | yes |
| 41.43 | the sphere every 0.1 s of the pass: its radius on screen | 0.1: r 35, 0.2: r 120, 0.3: r 276, 0.4: r 529, 0.5: r 904, 0.6: r 1200 | to r 1200 | 2 | yes |
| 41.43 | ... its alpha (its layer x the chart's bead under the shaded ball while that comes in, then the ball alone): least; bodies with a stroke | 1.000 0 | 1.000 0 | 2 | yes |
| 41.43 | ... what stood in the room goes under its light on its own measure: the chart's alpha / 1 - lift at each | 0.995/0.995, 0.907/0.907, 0.690/0.690, 0.429/0.429, 0.141/0.141, 0.000/0.000 | the same, falling to 0 | 2 | yes |
| 41.58 | ... the chart's type, the seven "≠", goes first, on the clock (0.15 s, linear): its alpha half way and at the end, and the sphere's radius then (it is 12 px from the first "≠" at r 115) | 0.50 0.00; r 66 | 0.50 0.00; r under 115 | 2 | yes |
| 41.48 | ... the first bead is the approach's from the pass's start (the chart's own hidden; the sphere's bead drawn at r 24 growing) | 0 1 25.9 | 0 1 > 24 | 2 | yes |
| 41.43 | the pass into the first bead: the layers part. A corner mark's travel on the far, mid and near layers (px), and the far and near layers' slide against the chart | far 177, mid 687, near 1105; far 516, near 436 | three different travels (a push or a pull, not a zoom) | 2 | yes |
| 41.71 | ... at its middle the bokeh and the staves are lifted (their alpha; 0.2 and 0.25 at rest) | 1.00 1.00 | > 0.2, > 0.25 | 2 | yes |
| 41.98 | F-bead reached (s, ox, oy); the sphere full (alpha), the vignette hidden under it | 2.4, -48.0, -816.0 1 0 | 2.4, -48.0, -816.0 1 0 | 2 | yes |
| 41.98 | ... the sphere is the field: centre and radius; its six stops on the field's values (breathing from film time); specular; grain | 960.0, 540.0, 1200.0; 6 of 6; 0.000; 0.0350 | 960.0, 540.0, 1200.0; 6 of 6; 0.000; 0.0350 | 2 | yes |
| 42.24 | ... and holds so to the cut (0.1 s): the body's alpha, radius; the chart | 1 1200 0 | 1 1200 0 | 2 | yes |
| - | the ten landings: the closest two (the seven "≠" to "no note the same") | 1.13 | >= 0.4 | 2 | yes |
| 12.56 | nothing lands during the push | none | none | 2 | yes |
| 0 | cut s01-cold-open to s02-title (the full-frame chrome field, nothing else in front of it): marks on screen in s01-cold-open's last state and s02-title's first, the same on both sides | 3 of 3 and 3; only before 0, only after 0 | 3 of 3 and 3; only before 0, only after 0 | 2 | yes |
