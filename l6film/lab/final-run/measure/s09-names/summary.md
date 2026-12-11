# Measurement

File: `lab/final-run/clips/s09-names-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 68.100 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.3 s (0.6 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 3.80 s | 0.1 s |  |
| 4.20 s | 0.1 s |  |
| 28.20 s | 0.1 s |  |
| 31.70 s | 0.1 s |  |
| 32.10 s | 0.1 s |  |
| 32.90 s | 0.1 s |  |
| 33.80 s | 0.2 s |  |
| 39.20 s | 0.1 s |  |
| 40.30 s | 0.1 s |  |
| 49.70 s | 0.1 s |  |
| 61.30 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.60 s | 0.3 s | 39 |  |
| 3.50 s | 1.3 s | 137 | small element moving |
| 5.10 s | 2.5 s | 97 | small element moving |
| 7.80 s | 0.5 s | 69 | small element moving |
| 8.40 s | 0.3 s | 68 | small element moving |
| 9.30 s | 1.4 s | 151 | small element moving |
| 11.00 s | 0.5 s | 67 | small element moving |
| 11.90 s | 0.5 s | 83 | small element moving |
| 12.50 s | 0.3 s | 126 | small element moving |
| 13.30 s | 0.6 s | 72 | small element moving |
| 14.10 s | 0.4 s | 70 | small element moving |
| 14.70 s | 0.5 s | 66 | small element moving |
| 16.70 s | 0.4 s | 151 | small element moving |
| 23.30 s | 0.5 s | 152 | small element moving |
| 27.00 s | 0.3 s | 156 | small element moving |
| 28.00 s | 0.3 s | 43 |  |
| 28.50 s | 5.7 s | 155 | small element moving |
| 34.30 s | 2.7 s | 187 | small element moving |
| 37.50 s | 0.4 s | 135 | small element moving |
| 38.00 s | 10.1 s | 168 | small element moving |
| 48.30 s | 6.5 s | 157 | small element moving |
| 55.10 s | 1.0 s | 156 | small element moving |
| 57.10 s | 0.6 s | 149 | small element moving |
| 57.90 s | 0.4 s | 117 | small element moving |
| 59.60 s | 1.3 s | 162 | small element moving |
| 61.30 s | 0.6 s | 52 | small element moving |
| 63.60 s | 3.0 s | 173 | small element moving |
| 66.70 s | 1.3 s | 168 | small element moving, runs to the end |

12 shorter run(s) totalling 2.0 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.333 s | jump | 0.51 | 0.26% |
| 9.167 s | jump | 0.08 | 0.06% |
| 10.917 s | jump | 0.12 | 0.06% |
| 12.567 s | jump | 0.08 | 0.06% |
| 13.750 s | jump | 0.08 | 0.07% |
| 15.867 s | jump | 0.10 | 0.10% |
| 15.983 s | jump | 0.11 | 0.07% |
| 16.867 s | jump | 0.08 | 0.06% |
| 17.383 s | jump | 0.13 | 0.14% |
| 19.067 s | jump | 0.13 | 0.17% |

## Loop seam

From the last frame back to the first: 11.60 on the scale of `frames.csv`, against a median frame change of 0.041, a 95th percentile of 0.56 and a largest of 4.31 at 27.650 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -16.2 LUFS, loudness range 3.9 LU, true peak -2.8 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -22.7, 4s -18.0, 5s -16.3, 6s -15.0, 7s -16.0, 8s -14.8, 9s -14.9, 10s -15.3, 11s -18.1, 12s -18.8, 13s -18.8, 14s -18.1, 15s -19.8, 16s -18.2, 17s -18.6, 18s -16.8, 19s -16.7, 20s -16.6, 21s -16.8, 22s -16.3, 23s -15.6, 24s -16.3, 25s -15.3, 26s -15.9, 27s -16.3, 28s -17.7, 29s -16.1, 30s -15.8, 31s -15.7, 32s -16.5, 33s -16.8, 34s -17.6, 35s -17.6, 36s -16.4, 37s -16.8, 38s -17.6, 39s -17.4, 40s -16.4, 41s -16.5, 42s -17.0, 43s -18.1, 44s -16.8, 45s -17.6, 46s -19.1, 47s -23.6, 48s -21.9, 49s -17.6, 50s -15.0, 51s -14.7, 52s -15.6, 53s -16.6, 54s -16.2, 55s -16.2, 56s -17.4, 57s -19.2, 58s -18.7, 59s -18.6, 60s -18.0, 61s -16.7, 62s -16.6, 63s -16.2, 64s -16.3, 65s -15.8, 66s -16.7, 67s -17.8, 68s -18.9

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 14 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`, `sheet-14.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
