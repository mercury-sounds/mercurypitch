# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/s09-names/clip-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 60.817 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 4.7 s (2.3 s per 30 s), longest 0.3 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 4.50 s | 0.1 s |  |
| 5.50 s | 0.1 s |  |
| 7.00 s | 0.1 s |  |
| 9.10 s | 0.3 s |  |
| 10.60 s | 0.2 s |  |
| 11.10 s | 0.3 s |  |
| 13.30 s | 0.2 s |  |
| 14.60 s | 0.1 s |  |
| 14.80 s | 0.2 s |  |
| 15.70 s | 0.1 s |  |
| 16.90 s | 0.1 s |  |
| 17.10 s | 0.1 s |  |
| 17.40 s | 0.1 s |  |
| 18.10 s | 0.1 s |  |
| 18.50 s | 0.1 s |  |
| 24.30 s | 0.1 s |  |
| 25.00 s | 0.1 s |  |
| 26.50 s | 0.2 s |  |
| 27.30 s | 0.1 s |  |
| 27.90 s | 0.1 s |  |
| 28.60 s | 0.1 s |  |
| 28.80 s | 0.1 s |  |
| 33.10 s | 0.1 s |  |
| 34.10 s | 0.1 s |  |
| 43.50 s | 0.1 s |  |
| 43.70 s | 0.1 s |  |
| 43.90 s | 0.2 s |  |
| 47.60 s | 0.1 s |  |
| 48.20 s | 0.1 s |  |
| 48.80 s | 0.1 s |  |
| 50.70 s | 0.1 s |  |
| 52.30 s | 0.1 s |  |
| 53.20 s | 0.1 s |  |
| 54.60 s | 0.1 s |  |
| 56.30 s | 0.1 s |  |
| 57.50 s | 0.1 s |  |
| 58.40 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 2.30 s | 0.3 s | 94 | small element moving |
| 3.50 s | 12.4 s | 161 | small element moving |
| 16.40 s | 6.4 s | 157 | small element moving |
| 23.80 s | 7.7 s | 191 | small element moving |
| 32.00 s | 0.5 s | 157 | small element moving |
| 32.70 s | 9.7 s | 159 | small element moving |
| 42.60 s | 5.9 s | 162 | small element moving |
| 48.70 s | 1.1 s | 160 | small element moving |
| 50.10 s | 1.2 s | 174 | small element moving |
| 51.50 s | 1.2 s | 149 | small element moving |
| 52.80 s | 2.3 s | 161 | small element moving |
| 56.10 s | 0.4 s | 56 | small element moving |
| 56.90 s | 3.9 s | 175 | small element moving, runs to the end |

6 shorter run(s) totalling 0.8 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.333 s | jump | 0.51 | 0.26% |
| 4.683 s | jump | 0.09 | 0.11% |
| 4.717 s | jump | 0.09 | 0.09% |
| 7.717 s | jump | 0.10 | 0.10% |
| 7.750 s | jump | 0.11 | 0.11% |
| 7.783 s | jump | 0.10 | 0.10% |
| 18.917 s | jump | 0.08 | 0.09% |
| 21.917 s | jump | 0.08 | 0.09% |
| 21.950 s | jump | 0.08 | 0.10% |
| 21.983 s | jump | 0.09 | 0.11% |
| 32.450 s | jump | 0.09 | 0.09% |
| 32.483 s | jump | 0.10 | 0.10% |
| 42.283 s | jump | 0.09 | 0.10% |
| 45.317 s | jump | 0.09 | 0.09% |
| 45.350 s | jump | 0.10 | 0.10% |
| 56.817 s | jump | 0.15 | 0.14% |
| 56.850 s | jump | 0.14 | 0.14% |
| 56.883 s | jump | 0.12 | 0.14% |
| 56.917 s | jump | 0.11 | 0.12% |
| 56.950 s | jump | 0.10 | 0.09% |

268 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 11.96 on the scale of `frames.csv`, against a median frame change of 0.011, a 95th percentile of 0.15 and a largest of 2.27 at 23.150 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -21.4 LUFS, loudness range 6.6 LU, true peak -1.5 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -26.2, 4s -23.1, 5s -21.8, 6s -22.5, 7s -23.9, 8s -24.1, 9s -25.3, 10s -24.0, 11s -25.0, 12s -24.8, 13s -25.9, 14s -23.8, 15s -23.3, 16s -22.9, 17s -21.3, 18s -21.0, 19s -21.2, 20s -20.9, 21s -21.0, 22s -20.5, 23s -22.2, 24s -21.3, 25s -21.1, 26s -21.0, 27s -21.8, 28s -24.1, 29s -28.1, 30s -24.2, 31s -22.4, 32s -22.0, 33s -21.8, 34s -22.1, 35s -21.2, 36s -24.7, 37s -27.3, 38s nan, 39s nan, 40s nan, 41s nan, 42s -27.3, 43s -22.8, 44s -19.8, 45s -19.8, 46s -21.1, 47s -22.2, 48s -21.8, 49s -21.8, 50s -24.3, 51s -28.4, 52s -31.6, 53s nan, 54s -31.1, 55s -24.0, 56s -22.3, 57s -21.1, 58s -21.9, 59s -23.4, 60s -27.3

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 7 contact sheet(s), one frame every 0.4 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
