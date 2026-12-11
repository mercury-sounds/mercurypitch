# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/s12-recap/clip-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 72.483 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 2.9 s (1.2 s per 30 s), longest 0.3 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 10.20 s | 0.1 s |  |
| 12.70 s | 0.1 s |  |
| 15.40 s | 0.3 s |  |
| 16.70 s | 0.1 s |  |
| 26.80 s | 0.1 s |  |
| 35.40 s | 0.1 s |  |
| 36.60 s | 0.1 s |  |
| 37.70 s | 0.3 s |  |
| 45.60 s | 0.2 s |  |
| 49.20 s | 0.1 s |  |
| 50.80 s | 0.1 s |  |
| 52.80 s | 0.1 s |  |
| 55.40 s | 0.1 s |  |
| 57.90 s | 0.1 s |  |
| 59.70 s | 0.1 s |  |
| 60.40 s | 0.3 s |  |
| 61.90 s | 0.2 s |  |
| 63.40 s | 0.1 s |  |
| 64.00 s | 0.2 s |  |
| 69.60 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.10 s | 1.4 s | 136 | small element moving |
| 2.80 s | 0.7 s | 148 | small element moving |
| 4.40 s | 0.4 s | 160 | small element moving |
| 4.90 s | 0.9 s | 104 | small element moving |
| 5.90 s | 6.1 s | 183 | small element moving |
| 12.50 s | 0.5 s | 92 | small element moving |
| 13.60 s | 2.3 s | 136 | small element moving |
| 16.10 s | 6.1 s | 199 | small element moving |
| 22.30 s | 3.0 s | 160 | small element moving |
| 25.40 s | 1.8 s | 174 | small element moving |
| 27.70 s | 1.3 s | 159 | small element moving |
| 29.20 s | 6.5 s | 175 | small element moving |
| 36.10 s | 2.4 s | 182 | small element moving |
| 39.00 s | 3.7 s | 217 | small element moving |
| 45.00 s | 0.9 s | 115 | small element moving |
| 46.10 s | 1.6 s | 173 | small element moving |
| 47.80 s | 3.5 s | 171 | small element moving |
| 51.40 s | 0.8 s | 169 | small element moving |
| 52.40 s | 2.2 s | 151 | small element moving |
| 54.90 s | 0.3 s | 58 | small element moving |
| 55.30 s | 0.5 s | 136 | small element moving |
| 56.20 s | 2.6 s | 142 | small element moving |
| 58.90 s | 3.3 s | 165 | small element moving |
| 62.30 s | 4.1 s | 168 | small element moving |
| 66.70 s | 2.3 s | 144 | small element moving |
| 69.20 s | 1.0 s | 128 | small element moving |
| 71.90 s | 0.5 s | 219 | small element moving, runs to the end |

6 shorter run(s) totalling 0.7 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 15.983 s | jump | 0.17 | 0.18% |
| 16.017 s | jump | 0.17 | 0.19% |
| 16.050 s | jump | 0.15 | 0.15% |
| 29.083 s | jump | 0.17 | 0.19% |
| 29.117 s | jump | 0.15 | 0.16% |
| 38.783 s | jump | 0.22 | 0.18% |
| 38.817 s | jump | 0.20 | 0.18% |
| 38.850 s | jump | 0.19 | 0.18% |
| 38.883 s | jump | 0.18 | 0.16% |
| 43.083 s | jump | 0.56 | 0.34% |
| 43.117 s | jump | 0.33 | 0.30% |
| 43.717 s | jump | 0.23 | 0.29% |
| 43.750 s | jump | 0.27 | 0.32% |
| 43.783 s | jump | 0.25 | 0.30% |
| 58.883 s | jump | 0.16 | 0.16% |
| 69.083 s | jump | 0.20 | 0.16% |
| 70.417 s | jump | 0.43 | 0.44% |
| 70.867 s | jump | 0.79 | 2.06% |
| 70.900 s | jump | 0.46 | 0.96% |
| 71.000 s | pop | 0.42 | 0.55% |

451 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 4.09 on the scale of `frames.csv`, against a median frame change of 0.016, a 95th percentile of 0.23 and a largest of 2.22 at 3.917 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -19.9 LUFS, loudness range 5.6 LU, true peak -1.9 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -21.0, 4s -21.4, 5s -21.0, 6s -20.5, 7s -20.8, 8s -22.4, 9s -30.0, 10s -25.5, 11s -22.3, 12s -20.0, 13s -20.5, 14s -20.0, 15s -20.1, 16s -20.2, 17s -20.5, 18s -23.1, 19s -24.7, 20s -55.0, 21s nan, 22s -25.7, 23s -21.2, 24s -19.4, 25s -19.7, 26s -20.8, 27s -22.2, 28s -20.2, 29s -20.8, 30s -21.8, 31s -29.2, 32s nan, 33s nan, 34s nan, 35s nan, 36s -25.2, 37s -21.6, 38s -21.2, 39s -19.9, 40s -20.5, 41s -19.9, 42s -21.5, 43s -23.0, 44s -25.2, 45s -24.8, 46s -23.5, 47s -20.7, 48s -20.6, 49s -19.5, 50s -20.5, 51s -20.1, 52s -21.1, 53s -20.0, 54s -20.2, 55s -20.3, 56s -20.9, 57s -21.2, 58s -20.9, 59s -20.4, 60s -20.1, 61s -19.7, 62s -20.8, 63s -19.9, 64s -20.5, 65s -19.7, 66s -22.5, 67s -21.2, 68s -21.4, 69s -20.7, 70s -20.8, 71s -22.8, 72s -24.7

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 15 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`, `sheet-14.jpg`, `sheet-15.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
