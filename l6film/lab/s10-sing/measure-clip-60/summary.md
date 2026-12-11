# Measurement

File: `lab/s10-sing/clip-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 30.600 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.8 s (1.8 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 2.10 s | 0.1 s |  |
| 3.30 s | 0.2 s |  |
| 6.00 s | 0.1 s |  |
| 9.70 s | 0.1 s |  |
| 12.50 s | 0.1 s |  |
| 12.90 s | 0.1 s |  |
| 17.30 s | 0.1 s |  |
| 17.50 s | 0.1 s |  |
| 22.60 s | 0.1 s |  |
| 23.20 s | 0.1 s |  |
| 23.70 s | 0.1 s |  |
| 25.00 s | 0.1 s |  |
| 26.50 s | 0.1 s |  |
| 26.70 s | 0.1 s |  |
| 30.10 s | 0.2 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.70 s | 1.6 s | 167 | small element moving |
| 2.80 s | 1.1 s | 131 | small element moving |
| 4.60 s | 2.8 s | 171 | small element moving |
| 7.60 s | 2.7 s | 171 | small element moving |
| 10.50 s | 0.8 s | 118 | small element moving |
| 11.50 s | 0.4 s | 176 | small element moving |
| 12.20 s | 2.4 s | 159 | small element moving |
| 14.70 s | 0.7 s | 112 | small element moving |
| 15.70 s | 3.3 s | 177 | small element moving |
| 19.30 s | 1.6 s | 130 | small element moving |
| 21.50 s | 2.8 s | 160 | small element moving |
| 24.40 s | 3.1 s | 166 | small element moving |
| 28.40 s | 0.6 s | 62 | small element moving |
| 30.00 s | 0.5 s | 84 | small element moving, runs to the end |

1 shorter run(s) totalling 0.1 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 4.150 s | jump | 0.20 | 0.14% |
| 5.417 s | jump | 0.14 | 0.14% |
| 5.450 s | jump | 0.12 | 0.13% |
| 10.317 s | jump | 0.15 | 0.13% |
| 10.350 s | jump | 0.14 | 0.13% |
| 10.383 s | jump | 0.12 | 0.13% |
| 10.417 s | jump | 0.15 | 0.14% |
| 10.450 s | jump | 0.14 | 0.13% |
| 14.550 s | jump | 0.15 | 0.13% |
| 14.583 s | jump | 0.13 | 0.14% |
| 14.617 s | jump | 0.15 | 0.14% |
| 14.650 s | jump | 0.14 | 0.14% |
| 24.317 s | jump | 0.14 | 0.14% |
| 24.350 s | jump | 0.15 | 0.14% |
| 24.383 s | jump | 0.13 | 0.14% |
| 28.033 s | jump | 0.22 | 0.67% |
| 28.150 s | jump | 0.22 | 0.15% |
| 28.183 s | jump | 0.20 | 0.18% |
| 28.217 s | jump | 0.19 | 0.15% |
| 28.250 s | jump | 0.12 | 0.13% |

145 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 11.21 on the scale of `frames.csv`, against a median frame change of 0.020, a 95th percentile of 0.36 and a largest of 1.35 at 21.117 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -19.9 LUFS, loudness range 2.9 LU, true peak -1.3 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -23.6, 4s -20.8, 5s -19.8, 6s -21.0, 7s -21.9, 8s -20.8, 9s -20.3, 10s -20.5, 11s -20.8, 12s -20.1, 13s -19.1, 14s -19.3, 15s -20.0, 16s -21.4, 17s -20.1, 18s -20.4, 19s -20.5, 20s -20.9, 21s -20.8, 22s -18.6, 23s -19.6, 24s -19.5, 25s -22.7, 26s -21.4, 27s -21.9, 28s -19.6, 29s -20.0, 30s -19.9

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 7 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
