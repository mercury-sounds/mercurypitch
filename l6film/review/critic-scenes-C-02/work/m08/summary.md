# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/s08-swap/clip-30.mp4`

| Property | Value |
| --- | --- |
| Duration | 68.633 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 4.3 s (1.9 s per 30 s), longest 0.3 s.
**Final hold:** 0.2 s.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 8.00 s | 0.1 s |  |
| 9.10 s | 0.1 s |  |
| 10.50 s | 0.1 s |  |
| 12.60 s | 0.3 s |  |
| 14.90 s | 0.2 s |  |
| 15.70 s | 0.1 s |  |
| 18.00 s | 0.1 s |  |
| 32.30 s | 0.2 s |  |
| 33.60 s | 0.2 s |  |
| 35.10 s | 0.1 s |  |
| 36.30 s | 0.1 s |  |
| 36.90 s | 0.1 s |  |
| 38.50 s | 0.2 s |  |
| 48.60 s | 0.1 s |  |
| 50.10 s | 0.1 s |  |
| 50.30 s | 0.2 s |  |
| 52.90 s | 0.1 s |  |
| 54.10 s | 0.3 s |  |
| 56.80 s | 0.3 s |  |
| 58.40 s | 0.1 s |  |
| 58.60 s | 0.2 s |  |
| 58.90 s | 0.1 s |  |
| 59.20 s | 0.1 s |  |
| 59.40 s | 0.1 s |  |
| 62.10 s | 0.1 s |  |
| 64.60 s | 0.1 s |  |
| 65.80 s | 0.3 s |  |
| 68.20 s | 0.1 s |  |
| 68.40 s | 0.2 s | final hold |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 3.40 s | 10.4 s | 208 | small element moving |
| 13.90 s | 8.5 s | 184 | small element moving |
| 23.00 s | 0.4 s | 156 | small element moving |
| 23.50 s | 0.4 s | 92 | small element moving |
| 24.00 s | 0.4 s | 102 | small element moving |
| 25.00 s | 0.4 s | 93 | small element moving |
| 25.50 s | 0.8 s | 149 | small element moving |
| 26.70 s | 0.3 s | 98 | small element moving |
| 27.10 s | 0.4 s | 105 | small element moving |
| 27.60 s | 0.3 s | 92 | small element moving |
| 28.10 s | 0.4 s | 94 | small element moving |
| 28.60 s | 0.4 s | 89 | small element moving |
| 29.20 s | 0.3 s | 96 | small element moving |
| 30.10 s | 0.9 s | 152 | small element moving |
| 31.70 s | 8.2 s | 176 | small element moving |
| 40.20 s | 0.3 s | 95 | small element moving |
| 45.90 s | 0.8 s | 116 | small element moving |
| 47.50 s | 0.6 s | 133 | small element moving |
| 48.40 s | 0.9 s | 146 | small element moving |
| 49.50 s | 14.5 s | 161 | small element moving |
| 64.10 s | 4.5 s | 160 | small element moving, runs to the end |

9 shorter run(s) totalling 1.2 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 48.833 s | pop | 0.04 | 0.04% |

## Loop seam

From the last frame back to the first: 9.63 on the scale of `frames.csv`, against a median frame change of 0.038, a 95th percentile of 1.03 and a largest of 8.21 at 44.733 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -21.0 LUFS, loudness range 4.2 LU, true peak -1.5 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -25.4, 4s -22.7, 5s -20.8, 6s -21.5, 7s -21.5, 8s -22.2, 9s -20.4, 10s -20.8, 11s -20.7, 12s -22.2, 13s -22.5, 14s -21.7, 15s -21.7, 16s -22.3, 17s -23.1, 18s -22.3, 19s -21.0, 20s -22.0, 21s -24.9, 22s -32.2, 23s -162.5, 24s -162.5, 25s -162.5, 26s -162.5, 27s -162.5, 28s -162.5, 29s -162.5, 30s -162.5, 31s -162.5, 32s -24.8, 33s -22.1, 34s -20.5, 35s -21.5, 36s -22.1, 37s -22.9, 38s -21.9, 39s -22.0, 40s -21.4, 41s -23.6, 42s -25.8, 43s -63.4, 44s nan, 45s -28.5, 46s -22.8, 47s -21.3, 48s -21.7, 49s -22.1, 50s -22.1, 51s -22.0, 52s -21.5, 53s -22.0, 54s -19.6, 55s -20.1, 56s -19.9, 57s -22.5, 58s -22.4, 59s -22.2, 60s -21.2, 61s -22.4, 62s -23.1, 63s -22.0, 64s -22.2, 65s -21.1, 66s -22.7, 67s -21.0, 68s -21.7

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 14 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`, `sheet-14.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
