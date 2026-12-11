# Group C's cuts, on rendered pixels

Written by `lab/s08-swap/cuts.py`. Each row is the last 60 fps frame of a scene's lab clip against the first of the next (1/60 s apart). The probes (`PROBE.md` in each scene's lab) hold the same cuts at one film time, mark by mark.

| Cut | Frames | Whole frame: mean, largest change (0 to 255) | In the carried object's box: mean, largest | Best match of the box within 3 px (dx, dy) |
| - | - | - | - | - |
| S7 to S8 (224.21, group B to C): the tall chart at P7, its three strips, the names switch, "transpose", "the names move" | `s08-swap/cut-s07-last.png`, `s08-swap/clip-still-first.png` | 0.51, 182 | 0.73, 43 | (0, 0), mean 0.73 |
| S8 to S9 (292.83): the mix-up card, complete | `s08-swap/clip-still-last.png`, `s09-names/clip-still-first.png` | 0.58, 83 | 0.94, 83 | (0, 0), mean 0.94 |
