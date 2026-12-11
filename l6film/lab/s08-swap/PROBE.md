# Probe: s08-swap

Written by `lab/s08-swap/probe.mjs` from `lab/s08-swap/probe-checks.js` (Chromium with the film's fonts; scenes loaded: s07-slide, s08-swap, s09-names). Each row is a scene seeked to a scene time, a value read from the DOM in screen px after every layer's transform, and the HANDOFFS or board value it must match within the tolerance (2 px unless given).

**103 of 103 pass.**

| At | Check | Measured | Wanted | Tol | Pass |
| - | - | - | - | - | - |
| 0 | frame 0: the chart at P7, the line on C (360, 550) to (1320, 340): worst centre error (px) | 0 | 0 | 0.05 | yes |
| 0 | ... its radius 20; the rows x 280 to 1440, y 145 to 655 (seventeen) | 20.0; 280.0, 1440.0, 145.0, 655.0 | 20.0; 280.0, 1440.0, 145.0, 655.0 | 2 | yes |
| 0 | ... the three strips at 48 px: letters baseline 713, names 767, numbers 814; under each bead (x 360 + 160 i), each gap half a column on | 713.0, 767.0, 814.0, 48.0; 360.0, 1320.0, 440.0, 1240.0 | 713.0, 767.0, 814.0, 48.0; 360.0, 1320.0, 440.0, 1240.0 | 2 | yes |
| 0 | ... the letters C C G G A A G, the names do do so so la la so, the numbers 0 +7 0 +2 0 −2, all ink | C C G G A A G | do do so so la la so | 0 +7 0 +2 0 −2 | #e6edf3 | C C G G A A G | do do so so la la so | 0 +7 0 +2 0 −2 0 | #e6edf3 | 2 | yes |
| 0 | ... the names switch x 1456 to 1614 (outline 1.5 px outside), y 669 to 777, its shared edge on y 723; "Do-re-mi" lit | 1456.0, 1614.1, 669.1, 777.1, 723.1 #a8b3bf #e6edf3 | 1456.0, 1614.0, 669.0, 777.0, 723.0 #a8b3bf #e6edf3 | 2 | yes |
| 0 | ... the chip "transpose" x 1456 to 1620, centred y 250; its definition baselines 318 and 358; "the names move" 430 and 470 | 1456.0, 1619.8, 318.0, 358.0, 430.0, 470.0 | 1456, 1620, 318, 358, 430, 470 | 2 | yes |
| 0 | ... the hosts at Small: Merc x 36 to 164, Tavi x 1756 to 1884, y 686 to 840 | 36.4, 163.6, 1756.4, 1883.6, 686.4, 840.0 | 36.4, 163.6, 1756.4, 1883.6, 686.4, 840.0 | 2 | yes |
| 0 | ... no kicker, no ghost, no copy, no bead lit, the card not in | 0 0 0 0 0 | 0.000 0 0 0 0.000 | 2 | yes |
| 0 | cut s07-slide to s08-swap (act4, group B to C; s07-slide as it stands): marks on screen in s07-slide's last state and s08-swap's first, the same on both sides | 89 of 89 and 89; only before 0, only after 0 | 89 of 89 and 89; only before 0, only after 0 | 2 | yes |
| 0 | ... the room's layers (far, under, mid, near transforms) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | 2 | yes |
| 0.4 | 8a: by act4 + 0.2 the line and its beads at 10 % and the rows at 25 % (LEAD-ANSWERS 114); chapter 3's strips and labels hidden (alpha) | 0.1 0.25 0 0 0 0 0 | 0.1 0.25 0 0 0 0 0 | 2 | yes |
| 1.37 | ... the card "04 Is it the ups and downs?" in, no wider than 1680 px | 04 Is it the ups and downs? 1 1478 | 04 Is it the ups and downs? 1 <= 1680 | 2 | yes |
| 1.2 | ... LEAD-ANSWERS 121: what the card's swept ink box cuts to 0 under the card (stretches numbered from 1, beads from 1) | C: stretches 2 3 4 6, beads 2 3 4 7 | C: stretches 2 3 4 6, beads 2 3 4 7 | 2 | yes |
| 0.4 | ... at 0.4 s, LEAD-ANSWERS 121: the strokes under the card's ink (number and title), and their highest level over the ground; the strokes elsewhere still painted, and theirs | 17 at 0.0; 8 at 18.6 | under: 0.0 | 2 | yes |
| 1.2 | ... at 1.2 s, LEAD-ANSWERS 121: the strokes under the card's ink (number and title), and their highest level over the ground; the strokes elsewhere still painted, and theirs | 12 at 0.0; 8 at 18.6 | under: 0.0 | 2 | yes |
| 2 | ... at 2.0 s, LEAD-ANSWERS 121: the strokes under the card's ink (number and title), and their highest level over the ground; the strokes elsewhere still painted, and theirs | 18 at 0.0; 8 at 33.0 | under: 0.0 | 2 | yes |
| 3.39 | 8b: settled at P8: the line on C (360, 640) to (1320, 430): worst centre error (px) | 0 | 0 | 0.05 | yes |
| 3.39 | ... sixteen rows x 280 to 1440, y 175 to 655; the line at full; the card out | 280.0, 1440.0, 175.0, 655.0 1 0 | 280.0, 1440.0, 175.0, 655.0 1 0 | 2 | yes |
| 3.39 | ... the six numbers back at baseline 758, 48 px, under each gap (x 440 to 1240), their layer at rest | 758.0, 48.0, 440.0, 1240.0 1 | 758.0, 48.0, 440.0, 1240.0 1 | 2 | yes |
| 2.89 | ... mid-move they ride half of the 56 px (baseline 786), hidden until the last 0.4 s | 786.0 0 | 786.0 0 | 2 | yes |
| 4.06 | ... on "downs" the six marks at baseline 702, 36 px: same up same up same down; mark 1 from x 381 (its glyph) to 499 | same up same up same down; 702.0, 36.0, 382.5, 499.0 | same up same up same down; 702.0, 36.0, 381.0, 499.0 | 2 | yes |
| 4.53 | ... on "remember" a light runs along the line (the run's alpha, its place along the line) | 1 0.4100 | 1, mid-line | 2 | yes |
| 5.65 | ... on "contour?" the trace runs along the line (its dash share of the length at half way) | 0.5000 2 | 0.5000 2 | 2 | yes |
| 7.27 | 8c: on "that." the marks' strip brightens once: a band the rows' width (x 280 to 1440) round the marks (y 672 to 712), under the beads' feet (660); gone before the copy draws | 1 280.0, 1440.0, 672.3, 712.3 0.10 | 1 280.0, 1440.0, 672.3, 712.3 >= 0 | 2 | yes |
| 13.76 | 8c (call 126): as they cross, the "+2" copy runs 20 px under the "+7" (their baselines), its ink 12 px or more over the floor (840) | 808.0, 827.9, 12.1 | 808.0, 828.0, >= 12 | 2 | yes |
| 14.51 | 8c: the copy's two dashed beads at (680, 580) and (840, 580), r 19 centre line (20 with its 3 px stroke) | 680.0, 580.0, 840.0, 580.0, 19.0 | 680.0, 580.0, 840.0, 580.0, 20.5 | 2 | yes |
| 14.51 | ... dashed rings r 30 round beads 1, 2, 5, 6 and 7 (worst centre error against the tune's beads; their radius) | 0.00 30.0 | 0.00 30.0 | 2 | yes |
| 14.51 | ... its "?" x 1366, baseline 452, 64 px, ink-2 | 1366.0, 452.0, 64.0 #a8b3bf | 1366.0, 452.0, 64.0 #a8b3bf | 2 | yes |
| 14.51 | ... "every up and down the same" x 300 to 759, baseline 240; "5 of 7 notes the same" to x 644, baseline 295 (36 px) | 300.0, 759.3, 240.0, 643.6, 295.0, 36.0 | 300, 759, 240, 644, 295, 36 | 2 | yes |
| 14.51 | ... the swap's "+2" under the tune's +7 (x 600) and "+7" under its +2 (x 920), baseline 808, 48 px, ink-2, each over a dashed underline at y 818, 56 px wide | +2 +7 600.0, 920.0, 808.0, 48.0, 818.0, 55.0 rgb(168,179,191) | +2 +7 600.0, 920.0, 808.0, 48.0, 818.0, 56 #a8b3bf | 2 | yes |
| 9.16 | ... on "every" the six marks pulse in a run, 0.08 s apart: each at its own peak (1.06 about its centre: local, LEAD-ANSWERS 99's fix; the board has 1.08) | 1.0600 1.0600 1.0600 1.0600 1.0600 1.0600 | 1.0600 1.0600 1.0600 1.0600 1.0600 1.0600 | 2 | yes |
| 10.99 | ... on "five" the five rings light one after another, 0.1 s apart: each at ink and 4.5 px at its own peak, none scaled; the two dashed beads as they were | ink/4.50/1 ink/4.50/1 ink/4.50/1 ink/4.50/1 ink/4.50/1 | #a8b3bf #a8b3bf | ink/4.50/1 ink/4.50/1 ink/4.50/1 ink/4.50/1 ink/4.50/1 | #a8b3bf #a8b3bf | 2 | yes |
| 11.87 | ... on "seven" a light runs along the copy's seven notes (the run's alpha) | 1 | 1 | 2 | yes |
| 13.19 | ... on "two" the copy's two rises (stretches 2 and 4) at ink and 6 px, still dashed; the other four as they were | ink-2/3.00/10 8 ink/6.00/10 8 ink-2/3.00/10 8 ink/6.00/10 8 ink-2/3.00/10 8 ink-2/3.00/10 8 | ink-2/3.00/10 8 ink/6.00/10 8 ink-2/3.00/10 8 ink/6.00/10 8 ink-2/3.00/10 8 ink-2/3.00/10 8 | 2 | yes |
| 16.23 | 8d: on "tune," the tune's line glows and a light runs along it; the copy not | true 1 0 | true 1 0 | 2 | yes |
| 17.21 | ... on "swap." the copy glows (its dashes at ink) and a light runs along it; the tune's line not | rgb(230,237,243) 1 0 | rgb(230,237,243) 1 0 | 2 | yes |
| 20.39 | 8d: the question x 960 to 1261, baseline 84 (36 px; LEAD-ANSWERS 141: 124 px higher and 100 px right of call 126's, for F-gap) | 960.0, 1261.8, 84.0, 36.0 | 960, 1261, 84, 36 | 2 | yes |
| 20.39 | ... pill "Yes" x 960 to 1424, pill "No" x 1479 to 1770 (55 px after it; 39 px wider than its words, the tick's room: 141), both centred y 131, 56 high; the ring timer (r 24) at (1810, 131) | 960.0, 1423.7, 1478.7, 1769.6, 131.0, 56.0, 1809.6, 131.0 | 960, 1424, 1479, 1770, 131, 56, 1810, 131 | 2 | yes |
| 20.39 | ... in the pause: no bead lit, the ring half round, nothing moving but the ring | 0 0.5000 1 | 0 0.5000 1 | 2 | yes |
| 20.39 | ... the landings: the question, pill 1, pill 2 (s apart) | 0.46 0.45 | 0.46 0.45 | 2 | yes |
| 30.34 | 8f: the push lands as the sound ends on F-swap, 1.08 about world (860, 820) (LEAD-ANSWERS 115): s, ox, oy | 1.08 -68.8 -65.6 | 1.08 -68.8 -65.6 | 2 | yes |
| 30.34 | ... there the rows stand x 233.6 to 1486.4, y 123.4 to 641.8 | 233.6, 1486.4, 123.4, 641.8 | 233.6, 1486.4, 123.4, 641.8 | 2 | yes |
| 30.34 | ... the frame's four corners travel, over the push (px a second: top left, top right, bottom left, bottom right) | 11.1 12.5 8.4 10.2 | each over 8 | 2 | yes |
| 30.34 | ... the strips' foot holds: the swap's underline at y 818 at F0 stands at (within 1 px) | 817.84 | 818 | 1 | yes |
| 30.34 | ... world type enlarged 1.08: the numbers 51.8 px, the marks 38.9 px; their layers rastered at 1.27, for the push in 8h (calls 124, 126), so scaled 1.08 / 1.27 | 51.8, 38.9 x 0.8504 0.8504 | 51.8, 38.9 x 0.8504 0.8504 | 2 | yes |
| 30.34 | ... bead 5's ring top has risen from y 340 to 301.6: its stroke's outer edge (4.5 units while lit, 4.9 px) px under the kind line's place (its lowest ink, y 202; LEAD-ANSWERS 141) | 301.6 97.2 | 301.6 97.2 | 2 | yes |
| 30.34 | ... call 126: the two evidence labels at 60 %; the swap's "+2" and "+7", what is compared, at full and ink-2 (alphas; fills) | 0.6, 0.6, 1.0, 1.0 rgb(168,179,191) rgb(168,179,191) | 0.6, 0.6, 1.0, 1.0 rgb(168,179,191) rgb(168,179,191) | 2 | yes |
| 30.34 | ... call 126: "every up and down the same" ends this far (px) left of the Yes pill's outline (v2.1: 40) | 207.8 | >= 90 | 2 | yes |
| 30.34 | ... the predict, frame-fixed, has not moved: the question, the pills | 960.0, 84.0, 960.0, 1769.6 translate3d(0px, 0px, 0px) translate3d(0px, 0px, 0px) translate3d(0px, 0px, 0px) | 960.0, 84.0, 960.0, 1769.6 and three layers at translate3d(0px, 0px, 0px) | 2 | yes |
| 30.34 | ... the hosts, screen space, have not moved | 36.4, 163.6, 1756.4, 1883.6, 686.4, 840.0 | 36.4, 163.6, 1756.4, 1883.6, 686.4, 840.0 | 2 | yes |
| 30.34 | ... the layers part: a mark at the frame's top left corner travels (px) on the far, mid and near layers (slow push: far 0, near 2.5 times the chart) | 0.0, 95.1, 237.7 | 0.0, 95.1, 237.7 | 2 | yes |
| 21.74 | ... it never stands still: the least travel of the chart's corner in any 0.5 s of the push (px; the kit's 6 % pushes, 3.4: BUILD-GUIDE § Motion) | 4.01 | > 3.4 | 2 | yes |
| 21.74 | ... the room's light does not change through it (bokeh 0.2, staves 0.25 mid-push) | 0.20 0.25 | 0.20 0.25 | 2 | yes |
| 22.99 | ... the tune sung: its bead 3 lit blue, full; the copy at 40 %; the tune's strokes at full | 1 0.4 1 | 1 0.4 1 | 2 | yes |
| 27.59 | ... the swap sung: its own bead 3 fills blue inside its dashes; the tune's line and its two unshared beads at 40 %; the copy at full; the five shared beads at full | 1 0.4 0.4 1 1 | 1 0.4 0.4 1 1 | 2 | yes |
| 28.59 | ... a shared note sounding (bead 5): the tune's bead lit blue, its dashed ring at ink | 1 rgb(230,237,243) | 1 rgb(230,237,243) | 2 | yes |
| 25.89 | ... the two lines trade places in the sound's 0.6 s of quiet (s after the tune ends; s before the swap starts) | 0.1, 0.2 | 0.1, 0.1 | 2 | yes |
| 32.14 | 8g: on b22 the camera goes on in from F-swap, no pull: it lands on F-gap (s, ox, oy); it starts on b22 (s after the sound) and runs at most 1.8 s, landed 0.05 s before "rise" (148; s) | 1.3, -216.0, -213.3; 0.4, 1.445, 0.050 | 1.3, -216.0, -213.3; 0.4, <= 1.8, 0.050 | 2 | yes |
| 30.68 | ... it starts where the slow zoom left the frame (s, ox, oy at b22, F-swap) | 1.1, -68.8, -65.6 | 1.1, -68.8, -65.6 | 2 | yes |
| 32.14 | ... the layers part at the turn's rates (132): at F-gap the glows 1.04, the staves 1.135, the bokeh and dust 1.432, the floor 1.405 about its horizon (y 840 holds), the chart 1.27 | 1.0, 1.1, 1.4, 1.4, 1.4 840.0 | 1.0, 1.1, 1.4, 1.4, 1.4 840.0 | 2 | yes |
| 32.14 | ... the frame's corners at their fastest through the push (px a second, the world under each corner, in screen px: top left, top right, bottom left, bottom right) | 360 458 273 394 | each over 8 | 2 | yes |
| 35.88 | ... the answer (141, item 1): the tick inside the No pill, its ink at x 1503 to 1530 (geometry 1505 to 1528, 4 px stroke): 25 px inside the outline, 12 px or more from the words; obsidian | 1502.7, 1529.7, 25.0, 12.0 #0d1117 | 1503, 1530, 25, >= 12 #0d1117 | 2 | yes |
| 35.88 | ... the No pill filled: its box ink at full, its words obsidian; the Yes pill at 50 % (its layer) | rgb(230,237,243) 1.000 rgb(13,17,23) 0.50 | rgb(230,237,243) 1.000 rgb(13,17,23) 0.50 | 2 | yes |
| 35.88 | ... the kind line x 984 to 1436, baseline 195, Outfit 500 30, ink-2, under the Yes pill | 984.0, 1435.6, 195.0, 30.0 500 #a8b3bf | 984, 1436, 195, 30 500 #a8b3bf | 2 | yes |
| 35.88 | ... at F-gap, the dashed rings round beads 5 and 6 (their stroke's outer edge, 1.9 px) under the kind line's lowest ink: px | 14.6, 14.6 | >= 12 | 2 | yes |
| 35.88 | ... the swap's two numbers lit to ink as each was said | rgb(230,237,243) rgb(230,237,243) | rgb(230,237,243) rgb(230,237,243) | 2 | yes |
| 38.46 | ... on "so" a light runs along the copy ("and so did the tune"); gone 0.05 s or more before the predict leaves, its run 0.4 s or more (148; its run, s to spare) | 1 0.62 0.05 | 1 >= 0.40 >= 0.05 | 2 | yes |
| 36.68 | ... "2 intervals changed" at world x 300 to 688, baseline 360, 44 px: at F-gap (141) x 165 to 658, baseline 244, 55.9 px | 165.0, 657.5, 243.9, 55.9 | 165, 658, 244, 55.9 | 2 | yes |
| 38.97 | ... the predict leaves up fast in turn: the rise (px) of the question, pill 1, pill 2 and the kind line 0.15 s in, each in its own composited layer | 1.0, 0.4, 0.1, 0.0 | falling, top first | 2 | yes |
| 39.27 | ... gone 0.4 s after it starts (alphas) | 0 0 0 0 | 0 0 0 0 | 2 | yes |
| 39.44 | 8h: before the sound the tune's own strokes are its ghost (chrome line 0, ghost 1; beads 3 and 4 rings) and its numbers ink-2; the five shared beads chrome, at full | 0 1 0 1 0 rgb(168,179,191) 1 | 0 1 0 1 0 rgb(168,179,191) 1 | 2 | yes |
| 40.59 | ... as its first rise sounds "+2" at the peak of its pulse (1.08 about its left baseline), the tune's "+7" over it 12 px or more away | 1.0800 15.5 | 1.0800 >= 12 | 2 | yes |
| 40.59 | ... and that stretch at ink, dashed; its own bead 3 filling blue | rgb(215,223,230) true | rgb(230,237,243) true | 2 | yes |
| 41.59 | ... as its second sounds, "+7" at 1.08 | 1.0800 | 1.0800 | 2 | yes |
| 43.44 | 8h at F-gap (call 126): 1.27 about world (800, 790); "every up and down the same" from x 165, its ink top inside the 54 px action-safe margin | 1.3, 165.0, 57.2 | 1.3, 165.0, >= 54 | 2 | yes |
| 44.05 | 8i: by o10 + 0.3 the copy, its numbers, the six numbers, the marks, the three labels and the "?" are gone, and the line is back at full | 0 0 0 0 0 0 0 0 | 1 1 | 0 0 0 0 0 0 0 0 | 1 1 | 2 | yes |
| 44.07 | ... the replay, C to F sharp: rigid over every 1/60 s (worst change of a bead's offset from bead 1, px), no bead lit | 0.000 0 | 0.000 0 | 2 | yes |
| 44.86 | ... landed six rows up (180 px): worst centre error against the line on F sharp at P8; the ghost left on C | 0.00 0.00 1 | 0.00 0.00 1 | 2 | yes |
| 44.86 | ... quick and silent: 0.8 s from "changing", landed before "kept" (s) | 0.8, 0.4 | 0.8, >= 0 | 2 | yes |
| 46.19 | ... the chart shrunk once into miniature 1: its sixteen rows at 0.33 (call 124), x 1180 to 1562.8, y 138.5 to 296.9 | 1180.0, 1562.8, 138.5, 296.9 | 1180.0, 1562.8, 138.5, 296.9 | 2 | yes |
| 46.19 | ... row 1 lands as it arrives: "Change every note, keep the intervals:" x 300, baseline 226 (36 px); "still “Twinkle”" baseline 285 (serif italic 48; call 124) | 300.0, 226.0, 36.0, 300.0, 285.0, 48.0 | 300, 226, 36, 300, 285, 48 | 2 | yes |
| 46.51 | ... miniature 2 is built in place: at the drop's start its line on C lies on miniature 1's ghost (worst centre error, px) | 0 | 0 | 0.05 | yes |
| 47.68 | ... dropped 125.05 px: its ten rows y 323 to 422, x 1180 to 1562.8 (call 124); the dashed copy drawn over it | 1180.0, 1562.8, 323.0, 422.0 1 | 1180, 1562.8, 323, 422 1 | 2 | yes |
| 50.93 | ... row 2: baselines 356 and 415; row 3 "not a list of notes" Outfit 600 40, baseline 489, to x 606, ink-2, dashed under at y 501, with its "?" (call 124) | 356.0, 415.0, 489.0, 606.4, 40.0, 501.0 rgb(168,179,191) 1 | 356, 415, 489, 606, 40, 501 rgb(168,179,191) 1 | 2 | yes |
| 50.33 | ... rows 1, 2 and 3 land this far apart (s) | 2.3, 2.1 | >= 0.4 each | 2 | yes |
| 52.76 | 8j: on "Right." her line is ink, its underline gone, its "?" a check at x 622 to 646 | rgb(230,237,243) 0 0 622.4, 647.5 | rgb(230,237,243) 0 0 622, 646 | 2 | yes |
| 54.63 | ... row 4 follows his words: the belief "a tune is a list of notes" in on "list", its name not yet, its underline not yet (alphas; the underline's drawn share) | 1 0 0.00 | 1 0 0.00 | 2 | yes |
| 54.65 | ... the belief, "COMMON MIX-UP", "on a piano" land this far apart (s); the underline draws from "mix-up:" over 1.0 s | 0.66 1.78; 0.46 1 | >= 0.40 each | 2 | yes |
| 58.06 | ... "on a piano:" at ink, "a row of keys to press" at ink-2 until said; no key lit | #e6edf3 rgb(168,179,191) 0 | #e6edf3 rgb(168,179,191) 0 | 2 | yes |
| 58.41 | ... on "row" a light runs along the row of keys (a key's light at 0.45 of a press, 0.06 s apart) and the words light | 0.44 0.45 0.45 0.36 0.18 0.00 0.00 0.00 rgb(230,237,243) | falling left to right; rgb(230,237,243) | 2 | yes |
| 59.33 | ... row 4: "COMMON MIX-UP" baseline 555 (mono 30); "a tune is a list of notes" 598, ink-2, dashed under at y 610 to x 654; "on a piano: ..." 651 (32 px; calls 124, 126: 14 px higher) | 555.0, 30.0, 598.0, 610.0, 654.4, 651.0, 32.0 rgb(168,179,191) | 555, 30, 598, 610, 654, 651, 32 rgb(168,179,191) | 2 | yes |
| 59.33 | ... call 126: row 3's ink to row 4's caps (px; 43 once its underline has gone, 277.31); its underline (y 501, 3 px) to row 4's caps | 42.0, 29.5 | 43.4 within 2 (the DOM ink reads 1.4 under the board model), 30.3 | 2 | yes |
| 59.33 | ... the keys as a piano (calls 124, 126): eight white keys butted, ink x 1180 to 1500, y 588 to 658 (their 2 px strokes centred 1 px inside: 1181 to 1499, 589 to 657), five black keys, no names; the light along the row gone before the presses | 1181.0, 1499.0, 589.0, 657.0 8 5 0.00 0 | 1181, 1499, 589, 657 8 5 0.00 0 | 2 | yes |
| 59.69 | ... on "keys" the presses run in the tune's order (keys 0 0 4 4 5 5 4, 0.1 s apart): 0.35 s in, keys 0 and 4 lit, 5 not yet | 10001000 | 10001000 | 2 | yes |
| 62.78 | 8k: "THE BETTER IDEA" baseline 723; "a tune is a pattern of intervals" serif italic 72, baseline 790, to x 1078; its descenders 12 px or more over the floor (828) | 723.0, 790.0, 72.0, 1078.9, 805.0 | 723, 790, 72, 1078, <= 828 | 2 | yes |
| 63.05 | ... the sentence lands at ink-2 and lights part by part as it is said: before "pattern" ("a tune", "is a pattern", "of intervals") | ink ink-2 ink-2 | ink ink-2 ink-2 | 2 | yes |
| 63.99 | ... after "intervals," | ink ink ink | ink ink ink | 2 | yes |
| 65.21 | ... on "start" a light runs along the line on C in miniature 1 (its stretches at ink, left first), the line on F sharp not yet | 111100 000000 | 111100 000000 | 2 | yes |
| 65.51 | ... 0.3 s later along the line on F sharp | 000011 111100 | 000011 111100 | 2 | yes |
| 66.94 | last frame: every row of the card at full, the keys dark, no stretch lit | 1 1 1 1 1 1 1 1 1 1 | 0 | 000000 000000 | 1 1 1 1 1 1 1 1 1 1 | 0 | 000000 000000 | 2 | yes |
| 66.94 | cut s08-swap to s09-names (act5: the mix-up card, complete): marks on screen in S8's last state and S9's first, the same on both sides | 146 of 146 and 146; only before 0, only after 0 | 146 of 146 and 146; only before 0, only after 0 | 2 | yes |
| 66.94 | ... the hosts' boxes on the two sides, to the hundredth (px apart) | 0.01 | 0 | 0.1 | yes |
| 66.94 | ... the room's layers (far, under, mid, near transforms) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | 2 | yes |
