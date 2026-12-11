# Measurement

File: `lab/final-run/clips/s11-your-turn-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 111.300 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.8 s (0.5 s per 30 s), longest 0.5 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 52.30 s | 0.1 s |  |
| 53.90 s | 0.1 s |  |
| 62.50 s | 0.2 s |  |
| 63.10 s | 0.1 s |  |
| 63.30 s | 0.4 s |  |
| 63.80 s | 0.2 s |  |
| 92.40 s | 0.1 s |  |
| 92.60 s | 0.5 s |  |
| 101.40 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.10 s | 1.9 s | 227 | small element moving |
| 3.20 s | 0.9 s | 99 | small element moving |
| 4.20 s | 9.0 s | 214 | small element moving |
| 13.80 s | 1.3 s | 72 | small element moving |
| 16.20 s | 2.1 s | 78 | small element moving |
| 18.50 s | 1.0 s | 100 | small element moving |
| 19.80 s | 1.8 s | 138 | small element moving |
| 22.30 s | 1.4 s | 106 | small element moving |
| 24.30 s | 0.6 s | 145 | small element moving |
| 25.00 s | 3.7 s | 162 | small element moving |
| 29.20 s | 2.8 s | 171 | small element moving |
| 32.10 s | 1.2 s | 173 | small element moving |
| 33.60 s | 0.6 s | 122 | small element moving |
| 34.50 s | 7.5 s | 172 | small element moving |
| 42.20 s | 6.8 s | 169 | small element moving |
| 51.20 s | 1.4 s | 150 | small element moving |
| 53.40 s | 1.9 s | 238 | small element moving |
| 55.80 s | 8.4 s | 234 | small element moving |
| 65.40 s | 1.5 s | 109 | small element moving |
| 67.10 s | 0.6 s | 133 | small element moving |
| 68.00 s | 1.1 s | 176 | small element moving |
| 69.30 s | 3.1 s | 163 | small element moving |
| 72.90 s | 0.5 s | 98 | small element moving |
| 73.50 s | 1.1 s | 83 | small element moving |
| 75.90 s | 0.4 s | 96 | small element moving |
| 76.50 s | 3.1 s | 168 | small element moving |
| 79.70 s | 13.6 s | 173 | small element moving |
| 93.60 s | 0.6 s | 138 | small element moving |
| 95.10 s | 0.6 s | 138 | small element moving |
| 96.20 s | 0.8 s | 90 | small element moving |
| 97.10 s | 0.3 s | 58 | small element moving |
| 97.50 s | 0.3 s | 151 | small element moving |
| 97.90 s | 1.3 s | 152 | small element moving |
| 99.30 s | 0.8 s | 84 | small element moving |
| 100.40 s | 1.8 s | 158 | small element moving |
| 102.30 s | 1.9 s | 156 | small element moving |
| 105.00 s | 0.3 s | 94 | small element moving |
| 105.60 s | 0.5 s | 106 | small element moving |
| 107.00 s | 1.6 s | 166 | small element moving |

20 shorter run(s) totalling 2.8 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 2.483 s | pop | 0.03 | 0.04% |
| 12.417 s | jump | 0.05 | 0.10% |
| 26.400 s | jump | 0.04 | 0.05% |
| 33.683 s | jump | 0.06 | 0.09% |
| 50.967 s | jump | 0.07 | 0.04% |
| 67.133 s | pop | 0.05 | 0.04% |
| 68.117 s | jump | 0.06 | 0.06% |
| 73.117 s | jump | 0.12 | 0.16% |
| 76.000 s | jump | 0.12 | 0.16% |
| 96.333 s | jump | 0.10 | 0.09% |
| 99.750 s | jump | 0.05 | 0.06% |
| 100.800 s | jump | 0.06 | 0.10% |

## Loop seam

From the last frame back to the first: 5.28 on the scale of `frames.csv`, against a median frame change of 0.023, a 95th percentile of 0.20 and a largest of 1.40 at 50.400 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -16.1 LUFS, loudness range 3.4 LU, true peak -2.9 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -15.7, 4s -16.7, 5s -19.0, 6s -16.1, 7s -16.1, 8s -15.2, 9s -15.2, 10s -15.4, 11s -16.1, 12s -17.2, 13s -17.7, 14s -16.8, 15s -17.4, 16s -16.1, 17s -15.9, 18s -16.0, 19s -15.9, 20s -17.8, 21s -17.0, 22s -16.6, 23s -15.7, 24s -15.2, 25s -16.1, 26s -15.5, 27s -16.4, 28s -15.5, 29s -17.5, 30s -16.2, 31s -16.6, 32s -15.7, 33s -17.8, 34s -17.6, 35s -18.2, 36s -16.3, 37s -16.3, 38s -15.9, 39s -15.9, 40s -15.8, 41s -16.3, 42s -16.9, 43s -17.4, 44s -16.9, 45s -17.0, 46s -17.5, 47s -17.9, 48s -17.8, 49s -17.8, 50s -16.5, 51s -16.2, 52s -15.4, 53s -16.8, 54s -17.5, 55s -19.2, 56s -17.8, 57s -19.4, 58s -21.3, 59s -49.8, 60s -52.9, 61s -52.8, 62s -52.9, 63s -52.9, 64s -53.0, 65s -23.2, 66s -19.3, 67s -17.9, 68s -17.2, 69s -17.3, 70s -16.4, 71s -18.1, 72s -20.6, 73s -23.9, 74s -17.9, 75s -16.2, 76s -15.6, 77s -16.8, 78s -16.7, 79s -16.2, 80s -15.8, 81s -16.2, 82s -16.6, 83s -16.9, 84s -16.2, 85s -15.9, 86s -16.4, 87s -17.8, 88s -17.6, 89s -16.2, 90s -14.8, 91s -15.4, 92s -16.0, 93s -18.6, 94s -18.8, 95s -18.4, 96s -18.1, 97s -17.6, 98s -17.0, 99s -16.6, 100s -17.2, 101s -17.8, 102s -17.8, 103s -16.1, 104s -16.4, 105s -16.0, 106s -16.3, 107s -16.9, 108s -18.4, 109s -21.0, 110s -19.2, 111s -18.0

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 23 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`, `sheet-14.jpg`, `sheet-15.jpg`, `sheet-16.jpg`, `sheet-17.jpg`, `sheet-18.jpg`, `sheet-19.jpg`, `sheet-20.jpg`, `sheet-21.jpg`, `sheet-22.jpg`, `sheet-23.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
