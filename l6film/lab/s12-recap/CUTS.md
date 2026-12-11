# Group E's cuts, on rendered pixels

Written by `lab/s12-recap/cuts.py`. Each row is the last 60 fps frame of a scene's lab clip against the first of the next (1/60 s apart). The probes (`PROBE.md` in each scene's lab) hold the same cuts at one film time, mark by mark.

| Cut | Frames | Whole frame: mean, largest change (0 to 255) | In the carried object's box: mean, largest | Best match of the box within 3 px (dx, dy) |
| - | - | - | - | - |
| S11 to S12 (442.66, group D to E, the matched cut): the guide's rows on L.RECAP.FROM; the room crossfades | `s11-your-turn/clip-still-last.png`, `s12-recap/clip-still-first.png` | 0.57, 37 | 1.16, 23 | (0, 0), mean 1.16 |
| S12 to S13 (515.13): the Leap glyph's two beads in flight on L.COLUMN.carry | `s12-recap/clip-still-last.png`, `s13-next/clip-still-first.png` | 0.45, 205 | 3.56, 203 | (-3, 0), mean 3.11 |
| S13 to S14 (525.34): the column in flight on L.COLUMN.shrink, its bracket and label fading | `s13-next/clip-still-last.png`, `s14-end/clip-still-first.png` | 0.83, 219 | 4.14, 219 | (3, -1), mean 2.47 |
