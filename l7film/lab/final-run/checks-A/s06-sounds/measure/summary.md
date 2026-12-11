# Measurement

File: `lab/final-run/clips/s06-sounds-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 61.033 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.8 s (0.4 s per 30 s), longest 0.1 s.
**Final hold:** 0.1 s.

| Starts | Length | Note |
| --- | --- | --- |
| 1.30 s | 0.1 s |  |
| 3.40 s | 0.1 s |  |
| 24.70 s | 0.1 s |  |
| 26.60 s | 0.1 s |  |
| 43.40 s | 0.1 s |  |
| 45.50 s | 0.1 s |  |
| 55.90 s | 0.1 s |  |
| 60.60 s | 0.1 s |  |
| 60.90 s | 0.1 s | final hold |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 2.40 s | 11.7 s | 169 | small element moving |
| 19.90 s | 0.9 s | 157 | small element moving |
| 20.90 s | 1.1 s | 162 | small element moving |
| 22.10 s | 0.3 s | 68 | small element moving |
| 23.10 s | 3.9 s | 157 | small element moving |
| 27.10 s | 2.7 s | 170 | small element moving |
| 30.50 s | 2.8 s | 159 | small element moving |
| 33.40 s | 3.5 s | 161 | small element moving |
| 38.00 s | 3.6 s | 160 | small element moving |
| 41.70 s | 2.0 s | 186 | small element moving |
| 44.50 s | 8.4 s | 201 | small element moving |
| 53.20 s | 0.5 s | 129 | small element moving |
| 53.80 s | 0.7 s | 129 | small element moving |
| 54.60 s | 4.0 s | 158 | small element moving |
| 59.10 s | 0.3 s | 200 | small element moving |
| 59.50 s | 1.5 s | 74 | small element moving, runs to the end |

2 shorter run(s) totalling 0.3 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.433 s | jump | 0.32 | 0.45% |
| 0.467 s | jump | 0.34 | 0.52% |
| 0.500 s | jump | 0.38 | 0.56% |
| 0.567 s | jump | 0.35 | 0.55% |
| 1.050 s | jump | 0.33 | 0.54% |
| 1.467 s | jump | 0.28 | 0.42% |
| 2.967 s | jump | 0.03 | 0.06% |
| 10.517 s | jump | 0.08 | 0.13% |
| 11.300 s | jump | 0.05 | 0.10% |
| 20.233 s | pop | 0.03 | 0.04% |
| 21.650 s | jump | 0.05 | 0.10% |
| 21.983 s | jump | 0.07 | 0.11% |
| 36.850 s | jump | 0.05 | 0.05% |
| 37.883 s | jump | 0.17 | 0.03% |
| 45.083 s | pop | 0.03 | 0.08% |
| 49.583 s | pop | 0.05 | 0.10% |
| 51.967 s | jump | 0.08 | 0.12% |

## Loop seam

From the last frame back to the first: 11.32 on the scale of `frames.csv`, against a median frame change of 0.030, a 95th percentile of 0.29 and a largest of 1.66 at 0.033 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -16.2 LUFS, loudness range 3.6 LU, true peak -2.9 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -20.0, 4s -15.9, 5s -15.7, 6s -15.8, 7s -17.8, 8s -16.9, 9s -16.2, 10s -16.6, 11s -16.0, 12s -18.0, 13s -19.3, 14s -27.9, 15s -22.6, 16s -19.7, 17s -17.9, 18s -17.7, 19s -17.7, 20s -17.9, 21s -18.1, 22s -18.2, 23s -16.5, 24s -15.0, 25s -15.3, 26s -16.1, 27s -17.7, 28s -17.2, 29s -15.9, 30s -16.0, 31s -16.2, 32s -17.1, 33s -16.5, 34s -15.8, 35s -15.9, 36s -15.8, 37s -16.2, 38s -16.1, 39s -17.8, 40s -16.1, 41s -17.0, 42s -16.2, 43s -16.9, 44s -16.9, 45s -16.6, 46s -16.1, 47s -16.4, 48s -15.5, 49s -17.1, 50s -16.6, 51s -17.3, 52s -16.4, 53s -16.2, 54s -16.1, 55s -17.4, 56s -19.0, 57s -19.1, 58s -17.7, 59s -15.7, 60s -15.1, 61s -15.7

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 13 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
