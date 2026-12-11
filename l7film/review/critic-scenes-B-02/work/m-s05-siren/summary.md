# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/lab/s05-siren/clip.mp4`

| Property | Value |
| --- | --- |
| Duration | 32.700 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | none |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.6 s (0.6 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 5.20 s | 0.1 s |  |
| 17.40 s | 0.1 s |  |
| 21.60 s | 0.1 s |  |
| 24.80 s | 0.1 s |  |
| 25.00 s | 0.2 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 2.20 s | 1.6 s | 175 | small element moving |
| 3.90 s | 3.2 s | 201 | small element moving |
| 13.20 s | 0.4 s | 142 | small element moving |
| 14.70 s | 1.9 s | 170 | small element moving |
| 16.70 s | 1.5 s | 156 | small element moving |
| 18.90 s | 1.5 s | 182 | small element moving |
| 20.80 s | 3.2 s | 160 | small element moving |
| 24.20 s | 0.3 s | 155 | small element moving |
| 24.70 s | 7.9 s | 181 | small element moving, runs to the end |

8 shorter run(s) totalling 1.0 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 16.500 s | jump | 0.04 | 0.04% |
| 19.200 s | jump | 0.04 | 0.04% |

## Loop seam

From the last frame back to the first: 8.55 on the scale of `frames.csv`, against a median frame change of 0.075, a 95th percentile of 0.48 and a largest of 1.06 at 1.067 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

No audio stream.

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 7 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
