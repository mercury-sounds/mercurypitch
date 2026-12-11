# Picture against sound (Lesson 7, the sound step)

`tools/sync-check.py` on each sound scene. Every scene's source (`compositions/*.html`, and for S8 the fixed
`assets/lib/gauge.js`) is newer than its 60 fps lab clip, or no 60 fps clip covers its sound. So each scene was
measured on stills rendered now through `tools/lab.mjs` (an unchanged copy, run from a mirror root outside the project):
`sync-check.py --scene <s> --times`, then `tools/sync-stills.py`. Each per-scene report gives its source's time
against its scene file's and the kit's. Shown less heard; a finding is over 33 ms.

| Scene | Source | What was read | Shown less heard (ms) | Over 33 ms |
| ----- | ------ | ------------- | --------------------- | ---------- |
| S1 `twinkle-col` | 113 stills, 12-11 08:14 | 7 lights (the beads) | -38.7 to -12.7 | 1: note 3 (B3, film 23.360), -38.7 |
| S5 `siren` | 81 stills, 12-11 07:54 | sets off; 2 turns | +9.9; +9.0, +9.5 | 0 |
| S6 `siren-trill`, `siren-ng` | 163 stills, 12-11 08:07 | 2 sets off; 4 turns | +22.0, +30.6; +2.0 to +9.0 | 0 |
| S8 `climb` | 213 stills, 12-11 08:03 (the fixed gauge.js) | the light; 24 moves | +0.4; -6.8 to +7.1 | 0 |
| S9 `band-notes` | 98 stills, 12-11 08:30 (made again after the kit's 07:40 change: same table) | 6 lights (the beads) | -4.9 to -2.0 | 0 |
| S11 `model-merc`, `model-tavi` | 163 stills, 12-11 08:10 | 2 sets off; 4 turns | +10.4, +11.2; +11.5 to +17.5 | 0 |

How to read them:

- A still shows the 30 fps frame floor(30 t) / 30 of the time it is asked for (hyperframes 0.8.97's `renderSeek` at its
  canonical 30 fps), so stills sample the scene at 30 fps: a light that steps between two frames is read half-way
  between them (+-17 ms), and the climb's moves, a quarter-second apart, alternate +-7 ms by where they fall between frames.
- S1, note 3: the tune draws a line up to each bead in the 0.2 s before its note, and the line's tip reaches the bead's
  centre in the first frame after the onset (+7 ms), before the bead itself starts to light. The bead's own light is
  a 0.2 s ramp from that frame on (its brightness 0.14, 0.25, 0.38, 0.50, 0.65, 0.83, 0.98 of lit, a frame apart). The
  ramp fitted through it starts 38.7 ms early; in the frames, nothing of the bead lights before its onset. Named, not
  fixed: a reading of the frames, not a measurement.
- A siren's or a model's head moves on at once, so its onset is the moment it sets off (a hinge on its distance from
  where it waited). The head is found as its blurred peak, which its short stroke pulls back while it is starting, so
  a set-off reads a few ms late; the turns, at full speed, do not.

## Renders show the picture one frame late

A render (`hyperframes render`, which the lab clips and the film draft use) shows in its frame k what the timeline shows
at frame k - 1:

| Source | Same picture as the stills? | Shown less heard (ms) | Stills |
| ------ | --------------------------- | --------------------- | ------ |
| `review/sound-01/sync/renders/s09-types-clip-12.50-30fps.mp4` (rendered now, 30 fps, through lab.mjs) | yes, the same files | 6 lights +28.4 to +31.3 | -4.9 to -2.0 |
| `lab/s09-types/draft-30fps.mp4` (12-04 06:10; S9's scene file 06:04) | yes | 6 lights +28.4 to +31.3 | -4.9 to -2.0 |
| `lab/s08-middle/climb-60fps.mp4` (12-04 05:24, before the gauge fix) | the climb's first 8 moves | light +14.8; moves 1 to 8 +16.6 to +17.1 | +0.4; -6.8 to +7.1 |

At every one of S9's six onsets the bead's brightness in the render's frame k equals the still's in frame k - 1. At
30 fps that is 33 ms: on the film, every light, set-off, turn and move above reads about 33 ms later than in this
table (S6's `siren-ng` set-off near +64 ms, S1's beads -6 to +21). For the director: the picture's renderer, not the
sound.

## The climb before the gauge fix

`s08-middle-climb60-before-fix.md`: S8's 60 fps clip from before LEAD-ANSWERS 179 reads moves 9 to 23 at +266 ms
(the known kit finding, LEAD-ANSWERS 178: 250 ms, plus the render's frame) and does not reach move 24 in its span.
On stills of the fixed kit every move is within 7 ms.
