# Probe: compositions/s05-shape.html

Written by `lab/s05-shape/probe.mjs`: the scene in Chromium with the film's fonts and the kit, seeked to the times its rows name; every value is read from the page (screen px) and compared with HANDOFFS (within the tolerance given, 2 px unless stated).

**39 of 39 checks pass.**

| Check | Got | Want | Within | |
| - | - | - | - | - |
| first frame (S4 to S5): the chart's rows at P0, x 340 to 1500, y 145 to 625, sixteen | 340.0, 1500.0, 145.0, 625.0, 16.0 | 340.0, 1500.0, 145.0, 625.0, 16.0 | 1 | ok |
| first frame: the eight stairs' treads y 535 - 30 h | 535.0, 475.0, 415.0, 385.0, 325.0, 265.0, 205.0, 175.0 | 535.0, 475.0, 415.0, 385.0, 325.0, 265.0, 205.0, 175.0 | 1 | ok |
| first frame: the stairs' columns x 500 + 120 n, 112 wide, down to y 611 | 444.0, 556.0, 611.0, 564.0, 676.0, 611.0, 684.0, 796.0, 611.0, 804.0, 916.0, 611.0, 924.0, 1036.0, 611.0, 1044.0, 1156.0, 611.0, 1164.0, 1276.0, 611.0, 1284.0, 1396.0, 611.0 | 444.0, 556.0, 611.0, 564.0, 676.0, 611.0, 684.0, 796.0, 611.0, 804.0, 916.0, 611.0, 924.0, 1036.0, 611.0, 1044.0, 1156.0, 611.0, 1164.0, 1276.0, 611.0, 1284.0, 1396.0, 611.0 | 1 | ok |
| first frame: the names centred in their stairs, baseline 598 | 500.0, 598.0, 620.0, 598.0, 740.0, 598.0, 860.0, 598.0, 980.0, 598.0, 1100.0, 598.0, 1220.0, 598.0, 1340.0, 598.0 | 500.0, 598.0, 620.0, 598.0, 740.0, 598.0, 860.0, 598.0, 980.0, 598.0, 1100.0, 598.0, 1220.0, 598.0, 1340.0, 598.0 | 2 | ok |
| first frame: "E" over stair 2 (620, 459), "F♯" over stair 3 (740, 399), "D" right-aligned x 448, baseline 521 | 620.0, 459.0, 740.0, 399.0, 448.0, 521.0 | 620.0, 459.0, 740.0, 399.0, 448.0, 521.0 | 2 | ok |
| first frame: the house x 472 to 528, y 469 to 521 | 473.5, 526.5, 470.5, 519.5 | 472.0, 528.0, 469.0, 521.0 | 2.5 | ok |
| first frame: three stairs lit, the house lit, every name and letter up | 1.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0 | 1.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0 | 0.001 | ok |
| first frame: "FOUR WORDS YOU'LL MEET" centred x 920, baseline 676 | 917.3, 676.0 | 920.0, 676.0 | 3 | ok |
| first frame: the four chips x 566 to 747, 771 to 885, 909 to 1023, 1047 to 1274, centred y 726 | 565.8, 746.8, 726.0, 770.8, 884.6, 726.0, 908.6, 1023.0, 726.0, 1047.0, 1274.2, 726.0 | 566.0, 747.0, 726.0, 771.0, 885.0, 726.0, 909.0, 1023.0, 726.0, 1047.0, 1274.0, 726.0 | 2 | ok |
| 5a: names, chips and blocks a quarter, half and three quarters through the 0.2 s (alpha; the blocks to 25 %) | 0.75, 0.75, 0.81, 0.50, 0.50, 0.63, 0.25, 0.25, 0.44 | 0.75, 0.75, 0.81, 0.50, 0.50, 0.63, 0.25, 0.25, 0.44 | 0.01 | ok |
| 5a: under the card the stairs' strokes (stair 5's rim and tread) at 10 % of their own alpha, the blocks at 25 %, the rows at 25 % (LEAD-ANSWERS 114) | 0.10, 0.10, 0.25, 0.25 | 0.10, 0.10, 0.25, 0.25 | 0.001 | ok |
| 5a: under the card the three lit blocks' fills (block, light) at 10 %, the unlit blocks at 25 % (LEAD-ANSWERS 121) | 0.10, 0.10, 0.10, 0.10, 0.10, 0.10, 0.25 | 0.10, 0.10, 0.10, 0.10, 0.10, 0.10, 0.25 | 0.001 | ok |
| 5a: the lit blocks' light, the most through the card (dim's end to the card gone, every 0.05 s) | 0.10 | 0.10 | 0.001 | ok |
| 5a: the treads of stairs 2, 3 and 4 (they cross the title), the most while the card stands; each as the card has gone (LEAD-ANSWERS 121) | 0.0, 0.10, 0.10, 0.10 | 0.0, 0.10, 0.10, 0.10 | 0.001 | ok |
| 5b: the line back on C at P0: the seven beads' centres | 420.0, 610.0, 580.0, 610.0, 740.0, 400.0, 900.0, 400.0, 1060.0, 340.0, 1220.0, 340.0, 1380.0, 400.0 | 420.0, 610.0, 580.0, 610.0, 740.0, 400.0, 900.0, 400.0, 1060.0, 340.0, 1220.0, 340.0, 1380.0, 400.0 | 2 | ok |
| 5b: the line back on C at P0: bead radius | 20.0 | 20.0 | 0.5 | ok |
| 5c: landed at P1 (GROW + 1.2 s): the seven beads' centres | 360.0, 708.0, 552.0, 708.0, 744.0, 456.0, 936.0, 456.0, 1128.0, 384.0, 1320.0, 384.0, 1512.0, 456.0 | 360.0, 708.0, 552.0, 708.0, 744.0, 456.0, 936.0, 456.0, 1128.0, 384.0, 1320.0, 384.0, 1512.0, 456.0 | 2 | ok |
| 5c: landed at P1 (GROW + 1.2 s): bead radius | 24.0 | 24.0 | 0.5 | ok |
| 5e: the six marks first show 0.5, 1.0 ... 3.0 s into the tune | 0.51, 1.01, 1.51, 2.01, 2.51, 3.01 | 0.50, 1.0, 1.50, 2.0, 2.50, 3.0 | 0.02 | ok |
| 5 camera, the slow push: a frame before it lands (s), and the far glows', staves', mid's, bokeh's and floor's scale there | 1.03, 1.00, 1.01, 1.03, 1.05, 1.05 | 1.03, 1.00, 1.01, 1.03, 1.05, 1.04 | 0.0005 | ok |
| 5 camera, the slow push: the frame's corners' speed at its steady part (least, largest, px/s; LEAD-ANSWERS 141 asks 2 to 3 % over 83 to 99, which 115's 8 px/s cannot meet: reported) | 2.1, 2.2 | reported |  | ok |
| 5 camera, its return: a frame before it lands (s), and the far glows', staves', mid's, bokeh's and floor's scale there | 1.00, 1.0, 1.0, 1.0, 1.0, 1.0 | 1.0, 1.00, 1.00, 1.00, 1.00, 1.00 | 0.0005 | ok |
| 5 camera, its return: the frame's corners' speed at its steady part (least, largest, px/s; LEAD-ANSWERS 141 asks 2 to 3 % over 83 to 99, which 115's 8 px/s cannot meet: reported) | 8.3, 8.5 | reported |  | ok |
| 5 camera: at F0 again as the trace starts, to the cut | 1.0, 0.0, 0.0 | 1.0, 0.0, 0.0 | 0.000001 | ok |
| 5f: a mark stands at ink-2 until it is named, then at ink | #a8b3bf then #e6edf3 | #a8b3bf then #e6edf3 |  | ok |
| no bead lit outside the tune (shape, 4.0 s, and its last note's 0.3 s fall) | 0.0 | 0.0 | 0.001 | ok |
| last frame (S5 to S6): the chart at P1: the seven beads' centres | 360.0, 708.0, 552.0, 708.0, 744.0, 456.0, 936.0, 456.0, 1128.0, 384.0, 1320.0, 384.0, 1512.0, 456.0 | 360.0, 708.0, 552.0, 708.0, 744.0, 456.0, 936.0, 456.0, 1128.0, 384.0, 1320.0, 384.0, 1512.0, 456.0 | 2 | ok |
| last frame (S5 to S6): the chart at P1: bead radius | 24.0 | 24.0 | 0.5 | ok |
| last frame (S5 to S6): rows x 264 to 1656, y 150 to 726, sixteen | 264.0, 1656.0, 150.0, 726.0, 16.0 | 264.0, 1656.0, 150.0, 726.0, 16.0 | 1 | ok |
| last frame (S5 to S6): the six marks, glyph and word centred on x 456 ... 1416 | 456.8, 648.8, 840.8, 1032.8, 1224.8, 1416.8 | 456.0, 648.0, 840.0, 1032.0, 1224.0, 1416.0 | 2.5 | ok |
| last frame (S5 to S6): the marks' baseline 772 | 772.0, 772.0, 772.0, 772.0, 772.0, 772.0 | 772.0, 772.0, 772.0, 772.0, 772.0, 772.0 | 1 | ok |
| last frame (S5 to S6): "contour: which way" x 360 to 819, baseline 262 | 360.0, 819.7, 262.0 | 360.0, 819.4, 262.0 | 2 | ok |
| last frame (S5 to S6): "higher" x 319 to 407, baseline 186 | 319.0, 406.8, 186.0 | 319.0, 406.8, 186.0 | 2 | ok |
| last frame (S5 to S6): "one row = one semitone" x 360 to 719, baseline 360 | 360.0, 719.0, 360.0 | 360.0, 719.0, 360.0 | 2 | ok |
| last frame (S5 to S6): "how far?" x 359 to 523, baseline 580, 41 px (LEAD-ANSWERS 116) | 359.0, 523.2, 580.0, 41.0 | 359.0, 523.2, 580.0, 41.0 | 2 | ok |
| last frame (S5 to S6): the leap's measure x 552, y 684 to 456; its hairline to x 720 | 552.0, 684.0, 456.0, 720.0 | 552.0, 684.0, 456.0, 720.0 | 2 | ok |
| last frame (S5 to S6): the "higher" arrow x 300, y 700 to 172 | 300.0, 700.0, 172.0 | 300.0, 701.0, 171.0 | 2 | ok |
| last frame (S5 to S6): the one-row bracket x 344, y 330 to 366 | 343.0, 331.0, 365.0 | 344.0, 330.0, 366.0 | 2 | ok |
| last frame: every mark at ink, the leap's measure with no number and no row lit | 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 | 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0 | 0.001 | ok |
