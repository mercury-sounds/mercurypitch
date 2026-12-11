# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/lab/s01-cold-open/draft-30fps.mp4`

| Property | Value |
| --- | --- |
| Duration | 46.533 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.6 s (1.0 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 2.50 s | 0.1 s |  |
| 7.20 s | 0.1 s |  |
| 14.80 s | 0.1 s |  |
| 15.00 s | 0.2 s |  |
| 20.70 s | 0.1 s |  |
| 21.80 s | 0.1 s |  |
| 29.40 s | 0.2 s |  |
| 34.00 s | 0.1 s |  |
| 34.80 s | 0.1 s |  |
| 36.40 s | 0.2 s |  |
| 40.30 s | 0.1 s |  |
| 41.90 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 3.2 s | 178 | small element moving |
| 3.30 s | 0.9 s | 215 | small element moving |
| 5.50 s | 1.0 s | 209 | small element moving |
| 6.70 s | 0.7 s | 208 | small element moving |
| 7.70 s | 1.3 s | 148 | small element moving |
| 9.40 s | 1.0 s | 240 | small element moving |
| 10.50 s | 2.6 s | 167 | small element moving |
| 13.20 s | 2.7 s | 203 | small element moving |
| 16.10 s | 4.9 s | 166 | small element moving |
| 21.20 s | 0.9 s | 165 | small element moving |
| 22.30 s | 5.8 s | 197 | small element moving |
| 28.80 s | 1.3 s | 166 | small element moving |
| 30.40 s | 1.3 s | 172 | small element moving |
| 32.10 s | 3.5 s | 173 | small element moving |
| 36.40 s | 0.5 s | 180 | small element moving |
| 39.20 s | 3.3 s | 182 | small element moving |
| 42.70 s | 0.6 s | 202 | small element moving |
| 43.50 s | 1.6 s | 142 | small element moving |
| 45.90 s | 0.6 s | 214 | small element moving, runs to the end |

3 shorter run(s) totalling 0.3 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 19.733 s | pop | 0.06 | 0.05% |
| 39.800 s | pop | 0.07 | 0.05% |
| 41.533 s | pop | 0.07 | 0.03% |

## Loop seam

From the last frame back to the first: 7.85 on the scale of `frames.csv`, against a median frame change of 0.048, a 95th percentile of 0.85 and a largest of 2.49 at 38.233 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -19.9 LUFS, loudness range 6.0 LU, true peak -1.6 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -20.8, 4s -20.3, 5s -19.5, 6s -19.5, 7s -19.9, 8s -18.6, 9s -18.5, 10s -18.5, 11s -20.7, 12s -21.5, 13s -21.4, 14s -21.2, 15s -22.0, 16s -20.5, 17s -20.6, 18s -19.7, 19s -21.6, 20s -24.0, 21s -29.0, 22s -24.7, 23s -24.7, 24s -24.7, 25s -59.3, 26s nan, 27s -24.5, 28s -22.6, 29s -19.3, 30s -19.6, 31s -19.4, 32s -21.9, 33s -20.8, 34s -19.8, 35s -19.2, 36s -20.0, 37s -21.3, 38s -21.9, 39s -20.1, 40s -20.1, 41s -20.6, 42s -22.2, 43s -21.4, 44s -20.0, 45s -20.4, 46s -22.0

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 10 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
