# The camera clip, move by move

Written by `lab/kit-src/moves.py`. `lab/kit-room/clip.mp4` (36.8 s, 60 fps; `lab/kit-src/room.html`), measured by the skill's `measure.py render` (`measure-clip/`: motion.csv, frames.csv, sheets; `lab/kit-src/measure.sh`). Mean, least and largest luma change against the sample 0.1 s before (0 to 255; measure.py compares at 320 px wide). At rest only the dust moves. One move is shortened for the lab, marked SHORT. The pass into the first bead is `lab/kit-open/` (L.approach); here F-bead and F-start are reached by cuts, as in the film. A slow push (3 s or more, 10 % of scale or less) takes real parallax, far 0 and near 2.5, with no change of light (L.SLOW_K, LEAD-ANSWERS 88): its parallax and its light, measured as the critics measured them, are in `PARALLAX.md`.

| Window (lab s) | Move | Mean | Least | Largest |
| - | - | - | - | - |
| 0.05 to 0.4 | rest at F0 (dust only) | 0.047 | 0.004 | 113 |
| 0.5 to 2.6 | push to F-lift (2.2 s, power2.inOut) | 1.394 | 0.014 | 229 |
| 2.65 to 2.95 | rest at F-lift | 0.011 | 0.006 | 8 |
| 3.85 to 7.8 | pull F-start to F0 (SHORT 4 s of 7.8) | 2.326 | 0.153 | 231 |
| 7.85 to 8.15 | rest at F0 | 0.017 | 0.004 | 4 |
| 8.25 to 16.2 | push to F-two (8 s, L.steady(8); a slow push: far 0, near 2.5) | 0.175 | 0.012 | 109 |
| 16.25 to 16.55 | rest at F-two | 0.009 | 0.005 | 7 |
| 16.65 to 17.8 | pull to F0 (1.2 s) | 1.154 | 0.116 | 214 |
| 18.25 to 26.8 | push to F-swap (8.6 s, L.steady(8.6); a slow push: far 0, near 2.5) | 0.176 | 0.017 | 103 |
| 26.9 to 27.6 | pull to F0 (0.8 s) | 1.846 | 0.092 | 202 |
| 27.7 to 27.95 | rest at F0 | 0.045 | 0.007 | 87 |
| 28.05 to 29.2 | push to F-turn (1.2 s) | 2.470 | 0.058 | 217 |
| 29.25 to 29.55 | rest at F-turn | 0.008 | 0.006 | 12 |
| 30.05 to 36.2 | push to F-end (3 %, 6.2 s, sine.inOut; a slow push: far 0, near 2.5) | 0.106 | 0.015 | 98 |
| 36.25 to 36.75 | rest at F-end | 0.007 | 0.006 | 5 |

The cuts (frames.csv, frame by frame): at 3, one frame (3.017: 11.41), the next 0.1 s at most 0.04 a frame; at 3.4, one frame (3.417: 11.41), the next 0.1 s at most 0.04 a frame; at 29.6, one frame (29.617: 7.02), the next 0.1 s at most 0.06 a frame. At the matched cut (29.6, F-turn to F0, `L.roomCut` over 0.3 s) this lab carries no object across it, so its world jumps to F0 on the cut frame while the room crossfades; in the film the recap's rows hold their pixels on the cut frame (L.RECAP.FROM is F-turn's guide rows), so nothing jumps.

The layers part on every move (the probe, `lab/kit-probe/RESULTS.md`, room: mid-move far < mid < near, all above 1; on a slow push the far layer still, at scale 1, and the near layers 2.5 times the chart), and a slow push changes no light (room: the staves and the bokeh at 0.250 and 0.200 mid-push, as at rest). The two 6 % pushes on `L.steady` never stand still: every 0.5 s window moves the frame's corners 3.4 px or more. The floor (y 840), the frame-fixed label and the two host boxes at the corners hold the same boxes at every probe time (screen space). The type layer's label (rastered at 1.5x, L.typeLayer) lands on its mid-layer twin's left edge within 0.75 px at every framing, and its CSS scale is never above 1 up to F-start.
