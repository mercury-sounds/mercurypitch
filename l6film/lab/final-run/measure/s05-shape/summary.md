# Measurement

File: `lab/final-run/clips/s05-shape-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 40.433 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.2 s (0.1 s per 30 s), longest 0.1 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 22.20 s | 0.1 s |  |
| 40.20 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.50 s | 0.4 s | 101 | small element moving |
| 2.80 s | 1.8 s | 202 | small element moving |
| 5.60 s | 0.5 s | 47 |  |
| 8.00 s | 7.4 s | 173 | small element moving |
| 15.50 s | 1.1 s | 175 | small element moving |
| 16.70 s | 2.8 s | 171 | small element moving |
| 19.70 s | 1.1 s | 170 | small element moving |
| 20.90 s | 2.0 s | 104 | small element moving |
| 23.10 s | 1.8 s | 171 | small element moving |
| 25.00 s | 4.1 s | 173 | small element moving |
| 29.40 s | 0.3 s | 83 | small element moving |
| 29.80 s | 2.0 s | 130 | small element moving |
| 32.00 s | 0.8 s | 99 | small element moving |
| 32.90 s | 0.4 s | 165 | small element moving |
| 33.40 s | 7.0 s | 213 | small element moving, runs to the end |

3 shorter run(s) totalling 0.3 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 18.400 s | jump | 0.08 | 0.13% |
| 20.100 s | jump | 0.10 | 0.15% |
| 20.383 s | jump | 0.09 | 0.15% |
| 21.783 s | jump | 0.09 | 0.18% |
| 23.483 s | jump | 0.11 | 0.17% |
| 25.183 s | jump | 0.09 | 0.19% |
| 25.683 s | jump | 0.09 | 0.14% |
| 26.883 s | jump | 0.10 | 0.18% |
| 29.317 s | jump | 0.14 | 0.20% |
| 29.617 s | jump | 0.11 | 0.14% |
| 29.750 s | jump | 0.13 | 0.21% |
| 30.183 s | jump | 0.12 | 0.18% |
| 30.600 s | pop | 0.11 | 0.17% |
| 30.967 s | jump | 0.10 | 0.15% |
| 31.033 s | jump | 0.14 | 0.18% |
| 31.467 s | jump | 0.11 | 0.15% |
| 31.900 s | jump | 0.18 | 0.24% |
| 32.217 s | jump | 0.11 | 0.15% |
| 32.300 s | jump | 0.10 | 0.14% |
| 32.500 s | jump | 0.10 | 0.13% |

9 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 8.83 on the scale of `frames.csv`, against a median frame change of 0.034, a 95th percentile of 0.22 and a largest of 1.34 at 2.183 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -15.9 LUFS, loudness range 2.8 LU, true peak -2.8 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -22.0, 4s -18.2, 5s -16.3, 6s -15.8, 7s -15.3, 8s -16.1, 9s -16.6, 10s -18.4, 11s -16.5, 12s -16.9, 13s -16.3, 14s -16.9, 15s -16.0, 16s -16.9, 17s -17.5, 18s -17.9, 19s -16.9, 20s -17.2, 21s -16.6, 22s -16.1, 23s -15.5, 24s -15.5, 25s -15.7, 26s -15.8, 27s -15.9, 28s -16.3, 29s -17.5, 30s -16.4, 31s -16.7, 32s -15.6, 33s -18.1, 34s -18.0, 35s -16.6, 36s -15.4, 37s -14.6, 38s -15.7, 39s -15.6, 40s -16.4

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 9 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
