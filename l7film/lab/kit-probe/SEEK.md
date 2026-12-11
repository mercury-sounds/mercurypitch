# Seek order on every kit lab page

Written by `lab/kit-src/seekcmp.py` from `lab/kit-src/probe.mjs --seek`: each case is one late frame rendered on a fresh page directly, and on a fresh page after the earlier frames named, in Chromium with the film's fonts and the kit. A frame must not depend on the frames before it: 0 pixels is the pass.

| Page | Frame (s) | After (s) | Pixels that differ | By 16 or more | Largest |
| - | - | - | - | - | - |
| kit-bands | 17.20 | 7.9, 14.6 | 0 | 0 | 0 |
| kit-bands | 22.30 | 9.3, 17.2 | 0 | 0 | 0 |
| kit-bands | 7.90 | 0.8, 2.4 | 0 | 0 | 0 |
| kit-bench | 12.80 | 5, 10 | 0 | 0 | 0 |
| kit-bench | 3.40 | 5, 8.4 | 0 | 0 | 0 |
| kit-bench | 5.00 | 1.5, 2.4 | 0 | 0 | 0 |
| kit-bench | 7.00 | 3.4, 5.8 | 0 | 0 | 0 |
| kit-cards | 18.20 | 11.6, 15.4 | 0 | 0 | 0 |
| kit-cards | 27.80 | 18.2, 21 | 0 | 0 | 0 |
| kit-cards | 33.40 | 27.8, 30 | 0 | 0 | 0 |
| kit-cards | 38.80 | 33.4, 36.6 | 0 | 0 | 0 |
| kit-cards | 8.60 | 3.8, 4.9 | 0 | 0 | 0 |
| kit-chart | 14.60 | 6, 9.5 | 0 | 0 | 0 |
| kit-chart | 19.90 | 12.3, 16 | 0 | 0 | 0 |
| kit-chart | 22.60 | 9, 19 | 0 | 0 | 0 |
| kit-column | 10.80 | 2, 6.9 | 0 | 0 | 0 |
| kit-column | 13.50 | 5.5, 12.4 | 0 | 0 | 0 |
| kit-column | 5.50 | 1.6, 3 | 0 | 0 | 0 |
| kit-folds | 10.00 | 5, 8.6 | 0 | 0 | 0 |
| kit-folds | 2.00 | 0.4, 1 | 0 | 0 | 0 |
| kit-folds | 5.00 | 2, 3 | 0 | 0 | 0 |
| kit-folds | 7.60 | 3, 5 | 0 | 0 | 0 |
| kit-gauge | 12.00 | 5.4, 8.4 | 0 | 0 | 0 |
| kit-gauge | 17.40 | 8.4, 16 | 0 | 0 | 0 |
| kit-gauge | 19.60 | 12, 18.7 | 0 | 0 | 0 |
| kit-guide | 17.60 | 4.4, 9 | 0 | 0 | 0 |
| kit-guide | 33.60 | 20.2, 30.6 | 0 | 0 | 0 |
| kit-guide | 37.00 | 23.5, 33.6 | 0 | 0 | 0 |
| kit-guide | 44.50 | 37, 42.6 | 0 | 0 | 0 |
| kit-guide | 47.30 | 44.5, 45.52 | 0 | 0 | 0 |
| kit-hops | 0.68 | 1.325, 0.4833 | 0 | 0 | 0 |
| kit-hops | 1.80 | 0.675, 1.325 | 0 | 0 | 0 |
| kit-leaps | 0.47 | 0.9, 0.666667 | 0 | 0 | 0 |
| kit-leaps | 0.90 | 0.466667, 0.266667 | 0 | 0 | 0 |
| kit-legacy | 1.80 | 0.5, 1.3 | 0 | 0 | 0 |
| kit-legacy | 3.00 | 0.8, 2.2 | 0 | 0 | 0 |
| kit-range | 16.00 | 9.4, 14.9 | 0 | 0 | 0 |
| kit-range | 4.40 | 0.6, 3 | 0 | 0 | 0 |
| kit-range | 9.40 | 4.4, 6 | 0 | 0 | 0 |
| kit-room | 10.50 | 3, 7.4 | 0 | 0 | 0 |
| kit-room | 18.40 | 10.5, 15 | 0 | 0 | 0 |
| kit-room | 2.00 | 0.3, 1.1 | 0 | 0 | 0 |
| kit-room | 27.30 | 18.4, 24 | 0 | 0 | 0 |
| kit-room | 32.30 | 27.3, 30.7 | 0 | 0 | 0 |
| kit-room | 34.50 | 32.3, 34.1 | 0 | 0 | 0 |
| kit-room | 41.10 | 34.5, 38 | 0 | 0 | 0 |
| kit-slice | 10.00 | 4.7, 8.4 | 0 | 0 | 0 |
| kit-slice | 13.20 | 9.5, 10.5 | 0 | 0 | 0 |
| kit-slice | 16.20 | 10, 13.9 | 0 | 0 | 0 |
| kit-turn | 20.60 | 10.6, 15.6 | 0 | 0 | 0 |
| kit-turn | 25.40 | 9.2, 20.6 | 0 | 0 | 0 |
| kit-turn | 31.60 | 25.4, 29.2 | 0 | 0 | 0 |
| kit-turn | 9.20 | 3.2, 5.4 | 0 | 0 | 0 |
