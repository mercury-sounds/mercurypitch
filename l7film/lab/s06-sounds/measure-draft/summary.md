# Measurement

File: `lab/s06-sounds/clip.mp4`

| Property | Value |
| --- | --- |
| Duration | 61.333 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.7 s (0.3 s per 30 s), longest 0.3 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 1.30 s | 0.1 s |  |
| 3.50 s | 0.1 s |  |
| 27.10 s | 0.1 s |  |
| 46.00 s | 0.1 s |  |
| 55.90 s | 0.3 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.10 s | 0.3 s | 40 |  |
| 2.40 s | 10.9 s | 209 | small element moving |
| 19.10 s | 1.7 s | 161 | small element moving |
| 21.60 s | 3.3 s | 154 | small element moving |
| 25.00 s | 1.1 s | 149 | small element moving |
| 26.20 s | 3.2 s | 157 | small element moving |
| 30.10 s | 6.3 s | 165 | small element moving |
| 37.50 s | 2.3 s | 160 | small element moving |
| 39.90 s | 1.7 s | 184 | small element moving |
| 41.70 s | 1.4 s | 185 | small element moving |
| 43.90 s | 9.0 s | 199 | small element moving |
| 53.20 s | 0.4 s | 129 | small element moving |
| 53.70 s | 0.9 s | 130 | small element moving |
| 54.70 s | 2.9 s | 162 | small element moving |
| 57.70 s | 1.1 s | 152 | small element moving |
| 59.60 s | 1.7 s | 68 | small element moving, runs to the end |

2 shorter run(s) totalling 0.3 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 28.033 s | pop | 0.05 | 0.03% |
| 45.800 s | pop | 0.04 | 0.04% |

## Loop seam

From the last frame back to the first: 11.33 on the scale of `frames.csv`, against a median frame change of 0.049, a 95th percentile of 0.46 and a largest of 2.55 at 0.067 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -20.5 LUFS, loudness range 5.1 LU, true peak -1.5 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -25.2, 4s -21.5, 5s -21.0, 6s -20.2, 7s -21.2, 8s -20.9, 9s -21.5, 10s -20.5, 11s -21.4, 12s -23.8, 13s -33.6, 14s nan, 15s nan, 16s nan, 17s nan, 18s nan, 19s nan, 20s -27.6, 21s -22.7, 22s -20.9, 23s -20.6, 24s -21.9, 25s -20.8, 26s -20.8, 27s -20.4, 28s -21.0, 29s -21.6, 30s -22.0, 31s -25.3, 32s -27.8, 33s -162.6, 34s -162.6, 35s -162.6, 36s -162.6, 37s -25.4, 38s -22.8, 39s -21.2, 40s -21.2, 41s -21.7, 42s -21.5, 43s -22.4, 44s -19.8, 45s -19.8, 46s -20.0, 47s -21.3, 48s -21.4, 49s -21.2, 50s -20.5, 51s -20.5, 52s -20.2, 53s -22.8, 54s -21.8, 55s -21.4, 56s -20.2, 57s -19.7, 58s -20.2, 59s -20.9, 60s -22.3, 61s -22.5

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 13 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
