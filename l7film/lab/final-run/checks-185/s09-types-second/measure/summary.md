# Measurement

File: `lab/final-run/clips-185/s09-types-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 52.050 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.1 s (0.6 s per 30 s), longest 0.1 s.
**Final hold:** 0.1 s.

| Starts | Length | Note |
| --- | --- | --- |
| 1.30 s | 0.1 s |  |
| 3.40 s | 0.1 s |  |
| 4.00 s | 0.1 s |  |
| 10.20 s | 0.1 s |  |
| 14.70 s | 0.1 s |  |
| 15.40 s | 0.1 s |  |
| 16.90 s | 0.1 s |  |
| 17.40 s | 0.1 s |  |
| 17.90 s | 0.1 s |  |
| 38.00 s | 0.1 s |  |
| 40.20 s | 0.1 s |  |
| 51.90 s | 0.1 s | final hold |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.60 s | 0.4 s | 151 | small element moving |
| 1.10 s | 0.4 s | 130 | small element moving |
| 3.10 s | 1.8 s | 129 | small element moving |
| 6.10 s | 1.2 s | 95 | small element moving |
| 8.40 s | 0.8 s | 151 | small element moving |
| 9.30 s | 1.2 s | 146 | small element moving |
| 10.60 s | 0.8 s | 159 | small element moving |
| 11.60 s | 0.8 s | 96 | small element moving |
| 12.60 s | 0.5 s | 86 | small element moving |
| 13.30 s | 0.7 s | 156 | small element moving |
| 14.10 s | 0.7 s | 90 | small element moving |
| 15.30 s | 2.8 s | 153 | small element moving |
| 18.90 s | 1.3 s | 103 | small element moving |
| 21.20 s | 3.7 s | 154 | small element moving |
| 25.00 s | 2.1 s | 138 | small element moving |
| 28.50 s | 0.4 s | 145 | small element moving |
| 30.00 s | 0.6 s | 93 | small element moving |
| 33.20 s | 1.2 s | 95 | small element moving |
| 35.80 s | 0.3 s | 39 |  |
| 36.30 s | 1.4 s | 97 | small element moving |
| 37.90 s | 1.0 s | 157 | small element moving |
| 40.10 s | 0.3 s | 43 |  |
| 40.70 s | 0.9 s | 57 | small element moving |
| 41.70 s | 0.6 s | 157 | small element moving |
| 44.50 s | 0.4 s | 54 | small element moving |
| 45.10 s | 1.9 s | 212 | small element moving |
| 50.00 s | 1.1 s | 155 | small element moving |

9 shorter run(s) totalling 1.2 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.433 s | jump | 0.22 | 0.31% |
| 0.467 s | jump | 0.24 | 0.35% |
| 0.500 s | jump | 0.28 | 0.40% |
| 0.567 s | jump | 0.24 | 0.41% |
| 1.050 s | jump | 0.19 | 0.31% |
| 1.467 s | jump | 0.18 | 0.28% |
| 25.483 s | jump | 0.04 | 0.08% |
| 43.783 s | jump | 0.22 | 0.35% |
| 43.817 s | jump | 0.21 | 0.38% |
| 48.183 s | jump | 0.17 | 0.09% |

## Loop seam

From the last frame back to the first: 14.09 on the scale of `frames.csv`, against a median frame change of 0.041, a 95th percentile of 0.46 and a largest of 1.19 at 31.950 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -15.9 LUFS, loudness range 3.5 LU, true peak -2.9 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -21.2, 4s -18.2, 5s -16.4, 6s -15.8, 7s -15.0, 8s -15.3, 9s -16.9, 10s -18.0, 11s -18.1, 12s -17.0, 13s -16.9, 14s -16.6, 15s -16.1, 16s -16.8, 17s -16.9, 18s -17.6, 19s -16.5, 20s -16.4, 21s -16.3, 22s -16.9, 23s -18.6, 24s -20.9, 25s -21.2, 26s -18.9, 27s -16.0, 28s -15.8, 29s -15.7, 30s -16.7, 31s -16.8, 32s -15.7, 33s -15.9, 34s -15.7, 35s -16.3, 36s -16.1, 37s -15.9, 38s -15.6, 39s -16.6, 40s -17.1, 41s -18.9, 42s -17.0, 43s -17.6, 44s -15.4, 45s -15.9, 46s -15.3, 47s -16.1, 48s -15.6, 49s -16.0, 50s -15.3, 51s -15.5, 52s -16.1

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 11 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
