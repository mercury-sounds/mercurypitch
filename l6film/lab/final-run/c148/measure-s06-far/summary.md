# Measurement

File: `lab/final-run/clips/s06-far-60-148.mp4`

| Property | Value |
| --- | --- |
| Duration | 58.083 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.9 s (1.0 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 6.40 s | 0.2 s |  |
| 10.00 s | 0.1 s |  |
| 10.40 s | 0.1 s |  |
| 13.80 s | 0.1 s |  |
| 29.50 s | 0.1 s |  |
| 29.90 s | 0.1 s |  |
| 30.70 s | 0.2 s |  |
| 34.60 s | 0.1 s |  |
| 37.50 s | 0.1 s |  |
| 43.20 s | 0.1 s |  |
| 51.50 s | 0.2 s |  |
| 53.10 s | 0.1 s |  |
| 54.00 s | 0.1 s |  |
| 56.10 s | 0.1 s |  |
| 57.20 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.50 s | 0.4 s | 81 | small element moving |
| 3.50 s | 1.5 s | 208 | small element moving |
| 5.40 s | 6.9 s | 156 | small element moving |
| 12.50 s | 2.8 s | 209 | small element moving |
| 15.40 s | 3.2 s | 153 | small element moving |
| 18.70 s | 0.4 s | 90 | small element moving |
| 19.20 s | 0.4 s | 132 | small element moving |
| 20.20 s | 0.4 s | 106 | small element moving |
| 21.20 s | 0.7 s | 69 | small element moving |
| 22.20 s | 0.4 s | 149 | small element moving |
| 22.70 s | 0.4 s | 107 | small element moving |
| 23.20 s | 0.4 s | 103 | small element moving |
| 23.70 s | 0.4 s | 91 | small element moving |
| 24.20 s | 0.4 s | 89 | small element moving |
| 25.20 s | 2.8 s | 151 | small element moving |
| 29.20 s | 2.9 s | 197 | small element moving |
| 32.50 s | 0.8 s | 105 | small element moving |
| 33.80 s | 4.3 s | 158 | small element moving |
| 38.40 s | 0.5 s | 217 | small element moving |
| 39.30 s | 4.4 s | 154 | small element moving |
| 43.90 s | 0.7 s | 225 | small element moving |
| 45.00 s | 9.7 s | 228 | small element moving |
| 55.10 s | 2.9 s | 156 | small element moving, runs to the end |

9 shorter run(s) totalling 1.2 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.333 s | jump | 0.61 | 0.13% |
| 14.200 s | jump | 0.07 | 0.04% |
| 14.483 s | pop | 0.04 | 0.04% |
| 14.567 s | pop | 0.05 | 0.04% |
| 14.750 s | pop | 0.05 | 0.04% |
| 31.567 s | jump | 0.05 | 0.08% |
| 31.600 s | jump | 0.05 | 0.08% |
| 31.633 s | jump | 0.05 | 0.09% |
| 31.667 s | jump | 0.05 | 0.09% |

## Loop seam

From the last frame back to the first: 9.98 on the scale of `frames.csv`, against a median frame change of 0.021, a 95th percentile of 0.34 and a largest of 1.37 at 2.183 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -16.2 LUFS, loudness range 2.7 LU, true peak -3.1 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -20.5, 4s -18.3, 5s -17.4, 6s -17.5, 7s -17.5, 8s -16.3, 9s -16.9, 10s -15.9, 11s -17.0, 12s -15.8, 13s -17.0, 14s -16.3, 15s -17.4, 16s -16.0, 17s -15.7, 18s -16.2, 19s -17.5, 20s -18.0, 21s -17.1, 22s -16.6, 23s -16.6, 24s -16.8, 25s -17.3, 26s -17.0, 27s -18.7, 28s -21.2, 29s -22.8, 30s -17.5, 31s -16.7, 32s -16.9, 33s -16.3, 34s -14.8, 35s -14.8, 36s -16.3, 37s -18.5, 38s -18.1, 39s -16.8, 40s -16.3, 41s -16.0, 42s -16.7, 43s -16.5, 44s -16.5, 45s -16.3, 46s -16.5, 47s -16.5, 48s -17.4, 49s -17.3, 50s -18.2, 51s -16.9, 52s -16.6, 53s -16.0, 54s -16.0, 55s -16.3, 56s -15.4, 57s -15.7, 58s -16.3

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 12 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
