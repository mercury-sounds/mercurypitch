# Probe: s12-recap

Written by `lab/s12-recap/probe.mjs` from `lab/s12-recap/probe-checks.js` (Chromium with the film's fonts; scenes loaded: s11-your-turn, s12-recap). Each row is a scene seeked to a scene time, a value read from the DOM in screen px after every layer's transform, and the HANDOFFS or board value it must match within the tolerance (2 px unless given).

**65 of 65 pass.**

| At | Check | Measured | Wanted | Tol | Pass |
| - | - | - | - | - | - |
| 0 | matched cut: thirteen rows each side; every row's fill and line box the same (worst edge, px) | 13 13; 0.40 | 13 13; <= 2 | 2 | yes |
| 0 | ... the rows on L.RECAP.FROM: x 1032 to 1800, y 150 to 524 | 1032.0, 1800.0, 150.0, 524.0 | 1032.0, 1800.0, 150.0, 524.0 | 2 | yes |
| 0 | ... the row lines' alpha, S11 last and S12 first (LEAD-ANSWERS 129 item 5: the same level) | 0.240 0.240 | equal | 2 | yes |
| 0 | ... the hosts' body boxes, S11 last and S12 first | {"merc":{"x0":30.5,"x1":189.5,"y0":648,"y1":840},"tavi":{"x0":1720.5,"x1":1879.5,"y0":648,"y1":840}} | {"merc":{"x0":30.5,"x1":189.5,"y0":648,"y1":840},"tavi":{"x0":1720.5,"x1":1879.5,"y0":648,"y1":840}} | the same | 2 | yes |
| 0 | ... nothing else on screen in S12 (kicker, question, lines at 0) | 0 0 | 0 0.000 | 2 | yes |
| 0.75 | 12a mid-glide: the rows on L.RECAP.rowsAt (top edge held at 150); LEAD-ANSWERS 141: the three lower rows fade in with the glide, so the grid runs on to the C row under the line drawing on it (its first bead's centre on the C row's centre, half a row over the grid's foot) | 671.0, 1704.5, 150.0, 649.0; 633.4 | 671.0, 1704.5, 150.0, (the foot); 633.4 | 2 | yes |
| 0.47 | 12a (141, item 4): the kicker lands on "Quick" and the line on C draws from the same word (443.12), riding the glide (0.8 s; the glide lands at 444.01) | 0.5, 0.5, 0.8, 1.3 | 443.1, 443.1, 0.8, 444.0 | 2 | yes |
| 1.4 | 12a: the recap chart, sixteen rows x 310 to 1609, y 150 to 687.6, as the glide lands (the line on it) | 16; 310.0, 1609.2, 150.0, 687.6 | 16; 310.0, 1609.2, 150.0, 687.6 | 2 | yes |
| 13.1 | 12b: bead 1 (399.6, 670.8), bead 7 (1474.8, 435.6); the copy from F sharp 201.6 higher | 399.6, 670.8, 1474.8, 435.6, 399.6, 469.2 | 399.6, 670.8, 1474.8, 435.6, 399.6, 469.2 | 2 | yes |
| 13.1 | "What stayed the same?" x 737 to 1184, baseline 116 | 737.2, 1184.7, 116.0 | 737, 1184, 116 | 2 | yes |
| 13.1 | ... its ring timer 16 px after its end, on its middle (y 96; r 24 since the kit pass) | 1224.7, 95.8 | 1222.8, 96.0 | 2 | yes |
| - | card 1's "0" (gold): centred x 489, baseline 587 | 489.0, 587.0 | 489.0, 587.0 | 2 | yes |
| - | card 1's "+7" (gold): centred x 668, baseline 469 | 668.0, 469.0 | 668.0, 469.0 | 2 | yes |
| - | card 1's "0" (gold): centred x 848, baseline 352 | 848.0, 352.0 | 848.0, 352.0 | 2 | yes |
| - | card 1's "+2" (gold): centred x 1027, baseline 318 | 1027.0, 318.0 | 1027.0, 318.0 | 2 | yes |
| - | card 1's "0" (gold): centred x 1206, baseline 285 | 1206.0, 285.0 | 1206.0, 285.0 | 2 | yes |
| - | card 1's "−2" (gold): centred x 1385, baseline 318 | 1385.0, 318.0 | 1385.0, 318.0 | 2 | yes |
| - | "the intervals": centred x 960, baseline 772 | 960.0, 772.0 | 960.0, 772.0 | 2 | yes |
| 28.51 | 12d at 3.0x: the pair, C (758, 670.8) and F (937.2, 502.8) mapped | 691.2, 736.0, 1228.8, 232.0 | 691.2, 736.0, 1228.8, 232.0 | 2 | yes |
| 28.51 | ... the measure from the C bead's top (648.4) to y 502.8 at x 758; its hairline to the F bead (914.8), mapped | 691.2, 668.8, 232.0, 1161.6 | 691.2, 668.8, 232.0, 1161.6 | 2 | yes |
| 28.51 | ... five cells, the gaps between them (px), the ticks drawn | 5; 2.00 2.00 2.00 2.00; 4 | 5; 2.00 x 4; 4 | 2 | yes |
| 28.51 | "a leap?": x 979, baseline 517 at 1x; at 1.4x size after the pushed F bead's edge (959.6, 502.8) | 1323.2, 251.9, 56.0 | 1323.2, 251.9, 56.0 | 2 | yes |
| 28.51 | ... its check 16 px after it (x 1125 to 1149), mapped | 1527.6, 1562.7 | 1527.6, 1561.2 | 2 | yes |
| 28.51 | "P4 · 5" right-aligned x 740, baseline 577; "like “Should auld”" x 740, 623; mapped | 658.0, 470.3, 658.0, 534.7, 67.2, 42.0 | 658.0, 470.3, 658.0, 534.7, 67.2, 42.0 | 2 | yes |
| 28.51 | 145: the scale; the pair's height over the frame's; F bead top - question ink foot; - ring timer foot; floor - C bead foot; type left; type right | 3.00 59.1 % 36.8, 45.0, 36.8, 326.7, 1562.7 | >= 1.8, about 60 %, each gap >= 12, type in 120 to 1800 | 2 | yes |
| 28.51 | ... the question is "A step or a leap?", and no tune line is drawn | 1 0 | 1.000 0 | 2 | yes |
| - | "2 intervals changed": x 340, baseline 250 | 340.0, 250.0 | 340.0, 250.0 | 2 | yes |
| - | "the sizes count too": x 340, baseline 316 | 340.0, 316.0 | 340.0, 316.0 | 2 | yes |
| - | the tune's "+7": centred x 668, baseline 748 | 668.0, 748.0 | 668.0, 748.0 | 2 | yes |
| - | the tune's "+2": centred x 1027, baseline 748 | 1027.0, 748.0 | 1027.0, 748.0 | 2 | yes |
| - | the swap's "+2": centred x 668, baseline 800 | 668.0, 800.0 | 668.0, 800.0 | 2 | yes |
| - | the swap's "+7": centred x 1027, baseline 800 | 1027.0, 800.0 | 1027.0, 800.0 | 2 | yes |
| 43.98 | ... the swap's dashed underline at y 810 | 810.0 | 810.0 | 2 | yes |
| 43.98 | ... the swapped beads 3 and 4 at (758, 603.6) and (937.2, 603.6); the tune's ghosts at (758, 435.6) and (937.2, 435.6) | 758.0, 603.6, 937.2, 603.6, 758.0, 435.6, 937.2, 435.6 | 758.0, 603.6, 937.2, 603.6, 758.0, 435.6, 937.2, 435.6 | 2 | yes |
| 43.98 | ... the question "Is this “Twinkle”?" up; the others gone | 0 0 1 | 0 0 1 | 2 | yes |
| 45.18 | 12g: in the first hop's air the recap is gone (chart, kicker, labels) | 0 0 0 | 0 0 0 | 2 | yes |
| 47.13 | ... Merc landed at (1290, 840), 300 (the renderer's root back at 0): body x 1210 to 1370, y 648 to 840 | 1210.5, 1369.5, 648.0, 840.0 | 1210.0, 1370.0, 648.0, 840.0 | 2 | yes |
| - | "Practise it.": x 170, baseline 150 | 170.0, 150.0 | 170.0, 150.0 | 2 | yes |
| - | "Interval Trainer": x 170, baseline 250 | 170.0, 250.0 | 170.0, 250.0 | 2 | yes |
| - | the sentence: x 226, baseline 338 | 226.0, 338.0 | 226.0, 338.0 | 2 | yes |
| - | "FREE": x 170, baseline 398 | 170.0, 398.0 | 170.0, 398.0 | 2 | yes |
| - | the address: x 170, baseline 458 | 170.0, 458.0 | 170.0, 458.0 | 2 | yes |
| - | "then tap Interval Trainer": x 170, baseline 594 | 170.0, 594.0 | 170.0, 594.0 | 2 | yes |
| 74.24 | the address to x 943; underlined at y 474 from "pitch" (x 616 to 943) | 943.4, 616.0, 943.0, 474.0 | 943, 616, 943, 474 | 2 | yes |
| 74.24 | its glyph x 170 to 210, y 318 to 346 | 170.0, 210.0, 318.0, 346.0 | 170, 210, 318, 346 | 2 | yes |
| 74.24 | the range note baselines 514, 548; the care lines 652 686 720, to x 870 or less | 514.0 548.0; 652.0 686.0 720.0; 870.8 | 514.0 548.0; 652.0 686.0 720.0; <= 870 | 2 | yes |
| - | the rest card's "Rest today" (141: 6 px lower): x 1064, baseline 250 | 1064.0, 250.0 | 1064.0, 250.0 | 2 | yes |
| - | the Leap card's eyebrow: x 1064, baseline 408 | 1064.0, 408.0 | 1064.0, 408.0 | 2 | yes |
| - | "Ear Lab’s Leap": x 1064, baseline 475 | 1064.0, 475.0 | 1064.0, 475.0 | 2 | yes |
| - | "two notes: name the interval": x 1112, baseline 530 | 1112.0, 530.0 | 1112.0, 530.0 | 2 | yes |
| 74.24 | panels (the 2 px stroke centred 1 px out): IT 129 to 1011, 95 to 749; rest 1033 to 1691, 95 to 357 (141: 6 px taller); Leap 373 to 621 | 129.0, 1011.0, 95.0, 749.0, 1033.0, 1691.0, 95.0, 357.0, 373.0, 621.0 | 129, 1011, 95, 749, 1033, 1691, 95, 357, 373, 621 | 2 | yes |
| 74.24 | the Leap card's glyph beads r 8 at (1072, 521) and (1090, 509) | 1072.0, 521.0, 1090.0, 509.0 | 1072.0, 521.0, 1090.0, 509.0 | 2 | yes |
| 74.24 | the Leap card's foot 8 px over Merc's keep-out (621 against 628) | 621.0 628.0 | 621.0 628.0 | 2 | yes |
| 75.52 | the drift landed: the Leap glyph at (1072, 507) and (1090, 495), where L.COLUMN.carry starts | 1072.0, 507.0, 1090.0, 495.0 | 1072.0, 507.0, 1090.0, 495.0 | 2 | yes |
| 16.53 | 12c (141, item 4; 145, item 3): the push starts as the second ring lands, on "second" (457.43; 136 had it on the second bead's fill, 460.86) | 485.8, 485.8 | 457.4, 457.4 | 2 | yes |
| 17.98 | 12c (item 3): two hollow rings on "first note" (456.60) and "second" (457.43), where the beads will be, pushed with the chart to 3.0x, their centre to (960, 484), landed 487.17 (x, y, r, alpha) | 691.2, 736.0, 63.5, 1.0, 1228.8, 232.0, 63.5, 1.0 | 691.2, 736.0, 63.4, 1.0, 1228.8, 232.0, 63.4, 1.0 | 2 | yes |
| 19.75 | ... the first fills on its onset: its ring gone, its bead in | 0 1 1 | 0 1 1 | 2 | yes |
| 31.75 | 12e (item 5): the chart back at its own place before Q3's first bead (s, dx, dy) | 1.1, -70.8, -163.6 | 1.1, -70.8, -163.6 | 2 | yes |
| 46.76 | 12h (item 6): the card whole on "Practise": every line in; the title, FREE and the tap line at ink-2 until said | 1 1 1 1 1 1 | 1 1 | rgb(168,179,191) rgb(168,179,191) rgb(168,179,191) | 1 x 6 | 1 1 | rgb(168,179,191) x 3 | 2 | yes |
| 48.59 | ... the title lit to ink as he says it | rgb(230,237,243) | rgb(230,237,243) | 2 | yes |
| 71 | 12k (item 8): "Ear Lab's Leap" lands on "Ear" (b51's second): alpha before, 0.2 s after | 540.24: 0 1 | 540.24: 0 1 | 2 | yes |
| 76.15 | 12k (131 item 1, 136 item 5): the carried beads at r 14 with their glow from card + 2.015 (545.39; r, halo) | 14.0, 1.0, 14.0, 1.0 | 14.0, 1.0, 14.0, 1.0 | 2 | yes |
| 76.69 | ... the column's rows: none before 514.60, then in (S13 takes them on): opacity before, rows at the last frame, row lines | 0 0.987 0.24 | 0 0.987 0.24 | 2 | yes |
| 76.69 | last frame: the two beads on L.COLUMN.carry at film time, at r 14 (131) (x, y, r) | 653.9, 731.6, 14.0, 659.2, 541.6, 14.0 | 653.9, 731.6, 14.0, 659.2, 541.6, 14.0 | 2 | yes |
| 76.69 | ... the cards gone | null none | none none | 2 | yes |
