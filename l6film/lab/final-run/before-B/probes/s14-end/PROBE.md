# Probe: s14-end

Written by `lab/s12-recap/probe.mjs` from `lab/s14-end/probe-checks.js` (Chromium with the film's fonts; scenes loaded: s13-next, s14-end). Each row is a scene seeked to a scene time, a value read from the DOM in screen px after every layer's transform, and the HANDOFFS or board value it must match within the tolerance (2 px unless given).

**13 of 13 pass.**

| At | Check | Measured | Wanted | Tol | Pass |
| - | - | - | - | - | - |
| 0 | cut S13 to S14: the column in flight on the same pixels (largest difference of its box and bead centres, px) | 0.00; 386.9, 733.2, 243.1, 751.1 | <= 2 | 2 | yes |
| 0 | ... the bracket and label still fading, the same alpha | 0.225 0.225 | equal | 2 | yes |
| 0 | ... the hosts the same, at 300 | {"merc":{"x0":1210.5,"x1":1369.5,"y0":648,"y1":840},"tavi":{"x0":1720.5,"x1":1879.5,"y0":648,"y1":840}} | {"merc":{"x0":1210.5,"x1":1369.5,"y0":648,"y1":840},"tavi":{"x0":1720.5,"x1":1879.5,"y0":648,"y1":840}} | the same | 2 | yes |
| 1.2 | the lockup within x 120 to 574, y 80 to 180 | 124.6, 497.4, 84.6, 175.4 | 120, 574, 80, 180 | 2 | yes |
| 1.2 | the address x 120 to 1191, baseline 320 | 120.0, 1190.9, 320.0 | 120, 1191, 320 | 2 | yes |
| 1.2 | "Interval Trainer and Leap are free" x 120 to 777, baseline 395 | 120.0, 777.5, 395.0 | 120, 777, 395 | 2 | yes |
| 1.2 | the hosts at End: Merc body x 1184 to 1396, y 584 to 840; Tavi x 1504 to 1716 | 1184.0, 1396.0, 584.0, 1504.0, 1716.0 | 1184, 1396, 584, 1504, 1716 | 2 | yes |
| 6.2 | last frame, F-end: the column at its end-card box under the 3 % push (x 1560 to 1722, y 150 to 388 at F0) | 1578.0, 1744.9, 138.3, 383.0 | 1578.0, 1744.9, 138.3, 383.4 | 2 | yes |
| 6.2 | ... the camera at F-end: s 1.03, ox -28.8, oy -16.2 | 1.0, -28.8, -16.2 | 1.0, -28.8, -16.2 | 2 | yes |
| 6.2 | ... the bracket and labels gone | none none | none none | 2 | yes |
| 6.2 | ... the end card's column: row lines and outline at 24 %, 1 px on screen (lines, sides: opacity; px); its ends at rest | 0.24 0.24 0.24 0.24 0.24; 1.00 to 1.00, 1.00 1.00 1.00 1.00; 1 1 1 1 1 1 | 0.24 0.24 x 4; 1.00; 1 x 6 | 2 | yes |
| 6.2 | ... the type frame-fixed: the lockup and the address where they landed | 124.6, 120.0, 320.0 | 120.0, 120.0, 320.0 | 2 | yes |
| 6.2 | the end push: the top left corner's travel over the scene on the far, mid and near layers (px); the mid layer's average and peak speed (px/s) | far 0.0, mid 33.0, near 82.6; mid 5.3 average, 8.3 peak; near 13.3 average | three different travels | 2 | yes |
