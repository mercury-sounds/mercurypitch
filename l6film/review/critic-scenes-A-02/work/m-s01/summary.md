# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/s01-cold-open/clip-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 40.700 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 2.1 s (1.5 s per 30 s), longest 0.4 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 0.30 s | 0.2 s |  |
| 9.80 s | 0.2 s |  |
| 12.00 s | 0.1 s |  |
| 14.30 s | 0.4 s |  |
| 17.50 s | 0.1 s |  |
| 27.90 s | 0.2 s |  |
| 30.10 s | 0.1 s |  |
| 32.30 s | 0.1 s |  |
| 32.70 s | 0.1 s |  |
| 34.50 s | 0.1 s |  |
| 35.50 s | 0.1 s |  |
| 35.70 s | 0.1 s |  |
| 36.60 s | 0.1 s |  |
| 38.60 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 1.2 s | 173 | small element moving |
| 1.30 s | 7.0 s | 215 | small element moving |
| 8.40 s | 4.0 s | 171 | small element moving |
| 14.10 s | 1.1 s | 157 | small element moving |
| 15.30 s | 2.8 s | 174 | small element moving |
| 18.20 s | 0.8 s | 186 | small element moving |
| 19.50 s | 3.2 s | 174 | small element moving |
| 24.00 s | 0.9 s | 173 | small element moving |
| 25.00 s | 5.5 s | 195 | small element moving |
| 31.00 s | 3.7 s | 161 | small element moving |
| 34.80 s | 2.5 s | 172 | small element moving |
| 37.80 s | 1.7 s | 160 | small element moving |

3 shorter run(s) totalling 0.4 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 1.150 s | jump | 0.13 | 0.13% |
| 1.250 s | jump | 0.12 | 0.14% |
| 8.317 s | jump | 0.14 | 0.15% |
| 8.350 s | jump | 0.13 | 0.14% |
| 11.350 s | jump | 0.12 | 0.14% |
| 11.383 s | jump | 0.13 | 0.15% |
| 11.417 s | jump | 0.12 | 0.14% |
| 15.217 s | jump | 0.14 | 0.14% |
| 15.250 s | jump | 0.14 | 0.14% |
| 15.283 s | jump | 0.14 | 0.13% |
| 27.350 s | jump | 0.13 | 0.14% |
| 30.517 s | jump | 0.13 | 0.13% |
| 30.550 s | jump | 0.15 | 0.15% |
| 30.583 s | jump | 0.14 | 0.13% |
| 33.550 s | jump | 0.13 | 0.17% |
| 33.583 s | jump | 0.12 | 0.18% |
| 33.617 s | jump | 0.13 | 0.18% |
| 33.650 s | jump | 0.12 | 0.16% |
| 39.317 s | jump | 0.13 | 0.13% |
| 39.350 s | jump | 0.13 | 0.14% |

183 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 20.62 on the scale of `frames.csv`, against a median frame change of 0.018, a 95th percentile of 0.42 and a largest of 7.80 at 40.083 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -20.8 LUFS, loudness range 4.5 LU, true peak -1.5 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -172.3, 4s -172.3, 5s -39.5, 6s -23.3, 7s -21.2, 8s -20.5, 9s -21.2, 10s -21.9, 11s -20.7, 12s -21.9, 13s -20.7, 14s -21.6, 15s -20.8, 16s -21.2, 17s -21.2, 18s -21.5, 19s -21.4, 20s -21.3, 21s -22.5, 22s -26.2, 23s -34.9, 24s nan, 25s nan, 26s nan, 27s nan, 28s nan, 29s -27.0, 30s -23.5, 31s -21.3, 32s -21.2, 33s -21.8, 34s -21.4, 35s -21.5, 36s -20.7, 37s -22.2, 38s -21.0, 39s -21.6, 40s -22.3

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 9 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
