# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/lab/s07-range/clip-12.91.mp4`

| Property | Value |
| --- | --- |
| Duration | 11.900 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | none |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.1 s (0.3 s per 30 s), longest 0.1 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 10.40 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.30 s | 10.3 s | 211 | small element moving |
| 10.70 s | 1.1 s | 184 | small element moving, runs to the end |

1 shorter run(s) totalling 0.1 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.333 s | jump | 0.05 | 0.04% |
| 0.367 s | jump | 0.07 | 0.04% |
| 0.400 s | jump | 0.06 | 0.04% |
| 0.433 s | jump | 0.05 | 0.04% |
| 3.033 s | jump | 0.10 | 0.09% |
| 3.067 s | jump | 0.09 | 0.10% |
| 3.100 s | jump | 0.09 | 0.09% |
| 3.133 s | jump | 0.08 | 0.08% |
| 3.167 s | jump | 0.10 | 0.10% |
| 3.200 s | jump | 0.09 | 0.08% |
| 3.233 s | jump | 0.05 | 0.04% |
| 3.267 s | jump | 0.05 | 0.04% |
| 4.100 s | jump | 0.05 | 0.04% |
| 4.133 s | jump | 0.04 | 0.04% |
| 6.900 s | jump | 0.04 | 0.03% |
| 6.933 s | jump | 0.05 | 0.04% |
| 7.200 s | jump | 0.04 | 0.04% |
| 7.367 s | jump | 0.07 | 0.06% |
| 7.400 s | jump | 0.06 | 0.05% |
| 9.633 s | jump | 0.04 | 0.04% |

7 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 2.47 on the scale of `frames.csv`, against a median frame change of 0.010, a 95th percentile of 0.07 and a largest of 0.21 at 10.667 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

No audio stream.

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 3 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
