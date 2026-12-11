# Probe: s10-sing

Written by `lab/s10-sing/probe.mjs` from `lab/s10-sing/probe-checks.js` (Chromium with the film's fonts; scenes loaded: s09-names, s10-sing). Each row is a scene seeked to a scene time, a value read from the DOM in screen px after every layer's transform, and the HANDOFFS or board value it must match within the tolerance (2 px unless given).

**43 of 43 pass.**

| At | Check | Measured | Wanted | Tol | Pass |
| - | - | - | - | - | - |
| 0 | cut s09-names to s10-sing (the chart at P5c, thirteen rows, the octave's pair, its measure (ticks only) and labels; the board, three rows): marks on screen in s09-names's last state and s10-sing's first, the same on both sides | 86 of 86 and 86; only before 0, only after 0 | 86 of 86 and 86; only before 0, only after 0 | 2 | yes |
| 0 | ... the room's layers (far, under, mid, near transforms) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | matrix(1, 0, 0, 1, 0, 0) | 2 | yes |
| 0 | frame 0: the rows (the guide's, on the chart's P5c rects) x 380 to 1660, y 110 to 500 | 380.0, 1660.0, 110.0, 500.0 | 380.0, 1660.0, 110.0, 500.0 | 2 | yes |
| 0 | ... the octave's beads at (940, 485) and (1100, 125); its measure at full; A3 and A4 at full; the board open, its words at full | 940.0, 485.0, 1100.0, 125.0 1 1 1 1 | 940.0, 485.0, 1100.0, 125.0 1 1 1 1 | 2 | yes |
| 0.4 | 10a: by sing + 0.2 the rows' fills at 25 %, their 1 px lines at 24 % (129.1), the board's words and the octave's labels hidden; the strokes at 10 %, or 0 where they cross the title's ink (beads A3 A4, measure, panel cut?) | 0.25 0.240 0 0 0 0.1 cuts true false true true | 0.25 0.240 0 0 0 0.1 cuts ... | 2 | yes |
| 0.15 | 10a, 10b (129.1): 276 frames (1/60 s) from 353.90 to 358.50: the rows' lines' least alpha from 353.99 to 358.45 (2.0:1 at 0.24); the least of the card's and the title's alpha from the card in to the title landed (no empty frame), and where | 0.240 / 0.100 at 356.285 | >= 0.22 / > 0.05 | 2 | yes |
| 2.63 | ... the handover, frame by frame | 356.218: card 0.518 title 0.000 | - | 2 | yes |
| 2.63 | ... the handover, frame by frame | 356.235: card 0.408 title 0.000 | - | 2 | yes |
| 2.63 | ... the handover, frame by frame | 356.252: card 0.280 title 0.000 | - | 2 | yes |
| 2.63 | ... the handover, frame by frame | 356.268: card 0.133 title 0.017 | - | 2 | yes |
| 2.63 | ... the handover, frame by frame | 356.285: card 0.000 title 0.100 | - | 2 | yes |
| 2.63 | ... the handover, frame by frame | 356.302: card 0.000 title 0.183 | - | 2 | yes |
| 2.63 | ... the handover, frame by frame | 356.318: card 0.000 title 0.267 | - | 2 | yes |
| 1.37 | ... the card "Sing it" (no numeral) in, 170 px | null Sing it 1 170px | null Sing it 1 170px | 2 | yes |
| 2.93 | 10b: the wipe: the rows x 807 to 1660; the board and the octave gone | 807.0, 1660.0, 110.0, 500.0 0 0 | 807.0, 1660.0, 110.0, 500.0 0 0 | 2 | yes |
| 2.93 | ... "Your turn." serif italic 96, x 260 to 621, y 131 to 201 (ink) | 260.0, 621.2, 130.0, 201.0 | 260, 621, 131, 201 | 2 | yes |
| 5.22 | ... the glide landed: the guide x 1000 to 1640, y 200 to 512 | 1000.0, 1640.0, 200.0, 512.0 | 1000.0, 1640.0, 200.0, 512.0 | 2 | yes |
| 5.22 | ... the six names right-aligned x 986 / 920, baseline = row centre + 16.9, at ink-2: worst error (px), fill | 0.02 rgb(168,179,191) | 0.00 rgb(168,179,191) | 2 | yes |
| 5.97 | ... "Nothing listens" 30 px, x 1000, baseline 645 | 1000.0, 645.0, 30.0 | 1000.0, 645.0, 30.0 | 2 | yes |
| 12.47 | 10d: the small doctor lines' first baseline after they land, after the ways, after the level, after the stop line (491, 526, 572, 649: no hole) | 491.0, 526.0, 572.0, 649.0 | 491.0, 526.0, 572.0, 649.0 | 2 | yes |
| 12.47 | ... under the conditions: their last line's ink to the doctor lines' first (px; board 12.8); the last condition reads "feels like hard work" | 12.0 "talking or singing feels like hard work" | >= 12 "talking or singing feels like hard work" | 2 | yes |
| 22.31 | 10f: the comfort line x 310, baselines 264, 306; to x 796 | 310.0, 264.0, 306.0, 795.6 | 310.0, 264.0, 306.0, 796.0 | 2 | yes |
| 22.31 | ... the conditions x 260, baselines 348 to 450; the ways 491; the level 526; the stop line 572, 614 | 260.0, 348.0, 450.0, 491.0, 526.0, 572.0, 614.0 | 260.0, 348.0, 450.0, 491.0, 526.0, 572.0, 614.0 | 2 | yes |
| 22.31 | ... the doctor lines, small: baselines 649 to 819; ink within x 260 to 761; last ink bottom 825 | 649.0, 819.0, 260.0, 761.0, 826.0 | 649.0, 819.0, 260, <= 761, 825 | 2 | yes |
| 22.31 | ... the voices' lines (F0 px: the camera is in 141's slow push): "do = D3 · Merc" x 1030 to 1331 baseline 559, "do = D4 · Tavi" 607, "an octave up" x 1347 to 1519 | 1030.0, 1331.4, 559.0, 607.0, 1347.4, 1519.1 | 1030.0, 1331.0, 559.0, 607.0, 1347.0, 1519.0 | 2 | yes |
| 22.31 | provisional: ink gaps (px): the comfort line over the conditions; the conditions over the ways; the ways over the level; the level over the stop line; the stop line over the small doctor lines; "mi" and "fa" | 12.0, 12.0, 12.0, 12.0, 12.0, 12.5 | each >= 12 (board 12.3, 12.9, 12.9, 12.9, 12.6, 12.5) | 2 | yes |
| 22.31 | ... the names lit to ink (370.37, do to la), the three ways' parts lit | rgb(230,237,243) rgb(230,237,243) rgb(230,237,243) rgb(230,237,243) rgb(230,237,243) rgb(230,237,243) | rgb(230,237,243) rgb(230,237,243) rgb(230,237,243) | rgb(230,237,243) rgb(230,237,243) rgb(230,237,243) rgb(230,237,243) rgb(230,237,243) rgb(230,237,243) | rgb(230,237,243) rgb(230,237,243) rgb(230,237,243) | 2 | yes |
| 28.81 | 10g: the closed block, a narrow strip (129.2): status list baselines 270, 313, 356; the stop line in three lines 419, 461, 503; the small doctor lines in seven, 561 to 765; ink to x 637; the comfort line, conditions, ways, level and the wide stop line and doctor lines gone | 270.0, 313.0, 356.0, 419.0, 461.0, 503.0, 561.0, 765.0, 636.6 0 0 0 0 0 0 0 | 270.0, 313.0, 356.0, 419.0, 461.0, 503.0, 561.0, 765.0, <= 637 0 0 0 0 0 0 0 | 2 | yes |
| 27.51 | 145, 381.15 to 382.05: the block's close as the wipe by lines (134): 22 outgoing/incoming pairs within 12 px; over 108 steps of 1/120 s, steps with a pair both at 8 % or more; the narrow layers' moves (no rise, no jump) | 0  | 0 | 0 | 0 | 2 | yes |
| 27.57 | 145: the wipe's span from "to" (381.205): out 0.000 to 0.480, in 0.222 to 0.599 s; the status list after it | yes | yes | 2 | yes |
| 21.31 | 10f (141, item 2): the slow push of 3 % over "Stop" to "to start you": each layer's scale over it, at the turn's rates (back, far, under, mid, near, floor-layer) | back 1.0045, far 1.0150, under 1.0480, mid 1.0300, near 1.0480, floor-layer 1.0450 | back 1.0045, far 1.0150, under 1.0480, mid 1.0300, near 1.0480, floor-layer 1.0450 | 2 | yes |
| 21.31 | ... it runs from "Stop" to "to" (s) and ends before the push (s between) | 0.0, 6.3 1.29 | 0.0, 6.3 1.30 | 2 | yes |
| 28.86 | 10g (129.3): from F0, through the slow push, to F-turn: each layer's scale over the two moves (back = the far glows, far = the staves, under = the bokeh, mid = the guide, near = the dust, floor-layer = the floor, about its horizon y 840) | back 1.030, far 1.100, under 1.320, mid 1.200, near 1.320, floor-layer 1.300 | back 1.030, far 1.100, under 1.320, mid 1.200, near 1.320, floor-layer 1.300 | 2 | yes |
| 28.86 | ... the floor's horizon stays at y 840 (the hosts stand on it) | 840.0 | 840.0 | 2 | yes |
| 29.46 | ... at its middle the bokeh and the staves are lifted (their alpha; 0.2 and 0.25 at rest) | 0.74 0.90 | > 0.2, > 0.25 | 2 | yes |
| 30.59 | last frame, F-turn: the guide x 1032 to 1800, y 150 to 524.4 | 1032.0, 1800.0, 150.0, 524.4 | 1032.0, 1800.0, 150.0, 524.4 | 2 | yes |
| 30.59 | ... its lines at baselines 581, 638, 684 (58 px); "an octave up" ends x 1655 | 580.8, 638.4, 684.0, 57.6, 1654.9 | 581.0, 638.0, 684.0, 58.0, 1655.0 | 2 | yes |
| 30.59 | ... "mi" and "fa" at F-turn, ink to ink (board 14.9) | 15.0 | >= 12 | 2 | yes |
| 30.59 | ... the names start at x 879 (58 px) | 879.3 | 879 | 2 | yes |
| 30.59 | ... the type layer rastered at F-sing's 1.5x (CSS scale 1.2 / 1.5) | 0.8 | 0.8 | 0.0001 | yes |
| 30.59 | ... the hosts at Corners: Merc x 30.5 to 189.5, Tavi x 1720.5 to 1879.5, y 648 to 840 | 30.5, 189.5, 1720.5, 1879.5, 648.0, 840.0 | 30.5, 189.5, 1720.5, 1879.5, 648.0, 840.0 | 2 | yes |
| 30.59 | seek order: the visible DOM at 30.59 seeked to directly and after 10.00: marks only one way | 0 / 0 of 65 | 0 / 0 of 65 | 2 | yes |
| 30.55 | seek order: the visible DOM at 30.55 seeked to directly and after 29.45: marks only one way | 0 / 0 of 65 | 0 / 0 of 65 | 2 | yes |
