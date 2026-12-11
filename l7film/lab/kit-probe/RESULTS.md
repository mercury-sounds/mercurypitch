# Kit probe: every module at the board's pixels

Written by `lab/kit-src/probe.mjs` (Chromium with the film's fonts). Each row is a lab page seeked to a time and one box read from the DOM in screen px, after every layer's transform, against `tools/board-geom.py`'s box of the same name in that still (`lab/kit-probe/board.json`), within the tolerance (1 px unless given); "check" rows are a page's own numbers against HANDOFFS.

**1103 of 1103 pass; the largest distance from a board box is 2.00 px.**

| Page | t | Still | Box | Kind | Measured (x0, y0, x1, y1) | Board | Off by | Tol | Pass |
| - | - | - | - | - | - | - | - | - | - |
| turn | 9.20 | 10e 339.5 | care card | outer | 234.0, 248.0, 572.0, 678.0 | 234.0, 248.0, 572.0, 678.0 | 0.00 | 1 | yes |
| turn | 9.20 | 10e 339.5 | the comfort line · 36.0 px (board 36) | type | 256.0, 317.6, 532.7, 435.9 | 256.0, 317.8, 532.7, 435.8 | 0.25 | 1 | yes |
| turn | 9.20 | 10e 339.5 | mark 1 | c | 255.0, 467.0, 293.0, 505.0 | 255.0, 467.0, 293.0, 505.0 | 0.00 | 1 | yes |
| turn | 9.20 | 10e 339.5 | mark 2 | c | 303.0, 467.0, 341.0, 505.0 | 303.0, 467.0, 341.0, 505.0 | 0.00 | 1 | yes |
| turn | 9.20 | 10e 339.5 | mark 3 | c | 351.0, 467.0, 389.0, 505.0 | 351.0, 467.0, 389.0, 505.0 | 0.00 | 1 | yes |
| turn | 9.20 | 10e 339.5 | mark 4 | c | 399.0, 467.0, 437.0, 505.0 | 399.0, 467.0, 437.0, 505.0 | 0.00 | 1 | yes |
| turn | 9.20 | 10e 339.5 | mark 5 | c | 447.0, 467.0, 485.0, 505.0 | 447.0, 467.0, 485.0, 505.0 | 0.00 | 1 | yes |
| turn | 9.20 | 10e 339.5 | mark 6 | c | 495.0, 467.0, 533.0, 505.0 | 495.0, 467.0, 533.0, 505.0 | 0.00 | 1 | yes |
| turn | 9.20 | 10e 339.5 | kicker · 30.0 px (board 30) | type | 120.0, 87.8, 471.0, 110.4 | 120.0, 87.8, 471.0, 110.3 | 0.08 | 1 | yes |
| turn | 9.20 | 10e 339.5 | the listener's line · 36.0 px (board 36) | type | 256.0, 743.6, 509.8, 814.6 | 256.0, 743.5, 509.8, 814.4 | 0.20 | 1 | yes |
| turn | 9.20 | 10e 339.5 | (10 of the board's 16 boxes are on this page) |  |  |  |  |  | - |
| turn | 10.60 | 11f 390.9 | care card | outer | 234.0, 248.0, 572.0, 678.0 | 234.0, 248.0, 572.0, 678.0 | 0.00 | 1 | yes |
| turn | 10.60 | 11f 390.9 | the comfort line · 36.0 px (board 36) | type | 256.0, 317.6, 532.7, 435.9 | 256.0, 317.8, 532.7, 435.8 | 0.25 | 1 | yes |
| turn | 10.60 | 11f 390.9 | mark 1 | c | 255.0, 467.0, 293.0, 505.0 | 255.0, 467.0, 293.0, 505.0 | 0.00 | 1 | yes |
| turn | 10.60 | 11f 390.9 | mark 2 | c | 303.0, 467.0, 341.0, 505.0 | 303.0, 467.0, 341.0, 505.0 | 0.00 | 1 | yes |
| turn | 10.60 | 11f 390.9 | mark 3 | c | 351.0, 467.0, 389.0, 505.0 | 351.0, 467.0, 389.0, 505.0 | 0.00 | 1 | yes |
| turn | 10.60 | 11f 390.9 | mark 4 | c | 399.0, 467.0, 437.0, 505.0 | 399.0, 467.0, 437.0, 505.0 | 0.00 | 1 | yes |
| turn | 10.60 | 11f 390.9 | mark 5 | c | 447.0, 467.0, 485.0, 505.0 | 447.0, 467.0, 485.0, 505.0 | 0.00 | 1 | yes |
| turn | 10.60 | 11f 390.9 | mark 6 | c | 495.0, 467.0, 533.0, 505.0 | 495.0, 467.0, 533.0, 505.0 | 0.00 | 1 | yes |
| turn | 10.60 | 11f 390.9 | the stop line · 36.0 px (board 36) | type | 256.0, 533.6, 546.6, 644.6 | 256.0, 533.8, 546.6, 644.4 | 0.25 | 1 | yes |
| turn | 10.60 | 11f 390.9 | kicker · 30.0 px (board 30) | type | 120.0, 87.8, 471.0, 110.4 | 120.0, 87.8, 471.0, 110.3 | 0.08 | 1 | yes |
| turn | 10.60 | 11f 390.9 | the listener's line · 36.0 px (board 36) | type | 256.0, 743.6, 509.8, 814.6 | 256.0, 743.5, 509.8, 814.4 | 0.20 | 1 | yes |
| turn | 10.60 | 11f 390.9 | (11 of the board's 23 boxes are on this page) |  |  |  |  |  | - |
| turn | 15.60 | 11j 411.5 | kicker · 30.0 px (board 30) | type | 120.0, 87.8, 471.0, 110.4 | 120.0, 87.8, 471.0, 110.3 | 0.08 | 1 | yes |
| turn | 15.60 | 11j 411.5 | How did that feel? · 64.0 px (board 64) | type | 754.7, 251.0, 1164.4, 301.0 | 755.3, 251.8, 1164.2, 300.6 | 0.84 | 1 | yes |
| turn | 15.60 | 11j 411.5 | capsule Easy | outer | 363.1, 358.0, 542.5, 442.0 | 363.2, 358.0, 542.6, 442.0 | 0.07 | 1 | yes |
| turn | 15.60 | 11j 411.5 | Easy · 48.0 px (board 48) | type | 401.1, 378.5, 504.8, 422.0 | 401.2, 378.4, 504.6, 422.0 | 0.13 | 1 | yes |
| turn | 15.60 | 11j 411.5 | capsule Workable | outer | 562.5, 358.0, 848.8, 442.0 | 562.6, 358.0, 848.8, 442.0 | 0.05 | 1 | yes |
| turn | 15.60 | 11j 411.5 | Workable · 48.0 px (board 48) | type | 600.5, 377.0, 810.8, 413.0 | 600.6, 377.4, 810.8, 412.7 | 0.45 | 1 | yes |
| turn | 15.60 | 11j 411.5 | capsule Effortful | outer | 868.8, 358.0, 1129.9, 442.0 | 868.8, 358.0, 1129.9, 442.0 | 0.04 | 1 | yes |
| turn | 15.60 | 11j 411.5 | Effortful · 48.0 px (board 48) | type | 906.8, 377.0, 1091.9, 413.0 | 906.8, 376.8, 1091.9, 412.7 | 0.27 | 1 | yes |
| turn | 15.60 | 11j 411.5 | capsule Uncomfortable | outer | 1149.9, 358.0, 1556.9, 442.0 | 1149.9, 358.0, 1556.9, 442.0 | 0.02 | 1 | yes |
| turn | 15.60 | 11j 411.5 | Uncomfortable · 48.0 px (board 48) | type | 1187.9, 377.0, 1518.9, 413.0 | 1187.9, 376.8, 1518.9, 412.7 | 0.27 | 1 | yes |
| turn | 15.60 | 11j 411.5 | (10 of the board's 10 boxes are on this page) |  |  |  |  |  | - |
| turn | 25.40 | 11k 433.5 | kicker · 30.0 px (board 30) | type | 120.0, 87.8, 471.0, 110.4 | 120.0, 87.8, 471.0, 110.3 | 0.08 | 1 | yes |
| turn | 25.40 | 11k 433.5 | How did that feel? · 64.0 px (board 64) | type | 754.7, 251.0, 1164.4, 301.0 | 755.3, 251.8, 1164.2, 300.6 | 0.84 | 1 | yes |
| turn | 25.40 | 11k 433.5 | capsule Easy | outer | 363.1, 358.0, 542.5, 442.0 | 363.2, 358.0, 542.6, 442.0 | 0.07 | 1 | yes |
| turn | 25.40 | 11k 433.5 | Easy · 48.0 px (board 48) | type | 401.1, 378.5, 504.8, 422.0 | 401.2, 378.4, 504.6, 422.0 | 0.13 | 1 | yes |
| turn | 25.40 | 11k 433.5 | capsule Workable | outer | 562.5, 358.0, 848.8, 442.0 | 562.6, 358.0, 848.8, 442.0 | 0.05 | 1 | yes |
| turn | 25.40 | 11k 433.5 | Workable · 48.0 px (board 48) | type | 600.5, 377.0, 810.8, 413.0 | 600.6, 377.4, 810.8, 412.7 | 0.45 | 1 | yes |
| turn | 25.40 | 11k 433.5 | capsule Effortful | outer | 868.8, 358.0, 1129.9, 442.0 | 868.8, 358.0, 1129.9, 442.0 | 0.04 | 1 | yes |
| turn | 25.40 | 11k 433.5 | Effortful · 48.0 px (board 48) | type | 906.8, 377.0, 1091.9, 413.0 | 906.8, 376.8, 1091.9, 412.7 | 0.27 | 1 | yes |
| turn | 25.40 | 11k 433.5 | capsule Uncomfortable | outer | 1149.9, 358.0, 1556.9, 442.0 | 1149.9, 358.0, 1556.9, 442.0 | 0.02 | 1 | yes |
| turn | 25.40 | 11k 433.5 | Uncomfortable · 48.0 px (board 48) | type | 1187.9, 377.0, 1518.9, 413.0 | 1187.9, 376.8, 1518.9, 412.7 | 0.27 | 1 | yes |
| turn | 25.40 | 11k 433.5 | enough singing for today · 40.0 px (board 40) | type | 1133.1, 468.6, 1573.6, 506.8 | 1133.1, 468.8, 1573.6, 506.4 | 0.35 | 1 | yes |
| turn | 25.40 | 11k 433.5 | the doctor lines · 40.0 px (board 40) | type | 420.1, 570.0, 1499.9, 789.0 | 420.1, 570.8, 1499.9, 788.4 | 0.80 | 1 | yes |
| turn | 25.40 | 11k 433.5 | underline "see a doctor" | geo | 478.1, 672.0, 693.2, 672.0 | 478.1, 672.0, 693.1, 672.0 | 0.09 | 1 | yes |
| turn | 25.40 | 11k 433.5 | underline "get help straight away." | geo | 766.2, 792.0, 1153.8, 792.0 | 766.1, 792.0, 1153.8, 792.0 | 0.01 | 1 | yes |
| turn | 25.40 | 11k 433.5 | (14 of the board's 14 boxes are on this page) |  |  |  |  |  | - |
| turn | 27.80 | 11l 439.2 | kicker · 30.0 px (board 30) | type | 120.0, 87.8, 471.0, 110.4 | 120.0, 87.8, 471.0, 110.3 | 0.08 | 1 | yes |
| turn | 27.80 | 11l 439.2 | How did that feel? · 64.0 px (board 64) | type | 754.7, 251.0, 1164.4, 301.0 | 755.3, 251.8, 1164.2, 300.6 | 0.84 | 1 | yes |
| turn | 27.80 | 11l 439.2 | capsule Easy | outer | 363.1, 358.0, 542.5, 442.0 | 363.2, 358.0, 542.6, 442.0 | 0.07 | 1 | yes |
| turn | 27.80 | 11l 439.2 | Easy · 48.0 px (board 48) | type | 401.1, 378.5, 504.8, 422.0 | 401.2, 378.4, 504.6, 422.0 | 0.13 | 1 | yes |
| turn | 27.80 | 11l 439.2 | capsule Workable | outer | 562.5, 358.0, 848.8, 442.0 | 562.6, 358.0, 848.8, 442.0 | 0.05 | 1 | yes |
| turn | 27.80 | 11l 439.2 | Workable · 48.0 px (board 48) | type | 600.5, 377.0, 810.8, 413.0 | 600.6, 377.4, 810.8, 412.7 | 0.45 | 1 | yes |
| turn | 27.80 | 11l 439.2 | capsule Effortful | outer | 868.8, 358.0, 1129.9, 442.0 | 868.8, 358.0, 1129.9, 442.0 | 0.04 | 1 | yes |
| turn | 27.80 | 11l 439.2 | Effortful · 48.0 px (board 48) | type | 906.8, 377.0, 1091.9, 413.0 | 906.8, 376.8, 1091.9, 412.7 | 0.27 | 1 | yes |
| turn | 27.80 | 11l 439.2 | capsule Uncomfortable | outer | 1149.9, 358.0, 1556.9, 442.0 | 1149.9, 358.0, 1556.9, 442.0 | 0.02 | 1 | yes |
| turn | 27.80 | 11l 439.2 | Uncomfortable · 48.0 px (board 48) | type | 1187.9, 377.0, 1518.9, 413.0 | 1187.9, 376.8, 1518.9, 412.7 | 0.27 | 1 | yes |
| turn | 27.80 | 11l 439.2 | rest before you sing again · 40.0 px (board 40) | type | 771.5, 468.6, 1227.1, 506.8 | 771.6, 468.8, 1227.2, 506.4 | 0.35 | 1 | yes |
| turn | 27.80 | 11l 439.2 | (11 of the board's 11 boxes are on this page) |  |  |  |  |  | - |
| turn | 29.20 | 11m 444.0 | kicker · 30.0 px (board 30) | type | 120.0, 87.8, 471.0, 110.4 | 120.0, 87.8, 471.0, 110.3 | 0.08 | 1 | yes |
| turn | 29.20 | 11m 444.0 | How did that feel? · 64.0 px (board 64) | type | 754.7, 251.0, 1164.4, 301.0 | 755.3, 251.8, 1164.2, 300.6 | 0.84 | 1 | yes |
| turn | 29.20 | 11m 444.0 | capsule Easy | outer | 363.1, 358.0, 542.5, 442.0 | 363.2, 358.0, 542.6, 442.0 | 0.07 | 1 | yes |
| turn | 29.20 | 11m 444.0 | Easy · 48.0 px (board 48) | type | 401.1, 378.5, 504.8, 422.0 | 401.2, 378.4, 504.6, 422.0 | 0.13 | 1 | yes |
| turn | 29.20 | 11m 444.0 | capsule Workable | outer | 562.5, 358.0, 848.8, 442.0 | 562.6, 358.0, 848.8, 442.0 | 0.05 | 1 | yes |
| turn | 29.20 | 11m 444.0 | Workable · 48.0 px (board 48) | type | 600.5, 377.0, 810.8, 413.0 | 600.6, 377.4, 810.8, 412.7 | 0.45 | 1 | yes |
| turn | 29.20 | 11m 444.0 | capsule Effortful | outer | 868.8, 358.0, 1129.9, 442.0 | 868.8, 358.0, 1129.9, 442.0 | 0.04 | 1 | yes |
| turn | 29.20 | 11m 444.0 | Effortful · 48.0 px (board 48) | type | 906.8, 377.0, 1091.9, 413.0 | 906.8, 376.8, 1091.9, 412.7 | 0.27 | 1 | yes |
| turn | 29.20 | 11m 444.0 | capsule Uncomfortable | outer | 1149.9, 358.0, 1556.9, 442.0 | 1149.9, 358.0, 1556.9, 442.0 | 0.02 | 1 | yes |
| turn | 29.20 | 11m 444.0 | Uncomfortable · 48.0 px (board 48) | type | 1187.9, 377.0, 1518.9, 413.0 | 1187.9, 376.8, 1518.9, 412.7 | 0.27 | 1 | yes |
| turn | 29.20 | 11m 444.0 | one gentle siren, done · 40.0 px (board 40) | type | 412.1, 468.6, 799.8, 506.8 | 412.2, 469.2, 799.9, 506.4 | 0.57 | 1 | yes |
| turn | 29.20 | 11m 444.0 | (11 of the board's 11 boxes are on this page) |  |  |  |  |  | - |
| turn | 31.60 | 11n 450.5 | kicker · 30.0 px (board 30) | type | 120.0, 87.8, 471.0, 110.4 | 120.0, 87.8, 471.0, 110.3 | 0.08 | 1 | yes |
| turn | 31.60 | 11n 450.5 | where did the glide feel easiest? · 52.0 px (board 52) | type | 180.0, 340.2, 750.7, 391.4 | 180.0, 340.9, 750.6, 391.3 | 0.68 | 1 | yes |
| turn | 31.60 | 11n 450.5 | near your comfortable middle · 52.0 px (board 52) | type | 180.0, 411.0, 741.4, 461.4 | 180.0, 411.0, 741.2, 461.2 | 0.19 | 1 | yes |
| turn | 31.60 | 11n 450.5 | (3 of the board's 6 boxes are on this page) |  |  |  |  |  | - |
| turn | 1.20 | check | six rings, r 18, 48 px apart, on y 486, empty at 35 % |  | 6 18 48 486 0.35 | 6 18 48 486 0.35 | 0.00 | 1 | yes |
| turn | 5.40 | check | part of the way through the fourth condition: rings filled |  | 3.00 | 3.00 | 0.00 | 0 | yes |
| turn | 5.40 | check | the fourth ring's outline about half drawn (its share) |  | 0.52 | 0.52 | 0.00 | 0.03 | yes |
| turn | 5.40 | check | the fifth and sixth still empty (their outlines not begun) |  | hidden hidden | hidden hidden | 0.00 | 1 | yes |
| turn | 6.10 | check | a ring as it fills scales 1.2 about its centre (0.08 s in: about 1.11) |  | 1.11 | 1.11 | 0.00 | 0.01 | yes |
| turn | 6.10 | check | its echo ring stops short of the next ring's edge (at its largest, r 28, the next ring's edge is 30 px from this one's centre) |  | 28.00 | 28.00 | 0.00 | 0 | yes |
| turn | 13.70 | check | a capsule's outline drawing in the 0.2 s before its word ("Workable" at 13.8): its share |  | 0.50 | 0.50 | 0.00 | 0.02 | yes |
| turn | 13.70 | check | and its word not yet shown |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| turn | 13.70 | check | no capsule is dashed: the outline is one stroke drawn round (its dash array a share of its whole length, not a pattern) |  | 1 | 1 | 0.00 | 1 | yes |
| turn | 17.80 | check | the reading line half-way through line 1 at half its time (linear in time): its length of the line's 1080 px |  | 539.86 | 540.00 | 0.14 | 1 | yes |
| turn | 17.80 | check | from the line's left end, x 420 |  | 420.14 | 420.00 | 0.14 | 1 | yes |
| turn | 17.80 | check | 12 px under the baseline (y 612) |  | 612.00 | 612.00 | 0.00 | 0.05 | yes |
| turn | 20.60 | check | line 2 being read: "see a doctor" already underlined behind the reading line, x 478 to 693 |  | 478 693 | 478 693 | 0.00 | 1 | yes |
| turn | 20.60 | check | the lines in ink up to the one being said (line 1, line 2), the rest ink-2 |  | ink ink ink-2 ink-2 | ink ink ink-2 ink-2 | 0.00 | 1 | yes |
| turn | 20.60 | check | line 1's reading line gone (it faded until line 2's first word) |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| turn | 21.80 | check | between two lines the finished line's reading line is fading (line 2 ended 21.6; line 3 starts 22.0) |  | 0.50 | 0.50 | 0.00 | 0.01 | yes |
| turn | 25.40 | check | after the last word: both underlines stand, at full chrome |  | 1 1 | 1 1 | 0.00 | 1 | yes |
| turn | 25.40 | check | no second stroke in an underlined row: the last line's reading line gone |  | true | true | 0.00 | 1 | yes |
| turn | 25.40 | check | the doctor lines at Inter 40 |  | 40px Inter | 40px Inter | 0.00 | 1 | yes |
| legacy | 0.80 | check | KIT-HYGIENE 12: every ghost segment ends on its ring's outer edge (20 chart units from the ring's centre: r 19 and half the 2 px stroke): the least |  | 20.00 | 20.00 | 0.00 | 0.05 | yes |
| legacy | 0.80 | check | and the most |  | 20.00 | 20.00 | 0.00 | 0.05 | yes |
| legacy | 0.80 | check | no mask and no clip on the ghost line |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| legacy | 0.80 | check | segments drawn (the two level pairs of rings, 2 px apart at their edges, have none to draw between them: 3 of the 6) |  | 6.00 | 3.00 | 3.00 | 3 | yes |
| legacy | 1.80 | check | KIT-HYGIENE 11: the faded copy is out of the paint (its group hidden) |  | hidden | hidden | 0.00 | 1 | yes |
| legacy | 1.80 | check | the ghost still shown |  | null | null | 0.00 | 1 | yes |
| legacy | 3.00 | check | KIT-HYGIENE 5: a figure drawn 1.1 times (its group's scale) |  | 1.10 | 1.10 | 0.00 | 0.001 | yes |
| legacy | 3.00 | check | about its top edge (the first row's top stays at baseline - 40) |  | 591.00 | 591.00 | 0.00 | 0.05 | yes |
| legacy | 3.00 | check | its two beads joined by their line, 3 px on screen |  | 3.00 | 3.00 | 0.00 | 0.02 | yes |
| legacy | 3.00 | check | the line under the beads (drawn before them) |  | true | true | 0.00 | 1 | yes |
| legacy | 3.00 | check | the waiting figure: two empty rings and no line |  | none none null | none none null | 0.00 | 1 | yes |
| column | 0.90 | 1a 3.6 | column outline | geo | 300.0, 250.0, 660.0, 778.0 | 300.0, 250.0, 660.0, 778.0 | 0.00 | 1 | yes |
| column | 0.90 | 1a 3.6 | 2-octave bracket | geo | 684.0, 250.0, 684.0, 778.0 | 684.0, 250.0, 684.0, 778.0 | 0.00 | 1 | yes |
| column | 0.90 | 1a 3.6 | octave bead 1 | c | 466.0, 764.0, 494.0, 792.0 | 466.0, 764.0, 494.0, 792.0 | 0.00 | 1 | yes |
| column | 0.90 | 1a 3.6 | octave bead 2 | c | 466.0, 500.0, 494.0, 528.0 | 466.0, 500.0, 494.0, 528.0 | 0.00 | 1 | yes |
| column | 0.90 | 1a 3.6 | octave bead 3 | c | 466.0, 236.0, 494.0, 264.0 | 466.0, 236.0, 494.0, 264.0 | 0.00 | 1 | yes |
| column | 0.90 | 1a 3.6 | 2 octaves · 40.0 px (board 40) | type | 704.0, 497.3, 875.9, 526.6 | 704.0, 497.4, 875.9, 526.4 | 0.23 | 1 | yes |
| column | 0.90 | 1a 3.6 | (6 of the board's 9 boxes are on this page; tagged but not in this still: bracket tick 1, bracket tick 3) |  |  |  |  |  | - |
| column | 5.50 | 1c 10.5 | column outline | geo | 330.0, 127.0, 798.0, 813.4 | 330.0, 127.0, 798.0, 813.4 | 0.00 | 1 | yes |
| column | 5.50 | 1c 10.5 | column band foot edge | geo | 330.0, 641.8, 798.0, 641.8 | 330.0, 641.8, 798.0, 641.8 | 0.00 | 1 | yes |
| column | 5.50 | 1c 10.5 | column band top edge | geo | 330.0, 298.6, 798.0, 298.6 | 330.0, 298.6, 798.0, 298.6 | 0.00 | 1 | yes |
| column | 5.50 | 1c 10.5 | hatch (top end) | geo | 330.0, 127.0, 798.0, 298.6 | 330.0, 127.0, 798.0, 298.6 | 0.00 | 1 | yes |
| column | 5.50 | 1c 10.5 | hatch (foot end) | geo | 330.0, 641.8, 798.0, 813.4 | 330.0, 641.8, 798.0, 813.4 | 0.00 | 1 | yes |
| column | 5.50 | 1c 10.5 | middle · 48.0 px (board 48) | type | 161.5, 451.9, 309.2, 487.9 | 161.4, 452.3, 309.3, 487.6 | 0.44 | 1 | yes |
| column | 5.50 | 1c 10.5 | the ends · 48.0 px (board 48) | type | 125.8, 194.5, 309.2, 230.5 | 125.7, 194.9, 309.2, 230.2 | 0.44 | 1 | yes |
| column | 5.50 | 1c 10.5 | 2-octave bracket | geo | 829.2, 127.0, 829.2, 813.4 | 829.2, 127.0, 829.2, 813.4 | 0.00 | 1 | yes |
| column | 5.50 | 1c 10.5 | bracket tick 1 | geo | 821.4, 813.4, 837.0, 813.4 | 821.4, 813.4, 837.0, 813.4 | 0.00 | 1 | yes |
| column | 5.50 | 1c 10.5 | bracket tick 2 | geo | 821.4, 470.2, 837.0, 470.2 | 821.4, 470.2, 837.0, 470.2 | 0.00 | 1 | yes |
| column | 5.50 | 1c 10.5 | bracket tick 3 | geo | 821.4, 127.0, 837.0, 127.0 | 821.4, 127.0, 837.0, 127.0 | 0.00 | 1 | yes |
| column | 5.50 | 1c 10.5 | 2 octaves · 52.0 px (board 52) | type | 855.2, 448.4, 1078.6, 486.6 | 855.2, 448.6, 1078.7, 486.3 | 0.29 | 1 | yes |
| column | 5.50 | 1c 10.5 | (12 of the board's 15 boxes are on this page) |  |  |  |  |  | - |
| column | 11.50 | 7c 179.5 | column outline | geo | 520.0, 119.8, 934.0, 727.0 | 520.0, 119.8, 934.0, 727.0 | 0.00 | 1 | yes |
| column | 11.50 | 7c 179.5 | column band foot edge | geo | 520.0, 575.2, 934.0, 575.2 | 520.0, 575.2, 934.0, 575.2 | 0.00 | 1 | yes |
| column | 11.50 | 7c 179.5 | column band top edge | geo | 520.0, 271.6, 934.0, 271.6 | 520.0, 271.6, 934.0, 271.6 | 0.00 | 1 | yes |
| column | 11.50 | 7c 179.5 | hatch (top end) | geo | 520.0, 119.8, 934.0, 271.6 | 520.0, 119.8, 934.0, 271.6 | 0.00 | 1 | yes |
| column | 11.50 | 7c 179.5 | hatch (foot end) | geo | 520.0, 575.2, 934.0, 727.0 | 520.0, 575.2, 934.0, 727.0 | 0.00 | 1 | yes |
| column | 11.50 | 7c 179.5 | middle · 48.0 px (board 48) | type | 356.2, 405.1, 504.0, 441.1 | 356.2, 405.5, 504.1, 440.8 | 0.45 | 1 | yes |
| column | 11.50 | 7c 179.5 | the ends · 48.0 px (board 48) | type | 320.5, 177.4, 504.0, 213.4 | 320.5, 177.8, 504.0, 213.1 | 0.45 | 1 | yes |
| column | 11.50 | 7c 179.5 | (7 of the board's 12 boxes are on this page) |  |  |  |  |  | - |
| column | 13.50 | 8b 198.5 | column outline | geo | 420.0, 230.0, 700.0, 758.0 | 420.0, 230.0, 700.0, 758.0 | 0.00 | 1 | yes |
| column | 13.50 | 8b 198.5 | column band foot edge | geo | 420.0, 626.0, 700.0, 626.0 | 420.0, 626.0, 700.0, 626.0 | 0.00 | 1 | yes |
| column | 13.50 | 8b 198.5 | column band top edge | geo | 420.0, 362.0, 700.0, 362.0 | 420.0, 362.0, 700.0, 362.0 | 0.00 | 1 | yes |
| column | 13.50 | 8b 198.5 | hatch (top end) | geo | 420.0, 230.0, 700.0, 362.0 | 420.0, 230.0, 700.0, 362.0 | 0.00 | 1 | yes |
| column | 13.50 | 8b 198.5 | hatch (foot end) | geo | 420.0, 626.0, 700.0, 758.0 | 420.0, 626.0, 700.0, 758.0 | 0.00 | 1 | yes |
| column | 13.50 | 8b 198.5 | middle · 48.0 px (board 48) | type | 256.2, 475.7, 404.0, 511.7 | 256.2, 476.1, 404.1, 511.4 | 0.45 | 1 | yes |
| column | 13.50 | 8b 198.5 | the ends · 48.0 px (board 48) | type | 220.5, 277.7, 404.0, 313.7 | 220.5, 278.1, 404.0, 313.4 | 0.45 | 1 | yes |
| column | 13.50 | 8b 198.5 | (7 of the board's 9 boxes are on this page) |  |  |  |  |  | - |
| column | 0.90 | check | frame 0: a row band 18 px high (22 less the 4 px gap), chrome 18 % |  | 18.00 | 18.00 | 0.00 | 0.01 | yes |
| column | 0.90 | check | frame 0: the lines that show (n 0 to 6 and 18 to 24: those between the row bands are out) |  | 14.00 | 14.00 | 0.00 | 0 | yes |
| column | 0.90 | check | frame 0: a line at ink 24 % (the foot line), 1 px |  | 0.24 | 0.24 | 0.00 | 0.001 | yes |
| column | 0.90 | check | frame 0: an end line at 60 % of that |  | 0.14 | 0.14 | 0.00 | 0.001 | yes |
| column | 5.50 | check | F-col: a line 1 px high on screen |  | 1.00 | 1.00 | 0.00 | 0.05 | yes |
| column | 5.50 | check | F-col: the lines 28.6 px apart on screen |  | 28.60 | 28.60 | 0.00 | 0.05 | yes |
| column | 5.50 | check | the lines look: every line at ink 30 % |  | 0.30 | 0.30 | 0.00 | 0.001 | yes |
| guide | 3.30 | 10b 312.9 | hill * (3 board boxes as one) | mean | 900.0, 402.0, 1700.0, 564.0 | 900.0, 402.0, 1700.0, 564.0 | 0.00 | 1 | yes |
| guide | 3.30 | 10b 312.9 | warm-up: one gentle siren · 56.0 px (board 56) | type | 900.0, 88.0, 1436.5, 142.3 | 900.0, 88.3, 1436.5, 142.2 | 0.28 | 1 | yes |
| guide | 3.30 | 10b 312.9 | (4 of the board's 7 boxes are on this page) |  |  |  |  |  | - |
| guide | 4.40 | 10e 339.5 | hill * (3 board boxes as one) | mean | 900.0, 402.0, 1700.0, 564.0 | 900.0, 402.0, 1700.0, 564.0 | 0.00 | 1 | yes |
| guide | 4.40 | 10e 339.5 | warm-up: one gentle siren · 56.0 px (board 56) | type | 900.0, 88.0, 1436.5, 142.3 | 900.0, 88.3, 1436.5, 142.2 | 0.28 | 1 | yes |
| guide | 4.40 | 10e 339.5 | the "ng" sample | mean | 906.0, 198.0, 966.0, 198.0 | 906.0, 198.0, 966.0, 198.0 | 0.00 | 1 | yes |
| guide | 4.40 | 10e 339.5 | ng · 48.0 px (board 48) | type | 994.0, 191.0, 1048.8, 225.5 | 994.0, 191.2, 1048.8, 225.3 | 0.24 | 1 | yes |
| guide | 4.40 | 10e 339.5 | (6 of the board's 16 boxes are on this page) |  |  |  |  |  | - |
| guide | 17.60 | 11a 353.5 | hill * (3 board boxes as one) | mean | 840.0, 400.8, 1800.0, 595.2 | 840.0, 400.8, 1800.0, 595.2 | 0.01 | 1 | yes |
| guide | 17.60 | 11a 353.5 | the "ng" sample | mean | 847.2, 156.0, 919.2, 156.0 | 847.2, 156.0, 919.2, 156.0 | 0.00 | 1 | yes |
| guide | 17.60 | 11a 353.5 | ng · 57.6 px (board 57.6) | type | 952.8, 147.6, 1018.5, 189.0 | 952.8, 147.9, 1018.5, 188.8 | 0.29 | 1 | yes |
| guide | 17.60 | 11a 353.5 | easy low note · 36.0 px (board 36) | type | 888.0, 612.3, 1107.6, 645.8 | 888.0, 612.3, 1107.6, 645.7 | 0.06 | 1 | yes |
| guide | 17.60 | 11a 353.5 | only as far as is easy · 36.0 px (board 36) | type | 1155.3, 338.3, 1484.7, 372.2 | 1155.3, 338.3, 1484.8, 372.1 | 0.06 | 1 | yes |
| guide | 17.60 | 11a 353.5 | back down · 36.0 px (board 36) | type | 1608.0, 420.3, 1783.2, 446.9 | 1608.0, 420.3, 1783.3, 446.8 | 0.09 | 1 | yes |
| guide | 17.60 | 11a 353.5 | (8 of the board's 18 boxes are on this page) |  |  |  |  |  | - |
| guide | 20.20 | 11c 370.0 | hill * (3 board boxes as one) | mean | 840.0, 400.8, 1800.0, 595.2 | 840.0, 400.8, 1800.0, 595.2 | 0.01 | 1 | yes |
| guide | 20.20 | 11c 370.0 | the "ng" sample | mean | 847.2, 156.0, 919.2, 156.0 | 847.2, 156.0, 919.2, 156.0 | 0.00 | 1 | yes |
| guide | 20.20 | 11c 370.0 | ng · 57.6 px (board 57.6) | type | 952.8, 147.6, 1018.5, 189.0 | 952.8, 147.9, 1018.5, 188.8 | 0.29 | 1 | yes |
| guide | 20.20 | 11c 370.0 | voice flips? · 43.2 px (board 43.2) | type | 1080.0, 234.7, 1293.2, 275.2 | 1080.0, 234.5, 1293.2, 275.1 | 0.14 | 1 | yes |
| guide | 20.20 | 11c 370.0 | her dashes | geo | 1080.0, 283.2, 1293.2, 283.2 | 1080.0, 283.2, 1293.6, 283.2 | 0.38 | 1 | yes |
| guide | 20.20 | 11c 370.0 | a change of register · every voice has them · 36.0 px (board 36) | type | 1080.0, 314.3, 1764.0, 348.6 | 1080.0, 314.3, 1764.0, 348.5 | 0.06 | 1 | yes |
| guide | 20.20 | 11c 370.0 | the small hill | geo | 1356.0, 196.8, 1632.0, 292.8 | 1356.0, 196.8, 1632.0, 292.8 | 0.00 | 1 | yes |
| guide | 20.20 | 11c 370.0 | (9 of the board's 19 boxes are on this page) |  |  |  |  |  | - |
| guide | 30.60 | 11f 390.9 | hill * (3 board boxes as one) | mean | 840.0, 400.8, 1800.0, 595.2 | 840.0, 400.8, 1800.0, 595.2 | 0.01 | 1 | yes |
| guide | 30.60 | 11f 390.9 | Tavi's hill * (3 board boxes as one) | mean | 840.0, 141.6, 1800.0, 336.0 | 840.0, 141.6, 1800.0, 336.0 | 0.01 | 1 | yes |
| guide | 30.60 | 11f 390.9 | the "ng" sample | mean | 847.2, 156.0, 919.2, 156.0 | 847.2, 156.0, 919.2, 156.0 | 0.00 | 1 | yes |
| guide | 30.60 | 11f 390.9 | ng · 57.6 px (board 57.6) | type | 952.8, 147.6, 1018.5, 189.0 | 952.8, 147.9, 1018.5, 188.8 | 0.29 | 1 | yes |
| guide | 30.60 | 11f 390.9 | Merc: lower · 57.6 px (board 57.6) | type | 1167.4, 500.1, 1472.8, 543.3 | 1167.4, 500.6, 1472.7, 543.0 | 0.54 | 1 | yes |
| guide | 30.60 | 11f 390.9 | blue dot | c | 1134.0, 514.8, 1148.4, 529.2 | 1134.0, 514.8, 1148.4, 529.2 | 0.00 | 1 | yes |
| guide | 30.60 | 11f 390.9 | Tavi: an octave up · 57.6 px (board 57.6) | type | 1087.7, 263.4, 1552.4, 316.5 | 1087.7, 263.8, 1552.3, 316.5 | 0.36 | 1 | yes |
| guide | 30.60 | 11f 390.9 | orange dot | c | 1053.6, 277.2, 1068.0, 291.6 | 1053.6, 277.2, 1068.0, 291.6 | 0.00 | 1 | yes |
| guide | 30.60 | 11f 390.9 | (12 of the board's 23 boxes are on this page) |  |  |  |  |  | - |
| guide | 44.50 | 11n 450.5 | the viewer's hill * (3 board boxes as one) | mean | 840.0, 271.2, 1800.0, 465.6 | 840.0, 271.2, 1800.0, 465.6 | 0.01 | 1 | yes |
| guide | 44.50 | 11n 450.5 | (3 of the board's 6 boxes are on this page) |  |  |  |  |  | - |
| guide | 26.20 | check | between hills the head does not travel: it is out of the paint (Merc's model ended at 25.3; Tavi's head comes up from 26.5) |  | hidden | hidden | 0.00 | 1 | yes |
| guide | 26.60 | check | the head comes up at Tavi's hill's start, (900, 348) in the world: x on screen |  | 840.00 | 840.00 | 0.00 | 0.1 | yes |
| guide | 26.60 | check | y on screen |  | 336.00 | 336.00 | 0.00 | 0.1 | yes |
| guide | 37.00 | check | F-sing, 3.0 s of the window: the head on the path (x on screen) |  | 1200.00 | 1200.00 | 0.00 | 0.1 | yes |
| guide | 37.00 | check | and between the pair's two lines: its centre midway (y on screen) |  | 285.00 | 285.00 | 0.00 | 0.1 | yes |
| guide | 37.00 | check | the pair 27 px across on screen (two 2 px lines 8 px either side, at 1.5x): the gap between the two lines' centres |  | 24.00 | 24.00 | 0.00 | 0.1 | yes |
| guide | 37.00 | check | the head's edge clear of each line by 2 world px (3 on screen): half the gap less the radius and half a line |  | 3.00 | 3.00 | 0.00 | 0.1 | yes |
| guide | 37.00 | check | the head travels 200 px a second on screen (its x one second on) |  | 200.00 | 200.00 | 0.00 | 0.1 | yes |
| guide | 45.40 | check | the matched cut, S11's side (F-turn): each of the 25 lines on its whole pixel row (the largest distance of a line's top from its row) |  | 0.00 | 0.00 | 0.00 | 0.02 | yes |
| guide | 45.40 | check | each 1 px high |  | 0.00 | 0.00 | 0.00 | 0.02 | yes |
| guide | 45.40 | check | from x 840 |  | 840.00 | 840.00 | 0.00 | 0.05 | yes |
| guide | 45.40 | check | to x 1800 |  | 1800.00 | 1800.00 | 0.00 | 0.05 | yes |
| guide | 45.40 | check | at ink 24 % |  | 0.24 | 0.24 | 0.00 | 0.001 | yes |
| guide | 45.40 | check | the room's ghost layers carry data-clear-skip (KIT-HYGIENE 9) |  | 5.00 | 5.00 | 0.00 | 0 | yes |
| guide | 45.52 | check | the matched cut, S12's side (F0): each of the 25 lines on its whole pixel row (the largest distance of a line's top from its row) |  | 0.00 | 0.00 | 0.00 | 0.02 | yes |
| guide | 45.52 | check | each 1 px high |  | 0.00 | 0.00 | 0.00 | 0.02 | yes |
| guide | 45.52 | check | from x 840 |  | 840.00 | 840.00 | 0.00 | 0.05 | yes |
| guide | 45.52 | check | to x 1800 |  | 1800.00 | 1800.00 | 0.00 | 0.05 | yes |
| guide | 45.52 | check | at ink 24 % |  | 0.24 | 0.24 | 0.00 | 0.001 | yes |
| guide | 45.52 | check | the room's ghost layers carry data-clear-skip (KIT-HYGIENE 9) |  | 5.00 | 5.00 | 0.00 | 0 | yes |
| guide | 47.30 | check | KIT-HYGIENE 4: Merc's hill mapped with the glided lines: its pair about the line n 2 of the recap's field at its foot (y 624), the mean of its two lines' feet |  | 624.00 | 624.00 | 0.00 | 0.6 | yes |
| guide | 47.30 | check | and about the line n 11 at its top (y 426) |  | 426.00 | 426.00 | 0.00 | 0.6 | yes |
| guide | 47.30 | check | the glide done: the lines are the recap chart's field, x 580 |  | 580.00 | 580.00 | 0.00 | 0.05 | yes |
| guide | 47.30 | check | to x 1660 |  | 1660.00 | 1660.00 | 0.00 | 0.05 | yes |
| guide | 47.30 | check | the foot line on y 668 |  | 668.00 | 668.00 | 0.00 | 0.05 | yes |
| guide | 47.30 | check | the top line on y 140 |  | 140.00 | 140.00 | 0.00 | 0.05 | yes |
| guide | 47.30 | check | at ink 12 % |  | 0.12 | 0.12 | 0.00 | 0.001 | yes |
| guide | 48.30 | check | KIT-HYGIENE 2: the lit row on the line n 7 (y 474), a line pitch high (18 px), under the hills: its top |  | 465.00 | 465.00 | 0.00 | 0.05 | yes |
| guide | 48.30 | check | its height |  | 18.00 | 18.00 | 0.00 | 0.05 | yes |
| guide | 48.30 | check | drawn before the hills in the guide's group (under them) |  | true | true | 0.00 | 1 | yes |
| guide | 48.68 | check | KIT-HYGIENE 3: mid-switch (0.08 s in), the old text going and the new one not yet drawn: alphas only |  | true true | true true | 0.00 | 1 | yes |
| guide | 48.68 | check | no slide on either (no transform) |  | null null | null null | 0.00 | 1 | yes |
| guide | 49.20 | check | KIT-HYGIENE 3: the switch done: the new text alone |  | 0 1 Merc: low | 0 1 Merc: low | 0.00 | 1 | yes |
| hops | 0.00 | check | frame 0 drawn: Merc on the floor at (110, 840) (the box's feet x) |  | 110.00 | 110.00 | 0.00 | 0.5 | yes |
| hops | 0.00 | check | frame 0 drawn: the lab note |  | 1.00 | 1.00 | 0.00 | 0 | yes |
| hops | 0.20 | check | standing: the floor light is the pass's own (the kit's canvas hidden) |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| hops | 0.48 | check | take-off (the first 60 fps frame lifted): the kit's floor light shown |  | 1.00 | 1.00 | 0.00 | 0 | yes |
| hops | 0.48 | check | its canvas held on the floor: top on screen at 840 - 0.836 x 300 (px) |  | 589.19 | 589.20 | 0.01 | 0.05 | yes |
| hops | 0.68 | check | hop 1 at the top of its air: the scene's arc (px) |  | 93.67 | 93.67 | 0.00 | 0.05 | yes |
| hops | 0.68 | check | with the renderer's own lift (its root y) on that frame: the apex, about 120 px (px) |  | 119.92 | 120.00 | 0.08 | 1.5 | yes |
| hops | 0.68 | check | the renderer's own root lift on that frame (px; 0.2016 units at the top, 26.3 px) |  | 26.25 | 26.30 | 0.05 | 1.5 | yes |
| hops | 0.68 | check | the floor light at the top: shown, its canvas still on the floor (top px) |  | 589.19 | 589.20 | 0.01 | 0.05 | yes |
| hops | 0.68 | check | it dims as he rises: its brightest alpha at the top over at take-off (the renderer's pool, peak 1 / (1 + 2.5 h) in linear light: 88 / 126 in the stored alpha) |  | 0.70 | 0.70 | 0.01 | 0.03 | yes |
| hops | 0.57 | check | a quarter into hop 1's air: the feet (x; a constant speed, 590 px in 0.41 s) |  | 257.50 | 257.50 | 0.00 | 0.5 | yes |
| hops | 0.78 | check | three quarters in: the speed between the two (px a second, constant: 590 / 0.41) |  | 1439.02 | 1439.02 | 0.00 | 3 | yes |
| hops | 0.87 | check | the last lifted 60 fps frame before touchdown: the kit's floor light shown, on the floor (top px) |  | 589.19 | 589.20 | 0.01 | 0.05 | yes |
| hops | 0.88 | check | touchdown's first frame: the feet at x 700 (the carry ended at touchdown) |  | 700.00 | 700.00 | 0.00 | 0.5 | yes |
| hops | 0.88 | check | the pass still on a frame drawn without its light: the kit's on the floor, at lift 0 (canvas top px) |  | 589.19 | 589.20 | 0.01 | 0.05 | yes |
| hops | 0.90 | check | the next frame: the pass's own floor light back (the kit's canvas hidden) |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| hops | 0.90 | check | and the feet still at x 700 |  | 700.00 | 700.00 | 0.00 | 0.5 | yes |
| hops | 1.05 | check | landed from hop 1: the feet still at x 700 (no slide along the floor) |  | 700.00 | 700.00 | 0.00 | 0.5 | yes |
| hops | 1.05 | check | on the floor (the box's feet at y 840) |  | 840.00 | 840.00 | 0.00 | 0.01 | yes |
| hops | 1.80 | check | landed from hop 2: the feet at x 1290 |  | 1290.00 | 1290.00 | 0.00 | 0.5 | yes |
| hops | 1.80 | check | on the floor |  | 840.00 | 840.00 | 0.00 | 0.01 | yes |
| leaps | 0.00 | check | frame 0 drawn: the lab note |  | 1.00 | 1.00 | 0.00 | 0 | yes |
| leaps | 0.00 | check | frame 0: no host yet (both passes start at 0.10) |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| leaps | 0.20 | check | merc crouched beyond the edge: the pass's own floor light (the kit's canvas hidden) |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| leaps | 0.20 | check | tavi crouched beyond the edge: the pass's own floor light (the kit's canvas hidden) |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| leaps | 0.27 | check | take-off, merc: the kit's floor light shown, held on the floor (canvas top px) |  | 589.19 | 589.20 | 0.01 | 0.05 | yes |
| leaps | 0.27 | check | take-off, tavi: the kit's floor light shown, held on the floor (canvas top px) |  | 589.19 | 589.20 | 0.01 | 0.05 | yes |
| leaps | 0.47 | check | the top, merc: the scene's arc (px) |  | 70.00 | 70.00 | 0.00 | 0.5 | yes |
| leaps | 0.47 | check | the top, merc: the floor light still on the floor (canvas top px) |  | 589.19 | 589.20 | 0.01 | 0.05 | yes |
| leaps | 0.47 | check | the top, merc: dimmer than at take-off (brightest alpha, top over take-off, under 1) |  | 0.74 | 0.75 | 0.01 | 0.15 | yes |
| leaps | 0.47 | check | the top, tavi: the scene's arc (px) |  | 70.00 | 70.00 | 0.00 | 0.5 | yes |
| leaps | 0.47 | check | the top, tavi: the floor light still on the floor (canvas top px) |  | 589.19 | 589.20 | 0.01 | 0.05 | yes |
| leaps | 0.47 | check | the top, tavi: dimmer than at take-off (brightest alpha, top over take-off, under 1) |  | 0.74 | 0.75 | 0.01 | 0.15 | yes |
| leaps | 0.67 | check | the last lifted frame, merc: the kit's floor light on the floor (canvas top px) |  | 589.19 | 589.20 | 0.01 | 0.05 | yes |
| leaps | 0.67 | check | the last lifted frame, tavi: the kit's floor light on the floor (canvas top px) |  | 589.19 | 589.20 | 0.01 | 0.05 | yes |
| leaps | 0.70 | check | landed, merc: the pass's own floor light back (the kit's canvas hidden) |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| leaps | 0.70 | check | landed, tavi: the pass's own floor light back (the kit's canvas hidden) |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| leaps | 0.90 | check | Merc settled at (110, 840): the box's feet x |  | 110.00 | 110.00 | 0.00 | 0.5 | yes |
| leaps | 0.90 | check | Tavi settled at (1800, 840) |  | 1800.00 | 1800.00 | 0.00 | 0.5 | yes |
| leaps | 0.90 | check | both on the floor |  | 840.00 | 840.00 | 0.00 | 0.01 | yes |
| cards | 3.80 | 8j 257.5 | mix-up card | outer | 288.0, 98.0, 1632.0, 792.0 | 288.0, 98.0, 1632.0, 792.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | COMMON MIX-UP · 30.0 px (board 30) | type | 330.0, 139.8, 634.2, 162.4 | 330.0, 139.8, 634.2, 162.3 | 0.07 | 1 | yes |
| cards | 3.80 | 8j 257.5 | the belief · 60.0 px (board 60) | type | 330.0, 187.0, 1056.4, 245.1 | 330.0, 187.3, 1056.3, 245.1 | 0.30 | 1 | yes |
| cards | 3.80 | 8j 257.5 | its dashes | geo | 330.0, 246.0, 1056.4, 246.0 | 330.0, 246.0, 1056.0, 246.0 | 0.44 | 1 | yes |
| cards | 3.80 | 8j 257.5 | BETTER · 30.0 px (board 30) | type | 330.0, 646.0, 470.4, 668.0 | 330.0, 646.1, 470.4, 668.1 | 0.10 | 1 | yes |
| cards | 3.80 | 8j 257.5 | the better idea · 56.0 px (board 56) | type | 330.0, 694.0, 1339.1, 748.3 | 330.0, 694.0, 1339.0, 748.2 | 0.10 | 1 | yes |
| cards | 3.80 | 8j 257.5 | column outline | geo | 760.0, 268.0, 934.0, 604.0 | 760.0, 268.0, 934.0, 604.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | column band foot edge | geo | 760.0, 520.0, 934.0, 520.0 | 760.0, 520.0, 934.0, 520.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | column band top edge | geo | 760.0, 352.0, 934.0, 352.0 | 760.0, 352.0, 934.0, 352.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | hatch (top end) | geo | 760.0, 268.0, 934.0, 352.0 | 760.0, 268.0, 934.0, 352.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | hatch (foot end) | geo | 760.0, 520.0, 934.0, 604.0 | 760.0, 520.0, 934.0, 604.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | tune bead 1 | c | 776.7, 501.0, 786.8, 511.0 | 776.8, 501.0, 786.8, 511.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | tune bead 2 | c | 798.5, 501.0, 808.5, 511.0 | 798.5, 501.0, 808.5, 511.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | tune bead 3 | c | 820.2, 403.0, 830.3, 413.0 | 820.3, 403.0, 830.3, 413.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | tune bead 4 | c | 842.0, 403.0, 852.0, 413.0 | 842.0, 403.0, 852.0, 413.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | tune bead 5 | c | 863.7, 375.0, 873.8, 385.0 | 863.8, 375.0, 873.8, 385.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | tune bead 6 | c | 885.5, 375.0, 895.5, 385.0 | 885.5, 375.0, 895.5, 385.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | tune bead 7 | c | 907.2, 403.0, 917.3, 413.0 | 907.3, 403.0, 917.3, 413.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | gold frame | outer | 756.5, 378.5, 937.5, 507.5 | 756.5, 378.5, 937.5, 507.5 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 0 | geo | 1071.2, 590.0, 1093.6, 604.0 | 1071.2, 590.0, 1093.6, 604.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 1 | geo | 1051.8, 576.0, 1071.2, 590.0 | 1051.8, 576.0, 1071.2, 590.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 2 | geo | 1035.4, 562.0, 1051.8, 576.0 | 1035.4, 562.0, 1051.8, 576.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 3 | geo | 1022.0, 548.0, 1035.4, 562.0 | 1022.0, 548.0, 1035.4, 562.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 4 | geo | 1011.5, 534.0, 1022.0, 548.0 | 1011.5, 534.0, 1022.0, 548.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 5 | geo | 1004.0, 520.0, 1011.5, 534.0 | 1004.0, 520.0, 1011.5, 534.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 6 | geo | 999.6, 506.0, 1004.0, 520.0 | 999.6, 506.0, 1004.0, 520.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 7 | geo | 998.1, 492.0, 999.6, 506.0 | 998.1, 492.0, 999.6, 506.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 8 | geo | 998.1, 478.0, 999.6, 492.0 | 998.1, 478.0, 999.6, 492.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 9 | geo | 999.6, 464.0, 1004.0, 478.0 | 999.6, 464.0, 1004.0, 478.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 10 | geo | 1004.0, 450.0, 1011.5, 464.0 | 1004.0, 450.0, 1011.5, 464.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 11 | geo | 1011.5, 436.0, 1022.0, 450.0 | 1011.5, 436.0, 1022.0, 450.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 12 | geo | 1022.0, 422.0, 1035.4, 436.0 | 1022.0, 422.0, 1035.4, 436.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 13 | geo | 1035.4, 408.0, 1051.8, 422.0 | 1035.4, 408.0, 1051.8, 422.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 14 | geo | 1051.8, 394.0, 1071.2, 408.0 | 1051.8, 394.0, 1071.2, 408.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 15 | geo | 1071.2, 380.0, 1093.6, 394.0 | 1071.2, 380.0, 1093.6, 394.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 16 | geo | 1093.6, 366.0, 1118.9, 380.0 | 1093.6, 366.0, 1118.9, 380.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 17 | geo | 1118.9, 352.0, 1147.3, 366.0 | 1118.9, 352.0, 1147.3, 366.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 18 | geo | 1147.3, 338.0, 1178.6, 352.0 | 1147.3, 338.0, 1178.6, 352.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 19 | geo | 1178.6, 324.0, 1212.9, 338.0 | 1178.6, 324.0, 1212.9, 338.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 20 | geo | 1212.9, 310.0, 1250.2, 324.0 | 1212.9, 310.0, 1250.2, 324.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 21 | geo | 1250.2, 296.0, 1290.5, 310.0 | 1250.2, 296.0, 1290.5, 310.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 22 | geo | 1290.5, 282.0, 1333.8, 296.0 | 1290.5, 282.0, 1333.8, 296.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | small trace 23 | geo | 1333.8, 268.0, 1380.0, 282.0 | 1333.8, 268.0, 1380.0, 282.0 | 0.00 | 1 | yes |
| cards | 3.80 | 8j 257.5 | least · 36.0 px (board 36) | type | 1018.1, 478.6, 1097.6, 505.6 | 1018.1, 478.9, 1097.6, 505.4 | 0.34 | 1 | yes |
| cards | 3.80 | 8j 257.5 | 9 of 24 · 48.0 px (board 48) | type | 363.6, 396.8, 744.0, 490.8 | 363.6, 396.7, 744.0, 490.5 | 0.27 | 1 | yes |
| cards | 3.80 | 8j 257.5 | the gold rule | geo | 363.6, 502.0, 514.2, 502.0 | 363.6, 502.0, 514.1, 502.0 | 0.07 | 1 | yes |
| cards | 3.80 | 8j 257.5 | (46 of the board's 46 boxes are on this page) |  |  |  |  |  | - |
| cards | 4.90 | 12a 456.7 | kicker · 30.0 px (board 30) | type | 120.0, 87.8, 377.4, 115.5 | 120.0, 87.8, 377.4, 115.4 | 0.10 | 1 | yes |
| cards | 4.90 | 12a 456.7 | question 1 · 56.0 px (board 56) | type | 687.8, 67.1, 1234.0, 110.9 | 687.8, 67.9, 1233.8, 110.6 | 0.73 | 1 | yes |
| cards | 4.90 | 12a 456.7 | ring timer | c | 1248.5, 64.3, 1299.5, 115.3 | 1248.3, 64.3, 1299.3, 115.3 | 0.15 | 1 | yes |
| cards | 4.90 | 12a 456.7 | column outline | geo | 360.0, 140.0, 580.0, 668.0 | 360.0, 140.0, 580.0, 668.0 | 0.00 | 1 | yes |
| cards | 4.90 | 12a 456.7 | column band foot edge | geo | 360.0, 536.0, 580.0, 536.0 | 360.0, 536.0, 580.0, 536.0 | 0.00 | 1 | yes |
| cards | 4.90 | 12a 456.7 | column band top edge | geo | 360.0, 272.0, 580.0, 272.0 | 360.0, 272.0, 580.0, 272.0 | 0.00 | 1 | yes |
| cards | 4.90 | 12a 456.7 | hatch (top end) | geo | 360.0, 140.0, 580.0, 272.0 | 360.0, 140.0, 580.0, 272.0 | 0.00 | 1 | yes |
| cards | 4.90 | 12a 456.7 | hatch (foot end) | geo | 360.0, 536.0, 580.0, 668.0 | 360.0, 536.0, 580.0, 668.0 | 0.00 | 1 | yes |
| cards | 4.90 | 12a 456.7 | band edge (field) foot | geo | 580.0, 536.0, 1660.0, 536.0 | 580.0, 536.0, 1660.0, 536.0 | 0.00 | 1 | yes |
| cards | 4.90 | 12a 456.7 | band edge (field) top | geo | 580.0, 272.0, 1660.0, 272.0 | 580.0, 272.0, 1660.0, 272.0 | 0.00 | 1 | yes |
| cards | 4.90 | 12a 456.7 | hatch (field, top end) | geo | 580.0, 140.0, 1660.0, 272.0 | 580.0, 140.0, 1660.0, 272.0 | 0.00 | 1 | yes |
| cards | 4.90 | 12a 456.7 | hatch (field, foot end) | geo | 580.0, 536.0, 1660.0, 668.0 | 580.0, 536.0, 1660.0, 668.0 | 0.00 | 1 | yes |
| cards | 4.90 | 12a 456.7 | middle · 48.0 px (board 48) | type | 196.2, 385.7, 344.0, 421.7 | 196.2, 386.1, 344.1, 421.4 | 0.45 | 1 | yes |
| cards | 4.90 | 12a 456.7 | the ends · 48.0 px (board 48) | type | 160.5, 187.7, 344.0, 223.7 | 160.5, 188.1, 344.0, 223.4 | 0.45 | 1 | yes |
| cards | 4.90 | 12a 456.7 | (14 of the board's 14 boxes are on this page) |  |  |  |  |  | - |
| cards | 8.60 | 12b 461.0 | hill * (3 board boxes as one) | geo | 580.0, 316.0, 1660.0, 514.0 | 580.0, 316.0, 1660.0, 514.0 | 0.00 | 1 | yes |
| cards | 8.60 | 12b 461.0 | kicker · 30.0 px (board 30) | type | 120.0, 87.8, 377.4, 115.5 | 120.0, 87.8, 377.4, 115.4 | 0.10 | 1 | yes |
| cards | 8.60 | 12b 461.0 | question 1 · 56.0 px (board 56) | type | 687.8, 67.1, 1234.0, 110.9 | 687.8, 67.9, 1233.8, 110.6 | 0.73 | 1 | yes |
| cards | 8.60 | 12b 461.0 | a smooth hill · 56.0 px (board 56) | type | 738.9, 708.0, 1001.6, 750.9 | 738.8, 708.3, 1001.0, 750.6 | 0.60 | 1 | yes |
| cards | 8.60 | 12b 461.0 | · no steps · 56.0 px (board 56) | type | 1009.7, 713.3, 1181.7, 762.3 | 1009.6, 713.6, 1181.3, 761.5 | 0.77 | 1 | yes |
| cards | 8.60 | 12b 461.0 | column outline | geo | 360.0, 140.0, 580.0, 668.0 | 360.0, 140.0, 580.0, 668.0 | 0.00 | 1 | yes |
| cards | 8.60 | 12b 461.0 | column band foot edge | geo | 360.0, 536.0, 580.0, 536.0 | 360.0, 536.0, 580.0, 536.0 | 0.00 | 1 | yes |
| cards | 8.60 | 12b 461.0 | column band top edge | geo | 360.0, 272.0, 580.0, 272.0 | 360.0, 272.0, 580.0, 272.0 | 0.00 | 1 | yes |
| cards | 8.60 | 12b 461.0 | hatch (top end) | geo | 360.0, 140.0, 580.0, 272.0 | 360.0, 140.0, 580.0, 272.0 | 0.00 | 1 | yes |
| cards | 8.60 | 12b 461.0 | hatch (foot end) | geo | 360.0, 536.0, 580.0, 668.0 | 360.0, 536.0, 580.0, 668.0 | 0.00 | 1 | yes |
| cards | 8.60 | 12b 461.0 | band edge (field) foot | geo | 580.0, 536.0, 1660.0, 536.0 | 580.0, 536.0, 1660.0, 536.0 | 0.00 | 1 | yes |
| cards | 8.60 | 12b 461.0 | band edge (field) top | geo | 580.0, 272.0, 1660.0, 272.0 | 580.0, 272.0, 1660.0, 272.0 | 0.00 | 1 | yes |
| cards | 8.60 | 12b 461.0 | hatch (field, top end) | geo | 580.0, 140.0, 1660.0, 272.0 | 580.0, 140.0, 1660.0, 272.0 | 0.00 | 1 | yes |
| cards | 8.60 | 12b 461.0 | hatch (field, foot end) | geo | 580.0, 536.0, 1660.0, 668.0 | 580.0, 536.0, 1660.0, 668.0 | 0.00 | 1 | yes |
| cards | 8.60 | 12b 461.0 | middle · 48.0 px (board 48) | type | 196.2, 385.7, 344.0, 421.7 | 196.2, 386.1, 344.1, 421.4 | 0.45 | 1 | yes |
| cards | 8.60 | 12b 461.0 | the ends · 48.0 px (board 48) | type | 160.5, 187.7, 344.0, 223.7 | 160.5, 188.1, 344.0, 223.4 | 0.45 | 1 | yes |
| cards | 8.60 | 12b 461.0 | (18 of the board's 18 boxes are on this page) |  |  |  |  |  | - |
| cards | 11.60 | 12d 474.5 | kicker · 30.0 px (board 30) | type | 120.0, 87.8, 377.4, 115.5 | 120.0, 87.8, 377.4, 115.4 | 0.10 | 1 | yes |
| cards | 11.60 | 12d 474.5 | question 2 · 52.0 px (board 52) | type | 609.0, 70.2, 1312.6, 121.4 | 609.0, 70.9, 1312.5, 121.3 | 0.68 | 1 | yes |
| cards | 11.60 | 12d 474.5 | its dashes | geo | 609.0, 124.0, 1312.6, 124.0 | 608.3, 124.0, 1311.7, 124.0 | 0.94 | 1 | yes |
| cards | 11.60 | 12d 474.5 | column outline | geo | 360.0, 140.0, 580.0, 668.0 | 360.0, 140.0, 580.0, 668.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | column band foot edge | geo | 360.0, 536.0, 580.0, 536.0 | 360.0, 536.0, 580.0, 536.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | column band top edge | geo | 360.0, 272.0, 580.0, 272.0 | 360.0, 272.0, 580.0, 272.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | hatch (top end) | geo | 360.0, 140.0, 580.0, 272.0 | 360.0, 140.0, 580.0, 272.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | hatch (foot end) | geo | 360.0, 536.0, 580.0, 668.0 | 360.0, 536.0, 580.0, 668.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | band edge (field) foot | geo | 580.0, 536.0, 1660.0, 536.0 | 580.0, 536.0, 1660.0, 536.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | band edge (field) top | geo | 580.0, 272.0, 1660.0, 272.0 | 580.0, 272.0, 1660.0, 272.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | hatch (field, top end) | geo | 580.0, 140.0, 1660.0, 272.0 | 580.0, 140.0, 1660.0, 272.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | hatch (field, foot end) | geo | 580.0, 536.0, 1660.0, 668.0 | 580.0, 536.0, 1660.0, 668.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | middle · 48.0 px (board 48) | type | 196.2, 385.7, 344.0, 421.7 | 196.2, 386.1, 344.1, 421.4 | 0.45 | 1 | yes |
| cards | 11.60 | 12d 474.5 | the ends · 48.0 px (board 48) | type | 160.5, 187.7, 344.0, 223.7 | 160.5, 188.1, 344.0, 223.4 | 0.45 | 1 | yes |
| cards | 11.60 | 12d 474.5 | tune bead 1 | c | 379.5, 506.0, 395.5, 522.0 | 379.5, 506.0, 395.5, 522.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | tune bead 2 | c | 407.0, 506.0, 423.0, 522.0 | 407.0, 506.0, 423.0, 522.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | tune bead 3 | c | 434.5, 352.0, 450.5, 368.0 | 434.5, 352.0, 450.5, 368.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | tune bead 4 | c | 462.0, 352.0, 478.0, 368.0 | 462.0, 352.0, 478.0, 368.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | tune bead 5 | c | 489.5, 308.0, 505.5, 324.0 | 489.5, 308.0, 505.5, 324.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | tune bead 6 | c | 517.0, 308.0, 533.0, 324.0 | 517.0, 308.0, 533.0, 324.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | tune bead 7 | c | 544.5, 352.0, 560.5, 368.0 | 544.5, 352.0, 560.5, 368.0 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | gold frame | outer | 356.5, 314.5, 583.5, 515.5 | 356.5, 314.5, 583.5, 515.5 | 0.00 | 1 | yes |
| cards | 11.60 | 12d 474.5 | 9 of 24 · 48.0 px (board 48) | type | 620.0, 396.8, 1232.5, 432.8 | 620.0, 396.6, 1232.5, 432.5 | 0.27 | 1 | yes |
| cards | 11.60 | 12d 474.5 | the gold rule | geo | 852.1, 444.0, 1002.7, 444.0 | 852.1, 444.0, 1002.6, 444.0 | 0.06 | 1 | yes |
| cards | 11.60 | 12d 474.5 | (24 of the board's 24 boxes are on this page) |  |  |  |  |  | - |
| cards | 15.40 | 12e 481.5 | kicker · 30.0 px (board 30) | type | 120.0, 87.8, 377.4, 115.5 | 120.0, 87.8, 377.4, 115.4 | 0.10 | 1 | yes |
| cards | 15.40 | 12e 481.5 | question 3 · 56.0 px (board 56) | type | 629.0, 67.1, 1292.8, 122.3 | 629.0, 67.9, 1292.6, 122.2 | 0.73 | 1 | yes |
| cards | 15.40 | 12e 481.5 | the range bar | geo | 700.0, 150.0, 1220.0, 636.0 | 700.0, 150.0, 1220.0, 636.0 | 0.00 | 1 | yes |
| cards | 15.40 | 12e 481.5 | (3 of the board's 4 boxes are on this page) |  |  |  |  |  | - |
| cards | 18.20 | 12f 488.5 | kicker · 30.0 px (board 30) | type | 120.0, 87.8, 377.4, 115.5 | 120.0, 87.8, 377.4, 115.4 | 0.10 | 1 | yes |
| cards | 18.20 | 12f 488.5 | question 3 · 56.0 px (board 56) | type | 629.0, 67.1, 1292.8, 122.3 | 629.0, 67.9, 1292.6, 122.2 | 0.73 | 1 | yes |
| cards | 18.20 | 12f 488.5 | not always? · 36.0 px (board 36) | type | 863.9, 665.6, 1056.1, 699.3 | 863.9, 665.5, 1056.1, 699.3 | 0.05 | 1 | yes |
| cards | 18.20 | 12f 488.5 | her dashes | geo | 863.9, 706.0, 1056.1, 706.0 | 864.0, 706.0, 1056.0, 706.0 | 0.10 | 1 | yes |
| cards | 18.20 | 12f 488.5 | her check | geo | 1072.1, 671.0, 1095.1, 689.0 | 1072.0, 669.0, 1094.0, 691.0 | 2.00 | 2.5 | yes |
| cards | 18.20 | 12f 488.5 | bar A | geo | 380.0, 150.0, 640.0, 636.0 | 380.0, 150.0, 640.0, 636.0 | 0.00 | 1 | yes |
| cards | 18.20 | 12f 488.5 | bar B | geo | 1280.0, 150.0, 1540.0, 636.0 | 1280.0, 150.0, 1540.0, 636.0 | 0.00 | 1 | yes |
| cards | 18.20 | 12f 488.5 | bracket A | geo | 654.0, 294.0, 654.0, 510.0 | 654.0, 294.0, 654.0, 510.0 | 0.00 | 1 | yes |
| cards | 18.20 | 12f 488.5 | bracket B | geo | 1554.0, 366.0, 1554.0, 582.0 | 1554.0, 366.0, 1554.0, 582.0 | 0.00 | 1 | yes |
| cards | 18.20 | 12f 488.5 | (9 of the board's 9 boxes are on this page) |  |  |  |  |  | - |
| cards | 21.00 | 12h 500.0 | rest card | outer | 1032.0, 94.0, 1692.0, 390.0 | 1032.0, 94.0, 1692.0, 390.0 | 0.00 | 1 | yes |
| cards | 21.00 | 12h 500.0 | rest eyebrow · 30.0 px (board 30) | type | 1062.0, 127.9, 1530.2, 194.5 | 1062.0, 127.9, 1530.2, 194.4 | 0.05 | 1 | yes |
| cards | 21.00 | 12h 500.0 | Rest today · 72.0 px (board 72) | type | 1058.6, 214.0, 1321.7, 283.8 | 1059.3, 214.4, 1321.4, 283.5 | 0.67 | 1 | yes |
| cards | 21.00 | 12h 500.0 | the rule under "Rest today" | geo | 1062.0, 286.0, 1322.0, 286.0 | 1062.0, 286.0, 1322.0, 286.0 | 0.00 | 1 | yes |
| cards | 21.00 | 12h 500.0 | rest lines · 30.0 px (board 30) | type | 1062.0, 300.4, 1577.1, 366.0 | 1062.0, 300.4, 1577.1, 366.0 | 0.03 | 1 | yes |
| cards | 21.00 | 12h 500.0 | (5 of the board's 5 boxes are on this page) |  |  |  |  |  | - |
| cards | 27.80 | 12k 528.5 | rest card | outer | 1032.0, 94.0, 1692.0, 390.0 | 1032.0, 94.0, 1692.0, 390.0 | 0.00 | 1 | yes |
| cards | 27.80 | 12k 528.5 | rest eyebrow · 30.0 px (board 30) | type | 1062.0, 127.9, 1530.2, 194.5 | 1062.0, 127.9, 1530.2, 194.4 | 0.05 | 1 | yes |
| cards | 27.80 | 12k 528.5 | Rest today · 72.0 px (board 72) | type | 1058.6, 214.0, 1321.7, 283.8 | 1059.3, 214.4, 1321.4, 283.5 | 0.67 | 1 | yes |
| cards | 27.80 | 12k 528.5 | the rule under "Rest today" | geo | 1062.0, 286.0, 1322.0, 286.0 | 1062.0, 286.0, 1322.0, 286.0 | 0.00 | 1 | yes |
| cards | 27.80 | 12k 528.5 | rest lines · 30.0 px (board 30) | type | 1062.0, 300.4, 1577.1, 366.0 | 1062.0, 300.4, 1577.1, 366.0 | 0.03 | 1 | yes |
| cards | 27.80 | 12k 528.5 | practise card | outer | 128.0, 94.0, 1012.0, 822.0 | 128.0, 94.0, 1012.0, 822.0 | 0.00 | 1 | yes |
| cards | 27.80 | 12k 528.5 | Felt easy or workable? · 30.0 px (board 30) | type | 162.0, 127.9, 466.2, 156.1 | 162.0, 128.0, 466.2, 156.1 | 0.08 | 1 | yes |
| cards | 27.80 | 12k 528.5 | Practise it. · 36.0 px (board 36) | type | 162.0, 174.1, 335.0, 200.6 | 162.0, 174.3, 335.0, 200.4 | 0.22 | 1 | yes |
| cards | 27.80 | 12k 528.5 | Vocal Range Test · 96.0 px (board 96) | type | 162.0, 224.0, 717.1, 317.0 | 162.0, 224.5, 716.9, 316.9 | 0.48 | 1 | yes |
| cards | 27.80 | 12k 528.5 | card rule | geo | 162.0, 330.0, 980.0, 330.0 | 162.0, 330.0, 980.0, 330.0 | 0.00 | 1 | yes |
| cards | 27.80 | 12k 528.5 | glide · hold · sing back five notes · 36.0 px (board 36) | type | 322.0, 363.6, 827.3, 397.9 | 322.0, 363.4, 827.4, 397.7 | 0.13 | 1 | yes |
| cards | 27.80 | 12k 528.5 | the address · 48.0 px (board 48) | type | 162.0, 434.0, 945.9, 480.5 | 162.0, 434.0, 945.9, 480.3 | 0.18 | 1 | yes |
| cards | 27.80 | 12k 528.5 | free, in your browser · 30.0 px (board 30) | type | 162.0, 501.9, 441.6, 530.1 | 162.0, 501.9, 441.6, 530.1 | 0.04 | 1 | yes |
| cards | 27.80 | 12k 528.5 | the card's notes · 30.0 px (board 30) | type | 162.0, 570.0, 736.8, 682.4 | 162.0, 570.1, 736.8, 682.3 | 0.10 | 1 | yes |
| cards | 27.80 | 12k 528.5 | the card's comfort line · 30.0 px (board 30) | type | 162.0, 744.0, 780.2, 772.4 | 162.0, 744.1, 780.1, 772.3 | 0.10 | 1 | yes |
| cards | 27.80 | 12k 528.5 | (15 of the board's 16 boxes are on this page) |  |  |  |  |  | - |
| cards | 33.40 | 13a 535.6 | kicker · 30.0 px (board 30) | type | 120.0, 88.0, 330.6, 110.0 | 120.0, 88.1, 330.6, 110.1 | 0.10 | 1 | yes |
| cards | 33.40 | 13a 535.6 | the tease line · 44.0 px (board 44) | type | 840.0, 297.7, 1324.7, 398.9 | 840.0, 298.1, 1324.8, 398.9 | 0.41 | 1 | yes |
| cards | 33.40 | 13a 535.6 | the grid | geo | 200.0, 300.0, 760.0, 620.0 | 200.0, 300.0, 760.0, 620.0 | 0.00 | 1 | yes |
| cards | 33.40 | 13a 535.6 | beat 1 · 48.0 px (board 48) | type | 220.8, 332.3, 249.2, 366.0 | 220.8, 332.2, 249.2, 366.0 | 0.09 | 1 | yes |
| cards | 33.40 | 13a 535.6 | beat 2 · 48.0 px (board 48) | type | 290.8, 331.5, 319.2, 366.0 | 290.8, 331.7, 319.2, 366.0 | 0.18 | 1 | yes |
| cards | 33.40 | 13a 535.6 | beat 3 · 48.0 px (board 48) | type | 360.8, 332.3, 389.2, 366.8 | 360.8, 332.2, 389.2, 366.5 | 0.27 | 1 | yes |
| cards | 33.40 | 13a 535.6 | beat 4 · 48.0 px (board 48) | type | 430.8, 332.3, 459.2, 366.0 | 430.8, 332.2, 459.2, 366.1 | 0.12 | 1 | yes |
| cards | 33.40 | 13a 535.6 | beat 5 · 48.0 px (board 48) | type | 500.8, 332.3, 529.2, 366.0 | 500.8, 332.2, 529.2, 366.0 | 0.09 | 1 | yes |
| cards | 33.40 | 13a 535.6 | beat 6 · 48.0 px (board 48) | type | 570.8, 331.5, 599.2, 366.0 | 570.8, 331.7, 599.2, 366.0 | 0.18 | 1 | yes |
| cards | 33.40 | 13a 535.6 | beat 7 · 48.0 px (board 48) | type | 640.8, 332.3, 669.2, 366.8 | 640.8, 332.2, 669.2, 366.5 | 0.27 | 1 | yes |
| cards | 33.40 | 13a 535.6 | beat 8 · 48.0 px (board 48) | type | 710.8, 332.3, 739.2, 366.0 | 710.8, 332.2, 739.2, 366.1 | 0.12 | 1 | yes |
| cards | 33.40 | 13a 535.6 | clap 1 | c | 221.0, 436.0, 249.0, 464.0 | 221.0, 436.0, 249.0, 464.0 | 0.00 | 1 | yes |
| cards | 33.40 | 13a 535.6 | clap 3 | c | 361.0, 436.0, 389.0, 464.0 | 361.0, 436.0, 389.0, 464.0 | 0.00 | 1 | yes |
| cards | 33.40 | 13a 535.6 | clap 5 | c | 501.0, 436.0, 529.0, 464.0 | 501.0, 436.0, 529.0, 464.0 | 0.00 | 1 | yes |
| cards | 33.40 | 13a 535.6 | clap 7 | c | 641.0, 436.0, 669.0, 464.0 | 641.0, 436.0, 669.0, 464.0 | 0.00 | 1 | yes |
| cards | 33.40 | 13a 535.6 | dashed clap 2 | c | 289.5, 534.5, 320.5, 565.5 | 289.5, 534.5, 320.5, 565.5 | 0.00 | 1 | yes |
| cards | 33.40 | 13a 535.6 | dashed clap 4 | c | 429.5, 534.5, 460.5, 565.5 | 429.5, 534.5, 460.5, 565.5 | 0.00 | 1 | yes |
| cards | 33.40 | 13a 535.6 | dashed clap 6 | c | 569.5, 534.5, 600.5, 565.5 | 569.5, 534.5, 600.5, 565.5 | 0.00 | 1 | yes |
| cards | 33.40 | 13a 535.6 | dashed clap 8 | c | 709.5, 534.5, 740.5, 565.5 | 709.5, 534.5, 740.5, 565.5 | 0.00 | 1 | yes |
| cards | 33.40 | 13a 535.6 | the row's "?" · 48.0 px (board 48) | type | 784.0, 531.8, 808.1, 567.8 | 784.0, 531.7, 808.1, 567.5 | 0.27 | 1 | yes |
| cards | 33.40 | 13a 535.6 | (20 of the board's 20 boxes are on this page) |  |  |  |  |  | - |
| cards | 35.40 | 13b 542.5 | Lesson 8's hook · 60.0 px (board 60) | type | 840.0, 255.0, 1464.2, 460.9 | 840.0, 255.3, 1464.0, 460.6 | 0.34 | 1 | yes |
| cards | 35.40 | 13b 542.5 | the grid | geo | 200.0, 300.0, 760.0, 620.0 | 200.0, 300.0, 760.0, 620.0 | 0.00 | 1 | yes |
| cards | 35.40 | 13b 542.5 | beat 1 · 48.0 px (board 48) | type | 220.8, 332.3, 249.2, 366.0 | 220.8, 332.2, 249.2, 366.0 | 0.09 | 1 | yes |
| cards | 35.40 | 13b 542.5 | beat 2 · 48.0 px (board 48) | type | 290.8, 331.5, 319.2, 366.0 | 290.8, 331.7, 319.2, 366.0 | 0.18 | 1 | yes |
| cards | 35.40 | 13b 542.5 | beat 3 · 48.0 px (board 48) | type | 360.8, 332.3, 389.2, 366.8 | 360.8, 332.2, 389.2, 366.5 | 0.27 | 1 | yes |
| cards | 35.40 | 13b 542.5 | beat 4 · 48.0 px (board 48) | type | 430.8, 332.3, 459.2, 366.0 | 430.8, 332.2, 459.2, 366.1 | 0.12 | 1 | yes |
| cards | 35.40 | 13b 542.5 | beat 5 · 48.0 px (board 48) | type | 500.8, 332.3, 529.2, 366.0 | 500.8, 332.2, 529.2, 366.0 | 0.09 | 1 | yes |
| cards | 35.40 | 13b 542.5 | beat 6 · 48.0 px (board 48) | type | 570.8, 331.5, 599.2, 366.0 | 570.8, 331.7, 599.2, 366.0 | 0.18 | 1 | yes |
| cards | 35.40 | 13b 542.5 | beat 7 · 48.0 px (board 48) | type | 640.8, 332.3, 669.2, 366.8 | 640.8, 332.2, 669.2, 366.5 | 0.27 | 1 | yes |
| cards | 35.40 | 13b 542.5 | beat 8 · 48.0 px (board 48) | type | 710.8, 332.3, 739.2, 366.0 | 710.8, 332.2, 739.2, 366.1 | 0.12 | 1 | yes |
| cards | 35.40 | 13b 542.5 | clap 1 | c | 221.0, 436.0, 249.0, 464.0 | 221.0, 436.0, 249.0, 464.0 | 0.00 | 1 | yes |
| cards | 35.40 | 13b 542.5 | clap 3 | c | 361.0, 436.0, 389.0, 464.0 | 361.0, 436.0, 389.0, 464.0 | 0.00 | 1 | yes |
| cards | 35.40 | 13b 542.5 | clap 5 | c | 501.0, 436.0, 529.0, 464.0 | 501.0, 436.0, 529.0, 464.0 | 0.00 | 1 | yes |
| cards | 35.40 | 13b 542.5 | clap 7 | c | 641.0, 436.0, 669.0, 464.0 | 641.0, 436.0, 669.0, 464.0 | 0.00 | 1 | yes |
| cards | 35.40 | 13b 542.5 | dashed clap 2 | c | 289.5, 534.5, 320.5, 565.5 | 289.5, 534.5, 320.5, 565.5 | 0.00 | 1 | yes |
| cards | 35.40 | 13b 542.5 | dashed clap 4 | c | 429.5, 534.5, 460.5, 565.5 | 429.5, 534.5, 460.5, 565.5 | 0.00 | 1 | yes |
| cards | 35.40 | 13b 542.5 | dashed clap 6 | c | 569.5, 534.5, 600.5, 565.5 | 569.5, 534.5, 600.5, 565.5 | 0.00 | 1 | yes |
| cards | 35.40 | 13b 542.5 | dashed clap 8 | c | 709.5, 534.5, 740.5, 565.5 | 709.5, 534.5, 740.5, 565.5 | 0.00 | 1 | yes |
| cards | 35.40 | 13b 542.5 | the row's "?" · 48.0 px (board 48) | type | 784.0, 531.8, 808.1, 567.8 | 784.0, 531.7, 808.1, 567.5 | 0.27 | 1 | yes |
| cards | 35.40 | 13b 542.5 | (19 of the board's 19 boxes are on this page; tagged but not in this still: kicker) |  |  |  |  |  | - |
| cards | 38.80 | 14 the end card | the address · 64.0 px (board 64) | type | 120.0, 272.0, 1165.2, 334.0 | 120.0, 272.0, 1165.1, 333.8 | 0.24 | 1 | yes |
| cards | 38.80 | 14 the end card | The Vocal Range Test is free, in your browser · 44.0 px (board 44) | type | 120.0, 362.7, 983.9, 404.6 | 120.0, 362.9, 983.9, 404.2 | 0.38 | 1 | yes |
| cards | 38.80 | 14 the end card | the grid, small | geo | 1470.0, 150.0, 1722.0, 294.0 | 1470.0, 150.0, 1722.0, 294.0 | 0.00 | 1 | yes |
| cards | 38.80 | 14 the end card | (3 of the board's 4 boxes are on this page; tagged but not in this still: clap 1, clap 3, clap 5, clap 7) |  |  |  |  |  | - |
| cards | 27.80 | check | the practise card's glyph inside x 162 to 302, y 360 to 400 (its last dot's edge is 4 px past the board's x 298, which is its centre) |  | 0.00 | 0.00 | 0.00 | 0.6 | yes |
| cards | 27.80 | check | its five dots r 4 at x 262 + 9 i on y 380 |  | 262 271 280 289 298 y 380 | 262 271 280 289 298 y 380 | 0.00 | 1 | yes |
| cards | 29.20 | check | the drift done: both cards 14 px up (the glyph's dots on y 366, where the carry takes them) |  | 366.00 | 366.00 | 0.00 | 0.05 | yes |
| cards | 30.00 | check | the carry mid-flight: the four dots never touch (the least gap between two, edge to edge, px) |  | 66.94 | 4.00 | 62.94 | 400 | yes |
| cards | 30.00 | check | each bowed under its chord (dot 1 below the straight line from (262, 366) to (235, 450)) |  | true | true | 0.00 | 1 | yes |
| cards | 30.00 | check | the grid's lines coming in under them (their alpha) |  | 0.95 | 0.95 | 0.00 | 0.01 | yes |
| cards | 30.65 | check | the carry lands on the claps: dot 4 at (655, 450), r 14 |  | 655.0 450.0 14.0 | 655.0 450.0 14.0 | 0.00 | 1 | yes |
| cards | 36.60 | check | the shrink, half-way (power2.inOut): the grid's left edge on x' = dx + s 200 |  | 835.00 | 835.00 | 0.00 | 0.5 | yes |
| cards | 36.60 | check | its lines 1 px on screen through the shrink (the outline's stroke times its scale) |  | 1.00 | 1.00 | 0.00 | 0.001 | yes |
| cards | 38.80 | check | the lockup's ink inside its box, x 120 to 574, y 80 to 180 (its art is narrower than the file's frame): the most it passes an edge |  | 0.00 | 0.00 | 0.00 | 0.01 | yes |
| cards | 38.80 | check | its left edge 4.6 px in (the orb's ring at 0.385 of its 12 px inset) |  | 124.62 | 124.60 | 0.02 | 0.5 | yes |
| room | 1.15 | check | the hosts are screen space: mid-push (F0 to F-col), Tavi's stand-in where it stood at rest, x 1720 |  | 1720.50 | 1720.50 | 0.00 | 0.6 | yes |
| room | 1.15 | check | and 192 px tall on the floor (y 648 to 840) |  | 648 840 | 648 840 | 0.00 | 1 | yes |
| room | 2.00 | check | F-col: the column x 330 |  | 330.00 | 330.00 | 0.00 | 0.6 | yes |
| room | 2.00 | check | to x 798 |  | 798.00 | 798.00 | 0.00 | 0.6 | yes |
| room | 2.00 | check | y 127 |  | 127.00 | 127.00 | 0.00 | 0.6 | yes |
| room | 2.00 | check | to y 813 |  | 813.40 | 813.40 | 0.00 | 0.6 | yes |
| room | 2.00 | check | the slowest corner of the push to F-col, px a second (the board: 107) |  | 107.35 | 107.00 | 0.35 | 1 | yes |
| room | 2.00 | check | the layers' scales at 2 (s 1.3): back, far, under, near, floor |  | 1.0450 1.1500 1.4800 1.4800 1.4500 | 1.0450 1.1500 1.4800 1.4800 1.4500 | 0.00 | 1 | yes |
| room | 2.00 | check | the floor about its horizon: its line stays on y 840 |  | 840.00 | 840.00 | 0.00 | 0.02 | yes |
| room | 3.80 | check | the slide out to the right, every 1/60 s of the 0.45 s Tavi takes: Merc never closer than 510 px to her (the least gap between their feet points; once she is out of frame he closes on her, off screen) |  | 510.00 | 510.00 | 0.00 | 0.001 | yes |
| room | 3.80 | check | 0.3 s in: Tavi 360 x 0.667^3 px on (power2.in) |  | 106.67 | 106.67 | 0.00 | 0.6 | yes |
| room | 4.15 | check | both out of frame by the slide's end (0.60 s): Merc's box's left edge |  | 2010.50 | 2010.50 | 0.00 | 0.6 | yes |
| room | 4.15 | check | Tavi's |  | 2080.50 | 2080.50 | 0.00 | 0.6 | yes |
| room | 7.40 | check | the slow zoom to F-siren on L.steady(6): half-way in time it is half-way in scale |  | 1.03 | 1.03 | 0.00 | 0.0005 | yes |
| room | 7.40 | check | and never stands still: the slowest frame corner then, px a second |  | 8.70 | 8.50 | 0.20 | 1 | yes |
| room | 10.50 | check | F-siren: the column x 336 |  | 336.00 | 336.00 | 0.00 | 0.6 | yes |
| room | 10.50 | check | to x 569 |  | 569.20 | 569.20 | 0.00 | 0.6 | yes |
| room | 10.50 | check | the field to x 1714 |  | 1714.00 | 1714.00 | 0.00 | 0.6 | yes |
| room | 10.50 | check | y 104 |  | 104.16 | 104.20 | 0.04 | 0.6 | yes |
| room | 10.50 | check | to y 664 |  | 663.84 | 663.80 | 0.04 | 0.6 | yes |
| room | 10.50 | check | the slowest corner of the push to F-siren (the board: 8.5) |  | 8.52 | 8.50 | 0.02 | 0.1 | yes |
| room | 10.50 | check | the layers' scales at 10.5 (s 1.06): back, far, under, near, floor |  | 1.0090 1.0300 1.0960 1.0960 1.0900 | 1.0090 1.0300 1.0960 1.0960 1.0900 | 0.00 | 1 | yes |
| room | 10.50 | check | the floor about its horizon: its line stays on y 840 |  | 840.00 | 840.00 | 0.00 | 0.02 | yes |
| room | 18.40 | check | F-listen: the column x 342 |  | 342.00 | 342.00 | 0.00 | 0.6 | yes |
| room | 18.40 | check | to x 584 |  | 584.00 | 584.00 | 0.00 | 0.6 | yes |
| room | 18.40 | check | the field to x 1772 |  | 1772.00 | 1772.00 | 0.00 | 0.6 | yes |
| room | 18.40 | check | y 94 to 674: its top |  | 93.60 | 93.60 | 0.00 | 0.6 | yes |
| room | 18.40 | check | the slowest corner (the board: 11.0) |  | 11.04 | 11.00 | 0.04 | 0.1 | yes |
| room | 18.40 | check | the layers' scales at 18.4 (s 1.1): back, far, under, near, floor |  | 1.0150 1.0500 1.1600 1.1600 1.1500 | 1.0150 1.0500 1.1600 1.1600 1.1500 | 0.00 | 1 | yes |
| room | 18.40 | check | the floor about its horizon: its line stays on y 840 |  | 840.00 | 840.00 | 0.00 | 0.02 | yes |
| room | 27.30 | check | F-climb: the column x 390 |  | 389.60 | 389.60 | 0.00 | 0.6 | yes |
| room | 27.30 | check | to x 692 |  | 692.00 | 692.00 | 0.00 | 0.6 | yes |
| room | 27.30 | check | y 209 |  | 208.88 | 208.90 | 0.02 | 0.6 | yes |
| room | 27.30 | check | to y 779 |  | 779.12 | 779.10 | 0.02 | 0.6 | yes |
| room | 27.30 | check | the gauge's bar x 714 |  | 713.60 | 713.60 | 0.00 | 0.6 | yes |
| room | 27.30 | check | to x 1470 |  | 1469.60 | 1469.60 | 0.00 | 0.6 | yes |
| room | 27.30 | check | the slowest corner (the board: 10.7) |  | 10.75 | 10.70 | 0.05 | 0.1 | yes |
| room | 27.30 | check | the layers' scales at 27.3 (s 1.08): back, far, under, near, floor |  | 1.0120 1.0400 1.1280 1.1280 1.1200 | 1.0120 1.0400 1.1280 1.1280 1.1200 | 0.00 | 1 | yes |
| room | 27.30 | check | the floor about its horizon: its line stays on y 840 |  | 840.00 | 840.00 | 0.00 | 0.02 | yes |
| room | 30.70 | check | F-turn: the guide x 840 |  | 840.00 | 840.00 | 0.00 | 0.6 | yes |
| room | 30.70 | check | to x 1800 |  | 1800.00 | 1800.00 | 0.00 | 0.6 | yes |
| room | 30.70 | check | its foot line y 638.4 |  | 638.40 | 638.40 | 0.00 | 0.6 | yes |
| room | 30.70 | check | its top line y 120 |  | 120.00 | 120.00 | 0.00 | 0.6 | yes |
| room | 30.70 | check | the slowest corner (the board: 118 and 51) |  | 118.22 | 118.00 | 0.22 | 1 | yes |
| room | 30.70 | check | the "ng" tag's name on screen (px): 48 in the world |  | 57.60 | 57.60 | 0.00 | 0.05 | yes |
| room | 30.70 | check | the layers' scales at 30.7 (s 1.2): back, far, under, near, floor |  | 1.0300 1.1000 1.3200 1.3200 1.3000 | 1.0300 1.1000 1.3200 1.3200 1.3000 | 0.00 | 1 | yes |
| room | 30.70 | check | the floor about its horizon: its line stays on y 840 |  | 840.00 | 840.00 | 0.00 | 0.02 | yes |
| room | 32.30 | check | F-sing: the guide x 600 |  | 600.00 | 600.00 | 0.00 | 0.6 | yes |
| room | 32.30 | check | to x 1800 |  | 1800.00 | 1800.00 | 0.00 | 0.6 | yes |
| room | 32.30 | check | its foot line y 744 |  | 744.00 | 744.00 | 0.00 | 0.6 | yes |
| room | 32.30 | check | its top line y 96 |  | 96.00 | 96.00 | 0.00 | 0.6 | yes |
| room | 32.30 | check | the slowest corner (the board: 118 and 51) |  | 51.48 | 51.00 | 0.48 | 1 | yes |
| room | 32.30 | check | the "ng" tag's name on screen (px): 48 in the world |  | 72.00 | 72.00 | 0.00 | 0.05 | yes |
| room | 32.30 | check | the layers' scales at 32.3 (s 1.5): back, far, under, near, floor |  | 1.0750 1.2500 1.8000 1.8000 1.7500 | 1.0750 1.2500 1.8000 1.8000 1.7500 | 0.00 | 1 | yes |
| room | 32.30 | check | the floor about its horizon: its line stays on y 840 |  | 840.00 | 840.00 | 0.00 | 0.02 | yes |
| room | 34.02 | check | the matched cut, 0.02 s in: the room's own layers and their ghosts cross (the ghost's alpha) |  | 0.99 | 0.99 | 0.00 | 0.002 | yes |
| room | 34.02 | check | the ghost of the far layer stands at F-turn's far transform (scale 1.1) |  | 1.10 | 1.10 | 0.00 | 0.0001 | yes |
| room | 34.02 | check | the camera at F0 |  | 1.00 | 1.00 | 0.00 | 0 | yes |
| room | 38.00 | check | the slow zoom to F-end, mid-way: no layer parts (back, far, under, near all at the world's scale; the floor still) |  | 1.0158 1.0158 1.0158 1.0158 1.0000 | 1.0158 1.0158 1.0158 1.0158 1.0000 | 0.00 | 1 | yes |
| room | 41.10 | check | F-end: the small grid 3 % closer about the frame's centre: x 1485.3 |  | 1485.30 | 1485.30 | 0.00 | 0.6 | yes |
| room | 41.10 | check | to x 1744.9 |  | 1744.86 | 1744.86 | 0.00 | 0.6 | yes |
| room | 41.10 | check | its lines still 1 px on screen |  | 1.00 | 1.00 | 0.00 | 0.001 | yes |
| folds | 2.00 | 4c 68.0 | vocal folds, from above · 30.0 px (board 30) | type | 1222.2, 677.9, 1537.8, 704.8 | 1222.2, 677.9, 1537.8, 704.7 | 0.02 | 1 | yes |
| folds | 2.00 | 4c 68.0 | column outline | geo | 300.0, 250.0, 660.0, 778.0 | 300.0, 250.0, 660.0, 778.0 | 0.00 | 1 | yes |
| folds | 2.00 | 4c 68.0 | the folds | geo | 1210.0, 270.0, 1550.0, 610.0 | 1210.0, 270.0, 1550.0, 610.0 | 0.00 | 1 | yes |
| folds | 2.00 | 4c 68.0 | the note | c | 468.0, 458.0, 492.0, 482.0 | 468.0, 458.0, 492.0, 482.0 | 0.00 | 1 | yes |
| folds | 2.00 | 4c 68.0 | (4 of the board's 7 boxes are on this page) |  |  |  |  |  | - |
| folds | 5.00 | 4d 72.0 | vocal folds, from above · 30.0 px (board 30) | type | 1222.2, 677.9, 1537.8, 704.8 | 1222.2, 677.9, 1537.8, 704.7 | 0.02 | 1 | yes |
| folds | 5.00 | 4d 72.0 | column outline | geo | 300.0, 250.0, 660.0, 778.0 | 300.0, 250.0, 660.0, 778.0 | 0.00 | 1 | yes |
| folds | 5.00 | 4d 72.0 | the folds | geo | 1210.0, 227.5, 1550.0, 652.5 | 1210.0, 227.5, 1550.0, 652.5 | 0.00 | 1 | yes |
| folds | 5.00 | 4d 72.0 | the note | c | 468.0, 458.0, 492.0, 482.0 | 468.0, 458.0, 492.0, 482.0 | 0.00 | 1 | yes |
| folds | 5.00 | 4d 72.0 | (4 of the board's 6 boxes are on this page) |  |  |  |  |  | - |
| folds | 0.15 | check | growing (0.15 s): the most a stroke's ink passes the ring's inner edge (px; under 0 is inside) |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| folds | 0.15 | check | its strokes in proportion: their width over 8 against the ring's size over its grown 340 |  | -0.00 | 0.00 | 0.00 | 0.01 | yes |
| folds | 0.45 | check | growing (0.45 s): the most a stroke's ink passes the ring's inner edge (px; under 0 is inside) |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| folds | 0.45 | check | its strokes in proportion: their width over 8 against the ring's size over its grown 340 |  | -0.00 | 0.00 | 0.00 | 0.01 | yes |
| folds | 0.75 | check | growing (0.75 s): the most a stroke's ink passes the ring's inner edge (px; under 0 is inside) |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| folds | 0.75 | check | its strokes in proportion: their width over 8 against the ring's size over its grown 340 |  | 0.00 | 0.00 | 0.00 | 0.01 | yes |
| folds | 2.00 | check | nearly closed: the folds' strokes 8 px |  | 8.00 | 8.00 | 0.00 | 0.01 | yes |
| folds | 2.00 | check | the shimmer runs at 18 a second of drawn time (the fold's end moves within its 3 px either way) |  | true | true | 0.00 | 1 | yes |
| folds | 5.00 | check | stretched: 1.25 times as long front to back (the box y 227.5 to 652.5: 425 px) |  | 425.00 | 425.00 | 0.00 | 0.05 | yes |
| folds | 5.00 | check | its width unchanged (340 px) |  | 340.00 | 340.00 | 0.00 | 0.05 | yes |
| folds | 5.00 | check | the strokes from 8 to 6 px |  | 6.00 | 6.00 | 0.00 | 0.01 | yes |
| folds | 5.00 | check | the shimmer half as fast again from 4.6: turns counted by 5.0 (18 x 5.0 + 9 x 0.4) |  | 93.60 | 93.60 | 0.00 | 0.001 | yes |
| folds | 6.70 | check | eased back as the chart opens: their own length again (340 px) |  | 340.00 | 340.00 | 0.00 | 0.05 | yes |
| folds | 6.70 | check | and their 8 px strokes |  | 8.00 | 8.00 | 0.00 | 0.01 | yes |
| slice | 4.70 | 1f 26.4 | column outline | geo | 330.0, 127.0, 798.0, 813.4 | 330.0, 127.0, 798.0, 813.4 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | column band foot edge | geo | 330.0, 641.8, 798.0, 641.8 | 330.0, 641.8, 798.0, 641.8 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | column band top edge | geo | 330.0, 298.6, 798.0, 298.6 | 330.0, 298.6, 798.0, 298.6 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | hatch (top end) | geo | 330.0, 127.0, 798.0, 298.6 | 330.0, 127.0, 798.0, 298.6 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | hatch (foot end) | geo | 330.0, 641.8, 798.0, 813.4 | 330.0, 641.8, 798.0, 813.4 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | middle · 48.0 px (board 48) | type | 161.5, 451.9, 309.2, 487.9 | 161.4, 452.3, 309.3, 487.6 | 0.44 | 1 | yes |
| slice | 4.70 | 1f 26.4 | the ends · 48.0 px (board 48) | type | 125.8, 194.5, 309.2, 230.5 | 125.7, 194.9, 309.2, 230.2 | 0.44 | 1 | yes |
| slice | 4.70 | 1f 26.4 | 2-octave bracket | geo | 829.2, 127.0, 829.2, 813.4 | 829.2, 127.0, 829.2, 813.4 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | bracket tick 1 | geo | 821.4, 813.4, 837.0, 813.4 | 821.4, 813.4, 837.0, 813.4 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | bracket tick 2 | geo | 821.4, 470.2, 837.0, 470.2 | 821.4, 470.2, 837.0, 470.2 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | bracket tick 3 | geo | 821.4, 127.0, 837.0, 127.0 | 821.4, 127.0, 837.0, 127.0 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | 2 octaves · 24 semitones · 52.0 px (board 52) | type | 855.2, 448.4, 1417.8, 486.6 | 855.2, 448.6, 1417.8, 486.3 | 0.29 | 1 | yes |
| slice | 4.70 | 1f 26.4 | tune bead 1 | c | 376.8, 601.5, 400.2, 624.9 | 376.8, 601.5, 400.2, 624.9 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | tune bead 2 | c | 435.3, 601.5, 458.7, 624.9 | 435.3, 601.5, 458.7, 624.9 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | tune bead 3 | c | 493.8, 401.3, 517.2, 424.7 | 493.8, 401.3, 517.2, 424.7 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | tune bead 4 | c | 552.3, 401.3, 575.7, 424.7 | 552.3, 401.3, 575.7, 424.7 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | tune bead 5 | c | 610.8, 344.1, 634.2, 367.5 | 610.8, 344.1, 634.2, 367.5 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | tune bead 6 | c | 669.3, 344.1, 692.7, 367.5 | 669.3, 344.1, 692.7, 367.5 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | tune bead 7 | c | 727.8, 401.3, 751.2, 424.7 | 727.8, 401.3, 751.2, 424.7 | 0.00 | 1 | yes |
| slice | 4.70 | 1f 26.4 | (19 of the board's 25 boxes are on this page) |  |  |  |  |  | - |
| slice | 8.40 | 1g 31.0 | column outline | geo | 330.0, 127.0, 798.0, 813.4 | 330.0, 127.0, 798.0, 813.4 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | column band foot edge | geo | 330.0, 641.8, 798.0, 641.8 | 330.0, 641.8, 798.0, 641.8 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | column band top edge | geo | 330.0, 298.6, 798.0, 298.6 | 330.0, 298.6, 798.0, 298.6 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | hatch (top end) | geo | 330.0, 127.0, 798.0, 298.6 | 330.0, 127.0, 798.0, 298.6 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | hatch (foot end) | geo | 330.0, 641.8, 798.0, 813.4 | 330.0, 641.8, 798.0, 813.4 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | middle · 48.0 px (board 48) | type | 161.5, 451.9, 309.2, 487.9 | 161.4, 452.3, 309.3, 487.6 | 0.44 | 1 | yes |
| slice | 8.40 | 1g 31.0 | the ends · 48.0 px (board 48) | type | 125.8, 194.5, 309.2, 230.5 | 125.7, 194.9, 309.2, 230.2 | 0.44 | 1 | yes |
| slice | 8.40 | 1g 31.0 | 2-octave bracket | geo | 829.2, 127.0, 829.2, 813.4 | 829.2, 127.0, 829.2, 813.4 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | bracket tick 1 | geo | 821.4, 813.4, 837.0, 813.4 | 821.4, 813.4, 837.0, 813.4 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | bracket tick 2 | geo | 821.4, 470.2, 837.0, 470.2 | 821.4, 470.2, 837.0, 470.2 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | bracket tick 3 | geo | 821.4, 127.0, 837.0, 127.0 | 821.4, 127.0, 837.0, 127.0 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | 9 of 24 · 52.0 px (board 52) | type | 855.2, 447.6, 1634.7, 486.6 | 855.2, 447.4, 1634.7, 486.3 | 0.29 | 1 | yes |
| slice | 8.40 | 1g 31.0 | tune bead 1 | c | 376.8, 601.5, 400.2, 624.9 | 376.8, 601.5, 400.2, 624.9 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | tune bead 2 | c | 435.3, 601.5, 458.7, 624.9 | 435.3, 601.5, 458.7, 624.9 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | tune bead 3 | c | 493.8, 401.3, 517.2, 424.7 | 493.8, 401.3, 517.2, 424.7 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | tune bead 4 | c | 552.3, 401.3, 575.7, 424.7 | 552.3, 401.3, 575.7, 424.7 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | tune bead 5 | c | 610.8, 344.1, 634.2, 367.5 | 610.8, 344.1, 634.2, 367.5 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | tune bead 6 | c | 669.3, 344.1, 692.7, 367.5 | 669.3, 344.1, 692.7, 367.5 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | tune bead 7 | c | 727.8, 401.3, 751.2, 424.7 | 727.8, 401.3, 751.2, 424.7 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | gold frame | outer | 325.5, 353.9, 802.6, 615.2 | 325.4, 353.9, 802.5, 615.1 | 0.00 | 1 | yes |
| slice | 8.40 | 1g 31.0 | (20 of the board's 27 boxes are on this page) |  |  |  |  |  | - |
| slice | 13.20 | 1i 41.9 | you choose where · 48.0 px (board 48) | type | 884.8, 374.0, 1183.5, 420.5 | 884.8, 374.2, 1183.4, 420.3 | 0.24 | 1 | yes |
| slice | 13.20 | 1i 41.9 | chip panel | outer | 754.5, 688.5, 1157.5, 807.5 | 754.5, 688.5, 1157.5, 807.5 | 0.00 | 1 | yes |
| slice | 13.20 | 1i 41.9 | chip line 1 · 36.0 px (board 36) | type | 776.0, 709.6, 1106.9, 736.6 | 776.0, 709.5, 1106.9, 736.4 | 0.20 | 1 | yes |
| slice | 13.20 | 1i 41.9 | chip line 2 · 30.0 px (board 30) | type | 776.0, 757.9, 1135.6, 786.5 | 776.0, 757.9, 1135.6, 786.5 | 0.05 | 1 | yes |
| slice | 13.20 | 1i 41.9 | column outline | geo | 300.0, 250.0, 660.0, 778.0 | 300.0, 250.0, 660.0, 778.0 | 0.00 | 1 | yes |
| slice | 13.20 | 1i 41.9 | 2-octave bracket | geo | 684.0, 250.0, 684.0, 778.0 | 684.0, 250.0, 684.0, 778.0 | 0.00 | 1 | yes |
| slice | 13.20 | 1i 41.9 | bracket tick 1 | geo | 678.0, 778.0, 690.0, 778.0 | 678.0, 778.0, 690.0, 778.0 | 0.00 | 1 | yes |
| slice | 13.20 | 1i 41.9 | bracket tick 2 | geo | 678.0, 514.0, 690.0, 514.0 | 678.0, 514.0, 690.0, 514.0 | 0.00 | 1 | yes |
| slice | 13.20 | 1i 41.9 | bracket tick 3 | geo | 678.0, 250.0, 690.0, 250.0 | 678.0, 250.0, 690.0, 250.0 | 0.00 | 1 | yes |
| slice | 13.20 | 1i 41.9 | tune bead 1 | c | 336.0, 615.0, 354.0, 633.0 | 336.0, 615.0, 354.0, 633.0 | 0.00 | 1 | yes |
| slice | 13.20 | 1i 41.9 | tune bead 2 | c | 381.0, 615.0, 399.0, 633.0 | 381.0, 615.0, 399.0, 633.0 | 0.00 | 1 | yes |
| slice | 13.20 | 1i 41.9 | tune bead 3 | c | 426.0, 461.0, 444.0, 479.0 | 426.0, 461.0, 444.0, 479.0 | 0.00 | 1 | yes |
| slice | 13.20 | 1i 41.9 | tune bead 4 | c | 471.0, 461.0, 489.0, 479.0 | 471.0, 461.0, 489.0, 479.0 | 0.00 | 1 | yes |
| slice | 13.20 | 1i 41.9 | tune bead 5 | c | 516.0, 417.0, 534.0, 435.0 | 516.0, 417.0, 534.0, 435.0 | 0.00 | 1 | yes |
| slice | 13.20 | 1i 41.9 | tune bead 6 | c | 561.0, 417.0, 579.0, 435.0 | 561.0, 417.0, 579.0, 435.0 | 0.00 | 1 | yes |
| slice | 13.20 | 1i 41.9 | tune bead 7 | c | 606.0, 461.0, 624.0, 479.0 | 606.0, 461.0, 624.0, 479.0 | 0.00 | 1 | yes |
| slice | 13.20 | 1i 41.9 | gold frame | outer | 296.5, 424.5, 663.5, 625.5 | 296.5, 424.5, 663.5, 625.5 | 0.00 | 1 | yes |
| slice | 13.20 | 1i 41.9 | (17 of the board's 17 boxes are on this page; tagged but not in this still: hatch (top end), hatch (foot end), column band foot edge, column band top edge) |  |  |  |  |  | - |
| slice | 16.20 | 8h 240.0 | column outline | geo | 420.0, 230.0, 700.0, 758.0 | 420.0, 230.0, 700.0, 758.0 | 0.00 | 1 | yes |
| slice | 16.20 | 8h 240.0 | column band foot edge | geo | 420.0, 626.0, 700.0, 626.0 | 420.0, 626.0, 700.0, 626.0 | 0.00 | 1 | yes |
| slice | 16.20 | 8h 240.0 | column band top edge | geo | 420.0, 362.0, 700.0, 362.0 | 420.0, 362.0, 700.0, 362.0 | 0.00 | 1 | yes |
| slice | 16.20 | 8h 240.0 | hatch (top end) | geo | 420.0, 230.0, 700.0, 362.0 | 420.0, 230.0, 700.0, 362.0 | 0.00 | 1 | yes |
| slice | 16.20 | 8h 240.0 | hatch (foot end) | geo | 420.0, 626.0, 700.0, 758.0 | 420.0, 626.0, 700.0, 758.0 | 0.00 | 1 | yes |
| slice | 16.20 | 8h 240.0 | middle · 48.0 px (board 48) | type | 256.2, 475.7, 404.0, 511.7 | 256.2, 476.1, 404.1, 511.4 | 0.45 | 1 | yes |
| slice | 16.20 | 8h 240.0 | the ends · 48.0 px (board 48) | type | 220.5, 277.7, 404.0, 313.7 | 220.5, 278.1, 404.0, 313.4 | 0.45 | 1 | yes |
| slice | 16.20 | 8h 240.0 | tune bead 1 | c | 447.0, 596.0, 463.0, 612.0 | 447.0, 596.0, 463.0, 612.0 | 0.00 | 1 | yes |
| slice | 16.20 | 8h 240.0 | tune bead 2 | c | 482.0, 596.0, 498.0, 612.0 | 482.0, 596.0, 498.0, 612.0 | 0.00 | 1 | yes |
| slice | 16.20 | 8h 240.0 | tune bead 3 | c | 517.0, 442.0, 533.0, 458.0 | 517.0, 442.0, 533.0, 458.0 | 0.00 | 1 | yes |
| slice | 16.20 | 8h 240.0 | tune bead 4 | c | 552.0, 442.0, 568.0, 458.0 | 552.0, 442.0, 568.0, 458.0 | 0.00 | 1 | yes |
| slice | 16.20 | 8h 240.0 | tune bead 5 | c | 587.0, 398.0, 603.0, 414.0 | 587.0, 398.0, 603.0, 414.0 | 0.00 | 1 | yes |
| slice | 16.20 | 8h 240.0 | tune bead 6 | c | 622.0, 398.0, 638.0, 414.0 | 622.0, 398.0, 638.0, 414.0 | 0.00 | 1 | yes |
| slice | 16.20 | 8h 240.0 | tune bead 7 | c | 657.0, 442.0, 673.0, 458.0 | 657.0, 442.0, 673.0, 458.0 | 0.00 | 1 | yes |
| slice | 16.20 | 8h 240.0 | gold frame | outer | 416.5, 404.5, 703.5, 605.5 | 416.5, 404.5, 703.5, 605.5 | 0.00 | 1 | yes |
| slice | 16.20 | 8h 240.0 | (15 of the board's 74 boxes are on this page) |  |  |  |  |  | - |
| slice | 17.00 | 12d 474.5 | column outline | geo | 360.0, 140.0, 580.0, 668.0 | 360.0, 140.0, 580.0, 668.0 | 0.00 | 1 | yes |
| slice | 17.00 | 12d 474.5 | column band foot edge | geo | 360.0, 536.0, 580.0, 536.0 | 360.0, 536.0, 580.0, 536.0 | 0.00 | 1 | yes |
| slice | 17.00 | 12d 474.5 | column band top edge | geo | 360.0, 272.0, 580.0, 272.0 | 360.0, 272.0, 580.0, 272.0 | 0.00 | 1 | yes |
| slice | 17.00 | 12d 474.5 | hatch (top end) | geo | 360.0, 140.0, 580.0, 272.0 | 360.0, 140.0, 580.0, 272.0 | 0.00 | 1 | yes |
| slice | 17.00 | 12d 474.5 | hatch (foot end) | geo | 360.0, 536.0, 580.0, 668.0 | 360.0, 536.0, 580.0, 668.0 | 0.00 | 1 | yes |
| slice | 17.00 | 12d 474.5 | middle · 48.0 px (board 48) | type | 196.2, 385.7, 344.0, 421.7 | 196.2, 386.1, 344.1, 421.4 | 0.45 | 1 | yes |
| slice | 17.00 | 12d 474.5 | the ends · 48.0 px (board 48) | type | 160.5, 187.7, 344.0, 223.7 | 160.5, 188.1, 344.0, 223.4 | 0.45 | 1 | yes |
| slice | 17.00 | 12d 474.5 | tune bead 1 | c | 379.5, 506.0, 395.5, 522.0 | 379.5, 506.0, 395.5, 522.0 | 0.00 | 1 | yes |
| slice | 17.00 | 12d 474.5 | tune bead 2 | c | 407.0, 506.0, 423.0, 522.0 | 407.0, 506.0, 423.0, 522.0 | 0.00 | 1 | yes |
| slice | 17.00 | 12d 474.5 | tune bead 3 | c | 434.5, 352.0, 450.5, 368.0 | 434.5, 352.0, 450.5, 368.0 | 0.00 | 1 | yes |
| slice | 17.00 | 12d 474.5 | tune bead 4 | c | 462.0, 352.0, 478.0, 368.0 | 462.0, 352.0, 478.0, 368.0 | 0.00 | 1 | yes |
| slice | 17.00 | 12d 474.5 | tune bead 5 | c | 489.5, 308.0, 505.5, 324.0 | 489.5, 308.0, 505.5, 324.0 | 0.00 | 1 | yes |
| slice | 17.00 | 12d 474.5 | tune bead 6 | c | 517.0, 308.0, 533.0, 324.0 | 517.0, 308.0, 533.0, 324.0 | 0.00 | 1 | yes |
| slice | 17.00 | 12d 474.5 | tune bead 7 | c | 544.5, 352.0, 560.5, 368.0 | 544.5, 352.0, 560.5, 368.0 | 0.00 | 1 | yes |
| slice | 17.00 | 12d 474.5 | gold frame | outer | 356.5, 314.5, 583.5, 515.5 | 356.5, 314.5, 583.5, 515.5 | 0.00 | 1 | yes |
| slice | 17.00 | 12d 474.5 | (15 of the board's 24 boxes are on this page) |  |  |  |  |  | - |
| slice | 4.70 | check | bead 1's centre on its line (n 7) at F-col |  | 613.20 | 613.20 | 0.00 | 0.05 | yes |
| slice | 4.70 | check | bead 2's centre on its line (n 7) at F-col |  | 613.20 | 613.20 | 0.00 | 0.05 | yes |
| slice | 4.70 | check | bead 3's centre on its line (n 14) at F-col |  | 413.00 | 413.00 | 0.00 | 0.05 | yes |
| slice | 4.70 | check | bead 4's centre on its line (n 14) at F-col |  | 413.00 | 413.00 | 0.00 | 0.05 | yes |
| slice | 4.70 | check | bead 5's centre on its line (n 16) at F-col |  | 355.80 | 355.80 | 0.00 | 0.05 | yes |
| slice | 4.70 | check | bead 6's centre on its line (n 16) at F-col |  | 355.80 | 355.80 | 0.00 | 0.05 | yes |
| slice | 4.70 | check | bead 7's centre on its line (n 14) at F-col |  | 413.00 | 413.00 | 0.00 | 0.05 | yes |
| slice | 4.70 | check | the beads 58.5 px apart on screen |  | 58.50 | 58.50 | 0.00 | 0.05 | yes |
| slice | 8.90 | check | the slice at rest: bead 1 on the line n 7 |  | 613.20 | 613.20 | 0.00 | 0.05 | yes |
| slice | 9.10 | check | rigid at 9.1 (off): the seven beads keep their offsets to the frame's four corners |  | 0.00 | 0.00 | 0.00 | 0.02 | yes |
| slice | 9.10 | check | silent at 9.1: no bead lit |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| slice | 9.30 | check | rigid at 9.3 (up): the seven beads keep their offsets to the frame's four corners |  | 0.00 | 0.00 | 0.00 | 0.02 | yes |
| slice | 9.30 | check | silent at 9.3: no bead lit |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| slice | 9.55 | check | rigid at 9.55 (up): the seven beads keep their offsets to the frame's four corners |  | 0.00 | 0.00 | 0.00 | 0.02 | yes |
| slice | 9.55 | check | silent at 9.55: no bead lit |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| slice | 9.80 | check | rigid at 9.8 (rest): the seven beads keep their offsets to the frame's four corners |  | 0.00 | 0.00 | 0.00 | 0.02 | yes |
| slice | 9.80 | check | silent at 9.8: no bead lit |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| slice | 10.00 | check | rigid at 10 (rest): the seven beads keep their offsets to the frame's four corners |  | 0.00 | 0.00 | 0.00 | 0.02 | yes |
| slice | 10.00 | check | silent at 10: no bead lit |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| slice | 10.00 | check | at rest in the hatch: the frame six lines up and 6 px off them (world y 288: 176.4 on screen at F-col; HANDOFFS gives the lines it stands over, y 184) |  | 176.40 | 176.40 | 0.00 | 1 | yes |
| slice | 10.50 | check | rigid at 10.5 (back): the seven beads keep their offsets to the frame's four corners |  | 0.00 | 0.00 | 0.00 | 0.02 | yes |
| slice | 10.50 | check | silent at 10.5: no bead lit |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| slice | 10.90 | check | rigid at 10.9 (down): the seven beads keep their offsets to the frame's four corners |  | 0.00 | 0.00 | 0.00 | 0.02 | yes |
| slice | 10.90 | check | silent at 10.9: no bead lit |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| slice | 10.98 | check | rigid at 10.98 (landed): the seven beads keep their offsets to the frame's four corners |  | 0.00 | 0.00 | 0.00 | 0.02 | yes |
| slice | 10.98 | check | silent at 10.98: no bead lit |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| slice | 10.98 | check | set down: bead 1 back on the line n 7 |  | 613.20 | 613.20 | 0.00 | 0.05 | yes |
| range | 4.40 | 7c 179.5 | column outline | geo | 520.0, 119.8, 934.0, 727.0 | 520.0, 119.8, 934.0, 727.0 | 0.00 | 1 | yes |
| range | 4.40 | 7c 179.5 | column band foot edge | geo | 520.0, 575.2, 934.0, 575.2 | 520.0, 575.2, 934.0, 575.2 | 0.00 | 1 | yes |
| range | 4.40 | 7c 179.5 | column band top edge | geo | 520.0, 271.6, 934.0, 271.6 | 520.0, 271.6, 934.0, 271.6 | 0.00 | 1 | yes |
| range | 4.40 | 7c 179.5 | hatch (top end) | geo | 520.0, 119.8, 934.0, 271.6 | 520.0, 119.8, 934.0, 271.6 | 0.00 | 1 | yes |
| range | 4.40 | 7c 179.5 | hatch (foot end) | geo | 520.0, 575.2, 934.0, 727.0 | 520.0, 575.2, 934.0, 727.0 | 0.00 | 1 | yes |
| range | 4.40 | 7c 179.5 | middle · 48.0 px (board 48) | type | 356.2, 405.1, 504.0, 441.1 | 356.2, 405.5, 504.1, 440.8 | 0.45 | 1 | yes |
| range | 4.40 | 7c 179.5 | the ends · 48.0 px (board 48) | type | 320.5, 177.4, 504.0, 213.4 | 320.5, 177.8, 504.0, 213.1 | 0.45 | 1 | yes |
| range | 4.40 | 7c 179.5 | the range's bracket | geo | 962.0, 120.0, 962.0, 727.0 | 962.0, 120.0, 962.0, 727.0 | 0.00 | 1 | yes |
| range | 4.40 | 7c 179.5 | end bead, top | c | 954.0, 112.0, 970.0, 128.0 | 954.0, 112.0, 970.0, 128.0 | 0.00 | 1 | yes |
| range | 4.40 | 7c 179.5 | end bead, foot | c | 954.0, 719.0, 970.0, 735.0 | 954.0, 719.0, 970.0, 735.0 | 0.00 | 1 | yes |
| range | 4.40 | 7c 179.5 | range: lowest note to highest · 40.0 px (board 40) | type | 990.0, 350.6, 1509.1, 388.8 | 990.0, 351.0, 1509.1, 388.6 | 0.38 | 1 | yes |
| range | 4.40 | 7c 179.5 | 2 octaves: a guide, not a rule · 36.0 px (board 36) | type | 990.0, 413.6, 1448.4, 447.9 | 990.0, 413.9, 1448.4, 447.7 | 0.34 | 1 | yes |
| range | 4.40 | 7c 179.5 | (12 of the board's 12 boxes are on this page) |  |  |  |  |  | - |
| range | 14.90 | 7d 190.9 | column outline | geo | 520.0, 119.8, 934.0, 727.0 | 520.0, 119.8, 934.0, 727.0 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | column band foot edge | geo | 520.0, 575.2, 934.0, 575.2 | 520.0, 575.2, 934.0, 575.2 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | column band top edge | geo | 520.0, 271.6, 934.0, 271.6 | 520.0, 271.6, 934.0, 271.6 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | hatch (top end) | geo | 520.0, 119.8, 934.0, 271.6 | 520.0, 119.8, 934.0, 271.6 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | hatch (foot end) | geo | 520.0, 575.2, 934.0, 727.0 | 520.0, 575.2, 934.0, 727.0 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | middle · 48.0 px (board 48) | type | 356.2, 405.1, 504.0, 441.1 | 356.2, 405.5, 504.1, 440.8 | 0.45 | 1 | yes |
| range | 14.90 | 7d 190.9 | the ends · 48.0 px (board 48) | type | 320.5, 177.4, 504.0, 213.4 | 320.5, 177.8, 504.0, 213.1 | 0.45 | 1 | yes |
| range | 14.90 | 7d 190.9 | the range's bracket | geo | 962.0, 120.0, 962.0, 727.0 | 962.0, 120.0, 962.0, 727.0 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | end bead, top | c | 954.0, 112.0, 970.0, 128.0 | 954.0, 112.0, 970.0, 128.0 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | end bead, foot | c | 954.0, 719.0, 970.0, 735.0 | 954.0, 719.0, 970.0, 735.0 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | capsule range | outer | 988.5, 395.5, 1099.7, 452.5 | 988.5, 395.5, 1099.7, 452.5 | 0.02 | 1 | yes |
| range | 14.90 | 7d 190.9 | range · 30.0 px (board 30) | type | 1004.0, 416.8, 1084.2, 438.1 | 1004.0, 416.8, 1084.2, 438.1 | 0.05 | 1 | yes |
| range | 14.90 | 7d 190.9 | one study · repeated recordings · 32.0 px (board 32) | type | 990.0, 306.8, 1440.4, 336.9 | 990.0, 306.8, 1440.4, 336.9 | 0.05 | 1 | yes |
| range | 14.90 | 7d 190.9 | varied by several semitones · 36.0 px (board 36) | type | 990.0, 493.6, 1437.5, 527.3 | 990.0, 493.9, 1437.5, 527.3 | 0.34 | 1 | yes |
| range | 14.90 | 7d 190.9 | capsule illustration | outer | 988.5, 565.5, 1165.4, 622.5 | 988.5, 565.5, 1165.3, 622.5 | 0.02 | 1 | yes |
| range | 14.90 | 7d 190.9 | illustration · 30.0 px (board 30) | type | 1004.0, 579.9, 1149.8, 602.0 | 1004.0, 579.9, 1149.9, 602.0 | 0.08 | 1 | yes |
| range | 14.90 | 7d 190.9 | ghost tick, top -51 | geo | 952.0, 69.4, 972.0, 69.4 | 952.0, 69.4, 972.0, 69.4 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | ghost tick, top -25 | geo | 952.0, 94.7, 972.0, 94.7 | 952.0, 94.7, 972.0, 94.7 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | ghost tick, top +25 | geo | 952.0, 145.3, 972.0, 145.3 | 952.0, 145.3, 972.0, 145.3 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | ghost tick, top +51 | geo | 952.0, 170.6, 972.0, 170.6 | 952.0, 170.6, 972.0, 170.6 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | ghost tick, foot -51 | geo | 952.0, 676.4, 972.0, 676.4 | 952.0, 676.4, 972.0, 676.4 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | ghost tick, foot -25 | geo | 952.0, 701.7, 972.0, 701.7 | 952.0, 701.7, 972.0, 701.7 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | ghost tick, foot +25 | geo | 952.0, 752.3, 972.0, 752.3 | 952.0, 752.3, 972.0, 752.3 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | ghost tick, foot +51 | geo | 952.0, 777.6, 972.0, 777.6 | 952.0, 777.6, 972.0, 777.6 | 0.00 | 1 | yes |
| range | 14.90 | 7d 190.9 | (24 of the board's 24 boxes are on this page) |  |  |  |  |  | - |
| range | 5.70 | check | the foot still home (y 727): its visits start 0.5 s after the top's |  | 727.00 | 727.00 | 0.00 | 0.05 | yes |
| range | 5.70 | check | while the top is on its way down (y over 125) |  | 1.00 | 1.00 | 0.00 | 0 | yes |
| range | 6.15 | check | the first visit reached after 0.95 s of travel: the top one line down (y 145.3) |  | 145.30 | 145.30 | 0.00 | 0.05 | yes |
| range | 6.20 | check | at rest in the visit's last 0.25 s (1.00 s in): the top |  | 145.30 | 145.30 | 0.00 | 0.05 | yes |
| range | 6.39 | check | at rest in the visit's last 0.25 s (1.19 s in): the top |  | 145.30 | 145.30 | 0.00 | 0.05 | yes |
| range | 6.65 | check | and the foot one line down too, 0.5 s later (y 752.3): the range has moved, not stretched |  | 752.30 | 752.30 | 0.00 | 0.05 | yes |
| range | 8.75 | check | the third visit: the top back to one line down (y 145.3) |  | 145.30 | 145.30 | 0.00 | 0.05 | yes |
| range | 8.75 | check | a ghost tick where the top stood a visit ago (two lines down, y 170.6), at 35 % |  | 0.35 | 0.35 | 0.00 | 0.005 | yes |
| range | 8.75 | check | and none above it yet (the ladder builds on one side first) |  | 0.00 | 0.00 | 0.00 | 0.0005 | yes |
| range | 11.10 | check | the fifth visit: the top two lines up (y 69.4) |  | 69.40 | 69.40 | 0.00 | 0.05 | yes |
| range | 11.20 | check | the bracket stretches with its ends: its line from the foot bead to the top bead |  | 69.40 | 69.40 | 0.00 | 0.05 | yes |
| range | 11.50 | check | and the foot one line up, 0.5 s later (y 701.7): both moved up, the range a line longer |  | 701.70 | 701.70 | 0.00 | 0.05 | yes |
| range | 14.80 | check | both ends home by the drift's end (the top y 120) |  | 120.00 | 120.00 | 0.00 | 0.05 | yes |
| range | 14.80 | check | the foot y 727 |  | 727.00 | 727.00 | 0.00 | 0.05 | yes |
| range | 16.00 | check | the eight ghost ticks settled to 25 % |  | 0.00 | 0.00 | 0.00 | 0.005 | yes |
| bench | 1.50 | 6c 114.5 | hill * (3 board boxes as one) | geo | 580.0, 296.0, 1660.0, 494.0 | 580.0, 296.0, 1660.0, 494.0 | 0.00 | 1 | yes |
| bench | 1.50 | 6c 114.5 | key sample "oo" | geo | 240.0, 740.0, 360.0, 740.0 | 240.0, 740.0, 360.0, 740.0 | 0.00 | 1 | yes |
| bench | 1.50 | 6c 114.5 | oo · 48.0 px (board 48) | type | 388.0, 733.0, 442.6, 757.8 | 388.0, 733.2, 442.6, 757.5 | 0.27 | 1 | yes |
| bench | 1.50 | 6c 114.5 | key sample, the lip trill | geo | 500.0, 740.0, 620.0, 740.0 | 500.0, 740.0, 620.0, 740.0 | 0.00 | 1 | yes |
| bench | 1.50 | 6c 114.5 | lip trill · 48.0 px (board 48) | type | 648.0, 721.8, 783.6, 766.8 | 648.0, 722.2, 783.6, 766.7 | 0.45 | 1 | yes |
| bench | 1.50 | 6c 114.5 | key sample "ng" | mean | 840.0, 740.0, 960.0, 740.0 | 840.0, 740.0, 960.0, 740.0 | 0.00 | 1 | yes |
| bench | 1.50 | 6c 114.5 | ng · 48.0 px (board 48) | type | 988.0, 733.0, 1042.8, 767.5 | 988.0, 733.2, 1042.8, 767.3 | 0.24 | 1 | yes |
| bench | 1.50 | 6c 114.5 | workbench panel | outer | 1238.0, 522.0, 1702.0, 702.0 | 1238.0, 522.0, 1702.0, 702.0 | 0.00 | 1 | yes |
| bench | 1.50 | 6c 114.5 | the lips | geo | 1262.0, 537.0, 1442.0, 687.0 | 1262.0, 537.0, 1442.0, 687.0 | 0.00 | 1 | yes |
| bench | 1.50 | 6c 114.5 | brrr · 36.0 px (board 36) | type | 1480.0, 597.6, 1546.8, 624.6 | 1480.0, 597.9, 1546.6, 624.4 | 0.34 | 1 | yes |
| bench | 1.50 | 6c 114.5 | column outline | geo | 360.0, 120.0, 580.0, 648.0 | 360.0, 120.0, 580.0, 648.0 | 0.00 | 1 | yes |
| bench | 1.50 | 6c 114.5 | column band foot edge | geo | 360.0, 516.0, 580.0, 516.0 | 360.0, 516.0, 580.0, 516.0 | 0.00 | 1 | yes |
| bench | 1.50 | 6c 114.5 | column band top edge | geo | 360.0, 252.0, 580.0, 252.0 | 360.0, 252.0, 580.0, 252.0 | 0.00 | 1 | yes |
| bench | 1.50 | 6c 114.5 | hatch (top end) | geo | 360.0, 120.0, 580.0, 252.0 | 360.0, 120.0, 580.0, 252.0 | 0.00 | 1 | yes |
| bench | 1.50 | 6c 114.5 | hatch (foot end) | geo | 360.0, 516.0, 580.0, 648.0 | 360.0, 516.0, 580.0, 648.0 | 0.00 | 1 | yes |
| bench | 1.50 | 6c 114.5 | band edge (field) foot | geo | 580.0, 516.0, 1660.0, 516.0 | 580.0, 516.0, 1660.0, 516.0 | 0.00 | 1 | yes |
| bench | 1.50 | 6c 114.5 | band edge (field) top | geo | 580.0, 252.0, 1660.0, 252.0 | 580.0, 252.0, 1660.0, 252.0 | 0.00 | 1 | yes |
| bench | 1.50 | 6c 114.5 | hatch (field, top end) | geo | 580.0, 120.0, 1660.0, 252.0 | 580.0, 120.0, 1660.0, 252.0 | 0.00 | 1 | yes |
| bench | 1.50 | 6c 114.5 | hatch (field, foot end) | geo | 580.0, 516.0, 1660.0, 648.0 | 580.0, 516.0, 1660.0, 648.0 | 0.00 | 1 | yes |
| bench | 1.50 | 6c 114.5 | middle · 48.0 px (board 48) | type | 196.2, 365.7, 344.0, 401.7 | 196.2, 366.1, 344.1, 401.4 | 0.45 | 1 | yes |
| bench | 1.50 | 6c 114.5 | the ends · 48.0 px (board 48) | type | 160.5, 167.7, 344.0, 203.7 | 160.5, 168.1, 344.0, 203.4 | 0.45 | 1 | yes |
| bench | 1.50 | 6c 114.5 | (23 of the board's 23 boxes are on this page) |  |  |  |  |  | - |
| bench | 5.00 | 6g 133.5 | key sample "oo" | geo | 240.0, 740.0, 360.0, 740.0 | 240.0, 740.0, 360.0, 740.0 | 0.00 | 1 | yes |
| bench | 5.00 | 6g 133.5 | oo · 48.0 px (board 48) | type | 388.0, 733.0, 442.6, 757.8 | 388.0, 733.2, 442.6, 757.5 | 0.27 | 1 | yes |
| bench | 5.00 | 6g 133.5 | key sample, the lip trill | geo | 500.0, 740.0, 620.0, 740.0 | 500.0, 740.0, 620.0, 740.0 | 0.00 | 1 | yes |
| bench | 5.00 | 6g 133.5 | lip trill · 48.0 px (board 48) | type | 648.0, 721.8, 783.6, 766.8 | 648.0, 722.2, 783.6, 766.7 | 0.45 | 1 | yes |
| bench | 5.00 | 6g 133.5 | key sample "ng" | mean | 840.0, 740.0, 960.0, 740.0 | 840.0, 740.0, 960.0, 740.0 | 0.00 | 1 | yes |
| bench | 5.00 | 6g 133.5 | ng · 48.0 px (board 48) | type | 988.0, 733.0, 1042.8, 767.5 | 988.0, 733.2, 1042.8, 767.3 | 0.24 | 1 | yes |
| bench | 5.00 | 6g 133.5 | workbench panel | outer | 698.0, 218.0, 1702.0, 702.0 | 698.0, 218.0, 1702.0, 702.0 | 0.00 | 1 | yes |
| bench | 5.00 | 6g 133.5 | the side view | geo | 792.0, 310.0, 1192.0, 610.0 | 792.0, 310.0, 1192.0, 610.0 | 0.00 | 1 | yes |
| bench | 5.00 | 6g 133.5 | as in “sing” · 44.0 px (board 44) | type | 1204.0, 317.7, 1422.7, 359.6 | 1204.0, 317.7, 1422.7, 359.5 | 0.17 | 1 | yes |
| bench | 5.00 | 6g 133.5 | soft palate: · 44.0 px (board 44) | type | 1204.0, 437.7, 1432.2, 478.9 | 1204.0, 437.6, 1432.2, 478.9 | 0.14 | 1 | yes |
| bench | 5.00 | 6g 133.5 | the soft palate's gloss · 36.0 px (board 36) | type | 1204.0, 497.6, 1525.6, 575.3 | 1204.0, 497.4, 1525.7, 575.3 | 0.11 | 1 | yes |
| bench | 5.00 | 6g 133.5 | (11 of the board's 11 boxes are on this page; tagged but not in this still: hatch (field, top end), hatch (field, foot end), band edge (field) foot, band edge (field) top, hatch (top end), hatch (foot end), column outline, column band foot edge, column band top edge, hill *) |  |  |  |  |  | - |
| bench | 7.00 | 6i 147.0 | three strokes * (3 board boxes as one) | geo | 580.0, 296.0, 1660.0, 494.0 | 580.0, 296.0, 1660.0, 494.0 | 0.00 | 1 | yes |
| bench | 7.00 | 6i 147.0 | key sample "oo" | geo | 240.0, 740.0, 360.0, 740.0 | 240.0, 740.0, 360.0, 740.0 | 0.00 | 1 | yes |
| bench | 7.00 | 6i 147.0 | oo · 48.0 px (board 48) | type | 388.0, 733.0, 442.6, 757.8 | 388.0, 733.2, 442.6, 757.5 | 0.27 | 1 | yes |
| bench | 7.00 | 6i 147.0 | key sample, the lip trill | geo | 500.0, 740.0, 620.0, 740.0 | 500.0, 740.0, 620.0, 740.0 | 0.00 | 1 | yes |
| bench | 7.00 | 6i 147.0 | lip trill · 48.0 px (board 48) | type | 648.0, 721.8, 783.6, 766.8 | 648.0, 722.2, 783.6, 766.7 | 0.45 | 1 | yes |
| bench | 7.00 | 6i 147.0 | key sample "ng" | mean | 840.0, 740.0, 960.0, 740.0 | 840.0, 740.0, 960.0, 740.0 | 0.00 | 1 | yes |
| bench | 7.00 | 6i 147.0 | ng · 48.0 px (board 48) | type | 988.0, 733.0, 1042.8, 767.5 | 988.0, 733.2, 1042.8, 767.3 | 0.24 | 1 | yes |
| bench | 7.00 | 6i 147.0 | one line · three sounds · 36.0 px (board 36) | type | 240.0, 665.6, 592.2, 692.6 | 240.0, 665.9, 592.3, 692.4 | 0.34 | 1 | yes |
| bench | 7.00 | 6i 147.0 | workbench panel | outer | 1238.0, 522.0, 1702.0, 702.0 | 1238.0, 522.0, 1702.0, 702.0 | 0.00 | 1 | yes |
| bench | 7.00 | 6i 147.0 | the side view | geo | 1262.0, 537.0, 1462.0, 687.0 | 1262.0, 537.0, 1462.0, 687.0 | 0.00 | 1 | yes |
| bench | 7.00 | 6i 147.0 | column outline | geo | 360.0, 120.0, 580.0, 648.0 | 360.0, 120.0, 580.0, 648.0 | 0.00 | 1 | yes |
| bench | 7.00 | 6i 147.0 | column band foot edge | geo | 360.0, 516.0, 580.0, 516.0 | 360.0, 516.0, 580.0, 516.0 | 0.00 | 1 | yes |
| bench | 7.00 | 6i 147.0 | column band top edge | geo | 360.0, 252.0, 580.0, 252.0 | 360.0, 252.0, 580.0, 252.0 | 0.00 | 1 | yes |
| bench | 7.00 | 6i 147.0 | hatch (top end) | geo | 360.0, 120.0, 580.0, 252.0 | 360.0, 120.0, 580.0, 252.0 | 0.00 | 1 | yes |
| bench | 7.00 | 6i 147.0 | hatch (foot end) | geo | 360.0, 516.0, 580.0, 648.0 | 360.0, 516.0, 580.0, 648.0 | 0.00 | 1 | yes |
| bench | 7.00 | 6i 147.0 | band edge (field) foot | geo | 580.0, 516.0, 1660.0, 516.0 | 580.0, 516.0, 1660.0, 516.0 | 0.00 | 1 | yes |
| bench | 7.00 | 6i 147.0 | band edge (field) top | geo | 580.0, 252.0, 1660.0, 252.0 | 580.0, 252.0, 1660.0, 252.0 | 0.00 | 1 | yes |
| bench | 7.00 | 6i 147.0 | hatch (field, top end) | geo | 580.0, 120.0, 1660.0, 252.0 | 580.0, 120.0, 1660.0, 252.0 | 0.00 | 1 | yes |
| bench | 7.00 | 6i 147.0 | hatch (field, foot end) | geo | 580.0, 516.0, 1660.0, 648.0 | 580.0, 516.0, 1660.0, 648.0 | 0.00 | 1 | yes |
| bench | 7.00 | 6i 147.0 | middle · 48.0 px (board 48) | type | 196.2, 365.7, 344.0, 401.7 | 196.2, 366.1, 344.1, 401.4 | 0.45 | 1 | yes |
| bench | 7.00 | 6i 147.0 | the ends · 48.0 px (board 48) | type | 160.5, 167.7, 344.0, 203.7 | 160.5, 168.1, 344.0, 203.4 | 0.45 | 1 | yes |
| bench | 7.00 | 6i 147.0 | (23 of the board's 23 boxes are on this page) |  |  |  |  |  | - |
| bench | 10.00 | 6j 156.0 | key sample "oo" | geo | 240.0, 740.0, 360.0, 740.0 | 240.0, 740.0, 360.0, 740.0 | 0.00 | 1 | yes |
| bench | 10.00 | 6j 156.0 | oo · 48.0 px (board 48) | type | 388.0, 733.0, 442.6, 757.8 | 388.0, 733.2, 442.6, 757.5 | 0.27 | 1 | yes |
| bench | 10.00 | 6j 156.0 | key sample, the lip trill | geo | 500.0, 740.0, 620.0, 740.0 | 500.0, 740.0, 620.0, 740.0 | 0.00 | 1 | yes |
| bench | 10.00 | 6j 156.0 | lip trill · 48.0 px (board 48) | type | 648.0, 721.8, 783.6, 766.8 | 648.0, 722.2, 783.6, 766.7 | 0.45 | 1 | yes |
| bench | 10.00 | 6j 156.0 | key sample "ng" | mean | 840.0, 740.0, 960.0, 740.0 | 840.0, 740.0, 960.0, 740.0 | 0.00 | 1 | yes |
| bench | 10.00 | 6j 156.0 | ng · 48.0 px (board 48) | type | 988.0, 733.0, 1042.8, 767.5 | 988.0, 733.2, 1042.8, 767.3 | 0.24 | 1 | yes |
| bench | 10.00 | 6j 156.0 | one line · three sounds · 36.0 px (board 36) | type | 240.0, 665.6, 592.2, 692.6 | 240.0, 665.9, 592.3, 692.4 | 0.34 | 1 | yes |
| bench | 10.00 | 6j 156.0 | workbench panel | outer | 698.0, 218.0, 1702.0, 702.0 | 698.0, 218.0, 1702.0, 702.0 | 0.00 | 1 | yes |
| bench | 10.00 | 6j 156.0 | the lips | geo | 1248.0, 310.0, 1608.0, 610.0 | 1248.0, 310.0, 1608.0, 610.0 | 0.00 | 1 | yes |
| bench | 10.00 | 6j 156.0 | the side view | geo | 792.0, 310.0, 1192.0, 610.0 | 792.0, 310.0, 1192.0, 610.0 | 0.00 | 1 | yes |
| bench | 10.00 | 6j 156.0 | partly closed · 44.0 px (board 44) | type | 1071.6, 627.7, 1328.3, 668.9 | 1071.7, 628.1, 1328.4, 668.9 | 0.41 | 1 | yes |
| bench | 10.00 | 6j 156.0 | (11 of the board's 11 boxes are on this page; tagged but not in this still: hatch (field, top end), hatch (field, foot end), band edge (field) foot, band edge (field) top, hatch (top end), hatch (foot end), column outline, column band foot edge, column band top edge, three strokes *) |  |  |  |  |  | - |
| bench | 12.80 | 6k 166.0 | key sample "oo" | geo | 240.0, 740.0, 360.0, 740.0 | 240.0, 740.0, 360.0, 740.0 | 0.00 | 1 | yes |
| bench | 12.80 | 6k 166.0 | oo · 48.0 px (board 48) | type | 388.0, 733.0, 442.6, 757.8 | 388.0, 733.2, 442.6, 757.5 | 0.27 | 1 | yes |
| bench | 12.80 | 6k 166.0 | key sample, the lip trill | geo | 500.0, 740.0, 620.0, 740.0 | 500.0, 740.0, 620.0, 740.0 | 0.00 | 1 | yes |
| bench | 12.80 | 6k 166.0 | lip trill · 48.0 px (board 48) | type | 648.0, 721.8, 783.6, 766.8 | 648.0, 722.2, 783.6, 766.7 | 0.45 | 1 | yes |
| bench | 12.80 | 6k 166.0 | key sample "ng" | mean | 840.0, 740.0, 960.0, 740.0 | 840.0, 740.0, 960.0, 740.0 | 0.00 | 1 | yes |
| bench | 12.80 | 6k 166.0 | ng · 48.0 px (board 48) | type | 988.0, 733.0, 1042.8, 767.5 | 988.0, 733.2, 1042.8, 767.3 | 0.24 | 1 | yes |
| bench | 12.80 | 6k 166.0 | one line · three sounds · 36.0 px (board 36) | type | 240.0, 665.6, 592.2, 692.6 | 240.0, 665.9, 592.3, 692.4 | 0.34 | 1 | yes |
| bench | 12.80 | 6k 166.0 | workbench panel | outer | 698.0, 218.0, 1702.0, 702.0 | 698.0, 218.0, 1702.0, 702.0 | 0.00 | 1 | yes |
| bench | 12.80 | 6k 166.0 | the "?" ring | c | 788.5, 368.5, 971.5, 551.5 | 788.5, 368.5, 971.5, 551.5 | 0.00 | 1 | yes |
| bench | 12.80 | 6k 166.0 | do they help singers? · 64.0 px (board 64) | type | 1010.0, 403.0, 1612.7, 464.0 | 1010.0, 403.0, 1612.7, 463.8 | 0.24 | 1 | yes |
| bench | 12.80 | 6k 166.0 | studies that test singers: still few · 36.0 px (board 36) | type | 1010.0, 503.6, 1536.2, 537.9 | 1010.0, 503.4, 1536.2, 537.7 | 0.13 | 1 | yes |
| bench | 12.80 | 6k 166.0 | (11 of the board's 11 boxes are on this page; tagged but not in this still: hatch (field, top end), hatch (field, foot end), band edge (field) foot, band edge (field) top, hatch (top end), hatch (foot end), column outline, column band foot edge, column band top edge, three strokes *) |  |  |  |  |  | - |
| bench | 1.50 | check | the small lips' ink inside their box (x 1262 to 1442, y 537 to 687): the most it passes an edge |  | 0.00 | 0.00 | 0.00 | 0.5 | yes |
| bench | 2.06 | check | the grow's start: no drawing in the panel (LEAD-ANSWERS 130; drawings showing) |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| bench | 2.40 | check | mid-grow (`b13`): no drawing in the panel (LEAD-ANSWERS 130; drawings showing) |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| bench | 3.40 | check | the side view drawing on at its grown size (its scale) |  | 2.00 | 2.00 | 0.00 | 0.001 | yes |
| bench | 3.40 | check | drawing on: part of its outline drawn (the face stroke's dash, 0 to 1) |  | 0.43 | 0.43 | 0.00 | 0.001 | yes |
| bench | 3.40 | check | its box where it lands (x 792 to 1192, y 310 to 610): the most its ink passes an edge |  | 0.00 | 0.00 | 0.00 | 0.5 | yes |
| bench | 5.00 | check | the grown side view's ink inside its box (x 792 to 1192, y 310 to 610) |  | 0.00 | 0.00 | 0.00 | 0.5 | yes |
| bench | 5.00 | check | `b13`'s type 12 px right of the side view's box (its x) |  | 12.00 | 12.00 | 0.00 | 0 | yes |
| bench | 5.00 | check | the grown drawing at twice the small one's size (its scale against the small one's 1) |  | 2.00 | 2.00 | 0.00 | 0.001 | yes |
| bench | 5.80 | check | mid-grow: every drawing showing inside the panel's inner edge (the most one passes it, px) |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| bench | 5.80 | check | mid-grow: the drawings' scale is the panel's, 1 + u (its scale less 1 + u) |  | -0.00 | 0.00 | 0.00 | 0.002 | yes |
| bench | 8.40 | check | mid-grow: every drawing showing inside the panel's inner edge (the most one passes it, px) |  | 0.00 | 0.00 | 0.00 | 0 | yes |
| bench | 8.40 | check | mid-grow: the drawings' scale is the panel's, 1 + u (its scale less 1 + u) |  | 0.00 | 0.00 | 0.00 | 0.002 | yes |
| bench | 10.00 | check | both drawings inside their boxes (the side view x 792 to 1192, the lips x 1248 to 1608, y 310 to 610) |  | 0.00 | 0.00 | 0.00 | 0.5 | yes |
| bench | 10.00 | check | the pair's boxes centred in the grown panel: their centre x (the panel's 1200) |  | 1200.00 | 1200.00 | 0.00 | 0.01 | yes |
| bench | 10.00 | check | and centre y (the panel's 460) |  | 460.00 | 460.00 | 0.00 | 0.01 | yes |
| bench | 10.00 | check | the scale point (L.BENCH.PIVOT x; the lead's about 1732) |  | 1732.00 | 1732.00 | 0.00 | 0 | yes |
| bench | 10.00 | check | its y (about 764) |  | 764.00 | 764.00 | 0.00 | 0 | yes |
| bench | 10.00 | check | the smallest type in the grown panel (px) |  | 36.00 | 36.00 | 0.00 | 0 | yes |
| bands | 2.40 | 9b 262.3 | band Bass | geo | 222.0, 370.0, 438.0, 658.0 | 222.0, 370.0, 438.0, 658.0 | 0.00 | 1 | yes |
| bands | 2.40 | 9b 262.3 | band Baritone | geo | 474.0, 334.0, 690.0, 622.0 | 474.0, 334.0, 690.0, 622.0 | 0.00 | 1 | yes |
| bands | 2.40 | 9b 262.3 | band Tenor | geo | 726.0, 274.0, 942.0, 562.0 | 726.0, 274.0, 942.0, 562.0 | 0.00 | 1 | yes |
| bands | 2.40 | 9b 262.3 | band Alto | geo | 978.0, 214.0, 1194.0, 502.0 | 978.0, 214.0, 1194.0, 502.0 | 0.00 | 1 | yes |
| bands | 2.40 | 9b 262.3 | band Mezzo-soprano | geo | 1230.0, 166.0, 1446.0, 454.0 | 1230.0, 166.0, 1446.0, 454.0 | 0.00 | 1 | yes |
| bands | 2.40 | 9b 262.3 | band Soprano | geo | 1482.0, 130.0, 1698.0, 418.0 | 1482.0, 130.0, 1698.0, 418.0 | 0.00 | 1 | yes |
| bands | 2.40 | 9b 262.3 | tenor? · 36.0 px (board 36) | type | 780.3, 223.6, 887.7, 250.6 | 780.3, 223.5, 887.8, 250.4 | 0.20 | 1 | yes |
| bands | 2.40 | 9b 262.3 | alto? · 36.0 px (board 36) | type | 1044.9, 163.6, 1127.1, 190.6 | 1044.9, 163.5, 1127.2, 190.4 | 0.20 | 1 | yes |
| bands | 2.40 | 9b 262.3 | (8 of the board's 8 boxes are on this page) |  |  |  |  |  | - |
| bands | 7.90 | 9c 270.9 | voice type: a name for a kind of voice · 32.0 px (board 32) | type | 250.0, 718.5, 780.7, 748.5 | 250.0, 718.4, 780.7, 748.5 | 0.10 | 1 | yes |
| bands | 7.90 | 9c 270.9 | band Bass | geo | 222.0, 370.0, 438.0, 658.0 | 222.0, 370.0, 438.0, 658.0 | 0.00 | 1 | yes |
| bands | 7.90 | 9c 270.9 | band Baritone | geo | 474.0, 334.0, 690.0, 622.0 | 474.0, 334.0, 690.0, 622.0 | 0.00 | 1 | yes |
| bands | 7.90 | 9c 270.9 | band Tenor | geo | 726.0, 274.0, 942.0, 562.0 | 726.0, 274.0, 942.0, 562.0 | 0.00 | 1 | yes |
| bands | 7.90 | 9c 270.9 | band Alto | geo | 978.0, 214.0, 1194.0, 502.0 | 978.0, 214.0, 1194.0, 502.0 | 0.00 | 1 | yes |
| bands | 7.90 | 9c 270.9 | band Mezzo-soprano | geo | 1230.0, 166.0, 1446.0, 454.0 | 1230.0, 166.0, 1446.0, 454.0 | 0.00 | 1 | yes |
| bands | 7.90 | 9c 270.9 | band Soprano | geo | 1482.0, 130.0, 1698.0, 418.0 | 1482.0, 130.0, 1698.0, 418.0 | 0.00 | 1 | yes |
| bands | 7.90 | 9c 270.9 | Bass · 48.0 px (board 48) | type | 279.4, 312.3, 380.6, 346.8 | 279.4, 312.2, 380.6, 346.5 | 0.27 | 1 | yes |
| bands | 7.90 | 9c 270.9 | Baritone · 48.0 px (board 48) | type | 487.6, 275.5, 676.4, 310.8 | 487.6, 275.8, 676.4, 310.5 | 0.30 | 1 | yes |
| bands | 7.90 | 9c 270.9 | Tenor · 48.0 px (board 48) | type | 771.2, 216.3, 896.9, 250.8 | 771.2, 216.2, 896.8, 250.5 | 0.27 | 1 | yes |
| bands | 7.90 | 9c 270.9 | Alto · 48.0 px (board 48) | type | 1040.2, 154.8, 1131.8, 190.8 | 1040.2, 155.2, 1131.8, 190.5 | 0.45 | 1 | yes |
| bands | 7.90 | 9c 270.9 | Mezzo-soprano · 48.0 px (board 48) | type | 1248.7, 56.3, 1427.3, 151.8 | 1248.7, 56.2, 1427.3, 151.7 | 0.09 | 1 | yes |
| bands | 7.90 | 9c 270.9 | Soprano · 48.0 px (board 48) | type | 1497.8, 71.5, 1682.2, 115.8 | 1497.8, 71.7, 1682.2, 115.7 | 0.18 | 1 | yes |
| bands | 7.90 | 9c 270.9 | middle bead Bass | c | 318.0, 502.0, 342.0, 526.0 | 318.0, 502.0, 342.0, 526.0 | 0.00 | 1 | yes |
| bands | 7.90 | 9c 270.9 | middle bead Baritone | c | 570.0, 466.0, 594.0, 490.0 | 570.0, 466.0, 594.0, 490.0 | 0.00 | 1 | yes |
| bands | 7.90 | 9c 270.9 | middle bead Tenor | c | 822.0, 406.0, 846.0, 430.0 | 822.0, 406.0, 846.0, 430.0 | 0.00 | 1 | yes |
| bands | 7.90 | 9c 270.9 | middle bead Alto | c | 1074.0, 346.0, 1098.0, 370.0 | 1074.0, 346.0, 1098.0, 370.0 | 0.00 | 1 | yes |
| bands | 7.90 | 9c 270.9 | middle bead Mezzo-soprano | c | 1326.0, 298.0, 1350.0, 322.0 | 1326.0, 298.0, 1350.0, 322.0 | 0.00 | 1 | yes |
| bands | 7.90 | 9c 270.9 | middle bead Soprano | c | 1578.0, 262.0, 1602.0, 286.0 | 1578.0, 262.0, 1602.0, 286.0 | 0.00 | 1 | yes |
| bands | 7.90 | 9c 270.9 | (19 of the board's 19 boxes are on this page) |  |  |  |  |  | - |
| bands | 13.80 | 9g 287.5 | the range bar | geo | 700.0, 150.0, 1220.0, 636.0 | 700.0, 150.0, 1220.0, 636.0 | 0.00 | 1 | yes |
| bands | 13.80 | 9g 287.5 | Singer A · 36.0 px (board 36) | type | 761.3, 102.1, 898.7, 135.9 | 761.3, 102.3, 898.7, 135.7 | 0.14 | 1 | yes |
| bands | 13.80 | 9g 287.5 | Singer B · 36.0 px (board 36) | type | 1022.3, 102.1, 1157.7, 135.9 | 1022.3, 102.3, 1157.7, 135.7 | 0.14 | 1 | yes |
| bands | 13.80 | 9g 287.5 | (3 of the board's 5 boxes are on this page) |  |  |  |  |  | - |
| bands | 17.20 | 9i 299.0 | bar A | geo | 440.0, 150.0, 700.0, 636.0 | 440.0, 150.0, 700.0, 636.0 | 0.00 | 1 | yes |
| bands | 17.20 | 9i 299.0 | bar B | geo | 1220.0, 150.0, 1480.0, 636.0 | 1220.0, 150.0, 1480.0, 636.0 | 0.00 | 1 | yes |
| bands | 17.20 | 9i 299.0 | Singer A · 36.0 px (board 36) | type | 501.3, 102.1, 638.7, 135.9 | 501.3, 102.3, 638.7, 135.7 | 0.14 | 1 | yes |
| bands | 17.20 | 9i 299.0 | Singer B · 36.0 px (board 36) | type | 1282.3, 102.1, 1417.7, 135.9 | 1282.3, 102.3, 1417.7, 135.7 | 0.14 | 1 | yes |
| bands | 17.20 | 9i 299.0 | bracket A | geo | 714.0, 294.0, 714.0, 510.0 | 714.0, 294.0, 714.0, 510.0 | 0.00 | 1 | yes |
| bands | 17.20 | 9i 299.0 | bracket B | geo | 1494.0, 366.0, 1494.0, 582.0 | 1494.0, 366.0, 1494.0, 582.0 | 0.00 | 1 | yes |
| bands | 17.20 | 9i 299.0 | could be a soprano · 40.0 px (board 40) | type | 401.3, 662.6, 738.7, 700.1 | 401.3, 663.0, 738.8, 700.1 | 0.38 | 1 | yes |
| bands | 17.20 | 9i 299.0 | could be a mezzo-soprano · 40.0 px (board 40) | type | 1113.7, 662.6, 1586.3, 700.1 | 1113.7, 663.0, 1586.3, 700.1 | 0.38 | 1 | yes |
| bands | 17.20 | 9i 299.0 | (8 of the board's 9 boxes are on this page) |  |  |  |  |  | - |
| bands | 22.30 | 9j 307.5 | band Bass | geo | 222.0, 370.0, 438.0, 658.0 | 222.0, 370.0, 438.0, 658.0 | 0.00 | 1 | yes |
| bands | 22.30 | 9j 307.5 | band Baritone | geo | 474.0, 334.0, 690.0, 622.0 | 474.0, 334.0, 690.0, 622.0 | 0.00 | 1 | yes |
| bands | 22.30 | 9j 307.5 | band Tenor | geo | 726.0, 274.0, 942.0, 562.0 | 726.0, 274.0, 942.0, 562.0 | 0.00 | 1 | yes |
| bands | 22.30 | 9j 307.5 | band Alto | geo | 978.0, 214.0, 1194.0, 502.0 | 978.0, 214.0, 1194.0, 502.0 | 0.00 | 1 | yes |
| bands | 22.30 | 9j 307.5 | band Mezzo-soprano | geo | 1230.0, 166.0, 1446.0, 454.0 | 1230.0, 166.0, 1446.0, 454.0 | 0.00 | 1 | yes |
| bands | 22.30 | 9j 307.5 | band Soprano | geo | 1482.0, 130.0, 1698.0, 418.0 | 1482.0, 130.0, 1698.0, 418.0 | 0.00 | 1 | yes |
| bands | 22.30 | 9j 307.5 | Bass · 48.0 px (board 48) | type | 279.4, 312.3, 380.6, 346.8 | 279.4, 312.2, 380.6, 346.5 | 0.27 | 1 | yes |
| bands | 22.30 | 9j 307.5 | Baritone · 48.0 px (board 48) | type | 487.6, 275.5, 676.4, 310.8 | 487.6, 275.8, 676.4, 310.5 | 0.30 | 1 | yes |
| bands | 22.30 | 9j 307.5 | Tenor · 48.0 px (board 48) | type | 771.2, 216.3, 896.9, 250.8 | 771.2, 216.2, 896.8, 250.5 | 0.27 | 1 | yes |
| bands | 22.30 | 9j 307.5 | Alto · 48.0 px (board 48) | type | 1040.2, 154.8, 1131.8, 190.8 | 1040.2, 155.2, 1131.8, 190.5 | 0.45 | 1 | yes |
| bands | 22.30 | 9j 307.5 | Mezzo-soprano · 48.0 px (board 48) | type | 1248.7, 56.3, 1427.3, 151.8 | 1248.7, 56.2, 1427.3, 151.7 | 0.09 | 1 | yes |
| bands | 22.30 | 9j 307.5 | Soprano · 48.0 px (board 48) | type | 1497.8, 71.5, 1682.2, 115.8 | 1497.8, 71.7, 1682.2, 115.7 | 0.18 | 1 | yes |
| bands | 22.30 | 9j 307.5 | (12 of the board's 15 boxes are on this page) |  |  |  |  |  | - |
| bands | 0.10 | check | the bare column at the card's place: its outline x 760 to 934 |  | 760.00 | 760.00 | 0.00 | 0.5 | yes |
| bands | 0.10 | check | and y 268 to 604 |  | 268.00 | 268.00 | 0.00 | 0.6 | yes |
| bands | 0.80 | check | outline 1 on its way (its left side between x 760 and x 222) |  | 222.00 | 222.00 | 0.00 | 0.5 | yes |
| bands | 0.80 | check | outline 6 still on the column's box (it leaves at 1.1) |  | 760.00 | 760.00 | 0.00 | 0.5 | yes |
| bands | 13.80 | check | one bar with no seam: the two inner sides not drawn |  | hidden hidden | hidden hidden | 0.00 | 1 | yes |
| bands | 13.80 | check | its semitone rows: 27 a half, both halves (LEAD-ANSWERS 132) |  | 54.00 | 54.00 | 0.00 | 0 | yes |
| bands | 13.80 | check | a row 14 px tall on the 18 px pitch: the lowest row y 620 to 634, the next from 602 (4 px apart) |  | 620 634 602 | 620 634 602 | 0.00 | 1 | yes |
| bands | 13.80 | check | the rows chrome at the bar's 10 % |  | 0.10 | 0.10 | 0.00 | 0 | yes |
| bands | 13.80 | check | the two halves meet at x 960 |  | 960.00 | 960.00 | 0.00 | 0.05 | yes |
| bands | 13.80 | check | and start there |  | 960.00 | 960.00 | 0.00 | 0.05 | yes |
| bands | 14.60 | check | parting: bar A's left edge on its way from x 700 to x 440 |  | 570.00 | 570.00 | 0.00 | 0.1 | yes |
| bands | 14.60 | check | "Singer A" rides its half (centred on it) |  | 700.13 | 700.00 | 0.13 | 1 | yes |
| bands | 17.20 | check | bracket A 14 px right of its bar (x 714) |  | 714.00 | 714.00 | 0.00 | 0.05 | yes |
| bands | 17.20 | check | each half keeps its 27 rows after the split |  | 54.00 | 54.00 | 0.00 | 0 | yes |
| bands | 17.20 | check | span A fills its own rows 7 to 18: its rows' top and foot (y 296 to 508) |  | 296 508 12 | 296 508 12 | 0.00 | 1 | yes |
| bands | 17.20 | check | span B its rows 3 to 14 (y 368 to 580), at 50 % |  | 368 580 0.5 | 368 580 0.5 | 0.00 | 1 | yes |
| bands | 17.20 | check | bar A's rows on bar A (its left x 440) |  | 440.00 | 440.00 | 0.00 | 0.05 | yes |
| bands | 22.30 | check | a band's ends are soft: its sides' alpha at the very top and foot |  | 0.00 | 0.00 | 0.00 | 0.001 | yes |
| bands | 22.30 | check | full 12 px in (the gradient's second stop, as a share of the band's 288 px) |  | 12.00 | 12.00 | 0.00 | 0.01 | yes |
| bands | 22.30 | check | the first overlap (157 item 3): inside Bass and Baritone's own columns, x 222 to 690 with the gap unshaded, y 370 to 622 |  | 222 690 370 622 2 | 222 690 370 622 2 | 0.00 | 1 | yes |
| chart | 2.20 | 5b 77.5 | column outline | geo | 360.0, 120.0, 580.0, 648.0 | 360.0, 120.0, 580.0, 648.0 | 0.00 | 1 | yes |
| chart | 2.20 | 5b 77.5 | column band foot edge | geo | 360.0, 516.0, 580.0, 516.0 | 360.0, 516.0, 580.0, 516.0 | 0.00 | 1 | yes |
| chart | 2.20 | 5b 77.5 | column band top edge | geo | 360.0, 252.0, 580.0, 252.0 | 360.0, 252.0, 580.0, 252.0 | 0.00 | 1 | yes |
| chart | 2.20 | 5b 77.5 | hatch (top end) | geo | 360.0, 120.0, 580.0, 252.0 | 360.0, 120.0, 580.0, 252.0 | 0.00 | 1 | yes |
| chart | 2.20 | 5b 77.5 | hatch (foot end) | geo | 360.0, 516.0, 580.0, 648.0 | 360.0, 516.0, 580.0, 648.0 | 0.00 | 1 | yes |
| chart | 2.20 | 5b 77.5 | middle · 48.0 px (board 48) | type | 196.2, 365.7, 344.0, 401.7 | 196.2, 366.1, 344.1, 401.4 | 0.45 | 1 | yes |
| chart | 2.20 | 5b 77.5 | the ends · 48.0 px (board 48) | type | 160.5, 167.7, 344.0, 203.7 | 160.5, 168.1, 344.0, 203.4 | 0.45 | 1 | yes |
| chart | 2.20 | 5b 77.5 | the note | c | 460.0, 484.0, 480.0, 504.0 | 460.0, 484.0, 480.0, 504.0 | 0.00 | 1 | yes |
| chart | 2.20 | 5b 77.5 | (8 of the board's 10 boxes are on this page) |  |  |  |  |  | - |
| chart | 12.30 | 5d 92.0 | hill * (3 board boxes as one) | geo | 580.0, 296.0, 1660.0, 494.0 | 580.0, 296.0, 1660.0, 494.0 | 0.00 | 1 | yes |
| chart | 12.30 | 5d 92.0 | column outline | geo | 360.0, 120.0, 580.0, 648.0 | 360.0, 120.0, 580.0, 648.0 | 0.00 | 1 | yes |
| chart | 12.30 | 5d 92.0 | column band foot edge | geo | 360.0, 516.0, 580.0, 516.0 | 360.0, 516.0, 580.0, 516.0 | 0.00 | 1 | yes |
| chart | 12.30 | 5d 92.0 | column band top edge | geo | 360.0, 252.0, 580.0, 252.0 | 360.0, 252.0, 580.0, 252.0 | 0.00 | 1 | yes |
| chart | 12.30 | 5d 92.0 | hatch (top end) | geo | 360.0, 120.0, 580.0, 252.0 | 360.0, 120.0, 580.0, 252.0 | 0.00 | 1 | yes |
| chart | 12.30 | 5d 92.0 | hatch (foot end) | geo | 360.0, 516.0, 580.0, 648.0 | 360.0, 516.0, 580.0, 648.0 | 0.00 | 1 | yes |
| chart | 12.30 | 5d 92.0 | band edge (field) foot | geo | 580.0, 516.0, 1660.0, 516.0 | 580.0, 516.0, 1660.0, 516.0 | 0.00 | 1 | yes |
| chart | 12.30 | 5d 92.0 | band edge (field) top | geo | 580.0, 252.0, 1660.0, 252.0 | 580.0, 252.0, 1660.0, 252.0 | 0.00 | 1 | yes |
| chart | 12.30 | 5d 92.0 | hatch (field, top end) | geo | 580.0, 120.0, 1660.0, 252.0 | 580.0, 120.0, 1660.0, 252.0 | 0.00 | 1 | yes |
| chart | 12.30 | 5d 92.0 | hatch (field, foot end) | geo | 580.0, 516.0, 1660.0, 648.0 | 580.0, 516.0, 1660.0, 648.0 | 0.00 | 1 | yes |
| chart | 12.30 | 5d 92.0 | middle · 48.0 px (board 48) | type | 196.2, 365.7, 344.0, 401.7 | 196.2, 366.1, 344.1, 401.4 | 0.45 | 1 | yes |
| chart | 12.30 | 5d 92.0 | the ends · 48.0 px (board 48) | type | 160.5, 167.7, 344.0, 203.7 | 160.5, 168.1, 344.0, 203.4 | 0.45 | 1 | yes |
| chart | 12.30 | 5d 92.0 | no steps · 36.0 px (board 36) | type | 660.0, 332.3, 793.9, 364.3 | 660.0, 332.3, 793.9, 364.3 | 0.02 | 1 | yes |
| chart | 12.30 | 5d 92.0 | the turn's bracket | geo | 1120.0, 252.0, 1120.0, 296.0 | 1120.0, 252.0, 1120.0, 296.0 | 0.00 | 1 | yes |
| chart | 12.30 | 5d 92.0 | turns round here · 36.0 px (board 36) | type | 1200.0, 265.6, 1467.2, 292.6 | 1200.0, 265.9, 1467.2, 292.4 | 0.34 | 1 | yes |
| chart | 12.30 | 5d 92.0 | (17 of the board's 19 boxes are on this page) |  |  |  |  |  | - |
| chart | 14.60 | 5e 97.5 | hill * (3 board boxes as one) | geo | 580.0, 296.0, 1660.0, 494.0 | 580.0, 296.0, 1660.0, 494.0 | 0.00 | 1 | yes |
| chart | 14.60 | 5e 97.5 | column outline | geo | 360.0, 120.0, 580.0, 648.0 | 360.0, 120.0, 580.0, 648.0 | 0.00 | 1 | yes |
| chart | 14.60 | 5e 97.5 | column band foot edge | geo | 360.0, 516.0, 580.0, 516.0 | 360.0, 516.0, 580.0, 516.0 | 0.00 | 1 | yes |
| chart | 14.60 | 5e 97.5 | column band top edge | geo | 360.0, 252.0, 580.0, 252.0 | 360.0, 252.0, 580.0, 252.0 | 0.00 | 1 | yes |
| chart | 14.60 | 5e 97.5 | hatch (top end) | geo | 360.0, 120.0, 580.0, 252.0 | 360.0, 120.0, 580.0, 252.0 | 0.00 | 1 | yes |
| chart | 14.60 | 5e 97.5 | hatch (foot end) | geo | 360.0, 516.0, 580.0, 648.0 | 360.0, 516.0, 580.0, 648.0 | 0.00 | 1 | yes |
| chart | 14.60 | 5e 97.5 | band edge (field) foot | geo | 580.0, 516.0, 1660.0, 516.0 | 580.0, 516.0, 1660.0, 516.0 | 0.00 | 1 | yes |
| chart | 14.60 | 5e 97.5 | band edge (field) top | geo | 580.0, 252.0, 1660.0, 252.0 | 580.0, 252.0, 1660.0, 252.0 | 0.00 | 1 | yes |
| chart | 14.60 | 5e 97.5 | hatch (field, top end) | geo | 580.0, 120.0, 1660.0, 252.0 | 580.0, 120.0, 1660.0, 252.0 | 0.00 | 1 | yes |
| chart | 14.60 | 5e 97.5 | hatch (field, foot end) | geo | 580.0, 516.0, 1660.0, 648.0 | 580.0, 516.0, 1660.0, 648.0 | 0.00 | 1 | yes |
| chart | 14.60 | 5e 97.5 | middle · 48.0 px (board 48) | type | 196.2, 365.7, 344.0, 401.7 | 196.2, 366.1, 344.1, 401.4 | 0.45 | 1 | yes |
| chart | 14.60 | 5e 97.5 | the ends · 48.0 px (board 48) | type | 160.5, 167.7, 344.0, 203.7 | 160.5, 168.1, 344.0, 203.4 | 0.45 | 1 | yes |
| chart | 14.60 | 5e 97.5 | never the whole range · 36.0 px (board 36) | type | 620.0, 170.6, 980.6, 204.9 | 620.0, 170.9, 980.6, 204.7 | 0.34 | 1 | yes |
| chart | 14.60 | 5e 97.5 | (15 of the board's 18 boxes are on this page) |  |  |  |  |  | - |
| chart | 16.00 | 5f 105.0 | hill * (3 board boxes as one) | geo | 580.0, 296.0, 1660.0, 494.0 | 580.0, 296.0, 1660.0, 494.0 | 0.00 | 1 | yes |
| chart | 16.00 | 5f 105.0 | column outline | geo | 360.0, 120.0, 580.0, 648.0 | 360.0, 120.0, 580.0, 648.0 | 0.00 | 1 | yes |
| chart | 16.00 | 5f 105.0 | column band foot edge | geo | 360.0, 516.0, 580.0, 516.0 | 360.0, 516.0, 580.0, 516.0 | 0.00 | 1 | yes |
| chart | 16.00 | 5f 105.0 | column band top edge | geo | 360.0, 252.0, 580.0, 252.0 | 360.0, 252.0, 580.0, 252.0 | 0.00 | 1 | yes |
| chart | 16.00 | 5f 105.0 | hatch (top end) | geo | 360.0, 120.0, 580.0, 252.0 | 360.0, 120.0, 580.0, 252.0 | 0.00 | 1 | yes |
| chart | 16.00 | 5f 105.0 | hatch (foot end) | geo | 360.0, 516.0, 580.0, 648.0 | 360.0, 516.0, 580.0, 648.0 | 0.00 | 1 | yes |
| chart | 16.00 | 5f 105.0 | band edge (field) foot | geo | 580.0, 516.0, 1660.0, 516.0 | 580.0, 516.0, 1660.0, 516.0 | 0.00 | 1 | yes |
| chart | 16.00 | 5f 105.0 | band edge (field) top | geo | 580.0, 252.0, 1660.0, 252.0 | 580.0, 252.0, 1660.0, 252.0 | 0.00 | 1 | yes |
| chart | 16.00 | 5f 105.0 | hatch (field, top end) | geo | 580.0, 120.0, 1660.0, 252.0 | 580.0, 120.0, 1660.0, 252.0 | 0.00 | 1 | yes |
| chart | 16.00 | 5f 105.0 | hatch (field, foot end) | geo | 580.0, 516.0, 1660.0, 648.0 | 580.0, 516.0, 1660.0, 648.0 | 0.00 | 1 | yes |
| chart | 16.00 | 5f 105.0 | middle · 48.0 px (board 48) | type | 196.2, 365.7, 344.0, 401.7 | 196.2, 366.1, 344.1, 401.4 | 0.45 | 1 | yes |
| chart | 16.00 | 5f 105.0 | the ends · 48.0 px (board 48) | type | 160.5, 167.7, 344.0, 203.7 | 160.5, 168.1, 344.0, 203.4 | 0.45 | 1 | yes |
| chart | 16.00 | 5f 105.0 | never the whole range · 36.0 px (board 36) | type | 620.0, 170.6, 980.6, 204.9 | 620.0, 170.9, 980.6, 204.7 | 0.34 | 1 | yes |
| chart | 16.00 | 5f 105.0 | gentle · 30.0 px (board 30) | type | 1077.2, 358.3, 1162.8, 386.5 | 1077.2, 358.3, 1162.8, 386.4 | 0.05 | 1 | yes |
| chart | 16.00 | 5f 105.0 | about speaking volume · 30.0 px (board 30) | type | 964.4, 402.3, 1275.6, 430.5 | 964.4, 402.3, 1275.6, 430.4 | 0.05 | 1 | yes |
| chart | 16.00 | 5f 105.0 | only as high as is easy · 30.0 px (board 30) | type | 974.7, 446.3, 1265.3, 474.5 | 974.7, 446.3, 1265.3, 474.4 | 0.05 | 1 | yes |
| chart | 16.00 | 5f 105.0 | (18 of the board's 21 boxes are on this page) |  |  |  |  |  | - |
| chart | 21.50 | 6i 147.0 | three strokes * (3 board boxes as one) | geo | 580.0, 296.0, 1660.0, 494.0 | 580.0, 296.0, 1660.0, 494.0 | 0.00 | 1 | yes |
| chart | 21.50 | 6i 147.0 | column outline | geo | 360.0, 120.0, 580.0, 648.0 | 360.0, 120.0, 580.0, 648.0 | 0.00 | 1 | yes |
| chart | 21.50 | 6i 147.0 | column band foot edge | geo | 360.0, 516.0, 580.0, 516.0 | 360.0, 516.0, 580.0, 516.0 | 0.00 | 1 | yes |
| chart | 21.50 | 6i 147.0 | column band top edge | geo | 360.0, 252.0, 580.0, 252.0 | 360.0, 252.0, 580.0, 252.0 | 0.00 | 1 | yes |
| chart | 21.50 | 6i 147.0 | hatch (top end) | geo | 360.0, 120.0, 580.0, 252.0 | 360.0, 120.0, 580.0, 252.0 | 0.00 | 1 | yes |
| chart | 21.50 | 6i 147.0 | hatch (foot end) | geo | 360.0, 516.0, 580.0, 648.0 | 360.0, 516.0, 580.0, 648.0 | 0.00 | 1 | yes |
| chart | 21.50 | 6i 147.0 | band edge (field) foot | geo | 580.0, 516.0, 1660.0, 516.0 | 580.0, 516.0, 1660.0, 516.0 | 0.00 | 1 | yes |
| chart | 21.50 | 6i 147.0 | band edge (field) top | geo | 580.0, 252.0, 1660.0, 252.0 | 580.0, 252.0, 1660.0, 252.0 | 0.00 | 1 | yes |
| chart | 21.50 | 6i 147.0 | hatch (field, top end) | geo | 580.0, 120.0, 1660.0, 252.0 | 580.0, 120.0, 1660.0, 252.0 | 0.00 | 1 | yes |
| chart | 21.50 | 6i 147.0 | hatch (field, foot end) | geo | 580.0, 516.0, 1660.0, 648.0 | 580.0, 516.0, 1660.0, 648.0 | 0.00 | 1 | yes |
| chart | 21.50 | 6i 147.0 | middle · 48.0 px (board 48) | type | 196.2, 365.7, 344.0, 401.7 | 196.2, 366.1, 344.1, 401.4 | 0.45 | 1 | yes |
| chart | 21.50 | 6i 147.0 | the ends · 48.0 px (board 48) | type | 160.5, 167.7, 344.0, 203.7 | 160.5, 168.1, 344.0, 203.4 | 0.45 | 1 | yes |
| chart | 21.50 | 6i 147.0 | (14 of the board's 23 boxes are on this page) |  |  |  |  |  | - |
| chart | 6.40 | check | the head at 3.0 s of the siren: on the path, 180 px a second from x 580 (world (1120, 296)) |  | 1130.80 | 1130.80 | 0.00 | 0.1 | yes |
| chart | 6.40 | check | its y on the path |  | 293.36 | 293.36 | 0.00 | 0.1 | yes |
| chart | 6.40 | check | the line's drawn end at the head |  | 1120.00 | 1120.00 | 0.00 | 0.05 | yes |
| chart | 9.30 | check | F-siren: the foot line (n 0) fades round Tavi (it reaches x 1714 on screen; her keep-out starts at x 1700) |  | a gradient | a gradient | 0.00 | 1 | yes |
| chart | 9.30 | check | its alpha inside her keep-out (within 20 screen px of her body) |  | 0.00 | 0.00 | 0.00 | 0.001 | yes |
| chart | 9.30 | check | a line no host is near (n 12) keeps its plain fill |  | plain | plain | 0.00 | 1 | yes |
| chart | 9.30 | check | the slowest frame corner in the slow zoom (px a second, at its middle; the board has 8.5) |  | 8.70 | 8.50 | 0.20 | 0.6 | yes |
| chart | 19.90 | check | F-listen: the dashes on the plain line (their box against the line's, the last gap aside) |  | 0.00 | 0.00 | 0.00 | 1 | yes |
| chart | 19.90 | check | the pair about the path: the mean of its two lines against the plain line |  | 0.00 | 0.00 | 0.00 | 1 | yes |
| chart | 19.90 | check | the dashes: 22 to the second of the siren's 6 s |  | 132.00 | 132.00 | 0.00 | 0 | yes |
| chart | 19.90 | check | the three strokes 27 px across on screen at F-listen (24.5 x 1.1) |  | 26.95 | 27.00 | 0.05 | 0.5 | yes |
| gauge | 5.40 | 8c 210.0 | column outline | geo | 420.0, 230.0, 700.0, 758.0 | 420.0, 230.0, 700.0, 758.0 | 0.00 | 1 | yes |
| gauge | 5.40 | 8c 210.0 | column band foot edge | geo | 420.0, 626.0, 700.0, 626.0 | 420.0, 626.0, 700.0, 626.0 | 0.00 | 1 | yes |
| gauge | 5.40 | 8c 210.0 | column band top edge | geo | 420.0, 362.0, 700.0, 362.0 | 420.0, 362.0, 700.0, 362.0 | 0.00 | 1 | yes |
| gauge | 5.40 | 8c 210.0 | hatch (top end) | geo | 420.0, 230.0, 700.0, 362.0 | 420.0, 230.0, 700.0, 362.0 | 0.00 | 1 | yes |
| gauge | 5.40 | 8c 210.0 | hatch (foot end) | geo | 420.0, 626.0, 700.0, 758.0 | 420.0, 626.0, 700.0, 758.0 | 0.00 | 1 | yes |
| gauge | 5.40 | 8c 210.0 | middle · 48.0 px (board 48) | type | 256.2, 475.7, 404.0, 511.7 | 256.2, 476.1, 404.1, 511.4 | 0.45 | 1 | yes |
| gauge | 5.40 | 8c 210.0 | the ends · 48.0 px (board 48) | type | 220.5, 277.7, 404.0, 313.7 | 220.5, 278.1, 404.0, 313.4 | 0.45 | 1 | yes |
| gauge | 5.40 | 8c 210.0 | the gauge's bar | outer | 720.0, 119.0, 1420.0, 145.0 | 720.0, 120.0, 1420.0, 144.0 | 1.00 | 1 | yes |
| gauge | 5.40 | 8c 210.0 | less · 30.0 px (board 30) | type | 720.0, 78.3, 770.3, 100.4 | 720.0, 78.3, 770.3, 100.3 | 0.08 | 1 | yes |
| gauge | 5.40 | 8c 210.0 | push · 36.0 px (board 36) | type | 1031.8, 73.6, 1108.2, 107.3 | 1031.8, 73.9, 1108.2, 107.3 | 0.34 | 1 | yes |
| gauge | 5.40 | 8c 210.0 | more · 30.0 px (board 30) | type | 1348.6, 85.1, 1420.0, 100.4 | 1348.6, 85.2, 1420.0, 100.3 | 0.08 | 1 | yes |
| gauge | 5.40 | 8c 210.0 | the gauge's print · 30.0 px (board 30) | type | 720.0, 166.0, 1258.0, 195.0 | 720.0, 166.1, 1258.0, 194.2 | 0.85 | 1 | yes |
| gauge | 5.40 | 8c 210.0 | (12 of the board's 13 boxes are on this page) |  |  |  |  |  | - |
| gauge | 16.00 | 8g 231.0 | column outline | geo | 420.0, 230.0, 700.0, 758.0 | 420.0, 230.0, 700.0, 758.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | column band foot edge | geo | 420.0, 626.0, 700.0, 626.0 | 420.0, 626.0, 700.0, 626.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | column band top edge | geo | 420.0, 362.0, 700.0, 362.0 | 420.0, 362.0, 700.0, 362.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | hatch (top end) | geo | 420.0, 230.0, 700.0, 362.0 | 420.0, 230.0, 700.0, 362.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | hatch (foot end) | geo | 420.0, 626.0, 700.0, 758.0 | 420.0, 626.0, 700.0, 758.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | middle · 48.0 px (board 48) | type | 256.2, 475.7, 404.0, 511.7 | 256.2, 476.1, 404.1, 511.4 | 0.45 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | the ends · 48.0 px (board 48) | type | 220.5, 277.7, 404.0, 313.7 | 220.5, 278.1, 404.0, 313.4 | 0.45 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | the gauge's bar | outer | 720.0, 119.0, 1420.0, 145.0 | 720.0, 120.0, 1420.0, 144.0 | 1.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | less · 30.0 px (board 30) | type | 720.0, 78.3, 770.3, 100.4 | 720.0, 78.3, 770.3, 100.3 | 0.08 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | push · 36.0 px (board 36) | type | 1031.8, 73.6, 1108.2, 107.3 | 1031.8, 73.9, 1108.2, 107.3 | 0.34 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | more · 30.0 px (board 30) | type | 1348.6, 85.1, 1420.0, 100.4 | 1348.6, 85.2, 1420.0, 100.3 | 0.08 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | the gauge's print · 30.0 px (board 30) | type | 720.0, 166.0, 1258.0, 195.0 | 720.0, 166.1, 1258.0, 194.2 | 0.85 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 0 | geo | 921.9, 736.0, 958.0, 758.0 | 921.9, 736.0, 958.0, 758.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 1 | geo | 890.6, 714.0, 921.9, 736.0 | 890.6, 714.0, 921.9, 736.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 2 | geo | 864.2, 692.0, 890.6, 714.0 | 864.2, 692.0, 890.6, 714.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 3 | geo | 842.5, 670.0, 864.2, 692.0 | 842.5, 670.0, 864.2, 692.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 4 | geo | 825.7, 648.0, 842.5, 670.0 | 825.7, 648.0, 842.5, 670.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 5 | geo | 813.6, 626.0, 825.7, 648.0 | 813.6, 626.0, 825.7, 648.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 6 | geo | 806.4, 604.0, 813.6, 626.0 | 806.4, 604.0, 813.6, 626.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 7 | geo | 804.0, 582.0, 806.4, 604.0 | 804.0, 582.0, 806.4, 604.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 8 | geo | 804.0, 560.0, 806.4, 582.0 | 804.0, 560.0, 806.4, 582.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 9 | geo | 806.4, 538.0, 813.6, 560.0 | 806.4, 538.0, 813.6, 560.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 10 | geo | 813.6, 516.0, 825.7, 538.0 | 813.6, 516.0, 825.7, 538.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 11 | geo | 825.7, 494.0, 842.5, 516.0 | 825.7, 494.0, 842.5, 516.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 12 | geo | 842.5, 472.0, 864.2, 494.0 | 842.5, 472.0, 864.2, 494.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 13 | geo | 864.2, 450.0, 890.6, 472.0 | 864.2, 450.0, 890.6, 472.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 14 | geo | 890.6, 428.0, 921.9, 450.0 | 890.6, 428.0, 921.9, 450.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 15 | geo | 921.9, 406.0, 958.0, 428.0 | 921.9, 406.0, 958.0, 428.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 16 | geo | 958.0, 384.0, 998.9, 406.0 | 958.0, 384.0, 998.9, 406.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 17 | geo | 998.9, 362.0, 1044.6, 384.0 | 998.9, 362.0, 1044.6, 384.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 18 | geo | 1044.6, 340.0, 1095.2, 362.0 | 1044.6, 340.0, 1095.2, 362.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 19 | geo | 1095.2, 318.0, 1150.5, 340.0 | 1095.2, 318.0, 1150.5, 340.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 20 | geo | 1150.5, 296.0, 1210.7, 318.0 | 1150.5, 296.0, 1210.7, 318.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 21 | geo | 1210.7, 274.0, 1275.6, 296.0 | 1210.7, 274.0, 1275.6, 296.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 22 | geo | 1275.6, 252.0, 1345.4, 274.0 | 1275.6, 252.0, 1345.4, 274.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | trace 23 | geo | 1345.4, 230.0, 1420.0, 252.0 | 1345.4, 230.0, 1420.0, 252.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 0 | c | 953.0, 753.0, 963.0, 763.0 | 953.0, 753.0, 963.0, 763.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 1 | c | 916.9, 731.0, 926.9, 741.0 | 916.9, 731.0, 926.9, 741.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 2 | c | 885.6, 709.0, 895.6, 719.0 | 885.6, 709.0, 895.6, 719.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 3 | c | 859.2, 687.0, 869.2, 697.0 | 859.2, 687.0, 869.2, 697.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 4 | c | 837.5, 665.0, 847.5, 675.0 | 837.5, 665.0, 847.5, 675.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 5 | c | 820.7, 643.0, 830.7, 653.0 | 820.7, 643.0, 830.7, 653.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 6 | c | 808.6, 621.0, 818.6, 631.0 | 808.6, 621.0, 818.6, 631.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 7 | c | 801.4, 599.0, 811.4, 609.0 | 801.4, 599.0, 811.4, 609.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 8 | c | 799.0, 577.0, 809.0, 587.0 | 799.0, 577.0, 809.0, 587.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 9 | c | 801.4, 555.0, 811.4, 565.0 | 801.4, 555.0, 811.4, 565.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 10 | c | 808.6, 533.0, 818.6, 543.0 | 808.6, 533.0, 818.6, 543.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 11 | c | 820.7, 511.0, 830.7, 521.0 | 820.7, 511.0, 830.7, 521.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 12 | c | 837.5, 489.0, 847.5, 499.0 | 837.5, 489.0, 847.5, 499.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 13 | c | 859.2, 467.0, 869.2, 477.0 | 859.2, 467.0, 869.2, 477.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 14 | c | 885.6, 445.0, 895.6, 455.0 | 885.6, 445.0, 895.6, 455.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 15 | c | 916.9, 423.0, 926.9, 433.0 | 916.9, 423.0, 926.9, 433.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 16 | c | 953.0, 401.0, 963.0, 411.0 | 953.0, 401.0, 963.0, 411.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 17 | c | 993.9, 379.0, 1003.9, 389.0 | 993.9, 379.0, 1003.9, 389.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 18 | c | 1039.6, 357.0, 1049.6, 367.0 | 1039.6, 357.0, 1049.6, 367.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 19 | c | 1090.2, 335.0, 1100.2, 345.0 | 1090.2, 335.0, 1100.2, 345.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 20 | c | 1145.5, 313.0, 1155.5, 323.0 | 1145.5, 313.0, 1155.5, 323.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 21 | c | 1205.7, 291.0, 1215.7, 301.0 | 1205.7, 291.0, 1215.7, 301.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 22 | c | 1270.6, 269.0, 1280.6, 279.0 | 1270.6, 269.0, 1280.6, 279.0 | 0.01 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 23 | c | 1340.4, 247.0, 1350.4, 257.0 | 1340.4, 247.0, 1350.4, 257.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | dot 24 | c | 1415.0, 225.0, 1425.0, 235.0 | 1415.0, 225.0, 1425.0, 235.0 | 0.00 | 1 | yes |
| gauge | 16.00 | 8g 231.0 | (61 of the board's 63 boxes are on this page) |  |  |  |  |  | - |
| gauge | 17.40 | 8h 240.0 | the term's chip | outer | 148.5, 60.5, 691.5, 179.5 | 148.5, 60.5, 691.5, 179.5 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | chip line 1 · 36.0 px (board 36) | type | 172.0, 81.6, 669.4, 108.6 | 172.0, 81.5, 669.4, 108.4 | 0.20 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | chip line 2 · 30.0 px (board 30) | type | 172.0, 129.9, 531.6, 158.5 | 172.0, 129.9, 531.6, 158.4 | 0.05 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | the tie | geo | 690.0, 132.0, 720.0, 132.0 | 690.0, 132.0, 720.0, 132.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | column outline | geo | 420.0, 230.0, 700.0, 758.0 | 420.0, 230.0, 700.0, 758.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | column band foot edge | geo | 420.0, 626.0, 700.0, 626.0 | 420.0, 626.0, 700.0, 626.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | column band top edge | geo | 420.0, 362.0, 700.0, 362.0 | 420.0, 362.0, 700.0, 362.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | hatch (top end) | geo | 420.0, 230.0, 700.0, 362.0 | 420.0, 230.0, 700.0, 362.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | hatch (foot end) | geo | 420.0, 626.0, 700.0, 758.0 | 420.0, 626.0, 700.0, 758.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | middle · 48.0 px (board 48) | type | 256.2, 475.7, 404.0, 511.7 | 256.2, 476.1, 404.1, 511.4 | 0.45 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | the ends · 48.0 px (board 48) | type | 220.5, 277.7, 404.0, 313.7 | 220.5, 278.1, 404.0, 313.4 | 0.45 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | the gauge's bar | outer | 720.0, 119.0, 1420.0, 145.0 | 720.0, 120.0, 1420.0, 144.0 | 1.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | less · 30.0 px (board 30) | type | 720.0, 78.3, 770.3, 100.4 | 720.0, 78.3, 770.3, 100.3 | 0.08 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | push · 36.0 px (board 36) | type | 1031.8, 73.6, 1108.2, 107.3 | 1031.8, 73.9, 1108.2, 107.3 | 0.34 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | more · 30.0 px (board 30) | type | 1348.6, 85.1, 1420.0, 100.4 | 1348.6, 85.2, 1420.0, 100.3 | 0.08 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | the gauge's print · 30.0 px (board 30) | type | 720.0, 166.0, 1258.0, 195.0 | 720.0, 166.1, 1258.0, 194.2 | 0.85 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 0 | geo | 921.9, 736.0, 958.0, 758.0 | 921.9, 736.0, 958.0, 758.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 1 | geo | 890.6, 714.0, 921.9, 736.0 | 890.6, 714.0, 921.9, 736.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 2 | geo | 864.2, 692.0, 890.6, 714.0 | 864.2, 692.0, 890.6, 714.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 3 | geo | 842.5, 670.0, 864.2, 692.0 | 842.5, 670.0, 864.2, 692.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 4 | geo | 825.7, 648.0, 842.5, 670.0 | 825.7, 648.0, 842.5, 670.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 5 | geo | 813.6, 626.0, 825.7, 648.0 | 813.6, 626.0, 825.7, 648.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 6 | geo | 806.4, 604.0, 813.6, 626.0 | 806.4, 604.0, 813.6, 626.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 7 | geo | 804.0, 582.0, 806.4, 604.0 | 804.0, 582.0, 806.4, 604.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 8 | geo | 804.0, 560.0, 806.4, 582.0 | 804.0, 560.0, 806.4, 582.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 9 | geo | 806.4, 538.0, 813.6, 560.0 | 806.4, 538.0, 813.6, 560.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 10 | geo | 813.6, 516.0, 825.7, 538.0 | 813.6, 516.0, 825.7, 538.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 11 | geo | 825.7, 494.0, 842.5, 516.0 | 825.7, 494.0, 842.5, 516.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 12 | geo | 842.5, 472.0, 864.2, 494.0 | 842.5, 472.0, 864.2, 494.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 13 | geo | 864.2, 450.0, 890.6, 472.0 | 864.2, 450.0, 890.6, 472.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 14 | geo | 890.6, 428.0, 921.9, 450.0 | 890.6, 428.0, 921.9, 450.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 15 | geo | 921.9, 406.0, 958.0, 428.0 | 921.9, 406.0, 958.0, 428.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 16 | geo | 958.0, 384.0, 998.9, 406.0 | 958.0, 384.0, 998.9, 406.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 17 | geo | 998.9, 362.0, 1044.6, 384.0 | 998.9, 362.0, 1044.6, 384.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 18 | geo | 1044.6, 340.0, 1095.2, 362.0 | 1044.6, 340.0, 1095.2, 362.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 19 | geo | 1095.2, 318.0, 1150.5, 340.0 | 1095.2, 318.0, 1150.5, 340.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 20 | geo | 1150.5, 296.0, 1210.7, 318.0 | 1150.5, 296.0, 1210.7, 318.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 21 | geo | 1210.7, 274.0, 1275.6, 296.0 | 1210.7, 274.0, 1275.6, 296.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 22 | geo | 1275.6, 252.0, 1345.4, 274.0 | 1275.6, 252.0, 1345.4, 274.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | trace 23 | geo | 1345.4, 230.0, 1420.0, 252.0 | 1345.4, 230.0, 1420.0, 252.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 0 | c | 953.0, 753.0, 963.0, 763.0 | 953.0, 753.0, 963.0, 763.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 1 | c | 916.9, 731.0, 926.9, 741.0 | 916.9, 731.0, 926.9, 741.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 2 | c | 885.6, 709.0, 895.6, 719.0 | 885.6, 709.0, 895.6, 719.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 3 | c | 859.2, 687.0, 869.2, 697.0 | 859.2, 687.0, 869.2, 697.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 4 | c | 837.5, 665.0, 847.5, 675.0 | 837.5, 665.0, 847.5, 675.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 5 | c | 820.7, 643.0, 830.7, 653.0 | 820.7, 643.0, 830.7, 653.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 6 | c | 808.6, 621.0, 818.6, 631.0 | 808.6, 621.0, 818.6, 631.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 7 | c | 801.4, 599.0, 811.4, 609.0 | 801.4, 599.0, 811.4, 609.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 8 | c | 799.0, 577.0, 809.0, 587.0 | 799.0, 577.0, 809.0, 587.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 9 | c | 801.4, 555.0, 811.4, 565.0 | 801.4, 555.0, 811.4, 565.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 10 | c | 808.6, 533.0, 818.6, 543.0 | 808.6, 533.0, 818.6, 543.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 11 | c | 820.7, 511.0, 830.7, 521.0 | 820.7, 511.0, 830.7, 521.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 12 | c | 837.5, 489.0, 847.5, 499.0 | 837.5, 489.0, 847.5, 499.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 13 | c | 859.2, 467.0, 869.2, 477.0 | 859.2, 467.0, 869.2, 477.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 14 | c | 885.6, 445.0, 895.6, 455.0 | 885.6, 445.0, 895.6, 455.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 15 | c | 916.9, 423.0, 926.9, 433.0 | 916.9, 423.0, 926.9, 433.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 16 | c | 953.0, 401.0, 963.0, 411.0 | 953.0, 401.0, 963.0, 411.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 17 | c | 993.9, 379.0, 1003.9, 389.0 | 993.9, 379.0, 1003.9, 389.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 18 | c | 1039.6, 357.0, 1049.6, 367.0 | 1039.6, 357.0, 1049.6, 367.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 19 | c | 1090.2, 335.0, 1100.2, 345.0 | 1090.2, 335.0, 1100.2, 345.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 20 | c | 1145.5, 313.0, 1155.5, 323.0 | 1145.5, 313.0, 1155.5, 323.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 21 | c | 1205.7, 291.0, 1215.7, 301.0 | 1205.7, 291.0, 1215.7, 301.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 22 | c | 1270.6, 269.0, 1280.6, 279.0 | 1270.6, 269.0, 1280.6, 279.0 | 0.01 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 23 | c | 1340.4, 247.0, 1350.4, 257.0 | 1340.4, 247.0, 1350.4, 257.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | dot 24 | c | 1415.0, 225.0, 1425.0, 235.0 | 1415.0, 225.0, 1425.0, 235.0 | 0.00 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | least · 36.0 px (board 36) | type | 824.0, 568.6, 903.5, 595.6 | 824.0, 568.9, 903.6, 595.4 | 0.34 | 1 | yes |
| gauge | 17.40 | 8h 240.0 | (66 of the board's 74 boxes are on this page) |  |  |  |  |  | - |
| gauge | 19.60 | 8j 257.5 | column outline | geo | 760.0, 268.0, 934.0, 604.0 | 760.0, 268.0, 934.0, 604.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | column band foot edge | geo | 760.0, 520.0, 934.0, 520.0 | 760.0, 520.0, 934.0, 520.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | column band top edge | geo | 760.0, 352.0, 934.0, 352.0 | 760.0, 352.0, 934.0, 352.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | hatch (top end) | geo | 760.0, 268.0, 934.0, 352.0 | 760.0, 268.0, 934.0, 352.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | hatch (foot end) | geo | 760.0, 520.0, 934.0, 604.0 | 760.0, 520.0, 934.0, 604.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 0 | geo | 1071.2, 590.0, 1093.6, 604.0 | 1071.2, 590.0, 1093.6, 604.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 1 | geo | 1051.8, 576.0, 1071.2, 590.0 | 1051.8, 576.0, 1071.2, 590.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 2 | geo | 1035.4, 562.0, 1051.8, 576.0 | 1035.4, 562.0, 1051.8, 576.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 3 | geo | 1022.0, 548.0, 1035.4, 562.0 | 1022.0, 548.0, 1035.4, 562.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 4 | geo | 1011.5, 534.0, 1022.0, 548.0 | 1011.5, 534.0, 1022.0, 548.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 5 | geo | 1004.0, 520.0, 1011.5, 534.0 | 1004.0, 520.0, 1011.5, 534.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 6 | geo | 999.6, 506.0, 1004.0, 520.0 | 999.6, 506.0, 1004.0, 520.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 7 | geo | 998.1, 492.0, 999.6, 506.0 | 998.1, 492.0, 999.6, 506.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 8 | geo | 998.1, 478.0, 999.6, 492.0 | 998.1, 478.0, 999.6, 492.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 9 | geo | 999.6, 464.0, 1004.0, 478.0 | 999.6, 464.0, 1004.0, 478.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 10 | geo | 1004.0, 450.0, 1011.5, 464.0 | 1004.0, 450.0, 1011.5, 464.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 11 | geo | 1011.5, 436.0, 1022.0, 450.0 | 1011.5, 436.0, 1022.0, 450.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 12 | geo | 1022.0, 422.0, 1035.4, 436.0 | 1022.0, 422.0, 1035.4, 436.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 13 | geo | 1035.4, 408.0, 1051.8, 422.0 | 1035.4, 408.0, 1051.8, 422.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 14 | geo | 1051.8, 394.0, 1071.2, 408.0 | 1051.8, 394.0, 1071.2, 408.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 15 | geo | 1071.2, 380.0, 1093.6, 394.0 | 1071.2, 380.0, 1093.6, 394.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 16 | geo | 1093.6, 366.0, 1118.9, 380.0 | 1093.6, 366.0, 1118.9, 380.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 17 | geo | 1118.9, 352.0, 1147.3, 366.0 | 1118.9, 352.0, 1147.3, 366.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 18 | geo | 1147.3, 338.0, 1178.6, 352.0 | 1147.3, 338.0, 1178.6, 352.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 19 | geo | 1178.6, 324.0, 1212.9, 338.0 | 1178.6, 324.0, 1212.9, 338.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 20 | geo | 1212.9, 310.0, 1250.2, 324.0 | 1212.9, 310.0, 1250.2, 324.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 21 | geo | 1250.2, 296.0, 1290.5, 310.0 | 1250.2, 296.0, 1290.5, 310.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 22 | geo | 1290.5, 282.0, 1333.8, 296.0 | 1290.5, 282.0, 1333.8, 296.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | small trace 23 | geo | 1333.8, 268.0, 1380.0, 282.0 | 1333.8, 268.0, 1380.0, 282.0 | 0.00 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | least · 36.0 px (board 36) | type | 1018.1, 478.6, 1097.6, 505.6 | 1018.1, 478.9, 1097.6, 505.4 | 0.34 | 1 | yes |
| gauge | 19.60 | 8j 257.5 | (30 of the board's 48 boxes are on this page; tagged but not in this still: dot 0, dot 1, dot 2, dot 3, dot 4, dot 5, dot 6, dot 7, dot 8, dot 9, dot 10, dot 11, dot 12, dot 13, dot 14, dot 15, dot 16, dot 17, dot 18, dot 19, dot 20, dot 21, dot 22, dot 23, dot 24) |  |  |  |  |  | - |
| gauge | 5.40 | check | the bar's outline stroked inside its box: no ink above y 120 (its top edge's centre line less half the 2 px stroke; its right edge's top) |  | 120.00 | 120.00 | 0.00 | 0.05 | yes |
| gauge | 5.40 | check | and none below y 144 |  | 144.00 | 144.00 | 0.00 | 0.05 | yes |
| gauge | 5.40 | check | the fill at rest before the climb: 238 px (n 0) |  | 238.00 | 238.00 | 0.00 | 0.5 | yes |
| gauge | 6.10 | check | the climb at 0.10 s, n 0: the fill's end, its tick, the hairline and the newest dot on one x (the largest gap, px on screen) |  | 0.00 | 0.00 | 0.00 | 0.5 | yes |
| gauge | 6.10 | check | the hairline ends at the field's top line (the line n 24) |  | 229.98 | 229.98 | 0.00 | 0.6 | yes |
| gauge | 7.60 | check | the climb at 1.60 s, n 6: the fill's end, its tick, the hairline and the newest dot on one x (the largest gap, px on screen) |  | 0.00 | 0.00 | 0.00 | 0.5 | yes |
| gauge | 7.60 | check | the hairline ends at the field's top line (the line n 24) |  | 225.43 | 225.43 | 0.00 | 0.6 | yes |
| gauge | 8.40 | check | the climb at 2.40 s, n 8: the fill's end, its tick, the hairline and the newest dot on one x (the largest gap, px on screen) |  | 0.00 | 0.00 | 0.00 | 0.5 | yes |
| gauge | 8.40 | check | the hairline ends at the field's top line (the line n 24) |  | 222.91 | 222.91 | 0.00 | 0.6 | yes |
| gauge | 8.40 | check | the fill least while the note is on n 8 (2.40 s in: 84 px) |  | 84.00 | 84.00 | 0.00 | 0.5 | yes |
| gauge | 8.70 | check | the climb at 2.70 s, n 8: the fill's end, its tick, the hairline and the newest dot on one x (the largest gap, px on screen) |  | 0.00 | 0.00 | 0.00 | 0.5 | yes |
| gauge | 8.70 | check | the hairline ends at the field's top line (the line n 24) |  | 221.96 | 221.96 | 0.00 | 0.6 | yes |
| gauge | 8.70 | check | the fill least while the note is on n 8 (2.70 s in: 84 px) |  | 84.00 | 84.00 | 0.00 | 0.5 | yes |
| gauge | 10.10 | check | the climb at 4.10 s, n 14: the fill's end, its tick, the hairline and the newest dot on one x (the largest gap, px on screen) |  | 0.00 | 0.00 | 0.00 | 0.5 | yes |
| gauge | 10.10 | check | the hairline ends at the field's top line (the line n 24) |  | 217.55 | 217.55 | 0.00 | 0.6 | yes |
| gauge | 11.60 | check | the climb at 5.60 s, n 20: the fill's end, its tick, the hairline and the newest dot on one x (the largest gap, px on screen) |  | 0.00 | 0.00 | 0.00 | 0.5 | yes |
| gauge | 11.60 | check | the hairline ends at the field's top line (the line n 24) |  | 212.82 | 212.82 | 0.00 | 0.6 | yes |
| gauge | 12.60 | check | the climb at 6.60 s, n 24: the fill's end, its tick, the hairline and the newest dot on one x (the largest gap, px on screen) |  | 0.00 | 0.00 | 0.00 | 0.5 | yes |
| gauge | 12.60 | check | the hairline ends at the field's top line (the line n 24) |  | 209.66 | 209.66 | 0.00 | 0.6 | yes |
| gauge | 12.90 | check | the climb at 6.90 s, n 24: the fill's end, its tick, the hairline and the newest dot on one x (the largest gap, px on screen) |  | 0.00 | 0.00 | 0.00 | 0.5 | yes |
| gauge | 12.90 | check | the hairline ends at the field's top line (the line n 24) |  | 208.90 | 208.90 | 0.00 | 0.6 | yes |
| gauge | 12.90 | check | the note on n 24 by 6.5 s; the fill full (700 px) |  | 700.00 | 700.00 | 0.00 | 0.5 | yes |
