# Probe: s03-promise

Written by `lab/s01-cold-open/probe.mjs` from `lab/s03-promise/probe-checks.js` (Chromium with the film's fonts; scenes loaded: s02-title, s03-promise). Each row is a scene seeked to a scene time, a value read from the DOM in screen px after every layer's transform, and the HANDOFFS or board value it must match within the tolerance (2 px unless given).

**45 of 45 pass.**

| At | Check | Measured | Wanted | Tol | Pass |
| - | - | - | - | - | - |
| 0 | cut S2 to S3: the bead in flight, S2 at its end against S3 at 0 (distance, px) | 0 | 0 | 0.05 | yes |
| 0 | ... its place and radius on screen (S3) | 342.5, 688.3, 23.8 | 342.5, 688.3, 23.8 | 2 | yes |
| 0 | cut S2 to S3: the rows at P0 under F-start, S2 against S3 (x0, x1, y0, y1) | 210.0, 1950.0, 2.5, 723.3 | 210.0, 1950.0, 2.5, 723.3 | 2 | yes |
| 0 | ... the rows' left edge feathered alike in both (the mask's ramp in chart units: 120 px on screen at 1.5x, x 210 to 330) | 340 to 420 units, alpha 0 to 1 | 340 to 420 units, alpha 0 to 1 | 2 | yes |
| 0 | ... sixteen rows at full in both | 16 16 | 16 16 | 2 | yes |
| 0 | S3 opens at F-start (s, ox, oy) | 1.5, -300.0, -215.0 | 1.5, -300.0, -215.0 | 2 | yes |
| 0 | S2's last 60 fps frame to S3's first: the bead moves (px, one frame of its flight) | 5.11 | < 12 | 2 | yes |
| 0.02 | the line draws from the cut (141): its drawn share one frame in, and the flying bead over its root (distance to (330, 700) less its radius) | 0.00; 0.033; -11.7 | 0.00; 0.033; < 0 | 2 | yes |
| 0.12 | the bead landed on the first place: (330, 700), r 30 | 330.0, 700.0, 30.0 | 330.0, 700.0, 30.0 | 2 | yes |
| 0.12 | the flying bead handed over (hidden) | none | none | 2 | yes |
| 0.12 | the seven places at F-start, (330, 700) to (1770, 385): worst centre error (px) | 0 | 0 | 2 | yes |
| 0.12 | the pull has not started (it starts at 0.30) | 1.5 | 1.5 | 0.0001 | yes |
| 0.62 | the kicker, in from b4's first word (film 44.32): its text, start x, baseline, size, weight, tracking (em), fill; its layer whole and at rest | BY THE END 120.0, 110.0, 30.0 500 0.18 rgb(168, 179, 191) JetBrains Mono | 1 translate3d(0px, 0px, 0px) | BY THE END 120.0, 110.0, 30.0 500 0.18 rgb(168, 179, 191) JetBrains Mono | 1 translate3d(0px, 0px, 0px) | 2 | yes |
| 0.62 | ... its ink on screen (x0, x1, y0, y1): 120 px from the left edge, clear of the chart (the highest bead's top at F-start is y 265) | 120.0, 354.0, 88.0, 110.0 | x 120 to about 354, y 88 to 110 | 2 | yes |
| 0.12 | ... half in after 0.1 s (0.2 s, linear), gliding in from the left in its own layer (a CSS move) | 0.5 css, from the left | 0.5 css, from the left | 2 | yes |
| 8.9 | ... it leaves up fast with the labels from b4's end + 0.03 (film 53.20 to 53.50): alpha half way, at the end | 0.5 0 | 0.5 0 | 2 | yes |
| 0.02 | the four landings (film 44.32, 45.71, 47.94, 50.86): the closest two (the kicker to "step or leap") | 1.39 | >= 0.4 | 2 | yes |
| 1.41 | "step or leap" as it lands: x 836 to 1149, y 550 to 604, 59 px | 836.1, 1149.3, 549.5, 605.6, 59.0 | 836, 1149, 550, 604, 59 | 2 | yes |
| 1.51 | ... half in after 0.1 s (0.2 s, linear), in its own layer | 0.5 | 0.5 | 0.01 | yes |
| 3.64 | "intervals by tunes you know" as it lands: x 809 to 1450, y 157 to 206, 52 px | 809.0, 1450.3, 157.0, 206.6, 52.3 | 809, 1450, 157, 206, 52 | 2 | yes |
| 3.74 | ... half in after 0.1 s (0.2 s, linear), in its own layer | 0.5 | 0.5 | 0.01 | yes |
| 6.56 | "one phrase · two starting notes" as it lands: x 767 to 1343, y 578 to 617, 42 px | 767.4, 1342.4, 577.5, 617.3, 41.8 | 767, 1343, 578, 617, 42 | 2 | yes |
| 6.66 | ... half in after 0.1 s (0.2 s, linear), in its own layer | 0.5 | 0.5 | 0.01 | yes |
| 8.06 | the second start, 0.4 s after "two" (film 51.96; in over 0.2 s, pulsed once with the first bead): a full chrome bead (its group, chrome, ghost alpha), three rows over bead 1 (dx, dy on screen), at its size (radius, the first bead's) | 1 1 0; 0.0, -90.0; 22.5, 22.5 | 1 1 0; 0, -90 x the scale; equal | 2 | yes |
| 8.26 | ... it settles to its ghost ring over 0.4 s, linear (film 52.56 to 52.96): chrome and ghost alpha half way, and at the end; then it stands 0.24 s as a ring before it leaves | 0.5 0.5 | 0 1 | 0.5 0.5 | 0 1 | 2 | yes |
| 8.66 | the second start settled, at F0: a ghost bead at (420, 520) | 420.0, 520.0 | 420.0, 520.0 | 2 | yes |
| 8.66 | ... its arrow from (420, 581.25) up to (420, 548.75) at rest, 8 px short of each bead (LEAD-ANSWERS 118; y top, y bottom) | 548.8, 581.3 | 548.8, 581.3 | 2 | yes |
| 8.66 | at F0 the three labels on one left edge (their start x), baselines 540, 250 and 600 | 760.0, 760.0, 760.0, 540.0, 250.0, 600.0 | 760.0, 760.0, 760.0, 540.0, 250.0, 600.0 | 2 | yes |
| 0.3 | the rows' left edge through the pull: the edge's own alpha at 1.5x, 1.4x (film 46.89), under 1.3x (film 47.99) and F0 | 1.50x: 0.00, 1.40x: 0.49, 1.30x: no mask, 1.00x: no mask | 1.50x: 0.00, 1.40x: about 0.50, 1.30x: no mask, 1.00x: no mask | 2 | yes |
| 0.3 | the pull to F0: the layers part. A corner mark's travel on the far, mid and near layers (px), and the far and near layers' slide against the chart | far 82, mid 246, near 328; far 164, near 82 | three different travels (a push or a pull, not a zoom) | 2 | yes |
| 4.2 | ... at its middle the bokeh and the staves are lifted (their alpha; 0.2 and 0.25 at rest) | 0.26 0.27 | > 0.2, > 0.25 | 2 | yes |
| 8.09 | the pull has landed on F0 (s, ox, oy) | 1.0, 0.0, 0.0 | 1.0, 0.0, 0.0 | 2 | yes |
| 8.09 | the pull's length (the board: 7.8 s, 44.60 to 52.40) | 7.79 | 7.8 | 0.05 | yes |
| 9.05 | up fast, half way: the labels' alpha linear | 0.5 | 0.5 | 0.01 | yes |
| 9.05 | ... their rise on power3.in (16 px x 0.5 to the 4th = 1 px), a CSS move | -1 | -1 | 0.05 | yes |
| 9.47 | S3's end: the line on C at P0, F0: worst centre error (px), r 20 | 0 | 0 | 0.5 | yes |
| 9.47 | ... the labels and the second start gone | 0 0 0 0 | 0 0 0 0 | 2 | yes |
| 9.47 | ... Tavi landed at her corner: body x 1720 to 1880, y 648 to 840 | 1720.5, 1879.5, 648.0, 840.0 | 1720.5, 1879.5, 648.0, 840.0 | 2 | yes |
| 8.1 | her leap starts on her pass's first frame (the board: 52.39, 1.38 s before b4a) | 8.1 | 8.09 | 0.02 | yes |
| 9.47 | ... Merc landed at his corner (141: in by 53.5): body x 30 to 190, y 648 to 840 | 30.5, 189.5, 648.0, 840.0 | 30.5, 189.5, 648.0, 840.0 | 2 | yes |
| 8.1 | ... his leap starts with hers, on his pass's first frame shown early | 8.1 | 8.1 | 0.001 | yes |
| 8.78 | ... landed and settled by film 53.08 (before 53.5): body x 30 to 190 | 30.5, 189.5 | 30.5, 189.5 | 2 | yes |
| 9.18 | ... the stand-in's switch (film 53.500) one frame before: the leap's and the stand-in's opacity | 1.00 0.00 | 1.00 0.00 | 2 | yes |
| 9.25 | ... the stand-in's switch (film 53.500) half way: the leap's and the stand-in's opacity | 1.00 0.50 | 1.00 0.50 | 2 | yes |
| 9.32 | ... the stand-in's switch (film 53.500) done: the leap's and the stand-in's opacity | 0.00 1.00 | 0.00 1.00 | 2 | yes |
