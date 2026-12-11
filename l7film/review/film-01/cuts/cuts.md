# The cuts of film-draft-01

Luma change in 0-255; "share" is the part of the pixels changing by more than 24. Outside = the frame less the hosts' boxes (body box, 20 px keep-out, down to the frame's foot). Baseline = the same measure one frame earlier, inside the outgoing scene. New cells = 16 px cells that change at the cut and in neither neighbouring step. Matched: the carried object's best whole-pixel shift (edges, within 4 px), the move of the centroid of what is drawn there (sub-pixel), and its luma change in place (mean / share).

| # | Cut | t (s) | Frames | Outside: mean / share / new cells | Baseline outside | Hosts' boxes: mean at the cut (the step before, the step after) | Matched: whole-px shift, centroid move, luma in place | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | s01-cold-open -> s02-title | 48.710 | 2922 / 2923 | 0.06 / 0.02% / 0 | 0.05 / 0.02% | none on screen | the hook, its two lines: (0, 0), centroid (-0.00, -0.00) px, luma 0.01 / 0.00% |  |
| 2 | s02-title -> s03-promise | 52.310 | 3138 / 3139 | 0.03 / 0.02% / 0 | 0.04 / 0.02% | Merc 1.08 (0.74, 1.21); Tavi 1.03 (0.65, 1.13) | plain |  |
| 3 | s03-promise -> s04-recall | 62.545 | 3752 / 3753 | 0.01 / 0.00% / 0 | 0.15 / 0.00% | Merc 0.46 (0.29, 0.36); Tavi 0.39 (0.15, 0.20) | plain |  |
| 4 | s04-recall -> s05-siren | 76.240 | 4574 / 4575 | 0.13 / 0.12% / 7 | 0.05 / 0.06% | Merc 0.38 (0.15, 0.07); Tavi 0.46 (0.37, 0.29) | plain |  |
| 5 | s05-siren -> s06-sounds | 110.100 | 6605 / 6606 | 0.00 / 0.00% / 0 | 0.00 / 0.00% | Merc 0.35 (0.16, 0.25); Tavi 0.35 (0.30, 0.34) | plain |  |
| 6 | s06-sounds -> s07-range | 171.125 | 10267 / 10268 | 0.41 / 0.08% / 0 | 0.00 / 0.00% | Merc 0.56 (0.28, 0.34); Tavi 0.50 (0.14, 0.10) | plain |  |
| 7 | s07-range -> s08-middle | 196.015 | 11760 / 11761 | 0.15 / 0.05% / 31 | 0.01 / 0.01% | Merc 0.37 (0.10, 0.19); Tavi 0.33 (0.04, 0.06) | the column at P3: (0, 0), centroid (+0.82, -0.80) px, luma 0.34 / 0.09% |  |
| 8 | s08-middle -> s09-types | 262.870 | 15772 / 15773 | 1.15 / 1.56% / 5 | 0.00 / 0.00% | Merc 0.35 (0.02, 0.14); Tavi 0.54 (0.01, 0.35) | plain |  |
| 9 | s09-types -> s10-sing | 314.915 | 18894 / 18895 | 0.25 / 0.04% / 21 | 0.00 / 0.00% | Merc 0.40 (0.23, 0.31); Tavi 0.40 (0.18, 0.20) | plain |  |
| 10 | s10-sing -> s11-your-turn | 350.695 | 21041 / 21042 | 0.00 / 0.00% / 0 | 0.00 / 0.00% | Merc 0.32 (0.07, 0.09); Tavi 0.37 (0.10, 0.18) | plain |  |
| 11 | s11-your-turn -> s12-recap | 461.985 | 27719 / 27720 | 0.68 / 0.00% / 0 | 0.00 / 0.00% | Merc 1.31 (0.01, 0.08); Tavi 0.77 (0.01, 0.09) | the guide's 25 lines: (0, 0), centroid (+1.01, -0.18) px, luma 0.52 / 0.00%; the noticing line and its answer: (0, 0), centroid (-0.03, +0.00) px, luma 1.04 / 0.00% |  |
| 12 | s12-recap -> s13-next | 542.210 | 32532 / 32533 | 0.07 / 0.09% / 1 | 0.07 / 0.09% | Merc 1.21 (0.09, 0.18); Tavi 1.26 (0.03, 0.09) | plain |  |
| 13 | s13-next -> s14-end | 554.695 | 33281 / 33282 | 1.14 / 1.07% / 0 | 1.29 / 1.44% | Merc 1.18 (0.22, 0.22); Tavi 1.14 (0.10, 0.11) | plain |  |

