# Measurement

File: `lab/final-run/clips/s01-cold-open-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 42.250 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.8 s (0.6 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 0.30 s | 0.1 s |  |
| 7.20 s | 0.2 s |  |
| 33.00 s | 0.1 s |  |
| 39.50 s | 0.2 s |  |
| 40.40 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 1.1 s | 181 | small element moving |
| 1.30 s | 0.4 s | 119 | small element moving |
| 1.80 s | 0.3 s | 114 | small element moving |
| 2.30 s | 0.4 s | 119 | small element moving |
| 2.80 s | 5.5 s | 214 | small element moving |
| 8.40 s | 0.4 s | 155 | small element moving |
| 8.90 s | 3.9 s | 169 | small element moving |
| 14.50 s | 2.1 s | 159 | small element moving |
| 16.70 s | 2.8 s | 159 | small element moving |
| 19.60 s | 0.9 s | 161 | small element moving |
| 20.90 s | 3.1 s | 167 | small element moving |
| 25.30 s | 6.9 s | 204 | small element moving |
| 32.40 s | 2.6 s | 175 | small element moving |
| 35.10 s | 0.7 s | 118 | small element moving |
| 35.90 s | 3.2 s | 175 | small element moving |
| 39.20 s | 1.6 s | 160 | small element moving |

2 shorter run(s) totalling 0.4 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 19.300 s | jump | 0.07 | 0.13% |
| 19.933 s | jump | 0.04 | 0.03% |
| 19.967 s | jump | 0.04 | 0.03% |

## Loop seam

From the last frame back to the first: 20.22 on the scale of `frames.csv`, against a median frame change of 0.024, a 95th percentile of 0.38 and a largest of 8.08 at 41.600 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -16.1 LUFS, loudness range 3.3 LU, true peak -2.8 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -18.0, 4s -17.0, 5s -17.1, 6s -15.4, 7s -15.5, 8s -15.3, 9s -16.5, 10s -16.3, 11s -16.7, 12s -17.2, 13s -17.9, 14s -16.4, 15s -15.6, 16s -16.3, 17s -15.8, 18s -16.5, 19s -16.2, 20s -17.6, 21s -16.7, 22s -16.6, 23s -18.4, 24s -24.5, 25s -52.8, 26s -24.8, 27s -19.8, 28s -17.4, 29s -16.2, 30s -15.9, 31s -15.4, 32s -16.6, 33s -15.6, 34s -16.0, 35s -14.9, 36s -16.2, 37s -16.7, 38s -17.6, 39s -17.2, 40s -16.1, 41s -16.6, 42s -18.5

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 9 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
