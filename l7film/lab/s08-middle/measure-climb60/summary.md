# Measurement

File: `lab/s08-middle/climb-60fps.mp4`

| Property | Value |
| --- | --- |
| Duration | 11.500 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.1 s (0.3 s per 30 s), longest 0.1 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 1.10 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 1.7 s | 131 | small element moving |
| 3.60 s | 0.5 s | 34 |  |
| 4.20 s | 0.3 s | 31 |  |
| 8.40 s | 1.7 s | 160 | small element moving |
| 11.10 s | 0.3 s | 74 | small element moving, runs to the end |

18 shorter run(s) totalling 2.1 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 1.850 s | jump | 0.31 | 0.32% |
| 2.100 s | jump | 0.29 | 0.30% |
| 2.350 s | jump | 0.30 | 0.20% |
| 2.600 s | jump | 0.30 | 0.20% |
| 2.850 s | jump | 0.27 | 0.24% |
| 3.100 s | jump | 0.28 | 0.25% |
| 3.350 s | jump | 0.24 | 0.20% |
| 3.600 s | jump | 0.19 | 0.18% |
| 5.100 s | jump | 0.25 | 0.19% |
| 5.350 s | jump | 0.33 | 0.26% |
| 5.600 s | jump | 0.28 | 0.21% |
| 6.100 s | jump | 0.25 | 0.18% |
| 6.850 s | jump | 0.27 | 0.19% |
| 7.100 s | jump | 0.26 | 0.20% |
| 7.350 s | jump | 0.30 | 0.22% |
| 7.850 s | jump | 0.28 | 0.19% |
| 8.100 s | jump | 0.27 | 0.20% |
| 8.350 s | jump | 0.34 | 0.20% |
| 8.633 s | jump | 0.11 | 0.28% |
| 10.033 s | jump | 0.08 | 0.22% |

60 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 1.98 on the scale of `frames.csv`, against a median frame change of 0.085, a 95th percentile of 0.32 and a largest of 0.79 at 10.617 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -19.4 LUFS, loudness range 14.1 LU, true peak -2.6 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -24.7, 4s -36.8, 5s -166.7, 6s -166.7, 7s -166.7, 8s -166.7, 9s -42.5, 10s -22.3, 11s -20.7

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 3 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
