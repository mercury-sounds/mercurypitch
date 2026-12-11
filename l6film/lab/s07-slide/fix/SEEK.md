# Seek order (LEAD-ANSWERS 116)

`seekorder.mjs` (this folder): each case a fresh page of the probe's harness, the scene seeked as listed, then a
screenshot and the scene's DOM as drawn (every element's attributes; `seek/*-dom.txt`, sha256 in `seek/REPORT-*.txt`).
`cmp.py` gives the pixel differences against the frame seeked first. "Straight" is a run in order over the last second
(1/60 s steps) to the frame.

| Scene, frame | Code | After the earlier frames (vs seeked first) | Straight run in order (vs seeked first) | DOM |
| - | - | - | - | - |
| S7 59.00, after 19.6 and 35.92 | before this round | 3,957 px differ, 198 by 16 or more, max 68 (the critic's numbers exactly) | 884 px, max 1 | after differs: the ghost line's stale paths, hidden letter faces |
| S7 59.00 | before, the ghost line's group set `display: none` by hand | 0 px | 890 px, max 2 | |
| S7 59.00 | this round (the scene takes the ghost out of the paint while it is out) | 6 px, max 2 | 884 px, max 1 | after still differs only in invisible elements |
| S6 54.20, after 20.0 and 34.5 | this round | 0 px | 1,091 px, 3 by 16 or more, max 20 (hairline ends at the leap's bead edges, x 1416 and 1546) | identical in all three |
| S5 38.90, after 10.0 and 25.0 | this round | 0 px | 134 px, max 1 | identical in all three |

Through HyperFrames' own snapshot (the critic's way, `seek-hf-first/`, `seek-hf-after/`): S7 59.00 alone against
19.6, 35.92, 59.0 in one run: 6 px differ, max 2.

What carried state: the kit's `L.tuneChart` does not redraw a line whose alpha is 0, so the ghost line (gone from
54.55, as the line comes home) kept the paths its last visible draw gave it, at C, exactly under the line. Seeked
first, the ghost was never drawn and has no paths. It shows nothing (its group's opacity is 0), but its presence under
the line changed how Chromium rasterised the line's and beads' edges. S7 now sets the ghost's group `display: none`
while its alpha is 0, so a stale ghost is never painted; while it shows, the kit redraws it every frame from `t`.

What remains is the browser's: with the DOM identical, a straight run in order differs from a fresh seek by 1 or 2
levels (S5, S7) and in S6 by up to 20 levels on 3 pixels where a hairline meets a bead's edge.
