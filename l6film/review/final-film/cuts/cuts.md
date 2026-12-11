# The cuts of film-final-60

Luma change in 0-255; "share" is the part of the pixels changing by more than 24. Outside = the frame less the hosts' boxes (body box, 20 px keep-out, down to the frame's foot). Baseline = the same measure one frame earlier, inside the outgoing scene. New cells = 16 px cells that change at the cut and in neither neighbouring step. Matched: the carried object's best whole-pixel shift (edges, within 4 px), the move of the centroid of what is drawn there (sub-pixel), and its luma change in place (mean / share).

| # | Cut | t (s) | Frames | Outside: mean / share / new cells | Baseline outside | Hosts' boxes: mean at the cut (the step before, the step after) | Matched: whole-px shift, centroid move, luma in place | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | s01-cold-open -> s02-title | 42.235 | 1267 / 1268 | 0.37 / 0.00% / 0 | 0.27 / 0.00% | none on screen | plain |  |
| 2 | s02-title -> s03-promise | 45.835 | 1375 / 1376 | 0.05 / 0.03% / 0 | 0.06 / 0.03% | none on screen | the bead in flight, landing: (-4, 4), centroid (-4.35, +3.80) px, luma 3.17 / 1.99% |  |
| 3 | s03-promise -> s04-recall | 55.605 | 1668 / 1669 | 0.01 / 0.00% / 0 | 0.01 / 0.00% | Merc 0.12 (0.35, 0.12); Tavi 0.09 (0.32, 0.23) | plain |  |
| 4 | s04-recall -> s05-shape | 79.120 | 2373 / 2374 | 0.00 / 0.00% / 0 | 0.00 / 0.00% | Merc 0.08 (0.40, 0.12); Tavi 0.30 (0.47, 0.34) | plain |  |
| 5 | s05-shape -> s06-far | 119.545 | 3586 / 3587 | 0.00 / 0.00% / 0 | 0.01 / 0.00% | Merc 0.32 (0.19, 0.18); Tavi 0.28 (0.15, 0.10) | plain |  |
| 6 | s06-far -> s07-slide | 177.615 | 5328 / 5329 | 0.01 / 0.00% / 0 | 0.01 / 0.00% | Merc 0.07 (0.08, 0.22); Tavi 0.27 (0.28, 0.29) | plain |  |
| 7 | s07-slide -> s08-swap | 240.120 | 7203 / 7204 | 0.01 / 0.00% / 0 | 0.01 / 0.00% | Merc 0.11 (0.21, 0.12); Tavi 0.05 (0.08, 0.12) | plain |  |
| 8 | s08-swap -> s09-names | 307.060 | 9211 / 9212 | 0.01 / 0.00% / 0 | 0.01 / 0.00% | Merc 0.23 (0.23, 0.15); Tavi 0.19 (0.14, 0.18) | plain |  |
| 9 | s09-names -> s10-sing | 375.155 | 11254 / 11255 | 0.00 / 0.00% / 0 | 0.00 / 0.00% | Merc 0.55 (0.55, 0.40); Tavi 0.22 (0.20, 0.04) | plain |  |
| 10 | s10-sing -> s11-your-turn | 407.920 | 12237 / 12238 | 0.01 / 0.00% / 0 | 0.01 / 0.00% | Merc 0.14 (0.13, 0.12); Tavi 0.35 (0.36, 0.22) | plain |  |
| 11 | s11-your-turn -> s12-recap | 469.240 | 14077 / 14078 | 0.21 / 0.00% / 0 | 0.22 / 0.00% | Merc 0.10 (0.07, 0.06); Tavi 0.15 (0.09, 0.10) | the guide's empty rows: (0, 0), centroid (+0.03, -0.05) px, luma 0.01 / 0.00% |  |
| 12 | s12-recap -> s13-next | 545.925 | 16377 / 16378 | 0.19 / 0.12% / 1 | 0.20 / 0.13% | Merc 0.07 (0.10, 0.20); Tavi 0.21 (0.16, 0.28) | plain |  |
| 13 | s13-next -> s14-end | 555.905 | 16677 / 16678 | 1.23 / 1.69% / 3 | 1.31 / 1.93% | Merc 0.16 (0.10, 0.10); Tavi 0.19 (0.10, 0.18) | plain |  |

