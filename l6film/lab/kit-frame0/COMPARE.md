# Frame 0 against Lesson 5's last tease frame

`lab/kit-frame0/clip-still-0.00.png` (this film's frame 0, `lab/kit-src/frame0.html`, rendered with the hosts' m01 passes) against `l5-542.0.png` (Lesson 5's `renders/film-draft-02.mp4` at 542.0 s, `ffmpeg -ss 542.0`). Measured by `compare.py`: each bead's centre by its edges (where the brightness crosses half way from the ground to the disc, on seven rows and seven columns through it).

| Bead | Lesson 5 (x, y, r) | Lesson 6 (x, y, r) | Distance (px) |
| - | - | - | - |
| 1 | 419.49, 744.49, 20.03 | 419.51, 744.49, 20.00 | 0.01 |
| 2 | 579.48, 744.50, 20.03 | 579.49, 744.48, 20.02 | 0.02 |
| 3 | 739.49, 534.50, 20.02 | 739.50, 534.48, 20.00 | 0.03 |
| 4 | 899.49, 534.53, 20.02 | 899.51, 534.48, 20.02 | 0.05 |
| 5 | 1059.51, 474.47, 19.99 | 1059.50, 474.47, 20.03 | 0.01 |
| 6 | 1219.51, 474.48, 20.01 | 1219.50, 474.48, 20.01 | 0.01 |
| 7 | 1379.49, 534.51, 20.01 | 1379.50, 534.49, 20.00 | 0.03 |

Worst bead distance: **0.05 px**. Rows, x extent of the fill: Lesson 5 339 to 1500, Lesson 6 340 to 1500.

The five differences HANDOFFS lists (§ Carried, Frame 0), each seen in `side-by-side.png` and `diff.png`:

1. The beads are chrome, filled (Lesson 5: lit blue with halos).
2. The seven arrows are not up (Lesson 5: up, from each bead to its copy).
3. The hosts stand at Corners, Merc (110, 840) and Tavi (1800, 840) (Lesson 5: Merc at (1290, 840)).
4. The hook is not in type (Lesson 5: its two lines top centre, baselines 130 and 200).
5. The kicker reads "FIND YOUR PITCH · LESSON 06" at (120, 110) (Lesson 5 at 542.0: no kicker shown; HANDOFFS says Lesson 5's read "NEXT TIME").

Everything else is the same drawing on the same pixels: the sixteen rows, the dashed copy six rows up and its "?" at (1430, 375).
