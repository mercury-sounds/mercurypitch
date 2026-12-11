# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/kit-lift/clip.mp4`

| Property | Value |
| --- | --- |
| Duration | 7.000 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | none |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 3.0 s (12.9 s per 30 s), longest 1.2 s.
**Final hold:** 0.4 s.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.6 s | longer than 0.5 s |
| 1.90 s | 1.2 s | longer than 0.5 s |
| 3.30 s | 0.1 s |  |
| 3.70 s | 1.0 s | longer than 0.5 s |
| 5.50 s | 0.1 s |  |
| 6.50 s | 0.4 s | final hold |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 0.6 s | 9 | nothing visible moves |
| 1.80 s | 1.3 s | 9 | nothing visible moves |
| 3.60 s | 1.1 s | 14 | nothing visible moves |
| 5.70 s | 1.2 s | 109 | small element moving, runs to the end |

2 shorter run(s) totalling 0.2 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 3.200 s | pop | 7.16 | 3.34% |

## Loop seam

From the last frame back to the first: 6.91 on the scale of `frames.csv`, against a median frame change of 0.015, a 95th percentile of 1.67 and a largest of 7.16 at 3.200 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

No audio stream.

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 2 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
