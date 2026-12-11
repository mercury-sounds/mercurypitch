# Clearance through motion: compositions/s07-slide.html

Written by `tools/clearance.mjs` (LEAD-ANSWERS 70, 90): every type box (ink, the board's model) against every stroke, bead and other type box, 3584 frames at 60 fps over 0-59.715 s (59.72 of the page's 59.72 s). Minimum 12 px.

**17 failures**: a pair closer than 12 px in the middle of a window than at both of its ends (motion), or ending a window under 12 px when its first sample was 12 px or more, or absent (arrives).

| Type | Against | Least (px) | At (s) | Window (s) | First / last sample (px) | Why |
| - | - | - | - | - | - | - |
| "03" #38 | circle in bead < line < lines #41 | -15.0 | 0.383 | 0-59.715 | - / - | motion |
| "03" #38 | path in line < lines < tune-units #39 | -1.5 | 0.383 | 0-59.715 | - / - | motion |
| "03" #38 | path in line < lines < tune-units #40 | -1.5 | 0.383 | 0-59.715 | - / - | motion |
| "03" #38 | path in guess #2 | -1.5 | 0.383 | 0-59.715 | - / - | motion |
| "Slide the whole tune" #42 | line in gap-measure < specimen #43 | -1.0 | 0.383 | 0-59.715 | - / - | motion |
| "Slide the whole tune" #42 | line in gap-measure < specimen #45 | -1.0 | 0.383 | 0-59.715 | - / - | motion |
| "Slide the whole tune" #42 | line in gap-measure < specimen #46 | -1.0 | 0.383 | 0-59.715 | - / - | motion |
| "Slide the whole tune" #42 | line in gap-measure < specimen #47 | -1.0 | 0.500 | 0-59.715 | - / - | motion |
| "Slide the whole tune" #42 | line in gap-measure < specimen #49 | -1.0 | 2.167 | 0-59.715 | - / - | motion |
| "Slide the whole tune" #42 | line in gap-measure < specimen #51 | 3.5 | 2.233 | 0-59.715 | - / - | motion |
| "Slide the whole tune" #42 | circle in bead < specimen #52 | 4.5 | 2.233 | 0-59.715 | - / - | motion |
| "03" #38 | circle in bead < line < lines #50 | 6.9 | 2.233 | 0-59.715 | - / - | motion |
| "C" #55 | circle in line < lines < tune-units #77 | 7.0 | 36.649 | 0-59.715 | - / - | motion |
| "C" #54 | circle in line < lines < tune-units #78 | 7.0 | 37.149 | 0-59.715 | - / - | motion |
| "by the same interval" #81 | "every note moved" #80 | 11.0 | 41.216 | 0-59.715 | - / 11.0 | arrives |
| "03" #38 | circle in bead < line < lines #48 | 11.9 | 1.867 | 0-59.715 | - / - | motion |
| "Do-re-mi" #84 | line in names-switch #85 | 11.9 | 49.799 | 0-59.715 | - / 11.9 | arrives |

## Under 12 px through a whole window (a still's clearance: the board's, listed, not failed)

| Type | Against | Least (px) | At (s) |
| - | - | - | - |
| "0" #1 | path in guess #2 | -1.5 | 0.000 |

## From 12 to 13 px (listed)

| Type | Against | Least (px) | At (s) |
| - | - | - | - |
| "C" #55 | circle in bead < line < lines #48 | 12.2 | 35.916 |
| "C" #55 | circle in bead < line < lines #76 | 12.2 | 35.916 |
