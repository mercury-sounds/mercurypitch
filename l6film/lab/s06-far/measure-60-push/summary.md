# Measurement

File: `lab/s06-far/clip-60-push.mp4`

| Property | Value |
| --- | --- |
| Duration | 8.500 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.1 s (0.4 s per 30 s), longest 0.1 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 0.10 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 2.2 s | 158 | small element moving |
| 2.30 s | 1.3 s | 153 | small element moving |
| 3.70 s | 1.1 s | 132 | small element moving |
| 4.90 s | 2.4 s | 148 | small element moving |
| 7.40 s | 0.3 s | 148 | small element moving |
| 7.80 s | 0.6 s | 123 | small element moving, runs to the end |

0 shorter run(s) totalling 0.0 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.883 s | jump | 0.09 | 0.05% |
| 1.383 s | jump | 0.10 | 0.05% |
| 2.250 s | jump | 0.11 | 0.05% |
| 2.283 s | jump | 0.11 | 0.05% |
| 2.383 s | jump | 0.11 | 0.07% |
| 2.417 s | jump | 0.12 | 0.07% |
| 2.883 s | jump | 0.10 | 0.05% |
| 3.383 s | jump | 0.10 | 0.05% |
| 4.217 s | jump | 0.09 | 0.05% |
| 4.383 s | jump | 0.10 | 0.05% |
| 4.817 s | jump | 0.10 | 0.05% |
| 4.850 s | jump | 0.12 | 0.06% |
| 4.883 s | jump | 0.09 | 0.05% |
| 4.917 s | jump | 0.11 | 0.05% |
| 5.883 s | jump | 0.11 | 0.06% |
| 6.383 s | jump | 0.11 | 0.05% |
| 7.350 s | jump | 0.12 | 0.07% |
| 7.383 s | jump | 0.11 | 0.05% |
| 7.417 s | jump | 0.11 | 0.05% |
| 8.283 s | jump | 0.06 | 0.05% |

40 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 5.71 on the scale of `frames.csv`, against a median frame change of 0.053, a 95th percentile of 0.10 and a largest of 0.19 at 3.633 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -70.0 LUFS, loudness range 0.0 LU, true peak -inf dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -172.3, 4s -172.3, 5s -172.3, 6s -172.3, 7s -172.3, 8s -172.3

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 2 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
