# Probe: s13-next

Written by `lab/s12-recap/probe.mjs` from `lab/s13-next/probe-checks.js` (Chromium with the film's fonts; scenes loaded: s12-recap, s13-next). Each row is a scene seeked to a scene time, a value read from the DOM in screen px after every layer's transform, and the HANDOFFS or board value it must match within the tolerance (2 px unless given).

**18 of 18 pass.**

| At | Check | Measured | Wanted | Tol | Pass |
| - | - | - | - | - | - |
| 0 | cut S12 to S13: the two beads in flight on the same pixels (largest centre distance, px; radii) | 0.00; 14.0, 14.0 | <= 2 | 2 | yes |
| 0 | ... the hosts the same (Merc at (1290, 840), Tavi at (1800, 840)) | {"merc":{"x0":1210.5,"x1":1369.5,"y0":648,"y1":840},"tavi":{"x0":1720.5,"x1":1879.5,"y0":648,"y1":840}} | {"merc":{"x0":1210.5,"x1":1369.5,"y0":648,"y1":840},"tavi":{"x0":1720.5,"x1":1879.5,"y0":648,"y1":840}} | the same | 2 | yes |
| 0 | ... the rows at S12's level (film-time curve from 514.60); no kicker yet | 0.987 0 | 0.987 0 | 2 | yes |
| 2.36 | 13a: the carried beads landed at (480, 778) and (480, 514), r 14 | 480.0, 778.0, 14.0, 480.0, 514.0, 14.0 | 480.0, 778.0, 14.0, 480.0, 514.0, 14.0 | 2 | yes |
| 2.36 | ... the first octave's rows x 300 to 660, y 514 to 778 | 300.0, 660.0, 514.0, 778.0 | 300, 660, 514, 778 | 2 | yes |
| 2.36 | ... the bracket at x 684 from y 778 to 514 | 684.0, 514.0, 778.0 | 685, 514, 778 | 2 | yes |
| - | "an octave · 12": x 704, baseline 658 | 704.0, 658.0 | 704.0, 658.0 | 2 | yes |
| - | the tease line: x 780, baseline 330 | 780.0, 330.0 | 780.0, 330.0 | 2 | yes |
| 2.36 | ... the tease line to x 1610 | 1610.4 | 1610 | 2 | yes |
| 4.84 | 13a: the second octave risen: rows y 250 to 514; its top bead at (480, 250); the bracket to y 250 | 250.0, 514.0, 480.0, 250.0, 250.0 | 250, 514, 480, 250, 250 | 2 | yes |
| - | "2 octaves": x 704, baseline 526 | 704.0, 526.0 | 704.0, 526.0 | 2 | yes |
| 8.03 | 13b: the middle half lit: rows 6 to 17 at full, the six at each end at 60 % (131) | 0.60 1.00 1.00 | 0.60 1.00 1.00 | 2 | yes |
| 8.03 | ... the row lines at 24 % (131) | 0.24 0.24 0.24 | 0.24 0.24 0.24 | 2 | yes |
| 8.03 | ... Lesson 7's hook x 780, baselines 330 and 410, to x 1463 and 1546 | 780.0, 330.0, 1462.8, 410.0, 1544.5 | 780, 330, 1463, 410, 1546 | 2 | yes |
| 8.03 | ... the top bead at the peak of its pulse, r 14 x 1.2 | 16.8 | 16.8 | 2 | yes |
| 8.03 | ... the tease line and kicker gone | 0 0 | 0 0 | 2 | yes |
| 9.89 | 13b: the hook holds through "note?" and the beat after it, at full until the last 0.3 s | 1 | 1 | 2 | yes |
| 10.21 | last frame: the hook gone; the column on L.COLUMN.shrink at film time (its scale) | 0 0.962 | gone, shrinking | 2 | yes |
