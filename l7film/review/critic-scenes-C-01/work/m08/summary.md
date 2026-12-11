# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/lab/s08-middle/draft-30fps.mp4`

| Property | Value |
| --- | --- |
| Duration | 66.267 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 5.6 s (2.5 s per 30 s), longest 0.4 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 3.50 s | 0.1 s |  |
| 3.90 s | 0.3 s |  |
| 6.20 s | 0.1 s |  |
| 9.70 s | 0.1 s |  |
| 11.10 s | 0.1 s |  |
| 11.50 s | 0.4 s |  |
| 12.30 s | 0.1 s |  |
| 12.50 s | 0.2 s |  |
| 13.50 s | 0.1 s |  |
| 13.70 s | 0.2 s |  |
| 14.60 s | 0.1 s |  |
| 16.20 s | 0.1 s |  |
| 17.10 s | 0.1 s |  |
| 17.30 s | 0.1 s |  |
| 17.50 s | 0.2 s |  |
| 18.30 s | 0.1 s |  |
| 20.70 s | 0.1 s |  |
| 25.60 s | 0.1 s |  |
| 33.10 s | 0.1 s |  |
| 37.20 s | 0.1 s |  |
| 38.10 s | 0.1 s |  |
| 38.80 s | 0.1 s |  |
| 40.00 s | 0.1 s |  |
| 42.00 s | 0.2 s |  |
| 44.10 s | 0.1 s |  |
| 46.50 s | 0.1 s |  |
| 48.40 s | 0.3 s |  |
| 50.10 s | 0.1 s |  |
| 50.30 s | 0.1 s |  |
| 50.60 s | 0.1 s |  |
| 54.40 s | 0.1 s |  |
| 54.70 s | 0.2 s |  |
| 56.20 s | 0.2 s |  |
| 58.50 s | 0.1 s |  |
| 61.40 s | 0.1 s |  |
| 61.80 s | 0.1 s |  |
| 62.20 s | 0.1 s |  |
| 63.20 s | 0.1 s |  |
| 63.60 s | 0.1 s |  |
| 65.30 s | 0.1 s |  |
| 65.50 s | 0.2 s |  |
| 66.00 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.10 s | 0.3 s | 71 | small element moving |
| 2.90 s | 4.4 s | 172 | small element moving |
| 7.40 s | 18.8 s | 161 | small element moving |
| 32.90 s | 1.7 s | 160 | small element moving |
| 35.60 s | 1.1 s | 159 | small element moving |
| 36.80 s | 3.4 s | 152 | small element moving |
| 40.50 s | 0.6 s | 101 | small element moving |
| 41.20 s | 11.6 s | 159 | small element moving |
| 53.10 s | 0.3 s | 71 | small element moving |
| 54.20 s | 0.3 s | 20 |  |
| 54.70 s | 3.1 s | 157 | small element moving |
| 57.90 s | 2.4 s | 156 | small element moving |
| 60.50 s | 5.7 s | 158 | small element moving, runs to the end |

13 shorter run(s) totalling 1.5 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 27.367 s | pop | 0.34 | 0.32% |
| 27.467 s | jump | 0.18 | 0.20% |
| 27.833 s | pop | 0.32 | 0.23% |
| 28.567 s | jump | 0.27 | 0.20% |
| 28.833 s | jump | 0.23 | 0.21% |
| 29.100 s | pop | 0.31 | 0.30% |
| 29.600 s | jump | 0.34 | 0.22% |
| 29.667 s | jump | 0.23 | 0.27% |
| 30.500 s | jump | 0.28 | 0.21% |
| 30.600 s | jump | 0.40 | 0.39% |
| 30.767 s | jump | 0.27 | 0.24% |
| 30.833 s | pop | 0.32 | 0.20% |
| 31.033 s | jump | 0.27 | 0.32% |
| 31.300 s | jump | 0.21 | 0.20% |
| 31.367 s | jump | 0.37 | 0.22% |
| 31.600 s | jump | 0.41 | 0.42% |
| 31.867 s | jump | 0.47 | 0.52% |
| 32.100 s | pop | 0.48 | 0.36% |
| 32.667 s | jump | 0.27 | 0.32% |
| 32.867 s | jump | 0.41 | 0.21% |

18 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 8.49 on the scale of `frames.csv`, against a median frame change of 0.027, a 95th percentile of 0.34 and a largest of 2.13 at 1.667 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -21.1 LUFS, loudness range 5.4 LU, true peak -1.5 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -24.1, 4s -23.4, 5s -20.9, 6s -21.8, 7s -21.4, 8s -21.1, 9s -21.4, 10s -19.5, 11s -20.5, 12s -20.5, 13s -22.6, 14s -23.8, 15s -24.1, 16s -24.3, 17s -21.4, 18s -21.3, 19s -21.2, 20s -22.5, 21s -21.9, 22s -21.4, 23s -23.1, 24s -26.0, 25s -30.7, 26s -25.9, 27s -25.9, 28s -27.7, 29s nan, 30s nan, 31s nan, 32s nan, 33s nan, 34s -23.5, 35s -22.4, 36s -21.2, 37s -21.9, 38s -21.6, 39s -21.7, 40s -23.2, 41s -21.9, 42s -22.1, 43s -22.1, 44s -21.9, 45s -21.9, 46s -21.8, 47s -21.1, 48s -21.0, 49s -20.9, 50s -21.8, 51s -21.4, 52s -21.3, 53s -21.4, 54s -19.8, 55s -19.7, 56s -20.7, 57s -23.0, 58s -22.8, 59s -22.7, 60s -20.5, 61s -20.8, 62s -20.5, 63s -22.5, 64s -21.7, 65s -22.5, 66s -23.5

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 14 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`, `sheet-14.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
