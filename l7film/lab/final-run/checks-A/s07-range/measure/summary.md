# Measurement

File: `lab/final-run/clips/s07-range-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 24.900 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.4 s (0.5 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 1.30 s | 0.1 s |  |
| 7.00 s | 0.1 s |  |
| 23.50 s | 0.2 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.10 s | 0.3 s | 40 |  |
| 3.10 s | 1.0 s | 128 | small element moving |
| 4.20 s | 0.4 s | 138 | small element moving |
| 4.70 s | 7.2 s | 197 | small element moving |
| 12.00 s | 0.4 s | 196 | small element moving |
| 12.90 s | 10.8 s | 207 | small element moving |
| 23.80 s | 1.0 s | 187 | small element moving, runs to the end |

1 shorter run(s) totalling 0.2 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.433 s | jump | 0.32 | 0.47% |
| 0.467 s | jump | 0.32 | 0.48% |
| 0.500 s | jump | 0.37 | 0.56% |
| 0.567 s | jump | 0.35 | 0.59% |
| 1.050 s | jump | 0.29 | 0.48% |
| 1.467 s | jump | 0.26 | 0.41% |
| 3.133 s | jump | 0.08 | 0.05% |

## Loop seam

From the last frame back to the first: 7.70 on the scale of `frames.csv`, against a median frame change of 0.017, a 95th percentile of 0.31 and a largest of 1.36 at 1.683 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -15.9 LUFS, loudness range 2.4 LU, true peak -2.9 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -18.5, 4s -17.2, 5s -15.6, 6s -16.2, 7s -16.0, 8s -16.1, 9s -16.1, 10s -16.3, 11s -16.5, 12s -17.8, 13s -17.6, 14s -16.6, 15s -17.2, 16s -16.0, 17s -16.8, 18s -15.0, 19s -15.6, 20s -16.0, 21s -18.0, 22s -18.8, 23s -17.9, 24s -16.6

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 5 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
