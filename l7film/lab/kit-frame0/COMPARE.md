# Frame 0 against Lesson 6's last tease frame

Written by `lab/kit-src/frame0.mjs` (KIT-HYGIENE 13; HANDOFFS § Carried from Lesson 6; LEAD-ANSWERS 41). Lesson 6 has
no final render yet (its S12 to S14 wait on the owner's voices), so the comparison is against its scene as it stands
today, rendered fresh from its own project with its own kit: `s13-next` at scene time 9.578 s (film
553.143 s on its present clock: its `SHRINK0` less one frame, the last frame where its hook stands whole and
its column is at rest). This film's side is `lab/kit-src/column.html` at 0.05 s: `L.column` at C0 in frame 0's look.
The hosts' videos are hidden in both, and so is the dust (it runs on film time, which the two films do not share).
If Lesson 6's final S13 moves a pixel, run this again: frame 0 follows it.

## The drawing, read from both DOMs (screen px; 1 px is the pass)

| What | Lesson 6 | Lesson 7 | Off by | Within 1 px |
| - | - | - | - | - |
| the 25 lines' y (the largest difference of any line) | 0.0 | 0.0 | 0.00 | yes |
| the lines' x, left and right | 300.0, 660.0 | 300.0, 660.0 | 0.00 | yes |
| bead 1: centre x, centre y, radius | 480.0, 778.0, 14.0 | 480.0, 778.0, 14.0 | 0.00 | yes |
| bead 2: centre x, centre y, radius | 480.0, 514.0, 14.0 | 480.0, 514.0, 14.0 | 0.00 | yes |
| bead 3: centre x, centre y, radius | 480.0, 250.0, 14.0 | 480.0, 250.0, 14.0 | 0.00 | yes |
| the bracket's box (x0, y0, x1, y1) | 674.0, 250.0, 684.0, 778.0 | 674.0, 250.0, 684.0, 778.0 | 0.00 | yes |
| "2 octaves": its start x, its baseline, its length | 704.0, 526.0, 171.9 | 704.0, 526.0, 171.9 | 0.00 | yes |

This film draws 14 of the 25 lines at frame 0 (the eleven between the twelve row bands are out, as in
Lesson 6's look). The label reads "2 octaves" in both ("2 octaves").

## The pictures, pixel by pixel

| Region | Pixels | That differ | By more than 4 | By 16 or more | Largest |
| - | - | - | - | - | - |
| the column (x 290 to 670, y 240 to 790) | 209000 | 192790 | 0 | 0 | 4 |
| the bracket (x 668 to 692, y 244 to 784) | 12960 | 10205 | 2 | 2 | 38 |
| the label (x 700 to 880, y 494 to 532) | 6840 | 5400 | 1075 | 649 | 115 |

The crops are `lab/kit-frame0/l6-last-tease-frame.jpg` and `l7-frame-0.jpg` (x 260 to 920, y 200 to 820). What is
left to differ is the room behind the drawing: this film's kit puts the room's soft layers each in a compositing
layer of its own (seek order), so a glow or a bokeh disc blends a level or two differently from Lesson 6's; the
bracket's corners (Lesson 6 strokes one path with round joins; this kit strokes the line and its ticks apart); and
**the label's glyph edges**: "2 octaves" stands on the same start, baseline and length in both, but here it is a
world label that the push to F-col enlarges, so it is drawn in the type layer, rastered at 1.3 times and scaled down
at F0 (HANDOFFS § Shared formulas, Moving type), where Lesson 6 set it straight into the frame. Its antialiased
edges differ; its place does not.

Three things differ from Lesson 6's frame on purpose and are not compared (HANDOFFS): the hook is not in type, the
kicker stands top left, and the hosts idle (from 0.15 s Tavi turns to Merc).

## The hosts (fix round 01: LEAD-ANSWERS 101, 108)

Lesson 6's side is its own frame with its hosts: `renders/film-draft-03.mp4` at 524.60, the frame the board names
as frame 0 (STORYBOARD 1a; `review/storyboard-00/l6-draft03-tease-524.60.jpg`). Lesson 6 has no final render yet;
when it has, run this again. This film's side is the column lab at 0.05 s with both m01 passes at their first frame,
placed by `L.mercGate` at S1's places (`L.HOSTS.mercRight`: (1290, 840) and (1800, 840) at 300, Tavi mirrored), in
the room's top layer, in Chromium. Each host is read from the picture: its body is every pixel with a channel at 120
or more in its region, and its eyes are the dark pixels inside the body (every channel under 45, in the body's
middle band, with body either side): where the eyes sit against the body's centre says which way the host faces.

| Host | Body box, Lesson 6 (x0, y0, x1, y1) | Body box, Lesson 7 | Off by (px) | Eyes from the body's centre, Lesson 6 (px) | Lesson 7 | Off by (px) |
| - | - | - | - | - | - | - |
| Merc | (1219, 662, 1359, 847) | (1219, 662, 1358, 844) | 3 | +17.9 (right) | +17.9 (right) | 0.0 |
| Tavi | (1729, 662, 1871, 841) | (1730, 662, 1870, 840) | 1 | -17.3 (left) | -17.2 (left) | 0.1 |

| Region | Pixels | Mean difference (levels) | By more than 16 | By more than 48 | Largest |
| - | - | - | - | - | - |
| Merc (x 1120 to 1460, y 540 to 860) | 108800 | 4.0 | 4638 | 844 | 211 |
| Tavi (x 1640 to 1920, y 540 to 860) | 89600 | 3.6 | 2096 | 379 | 228 |
| the empty room between them, for scale (x 700 to 1100, y 600 to 860) | 104000 | 1.5 | 10 | 0 | 25 |

Lesson 6's frame is a frame of an H.264 draft (4:2:0), this film's a screenshot, so their pixels differ by the coding
everywhere (the empty room's row); the boxes and the eyes are the measure. The crops are `lab/kit-frame0/l6-hosts.jpg`
and `l7-hosts.jpg` (x 1100 to 1920, y 540 to 900).
