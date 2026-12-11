# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/kit-specimen/clip.mp4`

| Property | Value |
| --- | --- |
| Duration | 9.600 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | none |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.0 s (3.1 s per 30 s), longest 0.2 s.
**Final hold:** 0.2 s.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 0.80 s | 0.1 s |  |
| 1.10 s | 0.1 s |  |
| 3.20 s | 0.1 s |  |
| 6.20 s | 0.1 s |  |
| 7.30 s | 0.2 s |  |
| 7.80 s | 0.1 s |  |
| 8.10 s | 0.1 s |  |
| 9.10 s | 0.1 s |  |
| 9.30 s | 0.2 s | final hold |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.20 s | 0.3 s | 224 | small element moving |
| 1.80 s | 0.3 s | 224 | small element moving |
| 3.60 s | 0.3 s | 220 | small element moving |
| 4.40 s | 0.5 s | 223 | small element moving |
| 5.90 s | 1.3 s | 220 | small element moving |
| 7.30 s | 0.7 s | 201 | small element moving |
| 8.10 s | 0.6 s | 224 | small element moving |
| 9.00 s | 0.5 s | 207 | small element moving, runs to the end |

9 shorter run(s) totalling 1.4 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 1.100 s | jump | 0.51 | 0.39% |
| 1.400 s | jump | 2.68 | 1.79% |
| 1.700 s | jump | 0.58 | 0.34% |
| 2.500 s | jump | 0.11 | 0.07% |
| 2.600 s | jump | 0.46 | 0.24% |
| 3.400 s | jump | 0.47 | 0.36% |
| 4.600 s | jump | 0.11 | 0.06% |
| 4.700 s | jump | 0.11 | 0.07% |
| 4.900 s | jump | 0.10 | 0.12% |
| 6.000 s | jump | 0.09 | 0.05% |
| 6.100 s | jump | 0.20 | 0.13% |
| 6.400 s | jump | 0.08 | 0.11% |
| 7.600 s | jump | 0.20 | 0.27% |
| 7.700 s | jump | 0.19 | 0.12% |
| 7.800 s | jump | 0.10 | 0.06% |
| 8.000 s | jump | 0.06 | 0.04% |
| 8.100 s | jump | 0.42 | 0.26% |
| 9.050 s | jump | 0.23 | 0.16% |
| 9.250 s | jump | 0.08 | 0.08% |

## Loop seam

From the last frame back to the first: 4.10 on the scale of `frames.csv`, against a median frame change of 0.045, a 95th percentile of 0.51 and a largest of 2.68 at 1.400 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

No audio stream.

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 2 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
