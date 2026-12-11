# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/kit-hosts/clip.mp4`

| Property | Value |
| --- | --- |
| Duration | 11.500 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | none |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.2 s (3.1 s per 30 s), longest 0.3 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 1.00 s | 0.2 s |  |
| 1.30 s | 0.3 s |  |
| 3.00 s | 0.2 s |  |
| 4.60 s | 0.1 s |  |
| 4.80 s | 0.1 s |  |
| 6.40 s | 0.1 s |  |
| 7.50 s | 0.1 s |  |
| 10.00 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 0.6 s | 160 | small element moving |
| 1.00 s | 0.7 s | 87 | small element moving |
| 2.00 s | 0.8 s | 175 | small element moving |
| 2.90 s | 0.4 s | 88 | small element moving |
| 3.60 s | 0.8 s | 149 | small element moving |
| 4.60 s | 0.6 s | 131 | small element moving |
| 5.50 s | 0.6 s | 99 | small element moving |
| 6.40 s | 0.6 s | 145 | small element moving |
| 7.30 s | 0.5 s | 79 | small element moving |
| 8.00 s | 0.3 s | 169 | small element moving |

7 shorter run(s) totalling 0.9 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 1.300 s | jump | 0.18 | 0.28% |
| 2.867 s | jump | 1.32 | 1.21% |
| 2.967 s | jump | 0.10 | 0.17% |
| 4.500 s | jump | 1.13 | 1.05% |
| 4.600 s | jump | 2.41 | 2.23% |
| 6.200 s | jump | 1.57 | 1.45% |
| 6.300 s | jump | 0.14 | 0.22% |
| 6.400 s | jump | 1.57 | 1.44% |
| 7.900 s | jump | 2.48 | 2.28% |
| 8.000 s | jump | 2.52 | 2.28% |
| 10.000 s | jump | 2.55 | 2.32% |
| 10.200 s | jump | 2.47 | 2.24% |

## Loop seam

From the last frame back to the first: 7.85 on the scale of `frames.csv`, against a median frame change of 0.068, a 95th percentile of 1.57 and a largest of 2.55 at 10.000 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

No audio stream.

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 3 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
