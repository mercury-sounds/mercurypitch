# Measurement

File: `lab/final-run/clips/s07-slide-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 62.517 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.9 s (0.9 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 4.50 s | 0.1 s |  |
| 4.70 s | 0.1 s |  |
| 9.70 s | 0.2 s |  |
| 10.90 s | 0.2 s |  |
| 20.70 s | 0.1 s |  |
| 26.40 s | 0.1 s |  |
| 26.80 s | 0.1 s |  |
| 31.70 s | 0.1 s |  |
| 32.80 s | 0.1 s |  |
| 33.70 s | 0.1 s |  |
| 44.90 s | 0.1 s |  |
| 45.90 s | 0.1 s |  |
| 51.90 s | 0.1 s |  |
| 52.90 s | 0.1 s |  |
| 59.50 s | 0.1 s |  |
| 62.30 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.60 s | 0.3 s | 44 |  |
| 3.30 s | 8.2 s | 158 | small element moving |
| 12.10 s | 4.4 s | 154 | small element moving |
| 17.50 s | 0.4 s | 68 | small element moving |
| 18.10 s | 0.4 s | 71 | small element moving |
| 20.10 s | 14.2 s | 202 | small element moving |
| 34.40 s | 0.3 s | 156 | small element moving |
| 36.60 s | 1.4 s | 217 | small element moving |
| 41.10 s | 0.5 s | 36 |  |
| 41.70 s | 6.8 s | 152 | small element moving |
| 48.70 s | 5.8 s | 157 | small element moving |
| 55.50 s | 0.3 s | 125 | small element moving |
| 56.60 s | 5.9 s | 156 | small element moving, runs to the end |

7 shorter run(s) totalling 0.8 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.333 s | jump | 0.54 | 0.11% |
| 38.350 s | jump | 0.17 | 0.14% |
| 38.717 s | jump | 0.15 | 0.13% |
| 39.250 s | jump | 0.14 | 0.12% |
| 40.100 s | jump | 0.08 | 0.03% |
| 40.167 s | jump | 0.16 | 0.13% |
| 40.583 s | jump | 0.14 | 0.14% |
| 41.067 s | jump | 0.14 | 0.13% |

## Loop seam

From the last frame back to the first: 8.96 on the scale of `frames.csv`, against a median frame change of 0.015, a 95th percentile of 0.32 and a largest of 2.40 at 55.033 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -16.1 LUFS, loudness range 3.1 LU, true peak -2.7 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -22.7, 4s -21.0, 5s -19.3, 6s -16.8, 7s -16.1, 8s -14.9, 9s -16.2, 10s -16.6, 11s -17.3, 12s -16.2, 13s -15.7, 14s -15.7, 15s -17.8, 16s -20.3, 17s -20.9, 18s -17.0, 19s -15.9, 20s -15.3, 21s -16.5, 22s -15.9, 23s -17.9, 24s -17.6, 25s -18.1, 26s -16.7, 27s -16.2, 28s -16.8, 29s -16.7, 30s -16.7, 31s -16.3, 32s -16.8, 33s -16.1, 34s -15.8, 35s -15.9, 36s -15.9, 37s -15.8, 38s -16.3, 39s -17.7, 40s -18.2, 41s -17.3, 42s -17.4, 43s -17.7, 44s -17.9, 45s -16.6, 46s -15.5, 47s -15.3, 48s -15.7, 49s -14.7, 50s -15.3, 51s -16.1, 52s -17.6, 53s -16.9, 54s -17.0, 55s -19.0, 56s -16.3, 57s -15.2, 58s -14.6, 59s -16.2, 60s -16.9, 61s -17.1, 62s -17.3

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 13 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
