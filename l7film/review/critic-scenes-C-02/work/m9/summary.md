# Measurement

File: `s09-full30.mp4`

| Property | Value |
| --- | --- |
| Duration | 49.767 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.0 s (0.6 s per 30 s), longest 0.1 s.
**Final hold:** 0.1 s.

| Starts | Length | Note |
| --- | --- | --- |
| 6.10 s | 0.1 s |  |
| 13.70 s | 0.1 s |  |
| 14.20 s | 0.1 s |  |
| 14.70 s | 0.1 s |  |
| 15.20 s | 0.1 s |  |
| 15.70 s | 0.1 s |  |
| 15.90 s | 0.1 s |  |
| 24.00 s | 0.1 s |  |
| 28.60 s | 0.1 s |  |
| 31.90 s | 0.1 s |  |
| 49.60 s | 0.1 s | final hold |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.60 s | 0.8 s | 153 | small element moving |
| 3.20 s | 1.1 s | 95 | small element moving |
| 5.50 s | 0.8 s | 97 | small element moving |
| 7.70 s | 0.5 s | 73 | small element moving |
| 8.40 s | 0.9 s | 150 | small element moving |
| 9.40 s | 0.4 s | 147 | small element moving |
| 10.00 s | 0.6 s | 167 | small element moving |
| 10.70 s | 0.4 s | 88 | small element moving |
| 11.20 s | 0.6 s | 157 | small element moving |
| 11.90 s | 4.2 s | 150 | small element moving |
| 16.70 s | 0.9 s | 105 | small element moving |
| 18.70 s | 6.1 s | 172 | small element moving |
| 26.00 s | 0.4 s | 84 | small element moving |
| 26.70 s | 0.4 s | 99 | small element moving |
| 28.20 s | 0.7 s | 94 | small element moving |
| 31.70 s | 0.9 s | 94 | small element moving |
| 32.70 s | 0.5 s | 158 | small element moving |
| 34.90 s | 1.3 s | 101 | small element moving |
| 36.40 s | 1.3 s | 158 | small element moving |
| 39.20 s | 1.2 s | 98 | small element moving |
| 42.90 s | 1.5 s | 211 | small element moving |
| 45.70 s | 1.3 s | 88 | small element moving |
| 48.00 s | 0.7 s | 156 | small element moving |
| 49.40 s | 0.3 s | 49 | small element moving, runs to the end |

15 shorter run(s) totalling 1.9 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 25.067 s | pop | 0.16 | 0.03% |
| 29.600 s | pop | 0.44 | 0.03% |

## Loop seam

From the last frame back to the first: 13.24 on the scale of `frames.csv`, against a median frame change of 0.091, a 95th percentile of 0.77 and a largest of 1.96 at 0.033 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -19.9 LUFS, loudness range 4.3 LU, true peak -2.3 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -23.0, 4s -21.1, 5s -18.8, 6s -19.4, 7s -19.3, 8s -20.0, 9s -19.9, 10s -20.2, 11s -21.1, 12s -21.2, 13s -21.9, 14s -24.1, 15s -28.9, 16s -159.1, 17s -26.1, 18s -23.2, 19s -21.4, 20s -20.7, 21s -22.2, 22s -24.4, 23s -22.8, 24s -22.4, 25s -19.5, 26s -20.7, 27s -19.3, 28s -21.5, 29s -21.5, 30s -23.5, 31s -20.6, 32s -21.1, 33s -20.3, 34s -23.3, 35s -19.3, 36s -19.6, 37s -18.7, 38s -20.9, 39s -20.4, 40s -19.9, 41s -20.2, 42s -19.1, 43s -19.1, 44s -19.3, 45s -20.7, 46s -20.5, 47s -20.6, 48s -19.7, 49s -20.7

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 10 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
