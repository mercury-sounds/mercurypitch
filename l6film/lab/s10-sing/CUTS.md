# Group D's cuts, on rendered pixels

Written by `lab/s10-sing/cuts.py`. Each row is the last 60 fps frame of a scene's lab clip against the first of the next (1/60 s apart). The probes (`PROBE.md` in each scene's lab) hold the same cuts at one film time, mark by mark.

| Cut | Frames | Whole frame: mean, largest change (0 to 255) | In the carried object's box: mean, largest | Best match of the box within 3 px (dx, dy) |
| - | - | - | - | - |
| S9 to S10 (353.64, group C to D): the chart at P5c with the octave, its measure and labels; the board | `s09-names/clip-still-last.png`, `s10-sing/clip-still-first.png` | 0.59, 65 | 0.86, 36 | (0, 0), mean 0.86 |
| S10 to S11 (384.23): F-turn, the guide with its amber path, names and lines; the closed block | `s10-sing/clip-still-last.png`, `s11-your-turn/clip-still-first.png` | 1.01, 75 | 1.63, 75 | (0, 0), mean 1.63 |
