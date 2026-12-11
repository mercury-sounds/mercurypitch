# Measurement

File: `lab/s08-middle/draft-30fps.mp4`

| Property | Value |
| --- | --- |
| Duration | 66.267 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.7 s (0.3 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 12.60 s | 0.1 s |  |
| 25.60 s | 0.1 s |  |
| 37.20 s | 0.1 s |  |
| 46.50 s | 0.1 s |  |
| 54.70 s | 0.2 s |  |
| 64.80 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.10 s | 0.3 s | 70 | small element moving |
| 2.90 s | 0.5 s | 205 | small element moving |
| 3.60 s | 2.8 s | 172 | small element moving |
| 7.40 s | 2.5 s | 161 | small element moving |
| 12.20 s | 1.2 s | 108 | small element moving |
| 14.60 s | 1.3 s | 121 | small element moving |
| 17.40 s | 0.5 s | 76 | small element moving |
| 18.60 s | 0.3 s | 148 | small element moving |
| 19.10 s | 7.1 s | 198 | small element moving |
| 28.10 s | 0.8 s | 33 |  |
| 32.90 s | 1.7 s | 159 | small element moving |
| 35.60 s | 1.7 s | 158 | small element moving |
| 37.50 s | 1.9 s | 155 | small element moving |
| 39.50 s | 0.7 s | 84 | small element moving |
| 40.50 s | 0.3 s | 102 | small element moving |
| 41.20 s | 0.4 s | 104 | small element moving |
| 41.70 s | 0.7 s | 198 | small element moving |
| 42.60 s | 0.6 s | 143 | small element moving |
| 43.60 s | 0.6 s | 75 | small element moving |
| 44.90 s | 2.5 s | 155 | small element moving |
| 48.00 s | 0.3 s | 59 | small element moving |
| 48.40 s | 0.5 s | 58 | small element moving |
| 49.00 s | 0.7 s | 128 | small element moving |
| 50.80 s | 0.6 s | 211 | small element moving |
| 52.00 s | 0.8 s | 161 | small element moving |
| 53.10 s | 0.3 s | 71 | small element moving |
| 54.20 s | 2.1 s | 160 | small element moving |
| 56.80 s | 1.0 s | 47 |  |
| 57.90 s | 0.3 s | 61 | small element moving |
| 58.30 s | 2.0 s | 158 | small element moving |
| 60.50 s | 1.3 s | 65 | small element moving |
| 61.90 s | 0.5 s | 152 | small element moving |
| 63.10 s | 0.9 s | 57 | small element moving |
| 64.20 s | 0.8 s | 158 | small element moving |
| 65.10 s | 1.1 s | 55 | small element moving, runs to the end |

23 shorter run(s) totalling 2.7 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 20.200 s | pop | 0.15 | 0.33% |
| 26.367 s | jump | 0.36 | 0.34% |
| 26.600 s | jump | 0.35 | 0.28% |
| 26.867 s | jump | 0.36 | 0.22% |
| 27.100 s | jump | 0.36 | 0.27% |
| 27.367 s | jump | 0.31 | 0.24% |
| 27.600 s | jump | 0.43 | 0.27% |
| 27.867 s | jump | 0.31 | 0.21% |
| 28.100 s | jump | 0.26 | 0.20% |
| 29.100 s | jump | 0.29 | 0.20% |
| 30.100 s | jump | 0.39 | 0.28% |
| 30.867 s | jump | 0.32 | 0.21% |
| 31.100 s | jump | 0.34 | 0.21% |
| 31.600 s | jump | 0.37 | 0.22% |
| 31.867 s | jump | 0.40 | 0.24% |
| 32.100 s | jump | 0.44 | 0.23% |
| 32.367 s | jump | 0.38 | 0.22% |
| 32.600 s | jump | 0.38 | 0.24% |
| 33.133 s | jump | 0.11 | 0.27% |
| 34.533 s | jump | 0.10 | 0.23% |

19 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 8.24 on the scale of `frames.csv`, against a median frame change of 0.076, a 95th percentile of 0.39 and a largest of 2.16 at 1.667 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -21.1 LUFS, loudness range 5.4 LU, true peak -1.5 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -24.1, 4s -23.4, 5s -20.9, 6s -21.8, 7s -21.4, 8s -21.1, 9s -21.4, 10s -19.5, 11s -20.5, 12s -20.5, 13s -22.6, 14s -23.8, 15s -24.1, 16s -24.3, 17s -21.4, 18s -21.3, 19s -21.2, 20s -22.5, 21s -21.9, 22s -21.4, 23s -23.1, 24s -26.0, 25s -30.7, 26s -25.9, 27s -25.9, 28s -27.7, 29s nan, 30s nan, 31s nan, 32s nan, 33s nan, 34s -23.5, 35s -22.4, 36s -21.2, 37s -21.9, 38s -21.6, 39s -21.7, 40s -23.2, 41s -21.9, 42s -22.1, 43s -22.1, 44s -21.9, 45s -21.9, 46s -21.8, 47s -21.1, 48s -21.0, 49s -20.9, 50s -21.8, 51s -21.4, 52s -21.3, 53s -21.4, 54s -19.8, 55s -19.7, 56s -20.7, 57s -23.0, 58s -22.8, 59s -22.7, 60s -20.5, 61s -20.8, 62s -20.5, 63s -22.5, 64s -21.7, 65s -22.5, 66s -23.5

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 14 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`, `sheet-14.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
