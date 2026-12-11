# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/lab/s06-sounds/clip.mp4`

| Property | Value |
| --- | --- |
| Duration | 61.333 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | none |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.5 s (0.7 s per 30 s), longest 0.3 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 1.30 s | 0.1 s |  |
| 23.00 s | 0.1 s |  |
| 25.70 s | 0.2 s |  |
| 27.10 s | 0.1 s |  |
| 28.70 s | 0.1 s |  |
| 29.00 s | 0.1 s |  |
| 46.00 s | 0.1 s |  |
| 47.70 s | 0.1 s |  |
| 48.10 s | 0.1 s |  |
| 52.30 s | 0.1 s |  |
| 52.60 s | 0.1 s |  |
| 55.90 s | 0.3 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.10 s | 0.3 s | 36 |  |
| 2.40 s | 10.9 s | 208 | small element moving |
| 19.10 s | 1.7 s | 161 | small element moving |
| 21.60 s | 3.3 s | 155 | small element moving |
| 25.00 s | 1.1 s | 148 | small element moving |
| 26.20 s | 3.2 s | 157 | small element moving |
| 30.10 s | 6.3 s | 163 | small element moving |
| 37.50 s | 4.1 s | 182 | small element moving |
| 41.70 s | 1.4 s | 185 | small element moving |
| 43.90 s | 8.8 s | 198 | small element moving |
| 53.20 s | 0.4 s | 130 | small element moving |
| 53.70 s | 1.2 s | 162 | small element moving |
| 55.00 s | 3.8 s | 153 | small element moving |
| 59.60 s | 1.7 s | 68 | small element moving, runs to the end |

2 shorter run(s) totalling 0.3 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 28.033 s | pop | 0.05 | 0.04% |
| 45.800 s | pop | 0.04 | 0.04% |

## Loop seam

From the last frame back to the first: 11.32 on the scale of `frames.csv`, against a median frame change of 0.042, a 95th percentile of 0.46 and a largest of 2.20 at 1.667 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

No audio stream.

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 13 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
