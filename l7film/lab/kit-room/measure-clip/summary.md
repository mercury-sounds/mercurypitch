# Measurement

File: `lab/kit-room/clip.mp4`

| Property | Value |
| --- | --- |
| Duration | 41.400 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | none |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.4 s (0.3 s per 30 s), longest 0.1 s.
**Final hold:** 0.1 s.

| Starts | Length | Note |
| --- | --- | --- |
| 0.20 s | 0.1 s |  |
| 12.20 s | 0.1 s |  |
| 27.20 s | 0.1 s |  |
| 32.20 s | 0.1 s |  |
| 41.20 s | 0.1 s | final hold |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 0.5 s | 43 |  |
| 1.70 s | 0.6 s | 46 |  |
| 3.40 s | 0.7 s | 55 | small element moving |
| 4.20 s | 0.3 s | 77 | small element moving |
| 4.60 s | 0.8 s | 54 | small element moving |
| 6.20 s | 0.6 s | 56 | small element moving |
| 7.10 s | 1.2 s | 54 | small element moving |
| 8.50 s | 0.5 s | 53 | small element moving |
| 9.10 s | 0.8 s | 54 | small element moving |
| 10.00 s | 0.9 s | 77 | small element moving |
| 11.90 s | 0.5 s | 76 | small element moving |
| 18.30 s | 0.4 s | 55 | small element moving |
| 20.00 s | 0.3 s | 77 | small element moving |
| 20.90 s | 0.4 s | 56 | small element moving |
| 27.00 s | 0.6 s | 45 |  |
| 30.30 s | 0.7 s | 76 | small element moving |
| 32.00 s | 0.6 s | 44 |  |
| 33.60 s | 0.3 s | 55 | small element moving |
| 34.60 s | 0.3 s | 78 | small element moving |
| 35.00 s | 6.3 s | 78 | small element moving, runs to the end |

24 shorter run(s) totalling 3.2 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 3.400 s | jump | 0.14 | 0.13% |
| 4.200 s | jump | 5.47 | 4.45% |
| 5.183 s | jump | 0.18 | 0.15% |
| 5.433 s | jump | 0.19 | 0.15% |
| 5.800 s | jump | 0.19 | 0.14% |
| 5.917 s | jump | 0.22 | 0.19% |
| 6.167 s | jump | 0.20 | 0.15% |
| 10.000 s | jump | 0.33 | 0.23% |
| 11.900 s | jump | 0.16 | 0.13% |
| 12.000 s | jump | 0.09 | 0.17% |
| 12.833 s | jump | 0.24 | 0.15% |
| 12.983 s | jump | 0.19 | 0.16% |
| 13.283 s | jump | 0.17 | 0.14% |
| 13.417 s | jump | 0.22 | 0.16% |
| 13.517 s | jump | 0.23 | 0.13% |
| 20.000 s | jump | 6.36 | 4.77% |
| 21.400 s | jump | 0.20 | 0.13% |
| 28.900 s | jump | 4.33 | 5.67% |
| 34.000 s | pop | 1.71 | 0.60% |
| 37.283 s | jump | 0.14 | 0.14% |

18 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 3.25 on the scale of `frames.csv`, against a median frame change of 0.115, a 95th percentile of 0.66 and a largest of 6.36 at 20.000 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

No audio stream.

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 9 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
