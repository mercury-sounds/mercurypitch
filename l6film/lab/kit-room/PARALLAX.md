# Do the slow pushes show their parallax, with no change of light?

Written by `lab/kit-src/parallax.py` (LEAD-ANSWERS 73 and 88; kit critics 01 and 02, item 5, by their method). For each slow push, the still at rest before it and the still at its middle (each push's progress 0.5). "Before" is `lab/kit-src/room-before.html`: the same page with the rig's parallax throughout (far 0.25, near 1.6) and no light, the kit before LEAD-ANSWERS 73 and 88. "Now" is `lab/kit-src/room.html`: the slow pushes at far 0 and near 2.5 (`L.SLOW_K`), no change of light. Levels 0 to 255.

## The far layer against the chart, mid-push

The stave lines (the far layer) in a column at the frame's left (x 20 to 200, away from the chart): the y of the three lines from y 150 down at rest, and in the middle frame warped back by the chart's transform; their mean shift is the far layer's separation from the chart there. The rig's geometry gives each layer's worst corner against the chart.

| Push | Before: lines, separation | Now: lines, separation | Rig mid-push, before: far, near (px) | Rig mid-push, now: far, near (px) |
| - | - | - | - | - |
| 6 % push to F-two | y 186, 208, 230 to 192, 213, 235: 5.3 px | y 186, 208, 230 to 194, 215, 237: 7.3 px | 30.4, 24.3 | 40.5, 60.7 |
| 6 % push to F-swap | y 186, 208, 230 to 199, 221, 242: 12.7 px | y 186, 208, 230 to 204, 225, 247: 17.3 px | 30.2, 24.1 | 40.2, 60.3 |
| 3 % push to F-end | y 186, 208, 230 to 189, 211, 233: 3.0 px | y 186, 208, 230 to 191, 212, 234: 4.3 px | 12.4, 9.9 | 16.5, 24.8 |

## The light: the top band's 99th-percentile luma

The raw frames' top band (y 0 to 250, the frame-fixed label masked out): at rest before the push, and mid-push.

| Push | Before: rest, mid-push | Now: rest, mid-push |
| - | - | - |
| 6 % push to F-two | 33.0, 33.0 | 33.0, 33.0 |
| 6 % push to F-swap | 33.0, 32.0 | 33.0, 32.0 |
| 3 % push to F-end | 33.0, 33.0 | 33.0, 33.0 |

## What moved against the chart

The middle frame warped back by the chart's transform, less the rest frame, over the top band: what is left moved against the chart (the staves, the bokeh, the dust).

| Push | Before: mean, 99th pct, pixels >= 4 | Now: mean, 99th pct, pixels >= 4 |
| - | - | - |
| 6 % push to F-two | 1.06, 6.6, 6.9 % | 1.18, 6.9, 8.8 % |
| 6 % push to F-swap | 1.18, 6.8, 7.6 % | 1.35, 7.2, 11.2 % |
| 3 % push to F-end | 0.99, 6.5, 7.0 % | 1.07, 6.7, 8.0 % |

Each `parallax-<framing>.png`: the rest frame's top 420 px, the middle frame warped back, and their difference times 8 (half size), now.
