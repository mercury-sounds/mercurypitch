# The lift, measured as kit critic 01 measured it

Written by `lab/kit-src/liftlight.py` (LEAD-ANSWERS 69). **Before**: the lift lab's clip the critic measured (`review/critic-kit-01/work/m-lift`; 30 fps; the shadow, black at 35 %). **After**: this round's (`lab/kit-lift/clip.mp4`, 60 fps; light: 10 units up, 15 % brighter, the rows at 40 %, the hover's 5-unit bob). Both at F-lift for S1 (the lift from 0.60: off to 0.85, travel to 1.65, settle to 2.00).

## 1. On and under the line at x 416 (luma, 0 to 255)

The critic: "Under the moving line it changes the ground by about 7 levels (28 to 21 at x 416)." A column 5 px wide at x 416, y 740 to 830 (the flat between beads 1 and 2), at rest (0.50) and at the off's end (0.85).

| | Line: peak luma, its y | Ground 10 to 20 px under the line | Bead 3's centre | The rows (x 980 to 1000, y 600 to 760) |
| - | - | - | - | - |
| Before | 201 at y 788 to 201 at y 788 (+0 px) | 29.7 to 24.2 (-5.5) | 209 to 208 (-0 %) | 23.9 to 20.6 (-3.3) |
| After | 201 at y 788 to 233 at y 777 (-11 px) | 29.7 to 38.8 (+9.2) | 209 to 231 (+11 %) | 23.9 to 18.8 (-5.1) |

The crops (`light-<before|after>-<t>.png`) are x 220 to 820, y 440 to 840: beads 1 to 4 and the rows.

## 2. The off phase in measure.py (0.1 s samples, 0.7 to 0.9)

The critic: "The off phase registers only as a global dim: largest change 9 to 12, under measure.py's noise level" (16: a sample counts as a hold when no pixel changes by 16 or more).

| | Samples | Mean change (largest of them) | Largest change |
| - | - | - | - |
| Before | 0.7 to 0.9 s | 0.609 | 12 |
| After | 0.7 to 0.9 s | 2.021 | 201 |

## 3. The hover in measure.py

The critic: "The P7 hover measures as a hard hold (lab 3.8 to 4.6: mean <= 0.026, largest <= 6)". The old lab hovered about 1.0 s (the critic read 3.8 to 4.6); the new one hovers at its film length, 1.97 s (3.65 to 5.62, as 180.65 to 182.62), and its samples run on through the hand-over to the travel (to 5.8).

| | Samples | Mean change (least to most) | Largest change (least to most: under 16 with a mean under 0.1 is a hold) | Holds measure.py reports in the clip |
| - | - | - | - | - |
| Before | 3.8 to 4.6 s | 0.006 to 0.026 | 3 to 6 | 3.0 s (12.9 s per 30 s), longest 1.2 s. (0.00 s for 0.6 s; 1.90 s for 1.2 s; 3.30 s for 0.1 s; 3.70 s for 1.0 s; 5.50 s for 0.1 s; 6.50 s for 0.4 s) |
| After | 3.8 to 5.8 s | 0.082 to 0.789 | 28 to 156 | 1.8 s (6.8 s per 30 s), longest 1.1 s. (0.00 s for 0.6 s; 2.00 s for 1.1 s; 3.30 s for 0.1 s; 7.50 s for 0.4 s) |

Every 0.1 s of the new hover and its hand-over to the travel moves a pixel by 16 or more (measure.py's threshold for a hold: it compares frames 0.1 s apart at 320 px wide), so none of it measures as a hold. The holds measure.py still lists in the new clip are the lab's own rests: its start (0 to 0.6), S1 after the settle to the lab's cut (2.0 to 3.1; in the film 1g's singing starts 0.1 s after the settle), P7 before the lift (3.3; in the film Merc is talking and the hosts idle) and its end. measure.py's own summaries: `review/critic-kit-01/work/m-lift/summary.md` (before) and `lab/kit-lift/measure-clip/summary.md` (after).
