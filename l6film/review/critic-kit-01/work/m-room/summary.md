# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/kit-room/clip.mp4`

| Property | Value |
| --- | --- |
| Duration | 33.600 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | none |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 3.6 s (3.2 s per 30 s), longest 0.3 s.
**Final hold:** 0.1 s.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.3 s |  |
| 0.40 s | 0.2 s |  |
| 2.60 s | 0.3 s |  |
| 3.50 s | 0.2 s |  |
| 7.80 s | 0.3 s |  |
| 8.20 s | 0.1 s |  |
| 16.20 s | 0.3 s |  |
| 17.80 s | 0.3 s |  |
| 18.20 s | 0.2 s |  |
| 27.70 s | 0.2 s |  |
| 28.00 s | 0.1 s |  |
| 29.20 s | 0.3 s |  |
| 30.00 s | 0.3 s |  |
| 32.70 s | 0.2 s |  |
| 33.00 s | 0.3 s |  |
| 33.40 s | 0.1 s | final hold |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 0.7 s | 113 | small element moving |
| 2.40 s | 0.6 s | 113 | small element moving |
| 3.10 s | 0.3 s | 94 | small element moving |
| 3.50 s | 0.4 s | 114 | small element moving |
| 7.70 s | 9.1 s | 109 | small element moving |
| 17.60 s | 9.3 s | 103 | small element moving |
| 27.50 s | 0.6 s | 98 | small element moving |
| 29.10 s | 0.5 s | 115 | small element moving |
| 29.80 s | 3.7 s | 101 | small element moving, runs to the end |

0 shorter run(s) totalling 0.0 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.400 s | jump | 0.17 | 0.15% |
| 2.367 s | jump | 0.18 | 0.18% |
| 3.033 s | jump | 11.42 | 4.88% |
| 3.433 s | jump | 11.41 | 5.00% |
| 3.800 s | jump | 0.16 | 0.17% |
| 8.200 s | jump | 0.18 | 0.17% |
| 11.533 s | jump | 0.13 | 0.15% |
| 13.200 s | jump | 0.13 | 0.15% |
| 14.033 s | jump | 0.12 | 0.15% |
| 14.600 s | jump | 0.13 | 0.14% |
| 15.700 s | jump | 0.12 | 0.14% |
| 18.200 s | jump | 0.21 | 0.19% |
| 26.800 s | jump | 0.18 | 0.15% |
| 29.633 s | jump | 7.04 | 3.91% |
| 30.000 s | jump | 0.18 | 0.17% |
| 31.100 s | jump | 0.15 | 0.15% |
| 31.267 s | jump | 0.16 | 0.15% |
| 31.433 s | jump | 0.16 | 0.16% |
| 31.767 s | jump | 0.14 | 0.15% |
| 31.933 s | jump | 0.15 | 0.15% |

49 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 3.23 on the scale of `frames.csv`, against a median frame change of 0.076, a 95th percentile of 1.46 and a largest of 11.42 at 3.033 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

No audio stream.

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 7 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
