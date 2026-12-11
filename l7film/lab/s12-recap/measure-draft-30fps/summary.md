# Measurement

File: `lab/s12-recap/draft-30fps.mp4`

| Property | Value |
| --- | --- |
| Duration | 79.200 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.5 s (0.6 s per 30 s), longest 0.5 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 2.60 s | 0.2 s |  |
| 8.90 s | 0.1 s |  |
| 19.90 s | 0.1 s |  |
| 33.70 s | 0.1 s |  |
| 43.90 s | 0.1 s |  |
| 52.60 s | 0.2 s |  |
| 69.40 s | 0.1 s |  |
| 77.20 s | 0.1 s |  |
| 77.70 s | 0.5 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.80 s | 0.3 s | 40 |  |
| 2.50 s | 0.6 s | 82 | small element moving |
| 4.30 s | 5.3 s | 170 | small element moving |
| 9.80 s | 0.5 s | 131 | small element moving |
| 10.40 s | 0.3 s | 114 | small element moving |
| 10.90 s | 2.3 s | 159 | small element moving |
| 13.30 s | 0.4 s | 153 | small element moving |
| 15.80 s | 2.7 s | 173 | small element moving |
| 18.80 s | 1.3 s | 107 | small element moving |
| 20.70 s | 0.7 s | 153 | small element moving |
| 22.30 s | 0.7 s | 165 | small element moving |
| 24.30 s | 0.4 s | 34 |  |
| 25.10 s | 0.4 s | 163 | small element moving |
| 25.60 s | 2.0 s | 157 | small element moving |
| 28.10 s | 4.7 s | 178 | small element moving |
| 33.40 s | 0.4 s | 47 |  |
| 35.40 s | 0.5 s | 160 | small element moving |
| 36.30 s | 0.7 s | 164 | small element moving |
| 40.40 s | 0.4 s | 83 | small element moving |
| 41.50 s | 0.8 s | 156 | small element moving |
| 42.80 s | 0.5 s | 180 | small element moving |
| 43.80 s | 0.5 s | 28 |  |
| 45.00 s | 0.7 s | 90 | small element moving |
| 50.20 s | 0.3 s | 33 |  |
| 51.10 s | 2.5 s | 175 | small element moving |
| 54.20 s | 2.2 s | 169 | small element moving |
| 56.50 s | 0.4 s | 136 | small element moving |
| 57.00 s | 0.5 s | 135 | small element moving |
| 57.90 s | 0.4 s | 136 | small element moving |
| 58.80 s | 0.4 s | 125 | small element moving |
| 59.40 s | 0.4 s | 133 | small element moving |
| 60.30 s | 0.4 s | 122 | small element moving |
| 60.80 s | 0.5 s | 165 | small element moving |
| 62.60 s | 0.3 s | 167 | small element moving |
| 63.30 s | 1.1 s | 142 | small element moving |
| 64.90 s | 2.4 s | 135 | small element moving |
| 67.60 s | 0.8 s | 172 | small element moving |
| 68.50 s | 0.4 s | 182 | small element moving |
| 69.00 s | 1.1 s | 167 | small element moving |
| 71.40 s | 3.2 s | 168 | small element moving |
| 74.80 s | 3.8 s | 167 | small element moving |

27 shorter run(s) totalling 3.4 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 3.133 s | pop | 0.22 | 0.05% |
| 7.867 s | jump | 0.04 | 0.04% |
| 21.067 s | pop | 0.06 | 0.05% |
| 54.600 s | pop | 0.09 | 0.06% |
| 64.133 s | pop | 0.07 | 0.06% |
| 73.133 s | pop | 0.07 | 0.06% |

## Loop seam

From the last frame back to the first: 5.31 on the scale of `frames.csv`, against a median frame change of 0.086, a 95th percentile of 0.70 and a largest of 6.23 at 49.533 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -21.0 LUFS, loudness range 4.5 LU, true peak -1.5 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -21.4, 4s -21.5, 5s -23.6, 6s -28.0, 7s -25.9, 8s -23.1, 9s -21.4, 10s -21.9, 11s -20.8, 12s -21.1, 13s -21.0, 14s -23.6, 15s -21.8, 16s -22.1, 17s -22.6, 18s -28.2, 19s -25.0, 20s -22.7, 21s -20.6, 22s -21.4, 23s -21.4, 24s -22.7, 25s -22.1, 26s -22.6, 27s -22.6, 28s -21.6, 29s -21.8, 30s -22.9, 31s -29.1, 32s -25.5, 33s -21.0, 34s -20.6, 35s -20.3, 36s -22.4, 37s -21.6, 38s -23.8, 39s -25.4, 40s -23.6, 41s -22.9, 42s -22.3, 43s -22.3, 44s -22.3, 45s -20.9, 46s -22.6, 47s -19.9, 48s -20.6, 49s -19.8, 50s -23.2, 51s -22.1, 52s -22.0, 53s -22.2, 54s -23.2, 55s -21.0, 56s -19.8, 57s -19.9, 58s -22.2, 59s -21.7, 60s -21.5, 61s -21.1, 62s -22.1, 63s -21.9, 64s -22.5, 65s -21.6, 66s -21.5, 67s -21.9, 68s -21.5, 69s -21.5, 70s -21.4, 71s -22.0, 72s -22.9, 73s -22.0, 74s -21.8, 75s -21.2, 76s -20.8, 77s -21.7, 78s -23.5, 79s -27.3

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 16 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`, `sheet-14.jpg`, `sheet-15.jpg`, `sheet-16.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
