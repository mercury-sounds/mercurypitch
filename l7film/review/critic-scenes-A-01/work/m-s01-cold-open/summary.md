# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/lab/s01-cold-open/draft-30fps.mp4`

| Property | Value |
| --- | --- |
| Duration | 46.505 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | aac 24000 Hz 1 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 2.0 s (1.3 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 2.50 s | 0.1 s |  |
| 7.20 s | 0.1 s |  |
| 9.70 s | 0.1 s |  |
| 13.90 s | 0.1 s |  |
| 14.80 s | 0.1 s |  |
| 15.00 s | 0.2 s |  |
| 20.70 s | 0.1 s |  |
| 29.40 s | 0.2 s |  |
| 31.70 s | 0.2 s |  |
| 34.00 s | 0.1 s |  |
| 34.80 s | 0.1 s |  |
| 35.30 s | 0.1 s |  |
| 36.40 s | 0.2 s |  |
| 40.30 s | 0.1 s |  |
| 41.90 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 3.2 s | 180 | small element moving |
| 3.30 s | 0.8 s | 170 | small element moving |
| 5.50 s | 1.0 s | 205 | small element moving |
| 6.70 s | 0.8 s | 208 | small element moving |
| 7.70 s | 5.3 s | 169 | small element moving |
| 13.20 s | 2.7 s | 204 | small element moving |
| 16.10 s | 4.9 s | 167 | small element moving |
| 21.20 s | 0.9 s | 165 | small element moving |
| 22.30 s | 5.8 s | 195 | small element moving |
| 28.80 s | 1.3 s | 166 | small element moving |
| 30.40 s | 0.3 s | 38 |  |
| 31.50 s | 4.1 s | 174 | small element moving |
| 36.40 s | 0.5 s | 181 | small element moving |
| 39.20 s | 2.4 s | 171 | small element moving |
| 41.70 s | 0.8 s | 183 | small element moving |
| 42.70 s | 0.6 s | 203 | small element moving |
| 43.50 s | 1.8 s | 196 | small element moving |
| 45.90 s | 0.5 s | 212 | small element moving, runs to the end |

3 shorter run(s) totalling 0.4 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 19.733 s | pop | 0.06 | 0.05% |
| 39.800 s | pop | 0.07 | 0.05% |
| 41.533 s | pop | 0.07 | 0.04% |
| 45.167 s | pop | 0.07 | 0.06% |

## Loop seam

From the last frame back to the first: 7.85 on the scale of `frames.csv`, against a median frame change of 0.046, a 95th percentile of 0.86 and a largest of 2.52 at 38.233 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -22.8 LUFS, loudness range 6.0 LU, true peak -1.7 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -23.7, 4s -23.2, 5s -22.5, 6s -22.5, 7s -22.9, 8s -21.5, 9s -21.5, 10s -21.5, 11s -23.6, 12s -24.5, 13s -24.3, 14s -24.1, 15s -24.9, 16s -23.5, 17s -23.6, 18s -22.7, 19s -24.5, 20s -27.0, 21s -31.9, 22s -27.7, 23s -27.7, 24s -27.7, 25s -62.4, 26s -172.1, 27s -27.5, 28s -25.5, 29s -22.3, 30s -22.5, 31s -22.4, 32s -24.9, 33s -23.7, 34s -22.8, 35s -22.1, 36s -22.9, 37s -24.2, 38s -24.8, 39s -23.1, 40s -23.0, 41s -23.5, 42s -25.2, 43s -24.4, 44s -22.9, 45s -23.3, 46s -24.9

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 10 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
