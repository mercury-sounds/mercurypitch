# Clearance through motion: compositions/s08-middle.html

Written by `tools/clearance.mjs` (LEAD-ANSWERS 70, 90): every type box (ink, the board's model) against every stroke, bead and other type box, 4025 frames at 60 fps over 0-1.85 s, 1.85-7.83 s, 7.83-23 s, 23-25.2 s, 25.2-26.3 s, 26.3-33.6 s, 33.6-34.715 s, 34.715-35.915 s, 35.915-41.36 s, 41.36-50.31 s, 50.31-54.045 s, 54.045-54.85 s, 54.85-55.65 s, 55.65-66.855 s (66.86 of the page's 66.86 s). Minimum 12 px.

**2 failures**: a pair closer than 12 px in the middle of a window than at both of its ends (motion), or ending a window under 12 px when its first sample was 12 px or more, or absent (arrives).

| Type | Against | Least (px) | At (s) | Window (s) | First / last sample (px) | Why |
| - | - | - | - | - | - | - |
| "middle" #5 | rect in mixup-panel #35 | -1.0 | 54.950 | 54.85-55.65 | - / - | motion |
| "the ends" #7 | rect in mixup-panel #35 | -1.0 | 54.950 | 54.85-55.65 | - / - | motion |

## Under 12 px through a whole window (a still's clearance: the board's, listed, not failed)

None.

## From 12 to 13 px (listed)

| Type | Against | Least (px) | At (s) |
| - | - | - | - |
| "push" #14 | path in push-gauge #15 | 12.7 | 26.367 |
| "middle" #5 | rect in slice #32 | 13.0 | 46.793 |

## Inside its own outline (a plate's type, and the drawings of a panel whose outline holds them)

Each one's least margin inside its own outline's inner edge over every frame (negative: across it or outside it, a failure). 6 measured, 0 outside.

| Type or drawing | Outline | Least margin (px) | At (s) |
| - | - | - | - |
| "At the very bottom" #18 | its own outline (rect in pill #19) | 12.4 | 36.448 |
| "Higher up" #20 | its own outline (rect in pill #21) | 12.4 | 36.531 |
| "range" #1 | its own outline (rect in chip #2) | 12.8 | 0.000 |
| "illustration" #3 | its own outline (rect in chip #4) | 12.9 | 0.000 |
| "where singing feels easiest" #26 | its own outline (rect in term-chip #27) | 19.5 | 42.243 |
| "comfortable middle = tessitura" #25 | its own outline (rect in term-chip #27) | 19.6 | 42.243 |
