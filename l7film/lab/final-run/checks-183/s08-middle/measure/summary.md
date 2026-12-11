# Measurement

File: `lab/final-run/clips-183/s08-middle-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 66.867 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.6 s (0.3 s per 30 s), longest 0.1 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 1.30 s | 0.1 s |  |
| 3.40 s | 0.1 s |  |
| 40.00 s | 0.1 s |  |
| 61.50 s | 0.1 s |  |
| 63.30 s | 0.1 s |  |
| 66.00 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.10 s | 0.3 s | 42 |  |
| 2.90 s | 0.7 s | 193 | small element moving |
| 3.80 s | 0.3 s | 64 | small element moving |
| 4.20 s | 2.7 s | 155 | small element moving |
| 8.00 s | 2.4 s | 159 | small element moving |
| 12.50 s | 1.7 s | 107 | small element moving |
| 15.30 s | 0.9 s | 152 | small element moving |
| 18.20 s | 0.7 s | 77 | small element moving |
| 19.50 s | 0.3 s | 58 | small element moving |
| 20.00 s | 6.4 s | 156 | small element moving |
| 28.70 s | 0.3 s | 28 |  |
| 33.00 s | 0.3 s | 26 |  |
| 33.40 s | 1.4 s | 157 | small element moving |
| 35.80 s | 0.8 s | 132 | small element moving |
| 36.80 s | 1.3 s | 151 | small element moving |
| 38.30 s | 2.4 s | 157 | small element moving |
| 40.80 s | 0.3 s | 157 | small element moving |
| 42.40 s | 0.4 s | 198 | small element moving |
| 42.90 s | 0.8 s | 208 | small element moving |
| 43.80 s | 0.7 s | 143 | small element moving |
| 44.70 s | 0.9 s | 134 | small element moving |
| 46.30 s | 2.6 s | 154 | small element moving |
| 49.20 s | 0.6 s | 49 | small element moving |
| 50.00 s | 0.4 s | 152 | small element moving |
| 50.50 s | 0.8 s | 107 | small element moving |
| 52.30 s | 0.6 s | 212 | small element moving |
| 53.50 s | 1.0 s | 162 | small element moving |
| 55.60 s | 2.5 s | 149 | small element moving |
| 58.40 s | 0.6 s | 134 | small element moving |
| 59.50 s | 1.6 s | 156 | small element moving |
| 61.30 s | 1.3 s | 143 | small element moving |
| 62.70 s | 0.7 s | 131 | small element moving |
| 63.90 s | 0.6 s | 58 | small element moving |
| 64.60 s | 0.7 s | 72 | small element moving |
| 65.40 s | 0.7 s | 73 | small element moving |
| 66.20 s | 0.6 s | 140 | small element moving, runs to the end |

30 shorter run(s) totalling 4.0 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.433 s | jump | 0.34 | 0.49% |
| 0.467 s | jump | 0.33 | 0.46% |
| 0.500 s | jump | 0.38 | 0.56% |
| 0.567 s | jump | 0.33 | 0.56% |
| 1.050 s | jump | 0.31 | 0.52% |
| 1.467 s | jump | 0.26 | 0.43% |
| 11.017 s | jump | 0.31 | 0.47% |
| 26.583 s | jump | 0.25 | 0.26% |
| 26.817 s | pop | 0.22 | 0.20% |
| 28.317 s | pop | 0.18 | 0.13% |
| 29.317 s | pop | 0.19 | 0.12% |
| 29.567 s | pop | 0.26 | 0.12% |
| 30.317 s | pop | 0.26 | 0.14% |
| 30.817 s | pop | 0.21 | 0.14% |
| 31.567 s | pop | 0.20 | 0.12% |
| 32.067 s | pop | 0.24 | 0.16% |
| 32.567 s | pop | 0.24 | 0.14% |
| 32.817 s | pop | 0.25 | 0.14% |
| 33.350 s | jump | 0.08 | 0.20% |
| 34.733 s | jump | 0.08 | 0.20% |

24 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 8.26 on the scale of `frames.csv`, against a median frame change of 0.040, a 95th percentile of 0.22 and a largest of 1.37 at 1.667 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -16.3 LUFS, loudness range 5.3 LU, true peak -1.3 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -17.5, 4s -15.6, 5s -14.7, 6s -16.8, 7s -17.5, 8s -18.0, 9s -16.2, 10s -16.4, 11s -15.5, 12s -16.9, 13s -16.1, 14s -16.6, 15s -16.3, 16s -18.2, 17s -17.3, 18s -16.4, 19s -15.5, 20s -16.4, 21s -16.4, 22s -17.0, 23s -16.4, 24s -19.0, 25s -20.6, 26s -21.3, 27s -20.5, 28s -19.4, 29s -21.3, 30s -20.7, 31s -20.7, 32s -20.7, 33s -20.7, 34s -19.8, 35s -16.8, 36s -15.4, 37s -16.0, 38s -17.1, 39s -17.3, 40s -15.8, 41s -16.1, 42s -16.1, 43s -15.3, 44s -15.7, 45s -15.4, 46s -15.9, 47s -16.4, 48s -17.4, 49s -17.5, 50s -17.3, 51s -17.1, 52s -16.8, 53s -15.9, 54s -16.5, 55s -17.2, 56s -16.3, 57s -15.4, 58s -15.3, 59s -16.7, 60s -16.7, 61s -15.6, 62s -15.3, 63s -15.7, 64s -18.2, 65s -16.4, 66s -16.2

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 14 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`, `sheet-14.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
