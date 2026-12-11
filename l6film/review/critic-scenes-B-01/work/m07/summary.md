# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/s07-slide/clip-60fps.mp4`

| Property | Value |
| --- | --- |
| Duration | 59.717 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 6.0 s (3.0 s per 30 s), longest 0.4 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 3.40 s | 0.1 s |  |
| 4.20 s | 0.4 s |  |
| 6.70 s | 0.1 s |  |
| 7.80 s | 0.1 s |  |
| 9.40 s | 0.2 s |  |
| 10.40 s | 0.2 s |  |
| 13.30 s | 0.1 s |  |
| 15.60 s | 0.1 s |  |
| 20.70 s | 0.1 s |  |
| 27.00 s | 0.3 s |  |
| 28.50 s | 0.1 s |  |
| 28.90 s | 0.1 s |  |
| 29.60 s | 0.1 s |  |
| 29.80 s | 0.2 s |  |
| 30.50 s | 0.1 s |  |
| 31.10 s | 0.1 s |  |
| 31.40 s | 0.1 s |  |
| 32.00 s | 0.1 s |  |
| 32.40 s | 0.1 s |  |
| 32.60 s | 0.3 s |  |
| 33.50 s | 0.2 s |  |
| 39.90 s | 0.1 s |  |
| 40.10 s | 0.2 s |  |
| 40.80 s | 0.1 s |  |
| 42.30 s | 0.4 s |  |
| 44.70 s | 0.1 s |  |
| 45.60 s | 0.1 s |  |
| 45.90 s | 0.3 s |  |
| 46.40 s | 0.2 s |  |
| 47.60 s | 0.1 s |  |
| 48.40 s | 0.1 s |  |
| 49.10 s | 0.1 s |  |
| 50.50 s | 0.1 s |  |
| 51.30 s | 0.1 s |  |
| 52.10 s | 0.2 s |  |
| 54.80 s | 0.1 s |  |
| 56.10 s | 0.1 s |  |
| 57.20 s | 0.3 s |  |
| 58.70 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.60 s | 0.3 s | 151 | small element moving |
| 3.30 s | 7.5 s | 169 | small element moving |
| 11.50 s | 4.4 s | 158 | small element moving |
| 16.90 s | 0.3 s | 59 | small element moving |
| 17.50 s | 0.3 s | 57 | small element moving |
| 19.30 s | 14.0 s | 227 | small element moving |
| 33.40 s | 0.4 s | 50 | small element moving |
| 35.40 s | 5.8 s | 211 | small element moving |
| 41.40 s | 11.1 s | 151 | small element moving |
| 53.60 s | 0.3 s | 79 | small element moving |
| 54.70 s | 3.6 s | 152 | small element moving |
| 58.40 s | 1.3 s | 156 | small element moving, runs to the end |

7 shorter run(s) totalling 0.8 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.333 s | jump | 0.35 | 0.08% |
| 5.417 s | jump | 0.08 | 0.09% |
| 5.450 s | jump | 0.10 | 0.10% |
| 5.483 s | jump | 0.09 | 0.10% |
| 11.050 s | jump | 0.15 | 0.08% |
| 11.083 s | jump | 0.14 | 0.10% |
| 11.117 s | jump | 0.17 | 0.09% |
| 11.150 s | jump | 0.10 | 0.08% |
| 29.117 s | jump | 0.07 | 0.08% |
| 29.150 s | jump | 0.07 | 0.08% |
| 43.950 s | jump | 0.08 | 0.08% |
| 43.983 s | jump | 0.08 | 0.08% |
| 49.683 s | jump | 0.08 | 0.08% |
| 49.717 s | jump | 0.08 | 0.09% |
| 49.750 s | jump | 0.09 | 0.09% |
| 49.783 s | jump | 0.11 | 0.08% |
| 55.383 s | jump | 0.07 | 0.08% |
| 55.417 s | jump | 0.08 | 0.08% |
| 55.450 s | jump | 0.09 | 0.09% |
| 59.283 s | jump | 0.09 | 0.08% |

151 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 8.97 on the scale of `frames.csv`, against a median frame change of 0.011, a 95th percentile of 0.33 and a largest of 2.40 at 53.117 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -19.9 LUFS, loudness range 4.2 LU, true peak -1.9 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -23.2, 4s -21.0, 5s -19.8, 6s -20.9, 7s -21.2, 8s -21.9, 9s -20.2, 10s -20.3, 11s -19.3, 12s -20.8, 13s -20.6, 14s -22.3, 15s -24.6, 16s -24.8, 17s -22.3, 18s -21.0, 19s -19.9, 20s -20.1, 21s -19.8, 22s -22.4, 23s -25.3, 24s -36.0, 25s -157.1, 26s -153.9, 27s -22.9, 28s -20.2, 29s -19.3, 30s -20.2, 31s -21.5, 32s -21.2, 33s -21.4, 34s -21.4, 35s -20.4, 36s -20.4, 37s -21.5, 38s -25.8, 39s -53.2, 40s -154.5, 41s -29.9, 42s -22.2, 43s -21.3, 44s -19.8, 45s -20.4, 46s -20.1, 47s -20.6, 48s -21.4, 49s -21.5, 50s -20.9, 51s -20.1, 52s -20.1, 53s -20.3, 54s -20.0, 55s -19.5, 56s -19.9, 57s -21.1, 58s -20.5, 59s -20.8

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 12 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
