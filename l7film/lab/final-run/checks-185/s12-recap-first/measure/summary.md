# Measurement

File: `lab/final-run/clips-185/s12-recap-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 80.233 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.8 s (0.3 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 12.10 s | 0.1 s |  |
| 26.40 s | 0.1 s |  |
| 48.10 s | 0.1 s |  |
| 53.10 s | 0.1 s |  |
| 78.40 s | 0.1 s |  |
| 78.70 s | 0.2 s |  |
| 79.30 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.70 s | 0.3 s | 89 | small element moving |
| 2.40 s | 0.6 s | 72 | small element moving |
| 4.30 s | 7.1 s | 176 | small element moving |
| 11.50 s | 0.4 s | 121 | small element moving |
| 12.10 s | 0.3 s | 54 | small element moving |
| 12.50 s | 1.7 s | 78 | small element moving |
| 14.30 s | 0.6 s | 138 | small element moving |
| 17.10 s | 2.7 s | 169 | small element moving |
| 19.90 s | 1.3 s | 171 | small element moving |
| 21.30 s | 0.4 s | 70 | small element moving |
| 21.80 s | 0.8 s | 73 | small element moving |
| 23.50 s | 0.7 s | 156 | small element moving |
| 25.40 s | 0.3 s | 44 |  |
| 26.20 s | 0.3 s | 45 |  |
| 26.60 s | 1.1 s | 141 | small element moving |
| 27.80 s | 0.6 s | 135 | small element moving |
| 29.20 s | 5.0 s | 168 | small element moving |
| 35.90 s | 0.9 s | 158 | small element moving |
| 37.50 s | 0.5 s | 81 | small element moving |
| 38.50 s | 0.3 s | 171 | small element moving |
| 40.50 s | 0.3 s | 170 | small element moving |
| 41.50 s | 0.3 s | 64 | small element moving |
| 42.50 s | 0.3 s | 159 | small element moving |
| 42.90 s | 0.3 s | 89 | small element moving |
| 43.50 s | 0.3 s | 146 | small element moving |
| 45.20 s | 0.5 s | 92 | small element moving |
| 48.00 s | 0.4 s | 77 | small element moving |
| 50.70 s | 2.2 s | 179 | small element moving |
| 53.00 s | 1.0 s | 158 | small element moving |
| 54.50 s | 2.5 s | 171 | small element moving |
| 57.10 s | 0.4 s | 143 | small element moving |
| 57.90 s | 0.6 s | 133 | small element moving |
| 58.60 s | 0.7 s | 140 | small element moving |
| 59.40 s | 0.7 s | 139 | small element moving |
| 60.90 s | 0.5 s | 164 | small element moving |
| 61.50 s | 0.3 s | 144 | small element moving |
| 63.50 s | 0.3 s | 131 | small element moving |
| 64.30 s | 1.0 s | 132 | small element moving |
| 66.00 s | 2.1 s | 158 | small element moving |
| 68.30 s | 0.5 s | 124 | small element moving |
| 68.90 s | 0.8 s | 178 | small element moving |
| 69.80 s | 0.8 s | 134 | small element moving |
| 71.80 s | 7.8 s | 180 | small element moving |

28 shorter run(s) totalling 3.7 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 34.167 s | jump | 0.07 | 0.12% |
| 39.500 s | jump | 0.34 | 0.41% |

## Loop seam

From the last frame back to the first: 5.17 on the scale of `frames.csv`, against a median frame change of 0.040, a 95th percentile of 0.41 and a largest of 5.17 at 50.000 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -16.0 LUFS, loudness range 5.0 LU, true peak -3.1 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -16.3, 4s -16.9, 5s -18.2, 6s -24.4, 7s -21.6, 8s -18.1, 9s -16.6, 10s -17.1, 11s -17.2, 12s -17.0, 13s -15.9, 14s -15.7, 15s -16.5, 16s -16.9, 17s -17.3, 18s -17.9, 19s -20.5, 20s -21.3, 21s -20.1, 22s -16.3, 23s -15.8, 24s -15.3, 25s -16.8, 26s -16.6, 27s -16.4, 28s -16.4, 29s -16.6, 30s -17.9, 31s -19.4, 32s -26.0, 33s -22.0, 34s -18.6, 35s -16.5, 36s -16.1, 37s -16.1, 38s -16.3, 39s -17.5, 40s -20.0, 41s -20.5, 42s -18.2, 43s -17.1, 44s -15.9, 45s -16.3, 46s -17.1, 47s -16.8, 48s -16.2, 49s -14.6, 50s -16.0, 51s -17.9, 52s -19.5, 53s -18.2, 54s -16.7, 55s -18.0, 56s -17.2, 57s -17.4, 58s -15.6, 59s -16.6, 60s -15.9, 61s -16.3, 62s -16.1, 63s -15.1, 64s -15.2, 65s -16.0, 66s -16.8, 67s -16.2, 68s -15.7, 69s -16.6, 70s -18.8, 71s -16.9, 72s -17.5, 73s -16.4, 74s -16.5, 75s -15.6, 76s -15.5, 77s -16.4, 78s -16.9, 79s -18.9, 80s -22.0

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 17 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`, `sheet-14.jpg`, `sheet-15.jpg`, `sheet-16.jpg`, `sheet-17.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
