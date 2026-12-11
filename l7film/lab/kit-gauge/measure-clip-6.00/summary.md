# Measurement

File: `lab/kit-gauge/clip-6.00.mp4`

| Property | Value |
| --- | --- |
| Duration | 4.000 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | none |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.0 s (0.0 s per 30 s), longest 0.0 s.
**Final hold:** none.

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 2.40 s | 0.6 s | 55 | small element moving |

13 shorter run(s) totalling 1.6 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.283 s | jump | 0.24 | 0.26% |
| 0.433 s | jump | 0.07 | 0.05% |
| 0.600 s | jump | 0.12 | 0.05% |
| 0.783 s | jump | 0.23 | 0.15% |
| 0.917 s | jump | 0.07 | 0.05% |
| 1.033 s | jump | 0.25 | 0.15% |
| 1.200 s | jump | 0.11 | 0.06% |
| 1.283 s | jump | 0.20 | 0.17% |
| 1.333 s | jump | 0.10 | 0.04% |
| 1.367 s | jump | 0.08 | 0.07% |
| 1.533 s | jump | 0.27 | 0.20% |
| 1.650 s | jump | 0.11 | 0.05% |
| 1.783 s | jump | 0.18 | 0.16% |
| 1.933 s | jump | 0.11 | 0.03% |
| 2.033 s | jump | 0.17 | 0.13% |
| 2.600 s | jump | 0.09 | 0.03% |
| 2.633 s | jump | 0.11 | 0.07% |
| 2.917 s | pop | 0.12 | 0.06% |
| 3.283 s | jump | 0.27 | 0.14% |
| 3.400 s | jump | 0.11 | 0.04% |

## Loop seam

From the last frame back to the first: 4.18 on the scale of `frames.csv`, against a median frame change of 0.093, a 95th percentile of 0.19 and a largest of 0.32 at 2.333 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

No audio stream.

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 1 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
