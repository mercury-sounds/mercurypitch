# Measurement

File: `lab/s07-slide/clip-60-7e-7h.mp4`

| Property | Value |
| --- | --- |
| Duration | 20.700 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 2.3 s (3.3 s per 30 s), longest 0.4 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 11.40 s | 0.3 s |  |
| 12.90 s | 0.1 s |  |
| 13.10 s | 0.1 s |  |
| 13.30 s | 0.1 s |  |
| 14.00 s | 0.1 s |  |
| 14.20 s | 0.2 s |  |
| 14.90 s | 0.1 s |  |
| 15.50 s | 0.1 s |  |
| 15.80 s | 0.1 s |  |
| 16.20 s | 0.4 s |  |
| 16.80 s | 0.1 s |  |
| 17.00 s | 0.3 s |  |
| 17.90 s | 0.2 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 0.3 s | 79 | small element moving |
| 1.30 s | 0.3 s | 58 | small element moving |
| 1.90 s | 0.3 s | 58 | small element moving |
| 3.70 s | 0.4 s | 196 | small element moving |
| 4.20 s | 13.5 s | 216 | small element moving |
| 17.80 s | 0.4 s | 50 | small element moving |
| 19.80 s | 0.8 s | 211 | small element moving, runs to the end |

5 shorter run(s) totalling 0.6 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.550 s | jump | 0.16 | 0.05% |
| 1.383 s | jump | 0.05 | 0.08% |
| 6.717 s | jump | 0.05 | 0.05% |
| 7.017 s | jump | 0.07 | 0.07% |
| 7.050 s | jump | 0.07 | 0.06% |
| 7.117 s | jump | 0.07 | 0.06% |
| 7.150 s | jump | 0.06 | 0.06% |
| 7.183 s | jump | 0.06 | 0.05% |
| 7.217 s | jump | 0.08 | 0.07% |
| 7.717 s | jump | 0.06 | 0.05% |
| 8.217 s | jump | 0.06 | 0.05% |
| 10.083 s | jump | 0.05 | 0.05% |
| 10.117 s | jump | 0.06 | 0.05% |
| 13.450 s | jump | 0.07 | 0.07% |
| 13.483 s | jump | 0.07 | 0.08% |
| 13.517 s | jump | 0.10 | 0.08% |
| 13.550 s | jump | 0.09 | 0.08% |
| 13.583 s | jump | 0.06 | 0.06% |
| 13.617 s | jump | 0.05 | 0.05% |
| 18.383 s | jump | 0.24 | 0.05% |

35 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 3.57 on the scale of `frames.csv`, against a median frame change of 0.016, a 95th percentile of 0.37 and a largest of 1.25 at 19.083 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -19.9 LUFS, loudness range 5.7 LU, true peak -1.9 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -19.3, 4s -20.0, 5s -20.0, 6s -21.6, 7s -24.8, 8s -30.4, 9s nan, 10s nan, 11s -23.0, 12s -21.3, 13s -19.7, 14s -20.9, 15s -21.2, 16s -21.1, 17s -21.2, 18s -21.8, 19s -20.9, 20s -20.3

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 5 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
