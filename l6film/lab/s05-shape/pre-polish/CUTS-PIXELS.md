# Group B's cuts, on rendered pixels

Written by `lab/s05-shape/cuts-b.py`: the last 60 fps frame of a scene's lab clip against the first of the next (1/60 s apart: the dust, the hosts and the encoder step one frame). The probe compares the carried marks themselves (`CUTS.md`: 0.000 px on both cuts inside the group).

| Cut | Clips | Whole frame: mean, largest change (0 to 255) | In the carried drawing's box: mean, largest | Pixels in the box changed by 24 or more |
| - | - | - | - | - |
| S4 to S5 (act1, group A to B): the rows at P0, the staircase, its letters, the heading, the four chips | `s04-recall/clip-60.mp4` (last), `s05-shape/clip-60fps.mp4` (first) | 0.54, 39 | 0.59, 28 | 0.001 % |
| S5 to S6 (act2): the chart at P1, its marks and legends, "how far?" and the leap's measure | `s05-shape/clip-60fps.mp4` (last), `s06-far/clip-60fps.mp4` (first) | 0.51, 37 | 0.73, 36 | 0.007 % |
| S6 to S7 (act3): the two bands, thirteen numbers, the three words, the specimen, its ladder, the tally | `s06-far/clip-60fps.mp4` (last), `s07-slide/clip-60fps.mp4` (first) | 0.48, 45 | 0.65, 33 | 0.006 % |
| S7 to S8 (act4, group B to C): the tall chart at P7, its three strips, the switch, "transpose", "the names move" | `s07-slide/clip-60fps.mp4` (last), `s08-swap/clip-60.mp4` (first) | 0.51, 182 | 0.73, 43 | 0.012 % |
