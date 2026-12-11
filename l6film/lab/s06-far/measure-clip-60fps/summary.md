# Measurement

File: `lab/s06-far/clip-60fps.mp4`

| Property | Value |
| --- | --- |
| Duration | 54.367 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 3.3 s (1.8 s per 30 s), longest 0.4 s.
**Final hold:** 0.1 s.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 4.20 s | 0.1 s |  |
| 6.20 s | 0.1 s |  |
| 6.40 s | 0.1 s |  |
| 7.00 s | 0.1 s |  |
| 9.40 s | 0.2 s |  |
| 10.50 s | 0.2 s |  |
| 13.20 s | 0.1 s |  |
| 13.40 s | 0.1 s |  |
| 13.70 s | 0.1 s |  |
| 15.00 s | 0.2 s |  |
| 17.10 s | 0.1 s |  |
| 17.30 s | 0.1 s |  |
| 29.60 s | 0.1 s |  |
| 33.50 s | 0.4 s |  |
| 34.10 s | 0.1 s |  |
| 35.30 s | 0.1 s |  |
| 38.00 s | 0.1 s |  |
| 39.00 s | 0.1 s |  |
| 40.00 s | 0.1 s |  |
| 41.00 s | 0.1 s |  |
| 48.40 s | 0.1 s |  |
| 49.20 s | 0.1 s |  |
| 50.30 s | 0.1 s |  |
| 52.90 s | 0.1 s |  |
| 53.90 s | 0.2 s |  |
| 54.20 s | 0.1 s | final hold |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.50 s | 0.4 s | 107 | small element moving |
| 3.50 s | 1.6 s | 201 | small element moving |
| 5.50 s | 6.6 s | 200 | small element moving |
| 12.30 s | 2.9 s | 209 | small element moving |
| 15.40 s | 4.0 s | 158 | small element moving |
| 19.50 s | 1.3 s | 155 | small element moving |
| 20.90 s | 1.1 s | 133 | small element moving |
| 22.10 s | 2.4 s | 149 | small element moving |
| 24.60 s | 0.3 s | 149 | small element moving |
| 25.00 s | 2.5 s | 152 | small element moving |
| 28.60 s | 1.9 s | 213 | small element moving |
| 30.80 s | 0.8 s | 199 | small element moving |
| 32.10 s | 4.1 s | 175 | small element moving |
| 36.50 s | 0.5 s | 217 | small element moving |
| 37.30 s | 4.3 s | 164 | small element moving |
| 41.70 s | 0.5 s | 226 | small element moving |
| 42.50 s | 2.8 s | 154 | small element moving |
| 45.40 s | 5.9 s | 220 | small element moving |
| 51.40 s | 0.3 s | 213 | small element moving |
| 52.00 s | 2.3 s | 155 | small element moving, runs to the end |

2 shorter run(s) totalling 0.2 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.333 s | jump | 0.60 | 0.12% |
| 4.983 s | jump | 0.07 | 0.08% |
| 5.017 s | jump | 0.09 | 0.10% |
| 8.050 s | jump | 0.07 | 0.08% |
| 8.083 s | jump | 0.08 | 0.08% |
| 8.117 s | jump | 0.07 | 0.08% |
| 15.483 s | jump | 0.08 | 0.09% |
| 15.517 s | jump | 0.09 | 0.09% |
| 15.550 s | jump | 0.09 | 0.08% |
| 19.617 s | jump | 0.12 | 0.08% |
| 34.383 s | jump | 0.08 | 0.09% |
| 39.317 s | jump | 0.09 | 0.10% |
| 39.350 s | jump | 0.09 | 0.09% |
| 39.383 s | jump | 0.08 | 0.08% |
| 44.383 s | jump | 0.09 | 0.09% |
| 44.417 s | jump | 0.09 | 0.08% |
| 44.450 s | jump | 0.08 | 0.08% |
| 49.450 s | jump | 0.08 | 0.08% |
| 49.483 s | jump | 0.08 | 0.08% |
| 49.517 s | jump | 0.08 | 0.08% |

184 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 9.99 on the scale of `frames.csv`, against a median frame change of 0.020, a 95th percentile of 0.38 and a largest of 1.37 at 2.183 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -19.9 LUFS, loudness range 6.4 LU, true peak -1.2 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -23.4, 4s -21.8, 5s -20.6, 6s -20.7, 7s -20.3, 8s -20.6, 9s -21.1, 10s -21.0, 11s -20.3, 12s -20.6, 13s -20.4, 14s -20.3, 15s -21.0, 16s -20.7, 17s -21.1, 18s -22.1, 19s -27.0, 20s -63.4, 21s -159.8, 22s -159.8, 23s -159.8, 24s -159.8, 25s -159.8, 26s -159.8, 27s -159.8, 28s -21.0, 29s -19.1, 30s -18.1, 31s -20.0, 32s -20.8, 33s -22.0, 34s -22.9, 35s -26.1, 36s -29.0, 37s -23.0, 38s -21.0, 39s -19.9, 40s -22.6, 41s -26.0, 42s -24.7, 43s -21.7, 44s -20.4, 45s -22.3, 46s -26.3, 47s -22.3, 48s -20.9, 49s -19.4, 50s -20.6, 51s -20.9, 52s -22.2, 53s -20.9, 54s -21.5

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 11 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
