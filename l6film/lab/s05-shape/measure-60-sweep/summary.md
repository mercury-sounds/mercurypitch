# Measurement

File: `lab/s05-shape/clip-60-sweep.mp4`

| Property | Value |
| --- | --- |
| Duration | 3.300 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.2 s (1.8 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 2.70 s | 0.2 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.10 s | 0.4 s | 34 |  |
| 2.50 s | 0.7 s | 155 | small element moving, runs to the end |

0 shorter run(s) totalling 0.0 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 1.517 s | jump | 0.26 | 0.06% |
| 1.550 s | jump | 0.26 | 0.05% |
| 1.617 s | jump | 0.22 | 0.03% |
| 1.650 s | jump | 0.24 | 0.04% |
| 1.683 s | jump | 0.26 | 0.04% |
| 1.883 s | jump | 0.36 | 0.12% |
| 1.917 s | jump | 0.30 | 0.13% |
| 1.950 s | jump | 0.34 | 0.14% |
| 1.983 s | jump | 0.34 | 0.13% |
| 2.017 s | jump | 0.32 | 0.10% |
| 2.050 s | jump | 0.28 | 0.07% |
| 2.083 s | jump | 0.20 | 0.04% |
| 2.950 s | jump | 0.06 | 0.04% |
| 2.983 s | jump | 0.09 | 0.08% |
| 3.017 s | jump | 0.07 | 0.06% |
| 3.083 s | jump | 0.08 | 0.07% |
| 3.117 s | jump | 0.08 | 0.07% |
| 3.150 s | jump | 0.05 | 0.06% |

## Loop seam

From the last frame back to the first: 1.23 on the scale of `frames.csv`, against a median frame change of 0.114, a 95th percentile of 0.25 and a largest of 0.36 at 1.883 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -22.9 LUFS, loudness range 20.6 LU, true peak -6.1 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -24.0

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 1 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
