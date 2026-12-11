# Group A's cuts, on rendered pixels

Written by `lab/s01-cold-open/cuts.py`. Each row is the last 60 fps frame of a scene's lab clip against the first of the next (1/60 s apart). The probes (`PROBE.md` in each scene's lab) hold the same cuts at one film time, where every carried mark is on the same pixels to 0.05 px.

| Cut | Frames | Whole frame: mean, largest change (0 to 255) | In the carried object's box: mean, largest | Carried bead (x, y, r) before and after |
| - | - | - | - | - |
| frame 0 against the kit's frame-0 lab (the reference for Lesson 5's pixels) | `s01-cold-open/clip-still-0.00.png`, `kit-frame0/clip-still-0.00.png` | 0.33, 21 | 0.12, 21 | - |
| S1 to S2 (40.70): the full-frame field | `s01-cold-open/clip-still-last.png`, `s02-title/clip-still-0.00.png` | 0.23, 4 | 0.23, 4 | - |
| S2 to S3 (44.30): the bead in flight over the rows at F-start | `s02-title/clip-still-last.png`, `s03-promise/clip-still-0.00.png` | 0.40, 199 | 0.53, 199 | (346.1, 684.9, 23.1) and (342.5, 688.4, 23.6): 5.0 px, one frame of its flight |
| S3 to S4 (53.77): the rows and the line on C at P0; Tavi landed | `s03-promise/clip-still-last.png`, `s04-recall/clip-still-0.00.png` | 0.44, 101 | 0.45, 32 | - |
| S4 to S5 (70.98, group A to B): the staircase, its letters, the heading, the four chips (group B's still at 0.02 s) | `s04-recall/clip-still-last.png`, `s05-shape/clip-still-0.02.png` | 0.54, 39 | 0.59, 28 | - |
