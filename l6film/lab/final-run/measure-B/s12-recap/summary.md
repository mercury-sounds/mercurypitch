# Measurement

File: `lab/final-run/clips/s12-recap-60-B.mp4`

| Property | Value |
| --- | --- |
| Duration | 76.700 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.8 s (0.7 s per 30 s), longest 0.3 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 1.50 s | 0.1 s |  |
| 5.50 s | 0.2 s |  |
| 16.10 s | 0.1 s |  |
| 39.60 s | 0.1 s |  |
| 42.70 s | 0.1 s |  |
| 44.40 s | 0.1 s |  |
| 47.40 s | 0.3 s |  |
| 47.90 s | 0.2 s |  |
| 55.90 s | 0.1 s |  |
| 59.10 s | 0.1 s |  |
| 61.50 s | 0.1 s |  |
| 61.80 s | 0.1 s |  |
| 71.70 s | 0.1 s |  |
| 74.30 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.30 s | 2.4 s | 90 | small element moving |
| 4.60 s | 1.3 s | 155 | small element moving |
| 6.00 s | 6.8 s | 171 | small element moving |
| 12.90 s | 1.3 s | 172 | small element moving |
| 14.80 s | 1.8 s | 122 | small element moving |
| 17.90 s | 1.6 s | 167 | small element moving |
| 19.70 s | 0.5 s | 211 | small element moving |
| 20.40 s | 0.7 s | 166 | small element moving |
| 21.20 s | 3.1 s | 165 | small element moving |
| 24.40 s | 0.7 s | 172 | small element moving |
| 26.20 s | 1.1 s | 116 | small element moving |
| 27.90 s | 1.9 s | 166 | small element moving |
| 31.30 s | 2.0 s | 171 | small element moving |
| 33.40 s | 4.9 s | 174 | small element moving |
| 38.70 s | 2.4 s | 189 | small element moving |
| 41.70 s | 2.9 s | 215 | small element moving |
| 46.80 s | 2.7 s | 119 | small element moving |
| 49.60 s | 0.3 s | 135 | small element moving |
| 50.00 s | 9.6 s | 168 | small element moving |
| 59.80 s | 14.6 s | 172 | small element moving |

10 shorter run(s) totalling 1.2 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 29.767 s | jump | 0.08 | 0.09% |
| 29.800 s | jump | 0.09 | 0.10% |
| 44.633 s | jump | 0.07 | 0.17% |
| 45.533 s | jump | 0.34 | 0.40% |
| 74.550 s | jump | 0.30 | 0.06% |
| 74.617 s | jump | 0.46 | 0.49% |
| 74.800 s | jump | 0.53 | 1.10% |
| 75.033 s | jump | 0.81 | 2.15% |

## Loop seam

From the last frame back to the first: 4.34 on the scale of `frames.csv`, against a median frame change of 0.021, a 95th percentile of 0.47 and a largest of 2.41 at 4.167 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -16.0 LUFS, loudness range 5.8 LU, true peak -2.7 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -15.5, 4s -15.8, 5s -15.2, 6s -18.6, 7s -18.0, 8s -20.9, 9s -21.6, 10s -22.1, 11s -17.8, 12s -17.3, 13s -15.8, 14s -17.5, 15s -16.5, 16s -16.5, 17s -16.3, 18s -16.8, 19s -17.2, 20s -17.1, 21s -16.6, 22s -20.0, 23s -22.1, 24s -22.0, 25s -19.5, 26s -15.8, 27s -16.0, 28s -16.5, 29s -16.6, 30s -16.1, 31s -15.2, 32s -16.9, 33s -17.3, 34s -17.6, 35s -17.2, 36s -17.1, 37s -18.8, 38s -21.9, 39s -22.3, 40s -18.6, 41s -16.5, 42s -14.7, 43s -15.1, 44s -15.5, 45s -18.9, 46s -20.8, 47s -20.9, 48s -21.8, 49s -17.7, 50s -16.8, 51s -15.9, 52s -16.0, 53s -17.1, 54s -16.2, 55s -16.7, 56s -15.9, 57s -15.2, 58s -15.3, 59s -16.4, 60s -18.7, 61s -18.1, 62s -17.7, 63s -16.5, 64s -16.7, 65s -16.6, 66s -15.6, 67s -15.7, 68s -14.8, 69s -16.8, 70s -17.1, 71s -18.0, 72s -15.9, 73s -15.9, 74s -15.6, 75s -18.0, 76s -20.2

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 16 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`, `sheet-14.jpg`, `sheet-15.jpg`, `sheet-16.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
