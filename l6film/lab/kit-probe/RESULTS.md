# Kit probe: every module at its HANDOFFS pixels

Written by `lab/kit-src/probe.mjs` (Chromium with the film's fonts). Each row is a lab page seeked to a time, a value read from the DOM (screen px, after every layer's transform), and the HANDOFFS value it must match within the tolerance (2 px unless given).

**994 of 994 pass.**

| Page | t | Check | Measured | HANDOFFS | Tol | Pass |
| - | - | - | - | - | - | - |
| board | 0.5 | the ruler at x 308 from the C row (557.75) to the G row (316.25) | 308.0, 557.8, 316.3 | 308.0, 557.8, 316.3 | 2 | yes |
| board | 0.5 | a tick at each of the seven row lines it crosses (C row centre to G row centre) | 7: 540.5 506.0 471.5 437.0 402.5 368.0 333.5 | 7: 540.5 to 333.5 | 2 | yes |
| board | 0.5 | hairline from its foot to bead 2's left edge (511) | 308.0, 511.0 | 308.0, 511.0 | 2 | yes |
| board | 0.5 | hairline from its top to bead 3's left edge (695) | 308.0, 695.0 | 308.0, 695.0 | 2 | yes |
| board | 0.5 | ladder "C" centred x 271, baseline 574.6 (row + 16.9); its count "1" centred x 225 | 271.0, 574.7; 225.0 | 271, 574.6; 225 | 2 | yes |
| board | 0.5 | ladder "D" centred x 182, baseline 505.6 (row + 16.9); its count "2" centred x 136 | 182.0, 505.7; 136.0 | 182, 505.6; 136 | 2 | yes |
| board | 0.5 | ladder "E" centred x 271, baseline 436.6 (row + 16.9); its count "3" centred x 225 | 271.0, 436.7; 225.0 | 271, 436.6; 225 | 2 | yes |
| board | 0.5 | ladder "F" centred x 182, baseline 402.1 (row + 16.9); its count "4" centred x 136 | 182.0, 402.2; 136.0 | 182, 402.1; 136 | 2 | yes |
| board | 0.5 | ladder "G" centred x 271, baseline 333.1 (row + 16.9); its count "5" centred x 225 | 271.0, 333.2; 225.0 | 271, 333.1; 225 | 2 | yes |
| board | 0.5 | the outermost count starts at x 122; the right column ends at x 290 ("G") | 121.8, 289.7 | 122, 290 | 2 | yes |
| board | 0.5 | "P5 · 7" right-aligned x 282, baseline 283 | 282.0, 283.3 | 282, 283 | 2 | yes |
| board | 0.5 | "5 letters: a fifth" x 980 baseline 410; "7 semitones: perfect" 470 | 980.0, 410.0, 980.0, 470.0 | 980, 410, 980, 470 | 2 | yes |
| board | 1.5 | the panel x 270 to 1650, y 535 to 787 (its 2 px stroke outside: geometry 269 to 1651, 534 to 788) | 269.0, 1651.0, 534.0, 788.0 | 269.0, 1651.0, 534.0, 788.0 | 2 | yes |
| board | 1.5 | heading x 300 to 829, baseline 571 | 300.0, 829.1, 571.0 | 300, 829, 571 | 2 | yes |
| board | 1.5 | row 1: name x 410, label x 800, tune x 980 to 1405, baseline 631 | 410.0, 800.0, 980.0, 1406.6, 631.0 | 410, 800, 980, 1405, 631 | 2 | yes |
| board | 1.5 | row 1's figure (its five rows) x 300 to 380, y 591 to 639 | 300.0, 380.0, 591.0, 639.0 | 300, 380, 591, 639 | 2 | yes |
| board | 1.5 | row 1's figure: both beads' ink inside its rows (LEAD-ANSWERS 93), px to the rows' top and foot | 13.8, 3.0 | >= 3 each | 2 | yes |
| board | 1.5 | row 2's figure: both beads' ink inside its rows (LEAD-ANSWERS 93), px to the rows' top and foot | 18.2, 3.0 | >= 3 each | 2 | yes |
| board | 1.5 | row 3's figure: both beads' ink inside its rows (LEAD-ANSWERS 93), px to the rows' top and foot | 3.0, 3.0 | >= 3 each | 2 | yes |
| board | 1.5 | the waiting row's lower bead inside its rows (3 px to the foot) | 3 | 3 | 0.01 | yes |
| board | 1.5 | row 2 waits: its "?" at x 410, baseline 695 | 410.0, 695.0 | 410, 695 | 2 | yes |
| board | 1.5 | the stem: x 308 from the ruler's foot (477.75 at P5b) to the board's top edge (535) | 308.0, 477.8, 535.0 | 308, 477.8, 535 | 2 | yes |
| board | 1.5 | the ruler's foot at P5b (the C row, 477.75) | 477.75 | 477.75 | 2 | yes |
| board | 2.9 | "narrower?" x 410, baseline 695, ink-2 to ink as it is checked | 410.0, 695.0 | 410, 695 | 2 | yes |
| board | 2.9 | its underline 12 px under its baseline (707) | 707 | 707 | 0.5 | yes |
| board | 3.5 | A3 (940, 485) and A4 (1100, 125), r 20 | 940.0, 485.0, 1100.0, 125.0 | 940, 485, 1100, 125 | 2 | yes |
| board | 3.5 | the measure at x 940 from y 465 to 125, twelve rows | 940.0, 465.0, 125.0; 12 rows | 940, 465, 125; 12 rows | 2 | yes |
| board | 3.5 | "A3 · Merc" right-aligned x 896, baseline 498; "A4 · Tavi" x 1144, baseline 138 | 896.3, 498.0, 1144.0, 138.0 | 896, 498, 1144, 138 | 2 | yes |
| board | 3.5 | the board's three rows | 1.000 1.000 1.000 | 1.000 1.000 1.000 | 2 | yes |
| coldopen | 0.2 | "+6 semitones" at F-lift: x 1525 to 1781, baseline 442 (43 px) | 1524.8, 1781.0, 442.0 | 1525, 1781, 442 | 2 | yes |
| coldopen | 0.2 | "+6 semitones" right of arrow 7 and under the copy's "?" (both on screen) | 48.2, 96.0 | > 24, > 54 | 2 | yes |
| coldopen | 0.2 | the seven "≠" on their plates, "no note the same" in, "every gap the same" not yet | 7 1.000 0.000 | 7 1 0 | 2 | yes |
| coldopen | 0.2 | the hosts at Corners from segment 0's passes (Merc talking at 30.40) | Merc Tavi | Merc Tavi | 2 | yes |
| coldopen | 0.45 | "+6 semitones" leaving up fast at 30.65 (0.15 of 0.3 s): alpha linear, its own layer | 0.5 | 0.5 | 0.01 | yes |
| coldopen | 0.45 | ... its rise on power3.in (GSAP's, u to the 4th: 16 px x 0.0625 = 1 px) | -1 | -1 | 0.05 | yes |
| coldopen | 1.7 | line A "no note the same" at F-lift: x 238, baseline 310, 43 px | 238.4, 310.0 | 238.4, 310.0 | 2 | yes |
| coldopen | 1.7 | line B "every gap the same": baseline 370, ending x 618 (31 px from the moved line's leap) | 238.4, 370.0, 618.1 | 238.4, 370.0, 618 | 2 | yes |
| coldopen | 1.7 | the seven "≠" each on its arrow's middle (on screen), on a plate | on, plates 7 | on, plates 7 | 2 | yes |
| coldopen | 1.7 | pill 1 x 680 to 986, centred y 646; pill 2 x 680 to 1131, centred y 716 | 680.0, 986.4, 680.0, 1131.0 | 680.0, 986.0, 680.0, 1131.0 | 2 | yes |
| coldopen | 1.7 | pill 2's check 12 px or more from its outline (ink 2 px past the geometry; outline outer edge x 678: LEAD-ANSWERS 93) | 12.0 | >= 12 | 2 | yes |
| coldopen | 1.7 | the ring timer at (1020, 646), drawn round | 1020.4, 646.0 | 1020.0, 646.0 | 2 | yes |
| coldopen | 1.7 | the hook: line 1 x 424 to 1497, baseline 130; line 2 x 661 to 1260, baseline 200 | 426.4, 1494.7, 130.0, 661.4, 1261.1, 200.0 | 424, 1497, 130, 661, 1260, 200 | 2 | yes |
| coldopen | 2.95 | at 39.75 the statements and the pills half gone (39.60 to 39.90, linear: LEAD-ANSWERS 84) | 0.50 0.50 0.50 | 0.50 0.50 0.50 | 2 | yes |
| coldopen | 2.95 | ... the hook leaving up fast from 39.65 (its own layer): alpha linear, 1/3 of its 0.3 s | 0.67 | 0.67 | 0.01 | yes |
| coldopen | 2.95 | ... the "≠" and the chart still whole (under the light from 39.90) | 1 | 1 | 0.001 | yes |
| coldopen | 3.25 | the answer half under the light at 40.05 (linear, 39.90 to 40.20) | 0.5 | 0.5 | 0.01 | yes |
| coldopen | 3.25 | the statements, the pills and the hook gone by 39.95 | 0.00 0.00 0.00 | 0.00 0.00 0.00 | 2 | yes |
| coldopen | 3.25 | the hosts out of frame (slid 360 px out by 39.95): Merc's box right of x 0? Tavi's left of x 1920? | -170.5, 2080.5 | < 0, > 1920 | 2 | yes |
| coldopen | 3.4 | the pass at r 317: the chrome sphere (LEAD-ANSWERS 77) | sphere | sphere | 2 | yes |
| column | 1 | the carry at 515.00 (from card + 1.62): bead 1 on its cubic, x on the chord's, y bowed under it, r between 8 and 14 | 781.5, 680.0, 10.9 | x 781.5, y below the chord 640.0, r 10.9 | 2 | yes |
| column | 1.95 | landed: the carried beads at (480, 778) and (480, 514), r 14 | 480.0, 778.0, 14.0, 480.0, 514.0, 14.0 | 480, 778, 14, 480, 514, 14 | 2 | yes |
| column | 1.95 | the first octave's rows x 300 to 660, y 514 to 778 | 300.0, 660.0, 514.0, 778.0 | 300, 660, 514, 778 | 2 | yes |
| column | 1.95 | the bracket at x 684 from y 778 to 514 | 674.0, 684.0, 514.0, 778.0 | x 674 to 685 (tick 10), 514, 778 | 2 | yes |
| column | 1.95 | "an octave · 12" x 704, baseline 658 | 704.0, 658.0 | 704, 658 | 2 | yes |
| column | 1.95 | the tease line x 780 to 1610, baseline 330 | 780.0, 1610.4, 330.0 | 780, 1610, 330 | 2 | yes |
| column | 3.45 | the second octave risen: rows y 250 to 514 | 300.0, 660.0, 250.0, 514.0 | 300, 660, 250, 514 | 2 | yes |
| column | 3.45 | its top bead at (480, 250) | 480.0, 250.0 | 480, 250 | 2 | yes |
| column | 3.45 | the bracket grown to y 250 | 250 | 250 | 1.5 | yes |
| column | 3.45 | "2 octaves" x 704, baseline 526 | 704.0, 526.0 | 704, 526 | 2 | yes |
| column | 4.2 | the middle half lit: rows 6 to 17 at full, the six at each end at 40 % | 0.40 1.00 1.00 | 0.40 1.00 1.00 | 2 | yes |
| column | 4.2 | Lesson 7's hook x 780, baselines 330 and 410, to x 1463 and 1546 | 780.0, 330.0, 1463.9, 410.0, 1547.0 | 780, 330, 1463, 410, 1546 | 2 | yes |
| column | 6.45 | the column in the end card's box: x 1560 to 1722, y 150 to 388 | 1560.0, 1722.0, 150.0, 387.6 | 1560, 1722, 150, 388 | 2 | yes |
| column | 6.45 | its bracket and labels gone | 0.0, 0.0, 0.0 | 0.0, 0.0, 0.0 | 2 | yes |
| column | 6.45 | the lockup x 120 to 574, y 80 to 180 | 124.6, 497.4, 84.6, 175.4 | within 120, 574, 80, 180 | 2 | yes |
| column | 6.45 | the address x 120 to 1191, baseline 320 | 120.0, 1190.9, 320.0 | 120, 1191, 320 | 2 | yes |
| column | 6.45 | "Interval Trainer and Leap are free" x 120 to 777, baseline 395 | 120.0, 776.8, 395.0 | 120, 777, 395 | 2 | yes |
| frame0 | 0 | the seven beads on L.TEASE.BEADS (x 420 + 160 i, Lesson 5's), worst centre error (px) | 0 | 0 | 0.01 | yes |
| frame0 | 0 | their radius 20 | 20 | 20 | 0.01 | yes |
| frame0 | 0 | the rows x 340 to 1500, y 280 to 760 | 340.0 to 1500.0, 280.0 to 760.5 | 340.0 to 1500.0, 280.0 to 760.5 | 2 | yes |
| frame0 | 0 | the kicker reads | FIND YOUR PITCH · LESSON 06 | FIND YOUR PITCH · LESSON 06 | 2 | yes |
| gap | 0.25 | growing: the ticks shown are those the vertical has passed | 3 | 3 (654, 618, 582; the line at y 552: power2.out is cubic) | 2 | yes |
| gap | 1 | the measure at x 552 | 552 | 552 | 2 | yes |
| gap | 1 | from bead 2's top, y 684 | 684 | 684 | 2 | yes |
| gap | 1 | to row 7's centre, y 456 | 456 | 456 | 2 | yes |
| gap | 1 | its 2 px on screen (2 / 1.2 units at P1) | 2 | 2 | 0.01 | yes |
| gap | 1 | ticks at the row lines it crosses (y, screen) | 654.0 618.0 582.0 546.0 510.0 474.0 | 654.0 618.0 582.0 546.0 510.0 474.0 | 2 | yes |
| gap | 1 | each tick 10 px | 10 | 10 | 0.1 | yes |
| gap | 1 | the hairline from the measure to bead 3's left edge (x 720), at y 456 | 552.0 to 720.0 at 456.0 | 552.0 to 720.0 at 456.0 | 2 | yes |
| gap | 1 | "how far?": x 352 to 528, baseline 580; 24 px to the measure | 352.0 to 528.3, 580.0; 22.8 | 352 to 528, 580; 23 (to the line's left edge) | 2 | yes |
| gap | 2.4 | the seven rows counted, all lit | 1.00 1.00 1.00 1.00 1.00 1.00 1.00 | 1.00 x 7 | 2 | yes |
| gap | 2.4 | counted rows: row 1 (C sharp) to row 7 (G), y 690 to 438 on screen | 690.0 to 438.0 | 690.0 to 438.0 | 2 | yes |
| gap | 3.2 | "higher" x 319 to 407, baseline 186 (13.2 px from the arrowhead) | 319.0 to 406.8, 186.0 | 319 to 407, 186 | 2 | yes |
| gap | 3.2 | its arrow up x 300, y 700 to 172 | 300.0, 700.0 to 172.0 | 300, 701 to 171 (round caps) | 2 | yes |
| gap | 3.2 | "one row = one semitone" x 360 to 719, baseline 360 | 360.0 to 719.0, 360.0 | 360 to 719, 360 | 2 | yes |
| gap | 3.2 | its bracket at x 344 spanning y 330 to 366 | 336.0 to 344.0, 330.0 to 366.0 | x near 344, y 330 to 366 | 2 | yes |
| gap | 3.2 | "contour: which way" x 360 to 819, baseline 262 | 360.0 to 819.6, 262.0 | 360 to 819, 262 | 2 | yes |
| guide | 0.5 | F0: the rows x 1000 to 1640, y 200 to 512 | 1000.0, 1640.0, 200.0, 512.0 | 1000, 1640, 200, 512 | 2 | yes |
| guide | 0.5 | bar 1: x 1004, 72 long, 16 high on row 0 (centre 500) | 1004.0, 72.0, 16.0, 500.0 | 1004.0, 72.0, 16.0, 500.0 | 2 | yes |
| guide | 0.5 | bar 2: x 1084, 72 long, 16 high on row 0 (centre 500) | 1084.0, 72.0, 16.0, 500.0 | 1084.0, 72.0, 16.0, 500.0 | 2 | yes |
| guide | 0.5 | bar 3: x 1164, 72 long, 16 high on row 7 (centre 332) | 1164.0, 72.0, 16.0, 332.0 | 1164.0, 72.0, 16.0, 332.0 | 2 | yes |
| guide | 0.5 | bar 4: x 1244, 72 long, 16 high on row 7 (centre 332) | 1244.0, 72.0, 16.0, 332.0 | 1244.0, 72.0, 16.0, 332.0 | 2 | yes |
| guide | 0.5 | bar 5: x 1324, 72 long, 16 high on row 9 (centre 284) | 1324.0, 72.0, 16.0, 284.0 | 1324.0, 72.0, 16.0, 284.0 | 2 | yes |
| guide | 0.5 | bar 6: x 1404, 72 long, 16 high on row 9 (centre 284) | 1404.0, 72.0, 16.0, 284.0 | 1404.0, 72.0, 16.0, 284.0 | 2 | yes |
| guide | 0.5 | bar 7: x 1484, 152 long, 16 high on row 7 (centre 332) | 1484.0, 152.0, 16.0, 332.0 | 1484.0, 152.0, 16.0, 332.0 | 2 | yes |
| guide | 0.5 | name "do" right-aligned x 986, baseline 516.9 | 986.0, 516.9 | 986.0, 516.9 | 2 | yes |
| guide | 0.5 | name "re" right-aligned x 920, baseline 468.9 | 920.0, 468.9 | 920.0, 468.9 | 2 | yes |
| guide | 0.5 | name "mi" right-aligned x 986, baseline 420.9 | 986.0, 420.9 | 986.0, 420.9 | 2 | yes |
| guide | 0.5 | name "fa" right-aligned x 920, baseline 396.9 | 920.0, 396.9 | 920.0, 396.9 | 2 | yes |
| guide | 0.5 | name "so" right-aligned x 986, baseline 348.9 | 986.0, 348.9 | 986.0, 348.9 | 2 | yes |
| guide | 0.5 | name "la" right-aligned x 920, baseline 300.9 | 920.0, 300.9 | 920.0, 300.9 | 2 | yes |
| guide | 0.5 | Merc's dot r 6 at (1008, 542) | 1008.0, 542.0 | 1008, 542 | 2 | yes |
| guide | 0.5 | "do = D3 · Merc" x 1030 to 1331, baseline 559 | 1030.0, 1331.3, 559.0 | 1030, 1331, 559 | 2 | yes |
| guide | 0.5 | "do = D4 · Tavi" x 1030, baseline 607 | 1030.0, 607.0 | 1030, 607 | 2 | yes |
| guide | 0.5 | "an octave up" x 1347 to 1519 (16 px after "do = D3 · Merc"), baseline 607 | 1347.4, 1519.0, 607.0 | 1347, 1519, 607 | 2 | yes |
| guide | 0.5 | "Nothing listens" x 1000, baseline 645 | 1000.0, 645.0 | 1000, 645 | 2 | yes |
| guide | 0.5 | the sweep parked at x 1000 (3 px), the rows' height (200 to 512) | 1000.0, 3.0, 200.0, 512.0 | 1000, 3, 200, 512 | 2 | yes |
| guide | 0.5 | the counter "1" centred on it, baseline 186 | 1000.0, 186.0 | 1000, 186 | 2 | yes |
| guide | 1.95 | the sweep at 1000 + 133.3 x 0.95 | 1126.67 | 1126.67 | 0.5 | yes |
| guide | 1.95 | the counter on the second note ("2") | 2 | 2 | 2 | yes |
| guide | 1.95 | centred on the sweep | 1126.67 | 1126.67 | 2 | yes |
| guide | 3.5 | F-turn: the guide x 1032 to 1800, y 150 to 524.4 | 1032.0, 1800.0, 150.0, 524.4 | 1032, 1800, 150, 524.4 | 2 | yes |
| guide | 3.5 | the type layer at its full raster (CSS scale 1.2 / 1.2) | 1 | 1 | 0.0001 | yes |
| guide | 3.5 | the names start at x 879 (the leftmost, from j0 3) | 879.3 | 879 | 2 | yes |
| guide | 3.5 | "do = F3 · Merc" baseline 581, from x 1068 | 1068.0, 580.8 | 1068, 581 | 2 | yes |
| guide | 3.5 | "an octave up" ends x 1655 (25 px left of Tavi's arcs, x 1680) | 1654.81 | 1655 | 2 | yes |
| guide | 3.5 | "one tune · two starting notes" x 1032 to 1487, baseline 686.4 | 1032.0, 1486.9, 686.4 | 1032, 1487, 686.4 | 2 | yes |
| guide | 3.5 | "transpose" x 1248 to 1445, y 406 to 470 (geometry: its 1.5 px stroke's centre line, 1.2x) | 1247.1, 1445.4, 404.7, 471.3 | 1247.1, 1445.9, 405.1, 470.9 | 2 | yes |
| guide | 3.5 | the path a dashed chrome outline, no amber | 1.000 / 0.000 | 1.000 / 0.000 | 2 | yes |
| guide | 5 | mid-glide: the rows between P5c's place and the guide's | 690.0, 1650.0, 155.0, 506.0 | 690.0, 1650.0, 155.0, 506.0 | 2 | yes |
| guide | 5.45 | the glide landed: the guide's own rows | 1000.0, 1640.0, 200.0, 512.0 | 1000, 1640, 200, 512 | 2 | yes |
| guide | 7 | the viewer's sweep (11c) on the plain dashed path over 253 frames: least dashed alpha, most amber (edge or bar), most bar lit | 1.000 / 0.000 / 0.000 | 1.000 / 0.000 / 0.000 | 2 | yes |
| guide | 7 | the sweep runs: at 1000 + 133.3 x 1.3 | 1173.33 | 1173.33 | 0.5 | yes |
| hosts | 0.3 | S1 Merc at Corners: centre x 110 | 110 | 110 | 2 | yes |
| hosts | 0.3 | S1 Merc at Corners: drawn at 300 | 300 | 300 | 2 | yes |
| hosts | 0.3 | S1 Merc at Corners: feet on 840 | 839.99 | 840 | 2 | yes |
| hosts | 0.3 | S1 Merc at Corners: box top 840 - 0.836 x 300 | 589.19 | 589.2 | 2 | yes |
| hosts | 0.3 | S1 Merc at Corners: reflection's sole row on 840 | 839.98 | 840 | 2 | yes |
| hosts | 0.3 | S1 Tavi at Corners: centre x 1800 | 1800 | 1800 | 2 | yes |
| hosts | 0.3 | S1 Tavi at Corners: drawn at 300 | 300 | 300 | 2 | yes |
| hosts | 0.3 | S1 Tavi at Corners: feet on 840 | 839.99 | 840 | 2 | yes |
| hosts | 0.3 | S1 Tavi at Corners: box top 840 - 0.836 x 300 | 589.19 | 589.2 | 2 | yes |
| hosts | 0.3 | S1 Tavi at Corners: reflection's sole row on 840 | 839.98 | 840 | 2 | yes |
| hosts | 0.3 | Tavi mirrored (scaleX(-1)) | scaleX(-1) | scaleX(-1) | 2 | yes |
| hosts | 0.3 | Merc not mirrored | none | none | 2 | yes |
| hosts | 1.1 | slid out: Merc's body box right edge (x - 360 + 0.265 S) | -170.5 | -170.5 | 2 | yes |
| hosts | 1.1 | off frame (body box right edge < 0) | yes | yes | 2 | yes |
| hosts | 1.1 | slid out: Tavi's body box left edge | 2080.5 | 2080.5 | 2 | yes |
| hosts | 1.1 | off frame (left edge > 1920) | yes | yes | 2 | yes |
| hosts | 1.77 | Tavi's leap, half way through the air at a constant speed: x 1800 + 300 (1 - 0.215 / 0.48) | 1965.63 | 1965.63 | 2 | yes |
| hosts | 1.77 | lifted 70 px of arc | 70.01 | 70 | 2 | yes |
| hosts | 2.3 | Tavi landed: centre x 1800 | 1800 | 1800 | 2 | yes |
| hosts | 2.3 | Tavi landed: drawn at 300 | 300 | 300 | 2 | yes |
| hosts | 2.3 | Tavi landed: feet on 840 | 839.99 | 840 | 2 | yes |
| hosts | 2.3 | Tavi landed: box top 840 - 0.836 x 300 | 589.19 | 589.2 | 2 | yes |
| hosts | 2.3 | Tavi landed: reflection's sole row on 840 | 839.98 | 840 | 2 | yes |
| hosts | 4.2 | Merc landed: centre x 110 | 110 | 110 | 2 | yes |
| hosts | 4.2 | Merc landed: drawn at 300 | 300 | 300 | 2 | yes |
| hosts | 4.2 | Merc landed: feet on 840 | 839.99 | 840 | 2 | yes |
| hosts | 4.2 | Merc landed: box top 840 - 0.836 x 300 | 589.19 | 589.2 | 2 | yes |
| hosts | 4.2 | Merc landed: reflection's sole row on 840 | 839.98 | 840 | 2 | yes |
| hosts | 5.9 | S6 Merc at Small: centre x 100 | 100 | 100 | 2 | yes |
| hosts | 5.9 | S6 Merc at Small: drawn at 240 | 240 | 240 | 2 | yes |
| hosts | 5.9 | S6 Merc at Small: feet on 840 | 839.99 | 840 | 2 | yes |
| hosts | 5.9 | S6 Merc at Small: box top 840 - 0.836 x 240 | 639.35 | 639.36 | 2 | yes |
| hosts | 5.9 | S6 Merc at Small: reflection's sole row on 840 | 839.98 | 840 | 2 | yes |
| hosts | 5.9 | S6 Tavi at Small: centre x 1820 | 1820 | 1820 | 2 | yes |
| hosts | 5.9 | S6 Tavi at Small: drawn at 240 | 240 | 240 | 2 | yes |
| hosts | 5.9 | S6 Tavi at Small: feet on 840 | 839.99 | 840 | 2 | yes |
| hosts | 5.9 | S6 Tavi at Small: box top 840 - 0.836 x 240 | 639.35 | 639.36 | 2 | yes |
| hosts | 5.9 | S6 Tavi at Small: reflection's sole row on 840 | 839.98 | 840 | 2 | yes |
| hosts | 7.7 | S9 Merc back at Corners: centre x 110 | 110 | 110 | 2 | yes |
| hosts | 7.7 | S9 Merc back at Corners: drawn at 300 | 300 | 300 | 2 | yes |
| hosts | 7.7 | S9 Merc back at Corners: feet on 840 | 839.99 | 840 | 2 | yes |
| hosts | 7.7 | S9 Merc back at Corners: box top 840 - 0.836 x 300 | 589.19 | 589.2 | 2 | yes |
| hosts | 7.7 | S9 Merc back at Corners: reflection's sole row on 840 | 839.98 | 840 | 2 | yes |
| hosts | 7.7 | S9 Tavi back at Corners: centre x 1800 | 1800 | 1800 | 2 | yes |
| hosts | 7.7 | S9 Tavi back at Corners: drawn at 300 | 300 | 300 | 2 | yes |
| hosts | 7.7 | S9 Tavi back at Corners: feet on 840 | 839.99 | 840 | 2 | yes |
| hosts | 7.7 | S9 Tavi back at Corners: box top 840 - 0.836 x 300 | 589.19 | 589.2 | 2 | yes |
| hosts | 7.7 | S9 Tavi back at Corners: reflection's sole row on 840 | 839.98 | 840 | 2 | yes |
| hosts | 8.5 | hop 1 through the air: px per 1/60 s frame, least and most | 21.38 to 21.38 | constant (590 / 0.46 s: 21.38) | 2 | yes |
| hosts | 8.5 | hop 1 landing: its frames after touchdown (no dead stop) | 19.6 16.0 12.5 8.9 5.3 1.8 0.0 | easing to 0 over 0.1 s | 2 | yes |
| hosts | 8.5 | Tavi's end hop through the air: px a frame | 6.60 to 6.60 | constant (190 / 0.48 s: 6.60) | 2 | yes |
| hosts | 8.5 | her landing | 6.0 4.9 3.8 2.7 1.6 0.5 0.0 | easing to 0 over 0.1 s | 2 | yes |
| hosts | 8.95 | S12 hop 1 landed: the renderer's root (px) the box cancels | 49.62 | > 0 (cancelled) | 2 | yes |
| hosts | 8.95 | the body (box centre + root) at 700 | 700 | 700 | 0.5 | yes |
| hosts | 8.95 | feet on 840 | 839.99 | 840 | 2 | yes |
| hosts | 9.7 | S12 hop 2 landed: the renderer's root (px) the box cancels | 27.42 | > 0 (cancelled) | 2 | yes |
| hosts | 9.7 | the body (box centre + root) at 1290 | 1290 | 1290 | 0.5 | yes |
| hosts | 9.7 | feet on 840 | 839.99 | 840 | 2 | yes |
| hosts | 11.4 | S14 Merc at End: centre x 1290 | 1290 | 1290 | 2 | yes |
| hosts | 11.4 | S14 Merc at End: drawn at 400 | 400 | 400 | 2 | yes |
| hosts | 11.4 | S14 Merc at End: feet on 840 | 839.99 | 840 | 2 | yes |
| hosts | 11.4 | S14 Merc at End: box top 840 - 0.836 x 400 | 505.59 | 505.6 | 2 | yes |
| hosts | 11.4 | S14 Merc at End: reflection's sole row on 840 | 839.99 | 840 | 2 | yes |
| hosts | 11.4 | S14 Tavi at End: centre x 1610 | 1610 | 1610 | 2 | yes |
| hosts | 11.4 | S14 Tavi at End: drawn at 400 | 400 | 400 | 2 | yes |
| hosts | 11.4 | S14 Tavi at End: feet on 840 | 839.99 | 840 | 2 | yes |
| hosts | 11.4 | S14 Tavi at End: box top 840 - 0.836 x 400 | 505.59 | 505.6 | 2 | yes |
| hosts | 11.4 | S14 Tavi at End: reflection's sole row on 840 | 839.99 | 840 | 2 | yes |
| lift | 0.5 | lift 1: the seven centres keep their offsets over 85 frames (worst, px) | 0 | 0 | 0.05 | yes |
| lift | 0.5 | no bead lit during the slide | 0 | 0 | 0 | yes |
| lift | 0.5 | no bead scaled during the slide | 0 | 0 | 0 | yes |
| lift | 0.5 | at rest: bead 1 at F-lift (320, 790) | 790 | 790 | 2 | yes |
| lift | 0.85 | off ends: the line up 10 units off its rows (12 px at 1.2x): bead 1 at y 778 | 778 | 778 | 0.05 | yes |
| lift | 0.85 | the line and its beads brightened 15 % (the light's sRGB gain) | 1.15 | 1.15 | 0.0005 | yes |
| lift | 0.85 | the rows dimmed to 40 % | 0.4 | 0.4 | 0.005 | yes |
| lift | 0.85 | the ghost in, under the lifted line | 1 | 1 | 0.001 | yes |
| lift | 0.85 | no shadow drawn (the lift is light) | 0 | 0 | 0 | yes |
| lift | 1.25 | mid-travel: bead 1 half way, held 12 px off (790 - 108 - 12) | 670 | 670 | 0.05 | yes |
| lift | 1.25 | still 15 % brighter | 1.15 | 1.15 | 0.0005 | yes |
| lift | 2.1 | set down exactly into the dashed copy (worst bead centre, px) | 0 | 0 | 0.5 | yes |
| lift | 2.1 | bead 1 at F-lift (320, 574) | 574320 | 574320 | 1 | yes |
| lift | 2.1 | 216 px on screen | 216 | 216 | 2 | yes |
| lift | 2.1 | the light gone (no filter) | none | none | 2 | yes |
| lift | 2.1 | the rows back to 100 % | 1 | 1 | 0.001 | yes |
| lift | 2.1 | the copy gone under the beads | 0 | 0 | 0.001 | yes |
| lift | 2.1 | the "?" stays | 1 | 1 | 0.001 | yes |
| lift | 4 | S7 rows: 40 % at the off's end (3.65), 70 % from 3.90 through the hover and the travel (3.90, 5.00, 6.20) | 0.400 0.700 0.700 0.700 | 0.400 0.700 0.700 0.700 | 2 | yes |
| lift | 4 | lift 2 (P7, up four): offsets kept over 215 frames (worst, px) | 0 | 0 | 0.05 | yes |
| lift | 4 | no bead lit | 0 | 0 | 0 | yes |
| lift | 4 | no bead scaled | 0 | 0 | 0 | yes |
| lift | 4 | hovering 10 units off its rows, bobbing: bead 1 y least and most (5-unit sine) | 535.00 to 545.00 | 535 to 545 | 2 | yes |
| lift | 4 | the hover never holds: its longest run of 1/60 s steps under 0.05 px (of 118 steps) | 2 | under 6 (0.1 s) | 2 | yes |
| lift | 4 | ... the sway across: bead 1 x least and most (3 units, 1.5 each way of x 360) | 358.50 to 361.50 | 358.50 to 361.50 | 2 | yes |
| lift | 4 | ... and the least it moves over any 0.1 s of the bob and its hand-over to the travel, 3.95 to 5.95 (px at 1920 wide; measure.py compares frames 0.1 s apart at 320 wide) | 0.77 | >= 0.7 | 2 | yes |
| lift | 7.5 | landed on E: bead 1 (360, 430) | 430 | 430 | 2 | yes |
| lift | 7.5 | bead 5 (1000, 160) | 160 | 160 | 2 | yes |
| lift | 7.5 | the letters turned over: 5 is C♯ | C♯ | C♯ | 2 | yes |
| lift | 7.5 | one face each (the flip) | 0 | 0 | 0 | yes |
| mixup | 0.9 | the question x 800 to 1101, baseline 208 | 800.0 to 1101.8, 208.0 | 800 to 1101, 208 | 2 | yes |
| mixup | 0.9 | pill 1 x 800 to 1264 | 800.0 to 1263.7 | 800 to 1264 | 2 | yes |
| mixup | 0.9 | pill 2 x 1312 to 1564, 48 px after the first | 1311.7 to 1563.6 | 1312 to 1564 | 2 | yes |
| mixup | 0.9 | the pills 56 high, centred y 255 (box 227 to 283, 2 px stroke outside) | 226.0 to 284.0 | 226.0 to 284.0 (geometry: the stroke's centre line) | 2 | yes |
| mixup | 0.9 | the ring timer centred (1598, 255) | 1597.6, 255.0 | 1598, 255 | 2 | yes |
| mixup | 0.9 | the check centred between the pills (its ink 8.5 px from each outline): geometry x 1276.5 to 1299.5 | 1276.2 to 1299.2 | 1276.5 to 1299.5 | 2 | yes |
| mixup | 0.9 | "a fair guess" x 824, baseline 319 | 824.0, 319.0 | 824, 319 | 2 | yes |
| mixup | 2.5 | row1a "Change every note, keep the intervals:" x 300, baseline 230 | 300.0, 230.0 (to x 919.2) | 300, 230 | 2 | yes |
| mixup | 2.5 | row1b "still “Twinkle”" x 300, baseline 289 | 299.0, 289.0 (to x 545.5) | 300, 289 | 2 | yes |
| mixup | 2.5 | row2a "Keep five notes, swap two intervals:" x 300, baseline 410 | 300.0, 410.0 (to x 876.3) | 300, 410 | 2 | yes |
| mixup | 2.5 | row2b "not “Twinkle”" x 300, baseline 469 | 300.0, 469.0 (to x 539.0) | 300, 469 | 2 | yes |
| mixup | 2.5 | row3 "not a list of notes" x 300, baseline 539 | 300.0, 539.0 (to x 606.5) | 300, 539 | 2 | yes |
| mixup | 2.5 | row4a "COMMON MIX-UP" x 300, baseline 587 | 300.0, 587.0 (to x 604.2) | 300, 587 | 2 | yes |
| mixup | 2.5 | row4b "a tune is a list of notes" x 300, baseline 630 | 300.0, 630.0 (to x 654.4) | 300, 630 | 2 | yes |
| mixup | 2.5 | row4c "on a piano: a row of keys to press" x 300, baseline 683 | 300.0, 683.0 (to x 772.5) | 300, 683 | 2 | yes |
| mixup | 2.5 | row5a "THE BETTER IDEA" x 300, baseline 737 | 300.0, 737.0 (to x 651.0) | 300, 737 | 2 | yes |
| mixup | 2.5 | row5b "a tune is a pattern of intervals" x 300, baseline 804 | 300.0, 804.0 (to x 1078.9) | 300, 804 | 2 | yes |
| mixup | 2.5 | row 3 to x 606 | 606.45 | 606 | 2 | yes |
| mixup | 2.5 | row 4's dashed underline at y 642, to x 654 | 642.0, to 654.4 | 642, to 654 | 2 | yes |
| mixup | 2.5 | miniature 1: x 1180 to 1640, y 150 to 340 (its rows) | 1179.6 to 1639.0, 149.9 to 340.2 | 1180 to 1640, 150 to 340 | 2 | yes |
| mixup | 2.5 | miniature 2: y 366 to 485 | 366.2 to 485.2 | 366 to 485 | 2 | yes |
| mixup | 2.5 | the keys x 1180 to 1500, y 620 to 690 | 1181.0 to 1499.0, 621.0 to 689.0 | 1180 to 1500, 620 to 690 | 2 | yes |
| mixup | 2.9 | row 3's check x 622 to 646 (16 px after its end) | 622.4 to 647.5 | 622 to 646 | 2 | yes |
| mixup | 2.9 | row 3 lit to ink (#e6edf3) | rgb(230,237,243) | rgb(230,237,243) | 2 | yes |
| mixup | 3.5 | the keys pressed so far: the tune's order (0 0 4 4 5 5 4) | 0.97 0.00 0.00 0.00 1.00 0.00 0.00 0.00 | keys 0, 4, 5 lit; the rest dark | 2 | yes |
| recap | 0.1 | the matched cut: the rows on F-turn's guide rows, x 1032 to 1800, y 150 to 524 (each row's line 1 px) | 1032.0, 1800.0, 150.0, 524.5 | 1032.0, 1800.0, 150.0, 524.0 | 2 | yes |
| recap | 0.7 | mid-glide: rows on L.RECAP.rowsAt (their top edge held at 150) | 671.0, 1704.5, 150.0, 555.9 | 671.0, 1704.5, 150.0, 555.4 | 2 | yes |
| recap | 1.6 | "What stayed the same?" x 737 to 1184, baseline 116 | 737.2, 1184.7, 116.0 | 737, 1184, 116 | 2 | yes |
| recap | 1.6 | its ring timer 16 px after its end, on its middle (y 96) | 1218.7, 95.8 | 1218.7, 96.0 | 2 | yes |
| recap | 1.6 | card 1's "0" (gold): centred x 489, baseline 587 | 489.0, 587.0 | 489.0, 587.0 | 2 | yes |
| recap | 1.6 | card 1's "+7" (gold): centred x 668, baseline 469 | 668.0, 469.0 | 668.0, 469.0 | 2 | yes |
| recap | 1.6 | card 1's "0" (gold): centred x 848, baseline 352 | 848.0, 352.0 | 848.0, 352.0 | 2 | yes |
| recap | 1.6 | card 1's "+2" (gold): centred x 1027, baseline 318 | 1027.0, 318.0 | 1027.0, 318.0 | 2 | yes |
| recap | 1.6 | card 1's "0" (gold): centred x 1206, baseline 285 | 1206.0, 285.0 | 1206.0, 285.0 | 2 | yes |
| recap | 1.6 | card 1's "−2" (gold): centred x 1385, baseline 318 | 1385.0, 318.0 | 1385.0, 318.0 | 2 | yes |
| recap | 1.6 | "the intervals": centred x 960, baseline 772 | 960.3, 772.0 | 960.0, 772.0 | 2 | yes |
| recap | 1.6 | PR: bead 1 (399.6, 670.8), bead 7 (1474.8, 435.6) | 399.6, 670.8, 1474.8, 435.6 | 399.6, 670.8, 1474.8, 435.6 | 2 | yes |
| recap | 2.7 | "a leap?": x 979, baseline 517 | 979.0, 517.0 | 979.0, 517.0 | 2 | yes |
| recap | 2.7 | "a leap?" to x 1109 | 1109 | 1109 | 2 | yes |
| recap | 2.7 | its check x 1125 to 1149 | 1125.0, 1150.1 | 1125, 1149 | 2 | yes |
| recap | 2.7 | "P4 · 5": right-aligned x 740, baseline 577 | 740.0, 577.0 | 740.0, 577.0 | 2 | yes |
| recap | 2.7 | "like “Should auld”": right-aligned x 740, baseline 623 | 740.0, 623.0 | 740.0, 623.0 | 2 | yes |
| recap | 2.7 | the measure at x 758 from the C bead's top (648.4) to y 502.8; its hairline to the F bead (914.8) | 758.0, 648.4, 502.8, 914.8 | 758, 648.4, 502.8, 914.8 | 2 | yes |
| recap | 2.7 | no ticks in card 2 (LEAD-ANSWERS 93): RECAP.CARD2 holds none and no line stands at y 706 | 0 | 0 | 0 | yes |
| recap | 2.7 | no tune line in card 2 (12c; LEAD-ANSWERS 70) | 0 | 0 | 0 | yes |
| recap | 3.5 | "2 intervals changed": x 340, baseline 250 | 340.0, 250.0 | 340.0, 250.0 | 2 | yes |
| recap | 3.5 | "the sizes count too": x 340, baseline 316 | 340.0, 316.0 | 340.0, 316.0 | 2 | yes |
| recap | 3.5 | the tune's "+7": centred x 668, baseline 748 | 668.0, 748.0 | 668.0, 748.0 | 2 | yes |
| recap | 3.5 | the tune's "+2": centred x 1027, baseline 748 | 1027.0, 748.0 | 1027.0, 748.0 | 2 | yes |
| recap | 3.5 | the swap's "+2": centred x 668, baseline 800 | 668.0, 800.0 | 668.0, 800.0 | 2 | yes |
| recap | 3.5 | the swap's "+7": centred x 1027, baseline 800 | 1027.0, 800.0 | 1027.0, 800.0 | 2 | yes |
| recap | 3.5 | its L.GUESS underline at y 810 | 810 | 810 | 0.5 | yes |
| recap | 3.5 | the swapped beads 3 and 4 at (758, 603.6) and (937.2, 603.6) | 758.0, 603.6, 937.2, 603.6 | 758, 603.6, 937.2, 603.6 | 2 | yes |
| recap | 4.3 | "Practise it.": x 170, baseline 150 | 170.0, 150.0 | 170.0, 150.0 | 2 | yes |
| recap | 4.3 | "Interval Trainer": x 170, baseline 250 | 170.0, 250.0 | 170.0, 250.0 | 2 | yes |
| recap | 4.3 | the sentence: x 226, baseline 338 | 226.0, 338.0 | 226.0, 338.0 | 2 | yes |
| recap | 4.3 | "FREE": x 170, baseline 398 | 170.0, 398.0 | 170.0, 398.0 | 2 | yes |
| recap | 4.3 | the address: x 170, baseline 458 | 170.0, 458.0 | 170.0, 458.0 | 2 | yes |
| recap | 4.3 | "then tap Interval Trainer": x 170, baseline 594 | 170.0, 594.0 | 170.0, 594.0 | 2 | yes |
| recap | 4.3 | the address to x 943; underlined at y 474 from "pitch" (x 616 to 943) | 943.4, 616.0, 943.0, 474.0 | 943, 616, 943, 474 | 2 | yes |
| recap | 4.3 | the rule at y 272, x 170 to 970 | 170.0, 970.0, 272.0 | 170, 970, 272 | 2 | yes |
| recap | 4.3 | its glyph x 170 to 210, y 318 to 346 (two beads r 8, the second 24 right and 12 higher) | 170.0, 210.0, 318.0, 346.0 | 170, 210, 318, 346 | 2 | yes |
| recap | 4.3 | the care lines: baselines 652 686 720, to x 870 | 652.0 686.0 720.0; 870.8 | 652.0 686.0 720.0; <= 870 | 2 | yes |
| recap | 4.3 | the rest card's "Rest today": x 1064, baseline 244 | 1064.0, 244.0 | 1064.0, 244.0 | 2 | yes |
| recap | 4.3 | the Leap card's eyebrow: x 1064, baseline 408 | 1064.0, 408.0 | 1064.0, 408.0 | 2 | yes |
| recap | 4.3 | "Ear Lab’s Leap": x 1064, baseline 475 | 1064.0, 475.0 | 1064.0, 475.0 | 2 | yes |
| recap | 4.3 | "two notes: name the interval": x 1112, baseline 530 | 1112.0, 530.0 | 1112.0, 530.0 | 2 | yes |
| recap | 4.3 | panels (geometry, the 2 px stroke centred 1 px out): IT 129 to 1011 from 95; rest 1033 to 1691, 95 to 351; Leap 373 to 621 | 129.0, 1011.0, 95.0, 1033.0, 1691.0, 95.0, 351.0, 373.0, 621.0 | 129, 1011, 95, 1033, 1691, 95, 351, 373, 621 | 2 | yes |
| recap | 4.3 | the Leap card's glyph beads r 8 at (1072, 521) and (1090, 509) | 1072.0, 521.0, 1090.0, 509.0 | 1072, 521, 1090, 509 | 2 | yes |
| recap | 5.9 | the drift landed: the cards up 14 px (the Leap glyph at (1072, 507) and (1090, 495), where L.COLUMN.carry starts) | 1072.0, 507.0, 1090.0, 495.0 | 1072, 507, 1090, 495 | 2 | yes |
| room | 0.2 | F0: world (420,745) x | 420 | 420 | 2 | yes |
| room | 0.2 | F0: world (420,745) y | 745 | 745 | 2 | yes |
| room | 0.2 | F0, at rest: staves and bokeh at their rest alpha (1 / 4, 1 / 5) | 0.250 / 0.200 | 0.250 / 0.200 | 2 | yes |
| room | 0.2 | type layer: its label's left edge on the mid layer twin's | 1000 | 1000 | 0.75 | yes |
| room | 0.2 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 0.2 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.67 | <= 1 | 2 | yes |
| room | 0.2 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 0.2 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 0.2 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 2.8 | F-lift: world (420,745) x | 320 | 320 | 2 | yes |
| room | 2.8 | F-lift: world (420,745) y | 790 | 790 | 2 | yes |
| room | 2.8 | F-lift: world (960,540) x | 968 | 968 | 2 | yes |
| room | 2.8 | F-lift: world (960,540) y | 544 | 544 | 2 | yes |
| room | 2.8 | F-lift, at rest: staves and bokeh at their rest alpha (1 / 4, 1 / 5) | 0.250 / 0.200 | 0.250 / 0.200 | 2 | yes |
| room | 2.8 | type layer: its label's left edge on the mid layer twin's | 1016 | 1016 | 0.75 | yes |
| room | 2.8 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 2.8 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.8 | <= 1 | 2 | yes |
| room | 2.8 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 2.8 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 2.8 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 3.2 | F-bead: world (420,565) x | 960 | 960 | 2 | yes |
| room | 3.2 | F-bead: world (420,565) y | 540 | 540 | 2 | yes |
| room | 3.2 | F-bead: world (420,745) x | 960 | 960 | 2 | yes |
| room | 3.2 | F-bead: world (420,745) y | 972 | 972 | 2 | yes |
| room | 3.2 | type layer: its label's left edge on the mid layer twin's | 2352 | 2352 | 0.75 | yes |
| room | 3.2 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 3.2 | type layer at F-bead (2.4x, beyond its 1.5x: no world type shows here in the film): CSS scale | 1.6 | 1.6 | 0.001 | yes |
| room | 3.2 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 3.2 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 3.2 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 3.6 | F-start: world (420,610) x | 330 | 330 | 2 | yes |
| room | 3.6 | F-start: world (420,610) y | 700 | 700 | 2 | yes |
| room | 3.6 | F-start: world (420,745) x | 330 | 330 | 2 | yes |
| room | 3.6 | F-start: world (420,745) y | 902.5 | 902.5 | 2 | yes |
| room | 3.6 | type layer: its label's left edge on the mid layer twin's | 1200 | 1200 | 0.75 | yes |
| room | 3.6 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 3.6 | type layer: its CSS scale (camera s / 1.5) never above 1 | 1 | <= 1 | 2 | yes |
| room | 3.6 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 3.6 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 3.6 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 8 | F0: world (420,745) x | 420 | 420 | 2 | yes |
| room | 8 | F0: world (420,745) y | 745 | 745 | 2 | yes |
| room | 8 | F0, at rest: staves and bokeh at their rest alpha (1 / 4, 1 / 5) | 0.250 / 0.200 | 0.250 / 0.200 | 2 | yes |
| room | 8 | type layer: its label's left edge on the mid layer twin's | 1000 | 1000 | 0.75 | yes |
| room | 8 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 8 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.67 | <= 1 | 2 | yes |
| room | 8 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 8 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 8 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 16.4 | F-two: world (713,477) x | 712.98 | 713 | 2 | yes |
| room | 16.4 | F-two: world (713,477) y | 477.02 | 477 | 2 | yes |
| room | 16.4 | F-two: world (420,745) x | 402.4 | 402.4 | 2 | yes |
| room | 16.4 | F-two: world (420,745) y | 761.1 | 761.1 | 2 | yes |
| room | 16.4 | the push on L.steady(8): least movement in any 0.5 s window (px) | 3.68 | >= 1 | 2 | yes |
| room | 16.4 | F-two, at rest: staves and bokeh at their rest alpha (1 / 4, 1 / 5) | 0.250 / 0.200 | 0.250 / 0.200 | 2 | yes |
| room | 16.4 | type layer: its label's left edge on the mid layer twin's | 1017.2 | 1017.2 | 0.75 | yes |
| room | 16.4 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 16.4 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.71 | <= 1 | 2 | yes |
| room | 16.4 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 16.4 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 16.4 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 18 | F0: world (420,745) x | 420 | 420 | 2 | yes |
| room | 18 | F0: world (420,745) y | 745 | 745 | 2 | yes |
| room | 18 | F0, at rest: staves and bokeh at their rest alpha (1 / 4, 1 / 5) | 0.250 / 0.200 | 0.250 / 0.200 | 2 | yes |
| room | 18 | type layer: its label's left edge on the mid layer twin's | 1000 | 1000 | 0.75 | yes |
| room | 18 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 18 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.67 | <= 1 | 2 | yes |
| room | 18 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 18 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 18 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 26.82 | F-swap: world (860,820) x | 860 | 860 | 2 | yes |
| room | 26.82 | F-swap: world (860,820) y | 820 | 820 | 2 | yes |
| room | 26.82 | F-swap: world (420,745) x | 393.6 | 393.6 | 2 | yes |
| room | 26.82 | F-swap: world (420,745) y | 740.5 | 740.5 | 2 | yes |
| room | 26.82 | the push on L.steady(8.6): least movement in any 0.5 s window (px) | 3.39 | >= 1 | 2 | yes |
| room | 26.82 | F-swap, at rest: staves and bokeh at their rest alpha (1 / 4, 1 / 5) | 0.250 / 0.200 | 0.250 / 0.200 | 2 | yes |
| room | 26.82 | type layer: its label's left edge on the mid layer twin's | 1008.4 | 1008.4 | 0.75 | yes |
| room | 26.82 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 26.82 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.71 | <= 1 | 2 | yes |
| room | 26.82 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 26.82 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 26.82 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 27.8 | F0: world (420,745) x | 420 | 420 | 2 | yes |
| room | 27.8 | F0: world (420,745) y | 745 | 745 | 2 | yes |
| room | 27.8 | F0, at rest: staves and bokeh at their rest alpha (1 / 4, 1 / 5) | 0.250 / 0.200 | 0.250 / 0.200 | 2 | yes |
| room | 27.8 | type layer: its label's left edge on the mid layer twin's | 1000 | 1000 | 0.75 | yes |
| room | 27.8 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 27.8 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.67 | <= 1 | 2 | yes |
| room | 27.8 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 27.8 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 27.8 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 29.4 | F-turn: world (840,450) x | 840 | 840 | 2 | yes |
| room | 29.4 | F-turn: world (840,450) y | 450 | 450 | 2 | yes |
| room | 29.4 | F-turn: world (1000,200) x | 1032 | 1032 | 2 | yes |
| room | 29.4 | F-turn: world (1000,200) y | 150 | 150 | 2 | yes |
| room | 29.4 | F-turn: world (1640,512) x | 1800 | 1800 | 2 | yes |
| room | 29.4 | F-turn: world (1640,512) y | 524.4 | 524.4 | 2 | yes |
| room | 29.4 | F-turn, at rest: staves and bokeh at their rest alpha (1 / 4, 1 / 5) | 0.250 / 0.200 | 0.250 / 0.200 | 2 | yes |
| room | 29.4 | type layer: its label's left edge on the mid layer twin's | 1032 | 1032 | 0.75 | yes |
| room | 29.4 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 29.4 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.8 | <= 1 | 2 | yes |
| room | 29.4 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 29.4 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 29.4 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 29.7 | F0 (after the matched cut): world (420,745) x | 420 | 420 | 2 | yes |
| room | 29.7 | F0 (after the matched cut): world (420,745) y | 745 | 745 | 2 | yes |
| room | 29.7 | F0 (after the matched cut), at rest: staves and bokeh at their rest alpha (1 / 4, 1 / 5) | 0.250 / 0.200 | 0.250 / 0.200 | 2 | yes |
| room | 29.7 | after the matched cut: near scale back to 1 | 1 | 1 | 0.0005 | yes |
| room | 29.7 | type layer: its label's left edge on the mid layer twin's | 1000 | 1000 | 0.75 | yes |
| room | 29.7 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 29.7 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.67 | <= 1 | 2 | yes |
| room | 29.7 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 29.7 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 29.7 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 36.5 | F-end: world (960,540) x | 960 | 960 | 2 | yes |
| room | 36.5 | F-end: world (960,540) y | 540 | 540 | 2 | yes |
| room | 36.5 | F-end: world (420,745) x | 403.8 | 403.8 | 2 | yes |
| room | 36.5 | F-end: world (420,745) y | 751.15 | 751.15 | 2 | yes |
| room | 36.5 | F-end, at rest: staves and bokeh at their rest alpha (1 / 4, 1 / 5) | 0.250 / 0.200 | 0.250 / 0.200 | 2 | yes |
| room | 36.5 | type layer: its label's left edge on the mid layer twin's | 1001.2 | 1001.2 | 0.75 | yes |
| room | 36.5 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 36.5 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.69 | <= 1 | 2 | yes |
| room | 36.5 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 36.5 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 36.5 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 1.5 | mid-move, push to F-lift: the layers part (far < mid < near, all above 1) | 1.0250 / 1.1000 / 1.1600 | far < mid < near | 2 | yes |
| room | 1.5 | push to F-lift: the near layer's path against the chart over the move (px; speed mid-move 144.8 px/s) | 108.9 | >= 15 | 2 | yes |
| room | 1.5 | type layer: its label's left edge on the mid layer twin's | 1008 | 1008 | 0.75 | yes |
| room | 1.5 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 1.5 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.73 | <= 1 | 2 | yes |
| room | 1.5 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 1.5 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 1.5 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 5.8 | mid-move, pull to F0 from F-start: the layers part (far < mid < near, all above 1) | 1.0625 / 1.2500 / 1.4000 | far < mid < near | 2 | yes |
| room | 5.8 | pull to F0 from F-start: the near layer's path against the chart over the move (px; speed mid-move 99.0 px/s) | 268.95 | >= 15 | 2 | yes |
| room | 5.8 | type layer: its label's left edge on the mid layer twin's | 1100 | 1100 | 0.75 | yes |
| room | 5.8 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 5.8 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.83 | <= 1 | 2 | yes |
| room | 5.8 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 5.8 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 5.8 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 12.2 | mid-move, push to F-two (a slow push): the far layer still (scale, x, y), near > mid > 1 | 1.0000 0.00 0.00 / 1.0300 / 1.0750 | 1.0000 0.00 0.00 / mid < near | 2 | yes |
| room | 12.2 | push to F-two: the near layer's path against the chart over the move (px; speed mid-move 14.2 px/s) | 109.92 | >= 15 | 2 | yes |
| room | 12.2 | push to F-two (a slow push): no change of light: staves and bokeh at their rest alpha (1 / 4, 1 / 5) | 0.250 / 0.201 | 0.250 / 0.200 | 2 | yes |
| room | 12.2 | type layer: its label's left edge on the mid layer twin's | 1008.6 | 1008.6 | 0.75 | yes |
| room | 12.2 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 12.2 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.69 | <= 1 | 2 | yes |
| room | 12.2 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 12.2 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 12.2 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 17.2 | mid-move, pull to F0 (the return from a slow push): far still at 1, near > mid > 1, near 2.5 times the chart | 1.0000 / 1.0300 / 1.0750 | 1.0000 / mid < near | 2 | yes |
| room | 17.2 | pull to F0: the near layer's path against the chart over the move (px; speed mid-move 266.6 px/s) | 110.21 | >= 15 | 2 | yes |
| room | 17.2 | type layer: its label's left edge on the mid layer twin's | 1008.6 | 1008.6 | 0.75 | yes |
| room | 17.2 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 17.2 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.69 | <= 1 | 2 | yes |
| room | 17.2 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 17.2 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 17.2 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 22.5 | mid-move, push to F-swap (a slow push): the far layer still (scale, x, y), near > mid > 1 | 1.0000 0.00 0.00 / 1.0300 / 1.0750 | 1.0000 0.00 0.00 / mid < near | 2 | yes |
| room | 22.5 | push to F-swap: the near layer's path against the chart over the move (px; speed mid-move 13.1 px/s) | 109.19 | >= 15 | 2 | yes |
| room | 22.5 | push to F-swap (a slow push): no change of light: staves and bokeh at their rest alpha (1 / 4, 1 / 5) | 0.250 / 0.200 | 0.250 / 0.200 | 2 | yes |
| room | 22.5 | type layer: its label's left edge on the mid layer twin's | 1004.2 | 1004.2 | 0.75 | yes |
| room | 22.5 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 22.5 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.69 | <= 1 | 2 | yes |
| room | 22.5 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 22.5 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 22.5 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 27.24 | mid-move, pull to F0 (the return from a slow push): far still at 1, near > mid > 1, near 2.5 times the chart | 1.0000 / 1.0300 / 1.0750 | 1.0000 / mid < near | 2 | yes |
| room | 27.24 | pull to F0: the near layer's path against the chart over the move (px; speed mid-move 391.7 px/s) | 109.62 | >= 15 | 2 | yes |
| room | 27.24 | type layer: its label's left edge on the mid layer twin's | 1004.2 | 1004.2 | 0.75 | yes |
| room | 27.24 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 27.24 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.69 | <= 1 | 2 | yes |
| room | 27.24 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 27.24 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 27.24 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 28.6 | mid-move, push to F-turn: the layers part (far < mid < near, all above 1) | 1.0250 / 1.1000 / 1.1600 | far < mid < near | 2 | yes |
| room | 28.6 | push to F-turn: the near layer's path against the chart over the move (px; speed mid-move 285.9 px/s) | 118.49 | >= 15 | 2 | yes |
| room | 28.6 | type layer: its label's left edge on the mid layer twin's | 1016 | 1016 | 0.75 | yes |
| room | 28.6 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 28.6 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.73 | <= 1 | 2 | yes |
| room | 28.6 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 28.6 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 28.6 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| room | 33.1 | mid-move, push to F-end (a slow push): the far layer still (scale, x, y), near > mid > 1 | 1.0000 0.00 0.00 / 1.0150 / 1.0375 | 1.0000 0.00 0.00 / mid < near | 2 | yes |
| room | 33.1 | push to F-end: the near layer's path against the chart over the move (px; speed mid-move 11.9 px/s) | 47.09 | >= 15 | 2 | yes |
| room | 33.1 | push to F-end (a slow push): no change of light: staves and bokeh at their rest alpha (1 / 4, 1 / 5) | 0.250 / 0.200 | 0.250 / 0.200 | 2 | yes |
| room | 33.1 | type layer: its label's left edge on the mid layer twin's | 1000.6 | 1000.6 | 0.75 | yes |
| room | 33.1 | type layer: its label 60 world px above its twin | 60 | 60 | 0.75 | yes |
| room | 33.1 | type layer: its CSS scale (camera s / 1.5) never above 1 | 0.68 | <= 1 | 2 | yes |
| room | 33.1 | frame-fixed label: same box (x, y, w, h) as at the first probe | 1440.00 84.00 279.09 45.00 | 1440.00 84.00 279.09 45.00 | 2 | yes |
| room | 33.1 | host boxes at the corners: same boxes as at the first probe | 30.5,648.0,159.0 1720.5,648.0,159.0 | 30.5,648.0,159.0 1720.5,648.0,159.0 | 2 | yes |
| room | 33.1 | floor line stays at y 840 (screen space) | 840 | 840 | 0.5 | yes |
| specimen | 0.5 | growing out of band 1: bead copy 1 on its route (half its time, power2.inOut) | 1120.8, 96.0 r 19.5 | 1120.8, 96.0 r 19.5 | 2 | yes |
| specimen | 0.5 | band 1's routes (the leap's, the tone's) cross above y 130: their highest points | (771, 96) (892, 96) (1251, 96) (1370, 96) | y under 130 | 2 | yes |
| specimen | 0.5 | band 2's routes (the semitone's) go out past x 1120 first: y where they pass x 1120 | 1120, 593 / 1120, 616 | still on band 2's level (y > 560) | 2 | yes |
| specimen | 1.2 | chip "interval" x 1180 to 1312, centred y 112 | 1180.0 to 1312.3 | 1180 to 1312 | 2 | yes |
| specimen | 1.2 | "the distance between two notes" x 1328 to 1755, on the chip's baseline (120) | 1328.0 to 1754.2, 119.7 | 1328 to 1755, 120 | 2 | yes |
| specimen | 1.5 | the question x 1180 to 1610, baseline 122 | 1180.0 to 1610.2, 122.0 | 1180 to 1610, 122 | 2 | yes |
| specimen | 1.5 | its ring timer centred (1644, 106) | 1644.2, 106.5 | 1644, 106 | 2 | yes |
| specimen | 1.5 | the 13th gap's link: from "star" (1010, 196.25) to How's pitch a column on (1130, 241.25), under its "−2" (x 1070) | 1010.00, 196.25 to 1130.00, 241.25 | 1010.00, 196.25 to 1130.00, 241.25 | 2 | yes |
| specimen | 1.5 | ... at the line's weight (3 px at 0.75) and 40 %, ending at its dashed ring's outer edge (r 14.25, 2.25 px): line end; ring r, width, dash; line width; alphas; ring shown | 1115.60, 235.85; 14.25 2.25 5.25 4.50; 3.00; 0.4/0.4; 1.000 | 1115.60, 235.85; 14.25 2.25 5.25 4.50; 3.00; 0.4/0.4; 1.000 | 2 | yes |
| specimen | 3.3 | leap: first bead (1440,606) | 1440.0, 606.0 r 24.0 | 1440, 606 r 24 | 2 | yes |
| specimen | 3.3 | leap: second bead (1570,270) | 1570.0, 270.0 | 1570, 270 | 2 | yes |
| specimen | 3.3 | leap: measure x 1352, y 606 to 270 | 1352.0, 606.0 to 270.0 | 1352, 606 to 270 | 2 | yes |
| specimen | 3.3 | leap: number "+7" right-aligned x 1330, baseline 460 | 1330.0, 460.0 | 1330, 460 | 2 | yes |
| specimen | 3.3 | leap: its baseline 22 px under the measure's middle | 22 | 22 | 0.01 | yes |
| specimen | 3.3 | leap: label "C up to G: 7 semitones" x 1180, baseline 678 | 1180.0, 678.0 | 1180, 678 | 2 | yes |
| specimen | 3.3 | its seven rows counted (C sharp to G) | 1.0 1.0 1.0 1.0 1.0 1.0 1.0 | 1.0 x 7 | 2 | yes |
| specimen | 3.3 | the ticks at its six row lines between | 7 | 6 | 2 | yes |
| specimen | 3.7 | "+7" travelling, half way: seen (alpha 1), on its route, shrinking to 48 | 1.00, x 852.0, baseline 466.0, size 48.0 | 1.00, x 852.1, baseline 466.0 | 2 | yes |
| specimen | 3.7 | its route ends centred on gap 2 of strip 1 (x 470), baseline 466 | 470.00, 466.00 | 470.00, 466.00 | 2 | yes |
| specimen | 4.85 | tone: first bead (1440,174) | 1440.0, 174.0 r 24.0 | 1440, 174 r 24 | 2 | yes |
| specimen | 4.85 | tone: second bead (1570,270) | 1570.0, 270.0 | 1570, 270 | 2 | yes |
| specimen | 4.85 | tone: measure x 1352, y 270 to 174 | 1352.0, 270.0 to 174.0 | 1352, 270 to 174 | 2 | yes |
| specimen | 4.85 | tone: number "−2" right-aligned x 1330, baseline 244 | 1330.0, 244.0 | 1330, 244 | 2 | yes |
| specimen | 4.85 | tone: its baseline 22 px under the measure's middle | 22 | 22 | 0.01 | yes |
| specimen | 4.85 | tone: label "a tone" x 1610, baseline 235 (beside its pair, LEAD-ANSWERS 77) | 1610.0, 235.0 | 1610, 235 | 2 | yes |
| specimen | 6.35 | semitone: first bead (1440,366) | 1440.0, 366.0 r 24.0 | 1440, 366 r 24 | 2 | yes |
| specimen | 6.35 | semitone: second bead (1570,414) | 1570.0, 414.0 | 1570, 414 | 2 | yes |
| specimen | 6.35 | semitone: measure x 1352, y 414 to 366 | 1352.0, 414.0 to 366.0 | 1352, 414 to 366 | 2 | yes |
| specimen | 6.35 | semitone: number "−1" right-aligned x 1330, baseline 412 | 1330.0, 412.0 | 1330, 412 | 2 | yes |
| specimen | 6.35 | semitone: its baseline 22 px under the measure's middle | 22 | 22 | 0.01 | yes |
| specimen | 6.35 | semitone: label "a semitone" x 1610, baseline 403 (beside its pair, LEAD-ANSWERS 77) | 1610.0, 403.0 | 1610, 403 | 2 | yes |
| specimen | 7 | "−1" travelling (0.4 of 0.6 s): seen, on its route down the specimen's left and along strip 2 | 1.00, x 620.2, baseline 820.0 | 1.00, x 620.2, baseline 820.0 | 2 | yes |
| specimen | 7.5 | "−1" arrived in strip 2 gap 2: centred x 470, baseline 820 | 470.0, 820.0 | 470, 820 | 2 | yes |
| specimen | 7.5 | the 13th gap's "−2" at x 1070, baseline 466, under its link | 1070.0, 466.0 | 1070, 466 | 2 | yes |
| specimen | 7.95 | the ladder: "F" centred x 1222 on its row (366: baseline half a capital under) | 1222.0, 382.9 | 1222, 382.9 | 2 | yes |
| specimen | 7.95 | "E" on its row (414) | 430.92 | 430.92 | 0.5 | yes |
| specimen | 7.95 | chip "step" x 426 to 513 | 426.0 to 512.5 | 426 to 513 | 2 | yes |
| specimen | 9.5 | chip "leap" x 500 to 587 | 500.0 to 586.9 | 500 to 587 | 2 | yes |
| specimen | 9.5 | "same" centred x 350, baseline 326 | 350.0, 326.0 | 350, 326 | 2 | yes |
| specimen | 9.5 | the leap's ladder C D E F G, the three between at ink-2 | rgb(230,237,243) rgb(168,179,191) rgb(168,179,191) rgb(168,179,191) rgb(230,237,243) | ends one colour, the three between another | 2 | yes |
| specimen | 9.5 | the tally x 1180 to 1587, baseline 678 | 1180.0 to 1587.0, 678.0 | 1180 to 1587, 678 | 2 | yes |
| stairs | 0.6 | rising: stair 1 (from 0.20, 0.4 s, power2.out) height of 76 at 0.60 | 76 | 76 | 0.5 | yes |
| stairs | 0.6 | stair 6 not yet risen (starts 0.60) | 0 | 0 | 0.01 | yes |
| stairs | 1.5 | stair 1: tread y 535 | 535 | 535 | 2 | yes |
| stairs | 1.5 | stair 1: x 444 to 556 | 444.0 to 556.0 | 444.0 to 556.0 | 2 | yes |
| stairs | 1.5 | stair 1: foot 611 | 611 | 611 | 2 | yes |
| stairs | 1.5 | name "do": centred x 500 | 500 | 500 | 2 | yes |
| stairs | 1.5 | name "do": baseline 598 | 598 | 598 | 2 | yes |
| stairs | 1.5 | stair 2: tread y 475 | 475 | 475 | 2 | yes |
| stairs | 1.5 | stair 2: x 564 to 676 | 564.0 to 676.0 | 564.0 to 676.0 | 2 | yes |
| stairs | 1.5 | stair 2: foot 611 | 611 | 611 | 2 | yes |
| stairs | 1.5 | name "re": centred x 620 | 620 | 620 | 2 | yes |
| stairs | 1.5 | name "re": baseline 598 | 598 | 598 | 2 | yes |
| stairs | 1.5 | stair 3: tread y 415 | 415 | 415 | 2 | yes |
| stairs | 1.5 | stair 3: x 684 to 796 | 684.0 to 796.0 | 684.0 to 796.0 | 2 | yes |
| stairs | 1.5 | stair 3: foot 611 | 611 | 611 | 2 | yes |
| stairs | 1.5 | name "mi": centred x 740 | 740 | 740 | 2 | yes |
| stairs | 1.5 | name "mi": baseline 598 | 598 | 598 | 2 | yes |
| stairs | 1.5 | stair 4: tread y 385 | 385 | 385 | 2 | yes |
| stairs | 1.5 | stair 4: x 804 to 916 | 804.0 to 916.0 | 804.0 to 916.0 | 2 | yes |
| stairs | 1.5 | stair 4: foot 611 | 611 | 611 | 2 | yes |
| stairs | 1.5 | name "fa": centred x 860 | 860 | 860 | 2 | yes |
| stairs | 1.5 | name "fa": baseline 598 | 598 | 598 | 2 | yes |
| stairs | 1.5 | stair 5: tread y 325 | 325 | 325 | 2 | yes |
| stairs | 1.5 | stair 5: x 924 to 1036 | 924.0 to 1036.0 | 924.0 to 1036.0 | 2 | yes |
| stairs | 1.5 | stair 5: foot 611 | 611 | 611 | 2 | yes |
| stairs | 1.5 | name "so": centred x 980 | 980 | 980 | 2 | yes |
| stairs | 1.5 | name "so": baseline 598 | 598 | 598 | 2 | yes |
| stairs | 1.5 | stair 6: tread y 265 | 265 | 265 | 2 | yes |
| stairs | 1.5 | stair 6: x 1044 to 1156 | 1044.0 to 1156.0 | 1044.0 to 1156.0 | 2 | yes |
| stairs | 1.5 | stair 6: foot 611 | 611 | 611 | 2 | yes |
| stairs | 1.5 | name "la": centred x 1100 | 1100 | 1100 | 2 | yes |
| stairs | 1.5 | name "la": baseline 598 | 598 | 598 | 2 | yes |
| stairs | 1.5 | stair 7: tread y 205 | 205 | 205 | 2 | yes |
| stairs | 1.5 | stair 7: x 1164 to 1276 | 1164.0 to 1276.0 | 1164.0 to 1276.0 | 2 | yes |
| stairs | 1.5 | stair 7: foot 611 | 611 | 611 | 2 | yes |
| stairs | 1.5 | name "ti": centred x 1220 | 1220 | 1220 | 2 | yes |
| stairs | 1.5 | name "ti": baseline 598 | 598 | 598 | 2 | yes |
| stairs | 1.5 | stair 8: tread y 175 | 175 | 175 | 2 | yes |
| stairs | 1.5 | stair 8: x 1284 to 1396 | 1284.0 to 1396.0 | 1284.0 to 1396.0 | 2 | yes |
| stairs | 1.5 | stair 8: foot 611 | 611 | 611 | 2 | yes |
| stairs | 1.5 | name "do": centred x 1340 | 1340 | 1340 | 2 | yes |
| stairs | 1.5 | name "do": baseline 598 | 598 | 598 | 2 | yes |
| stairs | 1.5 | the rim outside the block: its 2 px stroke centred 1 px out (geometry x 443), so its ink runs 442 to 444, the box's edge 444 its inner edge | 443 | 443 | 0.25 | yes |
| stairs | 1.5 | "E" centred over stair 2 (620), baseline 459 | 620.0, 459.0 | 620.0, 459.0 | 2 | yes |
| stairs | 1.5 | "?" centred over stair 3 (740), baseline 399 | 740.0, 399.0 | 740.0, 399.0 | 2 | yes |
| stairs | 1.5 | "D" right-aligned x 448, baseline 521 | 448.0, 521.0 | 448.0, 521.0 | 2 | yes |
| stairs | 1.5 | the house: x 472 to 528, y 469 to 521 (its outline centred on the path, 3 px) | 473.5 to 526.5, 470.5 to 519.5 | 472 to 528, 469 to 521 | 2 | yes |
| stairs | 1.5 | the question: x 642 to 1198, baseline 690 | 641.6 to 1198.4, 690.0 | 641.6 to 1198.4, 690 | 2 | yes |
| stairs | 1.5 | its ring timer centred (1232, 675) | 1232.4, 674.5 | 1232, 675 | 2 | yes |
| stairs | 3 | "D" at the peak of its pulse (1.2 about its left baseline): its right edge to the house's left wall (472) | 16.83 | 16.8 | 2 | yes |
| stairs | 3.5 | "F♯" centred over stair 3, baseline 399 | 740.0, 399.0 | 740, 399 | 2 | yes |
| stairs | 3.5 | "mi = F♯" centred x 920, baseline 690 | 920.0, 690.0 | 920, 690 | 2 | yes |
| stairs | 3.5 | "the names move with home" centred, baseline 752 | 920.6, 752.0 | 920, 752 | 2 | yes |
| stairs | 3.5 | the house lit (its ink fill) | 1.000 | 1.000 | 2 | yes |
| stairs | 5 | chip "interval": x 566 to 747 | 565.8 to 746.8 | 566 to 747 | 2 | yes |
| stairs | 5 | chip "step": x 771 to 885 | 770.8 to 884.6 | 771 to 885 | 2 | yes |
| stairs | 5 | chip "leap": x 909 to 1023 | 908.6 to 1023.0 | 909 to 1023 | 2 | yes |
| stairs | 5 | chip "transpose": x 1047 to 1274 | 1047.0 to 1274.2 | 1047 to 1274 | 2 | yes |
| stairs | 5 | the chips 66 high, y 693 to 759 inside, the 1.5 px stroke outside: geometry 692.25 to 759.75 (ink 691.5 to 760.5) | 692.25 to 759.75 | 692.25 to 759.75 | 2 | yes |
| stairs | 5 | the chip's word on L.capBase (cy 726, 44 px) | 737.22 | 737.22 | 0.5 | yes |
| stairs | 5 | the kicker centred x 920, baseline 676 | 920.0, 676.0 | 920, 676 | 2 | yes |
| stairs | 6.5 | S5: the blocks at 25 % | 0.25 | 0.25 | 0.001 | yes |
| stairs | 6.5 | their names hidden | 0 | 0 | 0.001 | yes |
| swap | 0.4 | never both drawn: frames of 37 (0.40 to 1.00, every 1/60 s) with both alphas over 0 | 0 | 0 | 0 | yes |
| swap | 0.4 | ... the alphas linear: old 1 to 0 over 0.50 to 0.62, new 0 to 1 over 0.62 to 0.75 (worst difference) | 0 | 0 | 0.002 | yes |
| swap | 0.4 | "Your turn." at rest: baseline 200 | 200 | 200 | 0.5 | yes |
| swap | 0.56 | mid-switch, the old half out: alpha 0.5 | 0.5 | 0.5 | 0.01 | yes |
| swap | 0.56 | ... risen (power2.in, GSAP's cubic, over 0.12 s: 12 x 0.125 = 1.5 px): baseline 198.5 | 198.5 | 198.5 | 0.3 | yes |
| swap | 0.56 | ... the new not yet drawn | 0 | 0 | 0 | yes |
| swap | 0.69 | mid-switch, the old gone | 0 | 0 | 0 | yes |
| swap | 0.69 | ... the new half in: alpha 0.538 (0.07 of 0.13 s) | 0.54 | 0.54 | 0.01 | yes |
| swap | 0.69 | ... rising from 12 px below (power2.out, cubic): baseline 200 + 12 (1 - 0.538) cubed = 201.2 | 201.18 | 201.18 | 0.3 | yes |
| swap | 1 | "How did that feel?" in place: baseline 200, x 260 | 200.0, 257 | 200.0, 260 (its italic overhang aside) | 2 | yes |
| swap | 1 | ... at full alpha, the old gone | 1 0 | 1 0 | 2 | yes |
| tune | 0.5 | frame 0: bead 1 x | 420 | 420 | 2 | yes |
| tune | 0.5 | frame 0: bead 1 y | 745 | 745 | 2 | yes |
| tune | 0.5 | frame 0: bead 2 x | 580 | 580 | 2 | yes |
| tune | 0.5 | frame 0: bead 2 y | 745 | 745 | 2 | yes |
| tune | 0.5 | frame 0: bead 3 x | 740 | 740 | 2 | yes |
| tune | 0.5 | frame 0: bead 3 y | 535 | 535 | 2 | yes |
| tune | 0.5 | frame 0: bead 4 x | 900 | 900 | 2 | yes |
| tune | 0.5 | frame 0: bead 4 y | 535 | 535 | 2 | yes |
| tune | 0.5 | frame 0: bead 5 x | 1060 | 1060 | 2 | yes |
| tune | 0.5 | frame 0: bead 5 y | 475 | 475 | 2 | yes |
| tune | 0.5 | frame 0: bead 6 x | 1220 | 1220 | 2 | yes |
| tune | 0.5 | frame 0: bead 6 y | 475 | 475 | 2 | yes |
| tune | 0.5 | frame 0: bead 7 x | 1380 | 1380 | 2 | yes |
| tune | 0.5 | frame 0: bead 7 y | 535 | 535 | 2 | yes |
| tune | 0.5 | frame 0: bead r | 20 | 20 | 0.5 | yes |
| tune | 0.5 | frame 0: rows x 340 to 1500 (left) | 340 | 340 | 2 | yes |
| tune | 0.5 | rows right | 1500 | 1500 | 2 | yes |
| tune | 0.5 | rows top 280 | 280 | 280 | 2 | yes |
| tune | 0.5 | rows foot 760 | 760 | 760 | 2 | yes |
| tune | 0.5 | copy 1 centre | 565420 | 565420 | 2 | yes |
| tune | 0.5 | copy 2 centre | 565580 | 565580 | 2 | yes |
| tune | 0.5 | copy 3 centre | 355740 | 355740 | 2 | yes |
| tune | 0.5 | copy 4 centre | 355900 | 355900 | 2 | yes |
| tune | 0.5 | copy 5 centre | 296060 | 296060 | 2 | yes |
| tune | 0.5 | copy 6 centre | 296220 | 296220 | 2 | yes |
| tune | 0.5 | copy 7 centre | 356380 | 356380 | 2 | yes |
| tune | 0.5 | no joining line at frame 0 (segment 1 has no path) | none | none | 2 | yes |
| tune | 0.5 | "?" x 1430 | 1430 | 1430 | 0.01 | yes |
| tune | 0.5 | "?" baseline 375 | 375 | 375 | 0.01 | yes |
| tune | 1.5 | lit bead 1 on F♯ at (420, 565) | 565 | 565 | 2 | yes |
| tune | 1.5 | lit halo reaches 12 px past the bead (r 32) | 32 | 32 | 0.5 | yes |
| tune | 1.5 | lit blue | #58a6ff | #58a6ff | 2 | yes |
| tune | 1.5 | bead 4 lit orange | #ff7448 | #ff7448 | 2 | yes |
| tune | 1.5 | gold segment 2: 5 units, glow 10 at 30 % | 5/10/0.3 | 5/10/0.3 | 2 | yes |
| tune | 1.5 | ghost bead: 2-unit chrome ring at 35 % | 2/0.35 | 2/0.35 | 2 | yes |
| tune | 1.5 | arrow 1 from (420, 721) to (420, 591) | M420.00 721.00L420.00 591.00 | M420.00 721.00L420.00 591.00 | 2 | yes |
| tune | 2.5 | P0: bead 1 x | 420 | 420 | 2 | yes |
| tune | 2.5 | P0: bead 1 y | 610 | 610 | 2 | yes |
| tune | 2.5 | P0: bead 2 x | 580 | 580 | 2 | yes |
| tune | 2.5 | P0: bead 2 y | 610 | 610 | 2 | yes |
| tune | 2.5 | P0: bead 3 x | 740 | 740 | 2 | yes |
| tune | 2.5 | P0: bead 3 y | 400 | 400 | 2 | yes |
| tune | 2.5 | P0: bead 4 x | 900 | 900 | 2 | yes |
| tune | 2.5 | P0: bead 4 y | 400 | 400 | 2 | yes |
| tune | 2.5 | P0: bead 5 x | 1060 | 1060 | 2 | yes |
| tune | 2.5 | P0: bead 5 y | 340 | 340 | 2 | yes |
| tune | 2.5 | P0: bead 6 x | 1220 | 1220 | 2 | yes |
| tune | 2.5 | P0: bead 6 y | 340 | 340 | 2 | yes |
| tune | 2.5 | P0: bead 7 x | 1380 | 1380 | 2 | yes |
| tune | 2.5 | P0: bead 7 y | 400 | 400 | 2 | yes |
| tune | 2.5 | P0: bead r | 20 | 20 | 0.5 | yes |
| tune | 3.5 | P1: bead 1 x | 360 | 360 | 2 | yes |
| tune | 3.5 | P1: bead 1 y | 708 | 708 | 2 | yes |
| tune | 3.5 | P1: bead 2 x | 552 | 552 | 2 | yes |
| tune | 3.5 | P1: bead 2 y | 708 | 708 | 2 | yes |
| tune | 3.5 | P1: bead 3 x | 744 | 744 | 2 | yes |
| tune | 3.5 | P1: bead 3 y | 456 | 456 | 2 | yes |
| tune | 3.5 | P1: bead 4 x | 936 | 936 | 2 | yes |
| tune | 3.5 | P1: bead 4 y | 456 | 456 | 2 | yes |
| tune | 3.5 | P1: bead 5 x | 1128 | 1128 | 2 | yes |
| tune | 3.5 | P1: bead 5 y | 384 | 384 | 2 | yes |
| tune | 3.5 | P1: bead 6 x | 1320 | 1320 | 2 | yes |
| tune | 3.5 | P1: bead 6 y | 384 | 384 | 2 | yes |
| tune | 3.5 | P1: bead 7 x | 1512 | 1512 | 2 | yes |
| tune | 3.5 | P1: bead 7 y | 456 | 456 | 2 | yes |
| tune | 3.5 | P1: bead r | 24 | 24 | 0.5 | yes |
| tune | 3.5 | P1 rows x 264 | 264 | 264 | 2 | yes |
| tune | 3.5 | P1 rows to x 1656 | 1656 | 1656 | 2 | yes |
| tune | 3.5 | P1 rows y 150 | 150 | 150 | 2 | yes |
| tune | 3.5 | P1 rows to y 726 | 726 | 726 | 2 | yes |
| tune | 3.5 | mark 1 "same": centre x | 456 | 456 | 2 | yes |
| tune | 3.5 | mark 1: baseline | 772 | 772 | 0.01 | yes |
| tune | 3.5 | mark 2 "up": centre x | 648 | 648 | 2 | yes |
| tune | 3.5 | mark 2: baseline | 772 | 772 | 0.01 | yes |
| tune | 3.5 | mark 3 "same": centre x | 840 | 840 | 2 | yes |
| tune | 3.5 | mark 3: baseline | 772 | 772 | 0.01 | yes |
| tune | 3.5 | mark 4 "up": centre x | 1032 | 1032 | 2 | yes |
| tune | 3.5 | mark 4: baseline | 772 | 772 | 0.01 | yes |
| tune | 3.5 | mark 5 "same": centre x | 1224 | 1224 | 2 | yes |
| tune | 3.5 | mark 5: baseline | 772 | 772 | 0.01 | yes |
| tune | 3.5 | mark 6 "down": centre x | 1416 | 1416 | 2 | yes |
| tune | 3.5 | mark 6: baseline | 772 | 772 | 0.01 | yes |
| tune | 4.5 | band 1: bead 1 x | 290 | 290 | 2 | yes |
| tune | 4.5 | band 1: bead 1 y | 353.75 | 353.75 | 2 | yes |
| tune | 4.5 | band 1: bead 2 x | 410 | 410 | 2 | yes |
| tune | 4.5 | band 1: bead 2 y | 353.75 | 353.75 | 2 | yes |
| tune | 4.5 | band 1: bead 3 x | 530 | 530 | 2 | yes |
| tune | 4.5 | band 1: bead 3 y | 196.25 | 196.25 | 2 | yes |
| tune | 4.5 | band 1: bead 4 x | 650 | 650 | 2 | yes |
| tune | 4.5 | band 1: bead 4 y | 196.25 | 196.25 | 2 | yes |
| tune | 4.5 | band 1: bead 5 x | 770 | 770 | 2 | yes |
| tune | 4.5 | band 1: bead 5 y | 151.25 | 151.25 | 2 | yes |
| tune | 4.5 | band 1: bead 6 x | 890 | 890 | 2 | yes |
| tune | 4.5 | band 1: bead 6 y | 151.25 | 151.25 | 2 | yes |
| tune | 4.5 | band 1: bead 7 x | 1010 | 1010 | 2 | yes |
| tune | 4.5 | band 1: bead 7 y | 196.25 | 196.25 | 2 | yes |
| tune | 4.5 | band 1: bead r | 15 | 15 | 0.5 | yes |
| tune | 4.5 | band 2: bead 1 x | 290 | 290 | 2 | yes |
| tune | 4.5 | band 2: bead 1 y | 595.25 | 595.25 | 2 | yes |
| tune | 4.5 | band 2: bead 2 x | 410 | 410 | 2 | yes |
| tune | 4.5 | band 2: bead 2 y | 595.25 | 595.25 | 2 | yes |
| tune | 4.5 | band 2: bead 3 x | 530 | 530 | 2 | yes |
| tune | 4.5 | band 2: bead 3 y | 617.75 | 617.75 | 2 | yes |
| tune | 4.5 | band 2: bead 4 x | 650 | 650 | 2 | yes |
| tune | 4.5 | band 2: bead 4 y | 617.75 | 617.75 | 2 | yes |
| tune | 4.5 | band 2: bead 5 x | 770 | 770 | 2 | yes |
| tune | 4.5 | band 2: bead 5 y | 662.75 | 662.75 | 2 | yes |
| tune | 4.5 | band 2: bead 6 x | 890 | 890 | 2 | yes |
| tune | 4.5 | band 2: bead 6 y | 662.75 | 662.75 | 2 | yes |
| tune | 4.5 | band 2: bead 7 x | 1010 | 1010 | 2 | yes |
| tune | 4.5 | band 2: bead 7 y | 707.75 | 707.75 | 2 | yes |
| tune | 4.5 | band 1 rows x 230 | 230 | 230 | 2 | yes |
| tune | 4.5 | to 1100 | 1100 | 1100 | 2 | yes |
| tune | 4.5 | y 140 | 140 | 140 | 2 | yes |
| tune | 4.5 | to 365 | 365 | 365 | 2 | yes |
| tune | 4.5 | band 2 rows y 494 | 494 | 494 | 2 | yes |
| tune | 4.5 | to 719 | 719 | 719 | 2 | yes |
| tune | 4.5 | syllable 1 1 "Twin-": centre x | 290 | 290 | 2 | yes |
| tune | 4.5 | syllable 1 1: baseline | 414 | 414 | 0.01 | yes |
| tune | 4.5 | syllable 1 2 "kle,": centre x | 410 | 410 | 2 | yes |
| tune | 4.5 | syllable 1 2: baseline | 414 | 414 | 0.01 | yes |
| tune | 4.5 | syllable 1 3 "twin-": centre x | 530 | 530 | 2 | yes |
| tune | 4.5 | syllable 1 3: baseline | 414 | 414 | 0.01 | yes |
| tune | 4.5 | syllable 1 4 "kle,": centre x | 650 | 650 | 2 | yes |
| tune | 4.5 | syllable 1 4: baseline | 414 | 414 | 0.01 | yes |
| tune | 4.5 | syllable 1 5 "lit-": centre x | 770 | 770 | 2 | yes |
| tune | 4.5 | syllable 1 5: baseline | 414 | 414 | 0.01 | yes |
| tune | 4.5 | syllable 1 6 "tle": centre x | 890 | 890 | 2 | yes |
| tune | 4.5 | syllable 1 6: baseline | 414 | 414 | 0.01 | yes |
| tune | 4.5 | syllable 1 7 "star": centre x | 1010.12 | 1010 | 2 | yes |
| tune | 4.5 | syllable 1 7: baseline | 414 | 414 | 0.01 | yes |
| tune | 4.5 | number 1 1 "0": centre x | 350 | 350 | 2 | yes |
| tune | 4.5 | number 1 1: baseline | 466 | 466 | 0.01 | yes |
| tune | 4.5 | number 1 2 "+7": centre x | 470 | 470 | 2 | yes |
| tune | 4.5 | number 1 2: baseline | 466 | 466 | 0.01 | yes |
| tune | 4.5 | number 1 3 "0": centre x | 590 | 590 | 2 | yes |
| tune | 4.5 | number 1 3: baseline | 466 | 466 | 0.01 | yes |
| tune | 4.5 | number 1 4 "+2": centre x | 710 | 710 | 2 | yes |
| tune | 4.5 | number 1 4: baseline | 466 | 466 | 0.01 | yes |
| tune | 4.5 | number 1 5 "0": centre x | 830 | 830 | 2 | yes |
| tune | 4.5 | number 1 5: baseline | 466 | 466 | 0.01 | yes |
| tune | 4.5 | number 1 6 "−2": centre x | 950 | 950 | 2 | yes |
| tune | 4.5 | number 1 6: baseline | 466 | 466 | 0.01 | yes |
| tune | 4.5 | number 1 7 "−2": centre x | 1070 | 1070 | 2 | yes |
| tune | 4.5 | number 1 7: baseline | 466 | 466 | 0.01 | yes |
| tune | 4.5 | number 2 1 "0": centre x | 350 | 350 | 2 | yes |
| tune | 4.5 | number 2 1: baseline | 820 | 820 | 0.01 | yes |
| tune | 4.5 | number 2 2 "−1": centre x | 470 | 470 | 2 | yes |
| tune | 4.5 | number 2 2: baseline | 820 | 820 | 0.01 | yes |
| tune | 4.5 | number 2 3 "0": centre x | 590 | 590 | 2 | yes |
| tune | 4.5 | number 2 3: baseline | 820 | 820 | 0.01 | yes |
| tune | 4.5 | number 2 4 "−2": centre x | 710 | 710 | 2 | yes |
| tune | 4.5 | number 2 4: baseline | 820 | 820 | 0.01 | yes |
| tune | 4.5 | number 2 5 "0": centre x | 830 | 830 | 2 | yes |
| tune | 4.5 | number 2 5: baseline | 820 | 820 | 0.01 | yes |
| tune | 4.5 | number 2 6 "−2": centre x | 950 | 950 | 2 | yes |
| tune | 4.5 | number 2 6: baseline | 820 | 820 | 0.01 | yes |
| tune | 4.5 | a fall is a true minus (U+2212) | 8722 | 8722 | 2 | yes |
| tune | 5.5 | P7 on E (C + 120 up): bead 1 x | 360 | 360 | 2 | yes |
| tune | 5.5 | P7 on E (C + 120 up): bead 1 y | 430 | 430 | 2 | yes |
| tune | 5.5 | P7 on E (C + 120 up): bead 2 x | 520 | 520 | 2 | yes |
| tune | 5.5 | P7 on E (C + 120 up): bead 2 y | 430 | 430 | 2 | yes |
| tune | 5.5 | P7 on E (C + 120 up): bead 3 x | 680 | 680 | 2 | yes |
| tune | 5.5 | P7 on E (C + 120 up): bead 3 y | 220 | 220 | 2 | yes |
| tune | 5.5 | P7 on E (C + 120 up): bead 4 x | 840 | 840 | 2 | yes |
| tune | 5.5 | P7 on E (C + 120 up): bead 4 y | 220 | 220 | 2 | yes |
| tune | 5.5 | P7 on E (C + 120 up): bead 5 x | 1000 | 1000 | 2 | yes |
| tune | 5.5 | P7 on E (C + 120 up): bead 5 y | 160 | 160 | 2 | yes |
| tune | 5.5 | P7 on E (C + 120 up): bead 6 x | 1160 | 1160 | 2 | yes |
| tune | 5.5 | P7 on E (C + 120 up): bead 6 y | 160 | 160 | 2 | yes |
| tune | 5.5 | P7 on E (C + 120 up): bead 7 x | 1320 | 1320 | 2 | yes |
| tune | 5.5 | P7 on E (C + 120 up): bead 7 y | 220 | 220 | 2 | yes |
| tune | 5.5 | P7 on E (C + 120 up): bead r | 20 | 20 | 0.5 | yes |
| tune | 5.5 | P7 ghost on C: bead 1 x | 360 | 360 | 2 | yes |
| tune | 5.5 | P7 ghost on C: bead 1 y | 550 | 550 | 2 | yes |
| tune | 5.5 | P7 ghost on C: bead 2 x | 520 | 520 | 2 | yes |
| tune | 5.5 | P7 ghost on C: bead 2 y | 550 | 550 | 2 | yes |
| tune | 5.5 | P7 ghost on C: bead 3 x | 680 | 680 | 2 | yes |
| tune | 5.5 | P7 ghost on C: bead 3 y | 340 | 340 | 2 | yes |
| tune | 5.5 | P7 ghost on C: bead 4 x | 840 | 840 | 2 | yes |
| tune | 5.5 | P7 ghost on C: bead 4 y | 340 | 340 | 2 | yes |
| tune | 5.5 | P7 ghost on C: bead 5 x | 1000 | 1000 | 2 | yes |
| tune | 5.5 | P7 ghost on C: bead 5 y | 280 | 280 | 2 | yes |
| tune | 5.5 | P7 ghost on C: bead 6 x | 1160 | 1160 | 2 | yes |
| tune | 5.5 | P7 ghost on C: bead 6 y | 280 | 280 | 2 | yes |
| tune | 5.5 | P7 ghost on C: bead 7 x | 1320 | 1320 | 2 | yes |
| tune | 5.5 | P7 ghost on C: bead 7 y | 340 | 340 | 2 | yes |
| tune | 5.5 | P7 rows x 280 | 280 | 280 | 2 | yes |
| tune | 5.5 | to 1440 | 1440 | 1440 | 2 | yes |
| tune | 5.5 | y 145 | 145 | 145 | 2 | yes |
| tune | 5.5 | to 655 | 655 | 655 | 2 | yes |
| tune | 5.5 | letter 1 "E": centre x | 360 | 360 | 2 | yes |
| tune | 5.5 | letter 1: baseline | 713 | 713 | 0.01 | yes |
| tune | 5.5 | letter 2 "E": centre x | 520 | 520 | 2 | yes |
| tune | 5.5 | letter 2: baseline | 713 | 713 | 0.01 | yes |
| tune | 5.5 | letter 3 "B": centre x | 680 | 680 | 2 | yes |
| tune | 5.5 | letter 3: baseline | 713 | 713 | 0.01 | yes |
| tune | 5.5 | letter 4 "B": centre x | 840 | 840 | 2 | yes |
| tune | 5.5 | letter 4: baseline | 713 | 713 | 0.01 | yes |
| tune | 5.5 | letter 5 "C♯": centre x | 1000 | 1000 | 2 | yes |
| tune | 5.5 | letter 5: baseline | 713 | 713 | 0.01 | yes |
| tune | 5.5 | letter 6 "C♯": centre x | 1160 | 1160 | 2 | yes |
| tune | 5.5 | letter 6: baseline | 713 | 713 | 0.01 | yes |
| tune | 5.5 | letter 7 "B": centre x | 1320 | 1320 | 2 | yes |
| tune | 5.5 | letter 7: baseline | 713 | 713 | 0.01 | yes |
| tune | 5.5 | name 1 "do": centre x | 360 | 360 | 2 | yes |
| tune | 5.5 | name 1: baseline | 767 | 767 | 0.01 | yes |
| tune | 5.5 | name 2 "do": centre x | 520 | 520 | 2 | yes |
| tune | 5.5 | name 2: baseline | 767 | 767 | 0.01 | yes |
| tune | 5.5 | name 3 "so": centre x | 680 | 680 | 2 | yes |
| tune | 5.5 | name 3: baseline | 767 | 767 | 0.01 | yes |
| tune | 5.5 | name 4 "so": centre x | 840 | 840 | 2 | yes |
| tune | 5.5 | name 4: baseline | 767 | 767 | 0.01 | yes |
| tune | 5.5 | name 5 "la": centre x | 1000 | 1000 | 2 | yes |
| tune | 5.5 | name 5: baseline | 767 | 767 | 0.01 | yes |
| tune | 5.5 | name 6 "la": centre x | 1160 | 1160 | 2 | yes |
| tune | 5.5 | name 6: baseline | 767 | 767 | 0.01 | yes |
| tune | 5.5 | name 7 "so": centre x | 1320 | 1320 | 2 | yes |
| tune | 5.5 | name 7: baseline | 767 | 767 | 0.01 | yes |
| tune | 5.5 | number 1 "0": centre x | 440 | 440 | 2 | yes |
| tune | 5.5 | number 1: baseline | 814 | 814 | 0.01 | yes |
| tune | 5.5 | number 2 "+7": centre x | 600 | 600 | 2 | yes |
| tune | 5.5 | number 2: baseline | 814 | 814 | 0.01 | yes |
| tune | 5.5 | number 3 "0": centre x | 760 | 760 | 2 | yes |
| tune | 5.5 | number 3: baseline | 814 | 814 | 0.01 | yes |
| tune | 5.5 | number 4 "+2": centre x | 920 | 920 | 2 | yes |
| tune | 5.5 | number 4: baseline | 814 | 814 | 0.01 | yes |
| tune | 5.5 | number 5 "0": centre x | 1080 | 1080 | 2 | yes |
| tune | 5.5 | number 5: baseline | 814 | 814 | 0.01 | yes |
| tune | 5.5 | number 6 "−2": centre x | 1240 | 1240 | 2 | yes |
| tune | 5.5 | number 6: baseline | 814 | 814 | 0.01 | yes |
| tune | 5.5 | the numbers gold | rgb(255,216,77) | rgb(255,216,77) | 2 | yes |
| tune | 6.5 | P8 on C: bead 1 x | 360 | 360 | 2 | yes |
| tune | 6.5 | P8 on C: bead 1 y | 640 | 640 | 2 | yes |
| tune | 6.5 | P8 on C: bead 2 x | 520 | 520 | 2 | yes |
| tune | 6.5 | P8 on C: bead 2 y | 640 | 640 | 2 | yes |
| tune | 6.5 | P8 on C: bead 3 x | 680 | 680 | 2 | yes |
| tune | 6.5 | P8 on C: bead 3 y | 430 | 430 | 2 | yes |
| tune | 6.5 | P8 on C: bead 4 x | 840 | 840 | 2 | yes |
| tune | 6.5 | P8 on C: bead 4 y | 430 | 430 | 2 | yes |
| tune | 6.5 | P8 on C: bead 5 x | 1000 | 1000 | 2 | yes |
| tune | 6.5 | P8 on C: bead 5 y | 370 | 370 | 2 | yes |
| tune | 6.5 | P8 on C: bead 6 x | 1160 | 1160 | 2 | yes |
| tune | 6.5 | P8 on C: bead 6 y | 370 | 370 | 2 | yes |
| tune | 6.5 | P8 on C: bead 7 x | 1320 | 1320 | 2 | yes |
| tune | 6.5 | P8 on C: bead 7 y | 430 | 430 | 2 | yes |
| tune | 6.5 | P8 on C: bead r | 20 | 20 | 0.5 | yes |
| tune | 6.5 | swap: dashed bead 3 at (680, 580) | 580 | 580 | 2 | yes |
| tune | 6.5 | dashed bead 4 x 840 | 840 | 840 | 2 | yes |
| tune | 6.5 | swap: ring 1 r 30 | 30 | 30 | 0.5 | yes |
| tune | 6.5 | P8 rows y 175 | 175 | 175 | 2 | yes |
| tune | 6.5 | to 655 | 655 | 655 | 2 | yes |
| tune | 6.5 | mark 1 "same": centre x | 440 | 440 | 2 | yes |
| tune | 6.5 | mark 1: baseline | 702 | 702 | 0.01 | yes |
| tune | 6.5 | mark 2 "up": centre x | 600 | 600 | 2 | yes |
| tune | 6.5 | mark 2: baseline | 702 | 702 | 0.01 | yes |
| tune | 6.5 | mark 3 "same": centre x | 760 | 760 | 2 | yes |
| tune | 6.5 | mark 3: baseline | 702 | 702 | 0.01 | yes |
| tune | 6.5 | mark 4 "up": centre x | 920 | 920 | 2 | yes |
| tune | 6.5 | mark 4: baseline | 702 | 702 | 0.01 | yes |
| tune | 6.5 | mark 5 "same": centre x | 1080 | 1080 | 2 | yes |
| tune | 6.5 | mark 5: baseline | 702 | 702 | 0.01 | yes |
| tune | 6.5 | mark 6 "down": centre x | 1240 | 1240 | 2 | yes |
| tune | 6.5 | mark 6: baseline | 702 | 702 | 0.01 | yes |
| tune | 6.5 | number 1 "0": centre x | 440 | 440 | 2 | yes |
| tune | 6.5 | number 1: baseline | 758 | 758 | 0.01 | yes |
| tune | 6.5 | number 2 "+7": centre x | 600 | 600 | 2 | yes |
| tune | 6.5 | number 2: baseline | 758 | 758 | 0.01 | yes |
| tune | 6.5 | number 3 "0": centre x | 760 | 760 | 2 | yes |
| tune | 6.5 | number 3: baseline | 758 | 758 | 0.01 | yes |
| tune | 6.5 | number 4 "+2": centre x | 920 | 920 | 2 | yes |
| tune | 6.5 | number 4: baseline | 758 | 758 | 0.01 | yes |
| tune | 6.5 | number 5 "0": centre x | 1080 | 1080 | 2 | yes |
| tune | 6.5 | number 5: baseline | 758 | 758 | 0.01 | yes |
| tune | 6.5 | number 6 "−2": centre x | 1240 | 1240 | 2 | yes |
| tune | 6.5 | number 6: baseline | 758 | 758 | 0.01 | yes |
| tune | 6.5 | swap 1 "+2": centre x | 600 | 600 | 2 | yes |
| tune | 6.5 | swap 1: baseline | 808 | 808 | 0.01 | yes |
| tune | 6.5 | swap 2 "+7": centre x | 920 | 920 | 2 | yes |
| tune | 6.5 | swap 2: baseline | 808 | 808 | 0.01 | yes |
| tune | 6.5 | "?" at x 1366, baseline 452 (world) | 1366 | 1366 | 3 | yes |
| tune | 7.5 | P5a: bead 1 x | 350 | 350 | 2 | yes |
| tune | 7.5 | P5a: bead 1 y | 557.75 | 557.75 | 2 | yes |
| tune | 7.5 | P5a: bead 2 x | 534 | 534 | 2 | yes |
| tune | 7.5 | P5a: bead 2 y | 557.75 | 557.75 | 2 | yes |
| tune | 7.5 | P5a: bead 3 x | 718 | 718 | 2 | yes |
| tune | 7.5 | P5a: bead 3 y | 316.25 | 316.25 | 2 | yes |
| tune | 7.5 | P5a: bead 4 x | 902 | 902 | 2 | yes |
| tune | 7.5 | P5a: bead 4 y | 316.25 | 316.25 | 2 | yes |
| tune | 7.5 | P5a: bead 5 x | 1086 | 1086 | 2 | yes |
| tune | 7.5 | P5a: bead 5 y | 247.25 | 247.25 | 2 | yes |
| tune | 7.5 | P5a: bead 6 x | 1270 | 1270 | 2 | yes |
| tune | 7.5 | P5a: bead 6 y | 247.25 | 247.25 | 2 | yes |
| tune | 7.5 | P5a: bead 7 x | 1454 | 1454 | 2 | yes |
| tune | 7.5 | P5a: bead 7 y | 316.25 | 316.25 | 2 | yes |
| tune | 7.5 | P5a: bead r | 23 | 23 | 0.5 | yes |
| tune | 7.5 | P5a rows x 120 | 120 | 120 | 2 | yes |
| tune | 7.5 | to 1730 | 1730 | 1730 | 2 | yes |
| tune | 7.5 | y 230 | 230 | 230 | 2 | yes |
| tune | 7.5 | to 575 | 575 | 575 | 2 | yes |
| tune | 8.5 | P5c rows x 380 | 380 | 380 | 2 | yes |
| tune | 8.5 | to 1660 | 1660 | 1660 | 2 | yes |
| tune | 8.5 | y 110 | 110 | 110 | 2 | yes |
| tune | 8.5 | to 500 | 500 | 500 | 2 | yes |
| tune | 9.5 | PR on C: bead 1 x | 399.6 | 399.6 | 2 | yes |
| tune | 9.5 | PR on C: bead 1 y | 670.8 | 670.8 | 2 | yes |
| tune | 9.5 | PR on C: bead 2 x | 578.8 | 578.8 | 2 | yes |
| tune | 9.5 | PR on C: bead 2 y | 670.8 | 670.8 | 2 | yes |
| tune | 9.5 | PR on C: bead 3 x | 758 | 758 | 2 | yes |
| tune | 9.5 | PR on C: bead 3 y | 435.6 | 435.6 | 2 | yes |
| tune | 9.5 | PR on C: bead 4 x | 937.2 | 937.2 | 2 | yes |
| tune | 9.5 | PR on C: bead 4 y | 435.6 | 435.6 | 2 | yes |
| tune | 9.5 | PR on C: bead 5 x | 1116.4 | 1116.4 | 2 | yes |
| tune | 9.5 | PR on C: bead 5 y | 368.4 | 368.4 | 2 | yes |
| tune | 9.5 | PR on C: bead 6 x | 1295.6 | 1295.6 | 2 | yes |
| tune | 9.5 | PR on C: bead 6 y | 368.4 | 368.4 | 2 | yes |
| tune | 9.5 | PR on C: bead 7 x | 1474.8 | 1474.8 | 2 | yes |
| tune | 9.5 | PR on C: bead 7 y | 435.6 | 435.6 | 2 | yes |
| tune | 9.5 | PR on C: bead r | 22.4 | 22.4 | 0.5 | yes |
| tune | 9.5 | PR: F♯ 201.6 higher | 469.2 | 469.2 | 2 | yes |
| tune | 9.5 | PR rows x 310 | 310 | 310 | 2 | yes |
| tune | 9.5 | to 1609 | 1609.2 | 1609.2 | 2 | yes |
| tune | 9.5 | y 150 | 150 | 150 | 2 | yes |
| tune | 9.5 | to 687.6 | 687.6 | 687.6 | 2 | yes |
| tune | 10.5 | MINI1 x 1180 | 1179.64 | 1180 | 2 | yes |
| tune | 10.5 | to 1640 | 1639 | 1640 | 2 | yes |
| tune | 10.5 | y 150 | 149.88 | 150 | 2 | yes |
| tune | 10.5 | to 340 | 339.96 | 340 | 2 | yes |
| tune | 10.5 | MINI2 y 366 | 366.16 | 366 | 2 | yes |
| tune | 10.5 | to 485 | 484.96 | 485 | 2 | yes |
| tune | 11.5 | the turnover: letters with both faces drawn | 0 | 0 | 0 | yes |
| tune | 11.5 | each letter's shown face and its scaleY (u 1, 0.75, 0.5, 0.35, 0.25, 0.15, 0.05) | 1.00E 0.50E 0 0.30G 0.50A 0.70A 0.90G | 1.00E 0.50E 0 0.30G 0.50A 0.70A 0.90G | 2 | yes |
| turn | 0.5 | "Your turn." x 260 to 674, baseline 200 | 260.0, 673.8, 200.0 | 260, 674, 200 | 2 | yes |
| turn | 0.5 | the leaf icon in x 260 to 296, y 236 to 272 | 267.5, 288.5, 240.5, 267.5 | within 260, 296, 236, 272 | 2 | yes |
| turn | 0.5 | the comfort line: x 310, baselines 264 306 | 310.0; 264.0 306.0 | 310; 264.0 306.0 | 2 | yes |
| turn | 0.5 | the comfort line to x 796 | 795.61 | 796 | 2 | yes |
| turn | 0.5 | the conditions: x 260, baselines 348 382 416 450 | 260.0; 348.0 382.0 416.0 450.0 | 260; 348.0 382.0 416.0 450.0 | 2 | yes |
| turn | 0.5 | the ways, baseline 491; the level, 526 | 491.0, 526.0 | 491, 526 | 2 | yes |
| turn | 0.5 | the stop line: x 260, baselines 572 614 | 260.0; 572.0 614.0 | 260; 572.0 614.0 | 2 | yes |
| turn | 0.5 | the small doctor lines: x 260, baselines 649 683 717 751 785 819 | 260.0; 649.0 683.0 717.0 751.0 785.0 819.0 | 260; 649.0 683.0 717.0 751.0 785.0 819.0 | 2 | yes |
| turn | 0.5 | the small doctor lines within x 260 to 761 | 761.02 | <= 761 | 2 | yes |
| turn | 1.95 | closed: the status list: x 260, baselines 270 313 356 | 260.0; 270.0 313.0 356.0 | 260; 270.0 313.0 356.0 | 2 | yes |
| turn | 1.95 | closed: the stop line (risen 110): x 260, baselines 462 504 | 260.0; 462.0 504.0 | 260; 462.0 504.0 | 2 | yes |
| turn | 1.95 | closed: the small doctor lines (risen 87): x 260, baselines 562 596 630 664 698 732 | 260.0; 562.0 596.0 630.0 664.0 698.0 732.0 | 260; 562.0 596.0 630.0 664.0 698.0 732.0 | 2 | yes |
| turn | 1.95 | the comfort line and its icon gone | 0.0, 0.0 | 0.0, 0.0 | 2 | yes |
| turn | 1.95 | "Get ready" the current one (ink) | rgb(230,237,243) | rgb(230,237,243) | 2 | yes |
| turn | 2.5 | "Resting? Just listen" x 260, baseline 399 | 260.0, 399.0 | 260, 399 | 2 | yes |
| turn | 3.5 | capsule "Easy" x 260 to 373, centred y 262 | 260.0, 372.6, 262.0 | 260.0, 373.0, 262.0 | 2 | yes |
| turn | 3.5 | capsule "Workable" x 389 to 568, centred y 262 | 388.6, 568.0, 262.0 | 389.0, 568.0, 262.0 | 2 | yes |
| turn | 3.5 | capsule "Effortful" x 260 to 424, centred y 326 | 260.0, 423.7, 326.0 | 260.0, 424.0, 326.0 | 2 | yes |
| turn | 3.5 | capsule "Uncomfortable" x 260 to 515, centred y 390 | 260.0, 514.9, 390.0 | 260.0, 515.0, 390.0 | 2 | yes |
| turn | 3.5 | "How did that feel?" x 260, baseline 200 | 260.0, 200.0 | 260, 200 | 2 | yes |
| turn | 3.5 | "rest before you sing again" from x 440, baseline 334 | 439.7, 333.6 | 440, 334 | 2 | yes |
| turn | 3.5 | "enough singing for today" from x 531 to 861, baseline 398 | 530.9, 861.7, 397.6 | 531, 861, 398 | 2 | yes |
| turn | 3.5 | feel: the stop line under the answers: x 260, baselines 462 504 | 260.0; 462.0 504.0 | 260; 462.0 504.0 | 2 | yes |
| turn | 4.2 | the full-size doctor lines: x 260, baselines 502 552 602 652 702 752 802 | 260.0; 502.0 552.0 602.0 652.0 702.0 752.0 802.0 | 260; 502.0 552.0 602.0 652.0 702.0 752.0 802.0 | 2 | yes |
| turn | 4.2 | the reading mark at the first line: x 238 to 244, y 474 to 514 | 238.0, 244.0, 474.0, 514.0 | 238, 244, 474, 514 | 2 | yes |
| turn | 5.5 | "either way" x 260, baseline 454 | 260.0, 454.0 | 260, 454 | 2 | yes |
| turn | 5.5 | its bracket at x 246 from y 300 to 416 | 246.0, 254.0, 300.0, 416.0 | x about 246, 300, 416 | 2 | yes |
| turn | 5.5 | the reading mark at 88 px a second (1.3 s in: y 474 + 114.4) | 588.4 | 588.4 | 0.5 | yes |
| turn | 5.5 | "see a doctor" underlined, 12 px under line 3 (baseline 602), from x 260 | 260.0, 614.0 | 260, 614 | 2 | yes |
| turn | 8.45 | the mark resting on the last line: y 774 to 814 | 774.0, 814.0 | 774, 814 | 2 | yes |
| turn | 8.45 | both underlines drawn, to the phrases' measured ends | 215.1, 387.7 | 215.1, 387.7 | 2 | yes |
| turn | 8.45 | "get help straight away." underlined at 814 (802 + 12) | 814 | 814 | 1 | yes |
| open | 0.45 | before the pass: the first bead at F-lift (320, 574) x | 320 | 320 | 2 | yes |
| open | 0.45 | y | 574 | 574 | 2 | yes |
| open | 0.45 | its radius (20 x 1.2) | 24 | 24 | 0.5 | yes |
| open | 0.45 | the approach: radius on screen per 1/30 s frame, least and largest ratio | 1.080 to 1.442 | every frame grows | 2 | yes |
| open | 0.45 | the approach: radius at 20, 35 and 50 % of its 0.7 s | 82.1 / 223.7 / 400.2 | log scale: 24 to 1200 | 2 | yes |
| open | 0.9 | the approach at r 478: the chrome sphere shown, the chart's bead gone (LEAD-ANSWERS 77) | sphere 0.22 | sphere 0.22 (dimmed to 20 % from r 250 to 500: LEAD-ANSWERS 92) | 2 | yes |
| open | 1.2 | F-bead reached (s) | 2.4 | 2.4 | 0.001 | yes |
| open | 1.2 | F-bead (ox) | -48 | -48 | 0.1 | yes |
| open | 1.2 | F-bead (oy) | -816 | -816 | 0.1 | yes |
| open | 1.2 | the bead's radius on screen at the end (L.approach r) | 1200 | 1200 | 1 | yes |
| open | 1.2 | the field full over the frame (its opacity) | 1 | 1 | 0.001 | yes |
| open | 1.2 | the vignette hidden under it | 0 | 0 | 0.001 | yes |
| open | 1.8 | S2 + 0.50: the field closed into the title bead on its rest (x) | 1062.97 | 1062.97 | 1 | yes |
| open | 1.8 | y | 644.32 | 644.32 | 1 | yes |
| open | 1.8 | its radius (22 x zoom) | 22.65 | 22.65 | 0.5 | yes |
| open | 3 | note 3 bobs on a 1.2 s cycle: its least and most dy over 42.0 to 43.1 (staff ride taken out) | -4.00 to 4.00 | -4 to 4 (8 px) | 2 | yes |
| open | 3.9 | the exit, 0.18 s in: the type's alpha linear (LEAD-ANSWERS 72) | 0.47 | 0.47 | 0.002 | yes |
| open | 3.9 | a note's alpha the same | 0.47 | 0.47 | 0.002 | yes |
| open | 3.9 | the type in its own composited layer (a CSS move, not an SVG transform) | css | css | 2 | yes |
| open | 4.05 | S2's rows: 0 at 43.12, 0.5 at 43.27, full at 43.42, 43.45 and 44.00 | 0.000 0.500 1.000 1.000 1.000 | 0.000 0.500 1.000 1.000 1.000 | 2 | yes |
| open | 4.05 | the field's chrome mix at its centre and at the corners (Lesson 2's 0.75 and 0.35 at L.FIELD.level 0.23) | 0.1725 0.0805 | 0.1725 0.0805 | 2 | yes |
| open | 4.89 | the flight rising out of the staff (its rest is the middle line): frames on a line, and the staff's alpha then | 4 frames at 60 fps, 43.420 to 43.470, alpha 0.99 or more | leaves through the top two lines | 2 | yes |
| open | 4.89 | the flight's descent to (330, 700), after its apex: the staff's alpha wherever the bead crosses a staff line (largest) | 0.006 at 43.99 | <= 0.25 | 2 | yes |
| open | 4.89 | the flight: the type's alpha wherever the bead crosses a line of the title's type (largest) | 0.000 | <= 0.25 | 2 | yes |
| open | 4.89 | S2's last frame: the rows at P0 under F-start, faded up | 1 | 1 | 0.001 | yes |
| open | 5.04 | landed: the flight's end (330, 700) x | 330 | 330 | 0.01 | yes |
| open | 5.04 | y | 700 | 700 | 0.01 | yes |
| open | 5.04 | its radius | 30 | 30 | 0.01 | yes |
| open | 5.04 | the chart's first bead under it, x | 330 | 330 | 2 | yes |
| open | 5.04 | y | 700 | 700 | 2 | yes |
| open | 5.04 | r (20 x 1.5) | 30 | 30 | 0.5 | yes |
| open | 5.04 | the flying bead handed over (hidden) | none | none | 2 | yes |
| open | 5.6 | S3, 0.40 s into the pull: s between F-start and F0 | 1.5 | 1 < s < 1.5 | 2 | yes |
