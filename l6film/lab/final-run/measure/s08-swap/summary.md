# Measurement

File: `lab/final-run/clips/s08-swap-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 66.950 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.3 s (0.6 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 10.10 s | 0.2 s |  |
| 14.90 s | 0.1 s |  |
| 18.10 s | 0.1 s |  |
| 37.50 s | 0.1 s |  |
| 37.70 s | 0.1 s |  |
| 43.00 s | 0.1 s |  |
| 49.10 s | 0.1 s |  |
| 53.80 s | 0.1 s |  |
| 58.90 s | 0.1 s |  |
| 60.60 s | 0.1 s |  |
| 66.70 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 3.40 s | 18.8 s | 230 | small element moving |
| 23.50 s | 0.3 s | 106 | small element moving |
| 23.90 s | 0.3 s | 78 | small element moving |
| 25.00 s | 0.7 s | 152 | small element moving |
| 26.50 s | 0.3 s | 74 | small element moving |
| 29.60 s | 1.2 s | 154 | small element moving |
| 32.40 s | 0.9 s | 57 | small element moving |
| 33.40 s | 2.8 s | 156 | small element moving |
| 36.40 s | 2.5 s | 217 | small element moving |
| 39.40 s | 2.2 s | 151 | small element moving |
| 41.70 s | 1.7 s | 155 | small element moving |
| 44.90 s | 0.4 s | 100 | small element moving |
| 46.10 s | 0.6 s | 209 | small element moving |
| 46.90 s | 1.4 s | 132 | small element moving |
| 48.40 s | 13.9 s | 161 | small element moving |
| 62.50 s | 4.4 s | 154 | small element moving, runs to the end |

13 shorter run(s) totalling 2.0 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.333 s | jump | 0.53 | 0.18% |

## Loop seam

From the last frame back to the first: 9.53 on the scale of `frames.csv`, against a median frame change of 0.019, a 95th percentile of 0.33 and a largest of 5.65 at 43.750 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -16.1 LUFS, loudness range 3.6 LU, true peak -2.8 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -24.3, 4s -19.3, 5s -16.5, 6s -15.1, 7s -15.5, 8s -16.9, 9s -18.7, 10s -16.5, 11s -15.0, 12s -14.5, 13s -16.2, 14s -16.6, 15s -16.6, 16s -15.9, 17s -15.7, 18s -16.0, 19s -16.6, 20s -19.3, 21s -23.2, 22s -27.3, 23s -21.0, 24s -18.3, 25s -17.1, 26s -17.0, 27s -17.7, 28s -17.9, 29s -17.8, 30s -16.7, 31s -17.1, 32s -15.9, 33s -15.5, 34s -14.8, 35s -16.0, 36s -17.5, 37s -16.6, 38s -16.6, 39s -16.2, 40s -18.5, 41s -18.2, 42s -18.1, 43s -16.8, 44s -16.7, 45s -16.5, 46s -16.5, 47s -17.2, 48s -15.4, 49s -14.4, 50s -14.5, 51s -16.0, 52s -18.5, 53s -18.4, 54s -17.3, 55s -16.4, 56s -16.3, 57s -16.3, 58s -16.5, 59s -15.4, 60s -16.2, 61s -17.2, 62s -17.0, 63s -17.2, 64s -15.9, 65s -16.7, 66s -15.6

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 14 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`, `sheet-14.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
