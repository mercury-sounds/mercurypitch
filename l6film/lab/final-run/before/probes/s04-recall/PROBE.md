# Probe: s04-recall

Written by `lab/s01-cold-open/probe.mjs` from `lab/s04-recall/probe-checks.js` (Chromium with the film's fonts; scenes loaded: s03-promise, s04-recall, s05-shape). Each row is a scene seeked to a scene time, a value read from the DOM in screen px after every layer's transform, and the HANDOFFS or board value it must match within the tolerance (2 px unless given).

**40 of 40 pass.**

| At | Check | Measured | Wanted | Tol | Pass |
| - | - | - | - | - | - |
| 0 | cut s03-promise to s04-recall (the rows and the line on C, Tavi at her corner): marks on screen in s03-promise's last state and s04-recall's first, the same on both sides | 55 of 55 and 55; only before 0, only after 0 | 55 of 55 and 55; only before 0, only after 0 | 2 | yes |
| 0 | ... the room's layers (far, under, mid, near transforms) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | 2 | yes |
| 0.43 | the line's alpha and the first stair's height (px) one frame before the rise, 0.2 s in and 0.4 s in: the line goes as the stairs grow, the chart never empty | 1.00/0 0.50/67 0.00/76 | 1.00/0 0.50/>0 0.00/76 | 2 | yes |
| 5.01 | the eight stairs: treads 535 - 30 h, 112 wide on x 500 + 120 n, foot 611: worst edge error (px) | 0 | 0 | 0.5 | yes |
| 5.01 | their names centred on their stairs, baseline 598: worst error (px) | 0.01 | 0 | 1 | yes |
| 5.01 | "?" centred over stair 3 (740), baseline 399 | 740.5, 399.0 | 740.0, 399.0 | 2 | yes |
| 5.01 | "D" right-aligned x 448, baseline 521 | 448.0, 521.0 | 448.0, 521.0 | 2 | yes |
| 5.01 | the home mark x 472 to 528, y 469 to 521 (the centre line of its outline) | 472.0, 528.0, 469.0, 521.0 | 472.0, 528.0, 469.0, 521.0 | 2 | yes |
| 5.01 | the question centred x 920, baseline 690, x 642 to 1198 | 920.0, 690.0, 641.6, 1198.4 | 920, 690, 642, 1198 | 2 | yes |
| 5.01 | its ring timer at (1238, 675), r 24 (the kit pass), half round | 1238.4, 674.5 | 1238.0, 675.0 | 2 | yes |
| 5.01 | the kicker "FROM LESSON 4" at (120, 110) | FROM LESSON 4 120.0, 110.0 | FROM LESSON 4 120.0, 110.0 | 2 | yes |
| 0 | Merc at his corner (141: on screen through b4a and q0), film 53.77: body x 30 to 190, y 648 to 840 | 30.5, 189.5, 648.0, 840.0 | 30.5, 189.5, 648.0, 840.0 | 2 | yes |
| 0.5 | Merc at his corner (141: on screen through b4a and q0), film 54.27: body x 30 to 190, y 648 to 840 | 30.5, 189.5, 648.0, 840.0 | 30.5, 189.5, 648.0, 840.0 | 2 | yes |
| 1.88 | Merc at his corner (141: on screen through b4a and q0), film 55.65: body x 30 to 190, y 648 to 840 | 30.5, 189.5, 648.0, 840.0 | 30.5, 189.5, 648.0, 840.0 | 2 | yes |
| 3.76 | Merc at his corner (141: on screen through b4a and q0), film 57.53: body x 30 to 190, y 648 to 840 | 30.5, 189.5, 648.0, 840.0 | 30.5, 189.5, 648.0, 840.0 | 2 | yes |
| 5.91 | Merc at his corner (141: on screen through b4a and q0), film 59.68: body x 30 to 190, y 648 to 840 | 30.5, 189.5, 648.0, 840.0 | 30.5, 189.5, 648.0, 840.0 | 2 | yes |
| 0 | ... from the cut to his pass, every 1/120 s: times with no Merc, with two | 0 0 | 0 0 | 2 | yes |
| 4.36 | ... his three gates' opacity (stand-in s05, stand-in s06, his pass) at film 58.133: the chunks' shared frame, then his pass fading in over 0.1 s | 1.00 0.00 0.00 | 1.00 0.00 0.00 | 2 | yes |
| 4.39 | ... his three gates' opacity (stand-in s05, stand-in s06, his pass) at film 58.158: the chunks' shared frame, then his pass fading in over 0.1 s | 0.00 1.00 0.00 | 0.00 1.00 0.00 | 2 | yes |
| 5.91 | ... his three gates' opacity (stand-in s05, stand-in s06, his pass) at film 59.683: the chunks' shared frame, then his pass fading in over 0.1 s | 0.00 1.00 0.00 | 0.00 1.00 0.00 | 2 | yes |
| 5.98 | ... his three gates' opacity (stand-in s05, stand-in s06, his pass) at film 59.750: the chunks' shared frame, then his pass fading in over 0.1 s | 0.00 1.00 0.50 | 0.00 1.00 0.50 | 2 | yes |
| 6.05 | ... his three gates' opacity (stand-in s05, stand-in s06, his pass) at film 59.816: the chunks' shared frame, then his pass fading in over 0.1 s | 0.00 0.00 1.00 | 0.00 0.00 1.00 | 2 | yes |
| 6.68 | "mi = F♯" lands 0.40 s or more after the "?" switches to "F♯" | 0.4 | >= 0.4 | 2 | yes |
| 6.34 | the switch, mid way out: the "?" half gone and rising, "F♯" not yet drawn (never both) | 0.5, 0.0 | 0.5, 0.0 | 2 | yes |
| 11.78 | "mi = F♯" centred x 920, baseline 690 (serif italic 64) | 920.0, 690.0, 64.0 | 920.0, 690.0, 64.0 | 2 | yes |
| 11.78 | "the names move with home" centred x 920, baseline 752 (serif italic 48) | 920.0, 752.0, 48.0 | 920.0, 752.0, 48.0 | 2 | yes |
| 11.78 | "F♯" over stair 3 (740, baseline 399), "E" over stair 2 (620, baseline 459) | 740.0, 399.0, 620.0, 459.0 | 740, 399, 620, 459 | 2 | yes |
| 11.78 | three stairs lit, the fourth not; the home mark lit | 1.000 1.000 1.000 0.000 1.000 | 1.000 1.000 1.000 0.000 1.000 | 2 | yes |
| 9.23 | on "mee" the third stair's rim and tread at ink (the peak of its light), its fill as lit | 1.000 1.000 1.000 | 1.000 1.000 1.000 | 2 | yes |
| 7.52 | on "Doh" the "D" at the peak of its pulse (1.2 about its left baseline) | 1.2000 | 1.2000 | 2 | yes |
| 16.71 | "FOUR WORDS YOU’LL MEET" centred x 920, baseline 676 | 920.0, 676.0 | 920.0, 676.0 | 2 | yes |
| 16.71 | chip "interval": x 566 to 747, y 693 to 759 | 565.8, 746.8, 693.0, 759.0 | 566.0, 747.0, 693.0, 759.0 | 2 | yes |
| 16.71 | chip "step": x 771 to 885, y 693 to 759 | 770.8, 884.6, 693.0, 759.0 | 771.0, 885.0, 693.0, 759.0 | 2 | yes |
| 16.71 | chip "leap": x 909 to 1023, y 693 to 759 | 908.6, 1023.0, 693.0, 759.0 | 909.0, 1023.0, 693.0, 759.0 | 2 | yes |
| 16.71 | chip "transpose": x 1047 to 1274, y 693 to 759 | 1047.0, 1274.2, 693.0, 759.0 | 1047.0, 1274.0, 693.0, 759.0 | 2 | yes |
| 14.75 | chip "step" at the peak of its pulse (1.06 about its own centre: see BUILD-NOTES), lit while it is named | 1.0600 rgb(230, 237, 243) | 1.0600 rgb(230, 237, 243) | 2 | yes |
| - | the fourteen landings: the closest two ("?" to "F♯" to "mi = F♯") | 0.4 | >= 0.4 | 2 | yes |
| 11.93 | the answer's lines are gone before the heading lands | 0.1 | >= 0 | 2 | yes |
| 0 | cut s04-recall to s05-shape (the rows, the staircase with three stairs and the house lit, its names and letters, the heading, the four chips, the hosts at Corners): marks on screen in s04-recall's last state and s05-shape's first, the same on both sides | 87 of 87 and 87; only before 0, only after 0 | 87 of 87 and 87; only before 0, only after 0 | 2 | yes |
| 0 | ... the room's layers (far, under, mid, near transforms) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | 2 | yes |
