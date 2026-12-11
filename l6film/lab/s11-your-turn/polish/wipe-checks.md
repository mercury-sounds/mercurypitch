# Probe: s11-your-turn

Written by `lab/s10-sing/probe.mjs` from `lab/s11-your-turn/probe-checks.js` (Chromium with the film's fonts; scenes loaded: s11-your-turn). Each row is a scene seeked to a scene time, a value read from the DOM in screen px after every layer's transform, and the HANDOFFS or board value it must match within the tolerance (2 px unless given).

**5 of 5 pass.**

| At | Check | Measured | Wanted | Tol | Pass |
| - | - | - | - | - | - |
| - | W1 (401.50, 434.00): front y 435.0 to 829.0; out starts: stop0 0.000, stop1 0.043, stop2 0.085, docS0 0.149, docS1 0.184, docS2 0.217, docS3 0.253, docS4 0.286, docS5 0.322, docS6 0.356 | 0 | 0 | 2 | yes |
| - | W1 (401.50, 434.00): in starts: doc0 0.177, doc1 0.241, doc2 0.276, doc3 0.345, doc4 0.378, doc5 0.448, doc6 0.448; last landed +0.598; last out gone +0.456; t0 401.500 434.000 | 0 | 0 | 2 | yes |
| - | W2 (416.00): front y 151.0 to 829.0; out starts: q 0.000, cap0 0.049, cap1 0.049, cap2 0.087, cap3 0.124, line0 0.095, line1 0.133, either 0.165, br 0.087, doc0 0.198, doc1 0.227, doc2 0.256, doc3 0.286, doc4 0.316, doc5 0.345, doc6 0.375 | 0 | 0 | 2 | yes |
| - | W2 (416.00): in starts: title 0.092, status0 0.141, status1 0.187, status2 0.216, stop0 0.257, stop1 0.290, stop2 0.319, docS0 0.348, docS1 0.378, docS2 0.408, docS3 0.408, docS4 0.437, docS5 0.467, docS6 0.467; last landed +0.617; last out gone +0.475; t0 416.005 | 0 | 0 | 2 | yes |
| - | GLIDE0 434.598 | 0 | 0 | 2 | yes |
