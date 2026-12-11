# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/s05-shape/clip-60fps.mp4`

| Property | Value |
| --- | --- |
| Duration | 39.150 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.6 s (1.2 s per 30 s), longest 0.4 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 7.90 s | 0.4 s |  |
| 10.00 s | 0.1 s |  |
| 22.50 s | 0.2 s |  |
| 23.80 s | 0.1 s |  |
| 25.80 s | 0.1 s |  |
| 26.70 s | 0.1 s |  |
| 34.60 s | 0.1 s |  |
| 35.90 s | 0.1 s |  |
| 36.30 s | 0.1 s |  |
| 36.90 s | 0.1 s |  |
| 38.70 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.50 s | 0.4 s | 102 | small element moving |
| 3.10 s | 1.2 s | 177 | small element moving |
| 5.50 s | 11.0 s | 168 | small element moving |
| 16.60 s | 14.6 s | 212 | small element moving |
| 31.30 s | 6.5 s | 201 | small element moving |
| 37.90 s | 1.2 s | 157 | small element moving, runs to the end |

4 shorter run(s) totalling 0.5 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 4.283 s | jump | 0.13 | 0.15% |
| 4.317 s | jump | 0.15 | 0.15% |
| 4.350 s | jump | 0.15 | 0.15% |
| 7.283 s | jump | 0.14 | 0.12% |
| 7.317 s | jump | 0.12 | 0.13% |
| 7.350 s | jump | 0.13 | 0.14% |
| 7.383 s | jump | 0.12 | 0.13% |
| 15.450 s | jump | 0.13 | 0.13% |
| 15.483 s | jump | 0.13 | 0.14% |
| 15.517 s | jump | 0.12 | 0.13% |
| 16.517 s | jump | 0.15 | 0.13% |
| 23.283 s | jump | 0.12 | 0.12% |
| 23.317 s | jump | 0.13 | 0.13% |
| 23.350 s | jump | 0.13 | 0.13% |
| 31.217 s | jump | 0.13 | 0.15% |
| 31.250 s | jump | 0.17 | 0.21% |
| 31.283 s | jump | 0.20 | 0.27% |
| 37.817 s | jump | 0.15 | 0.14% |
| 37.850 s | jump | 0.15 | 0.14% |
| 37.883 s | jump | 0.14 | 0.13% |

247 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 8.85 on the scale of `frames.csv`, against a median frame change of 0.017, a 95th percentile of 0.15 and a largest of 1.32 at 2.183 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -21.0 LUFS, loudness range 3.4 LU, true peak -1.5 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -25.1, 4s -23.4, 5s -21.6, 6s -21.7, 7s -21.7, 8s -22.8, 9s -22.4, 10s -22.5, 11s -20.5, 12s -21.3, 13s -20.7, 14s -21.4, 15s -21.3, 16s -22.5, 17s -25.7, 18s -31.0, 19s -162.7, 20s -162.7, 21s -23.6, 22s -21.0, 23s -19.8, 24s -21.7, 25s -21.8, 26s -21.9, 27s -21.5, 28s -23.4, 29s -22.5, 30s -22.2, 31s -20.7, 32s -21.8, 33s -21.2, 34s -21.9, 35s -21.1, 36s -21.0, 37s -21.7, 38s -21.6, 39s -23.0

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 8 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
