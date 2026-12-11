# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/lab/s05-siren/clip-1.66.mp4`

| Property | Value |
| --- | --- |
| Duration | 18.517 s |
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
| 0.50 s | 1.6 s | 175 | small element moving |
| 2.30 s | 3.1 s | 185 | small element moving |
| 11.40 s | 0.5 s | 161 | small element moving |
| 13.00 s | 1.9 s | 169 | small element moving |
| 15.10 s | 1.4 s | 142 | small element moving |
| 17.30 s | 1.2 s | 184 | small element moving, runs to the end |

7 shorter run(s) totalling 1.0 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 1.933 s | pop | 0.07 | 0.10% |
| 2.983 s | jump | 0.10 | 0.09% |
| 3.017 s | jump | 0.12 | 0.13% |
| 3.050 s | jump | 0.13 | 0.14% |
| 3.083 s | jump | 0.12 | 0.14% |
| 3.117 s | jump | 0.11 | 0.11% |
| 3.150 s | jump | 0.11 | 0.12% |
| 4.083 s | jump | 0.09 | 0.07% |
| 6.883 s | jump | 0.18 | 0.07% |
| 8.767 s | jump | 0.12 | 0.11% |
| 9.583 s | jump | 0.16 | 0.07% |
| 10.917 s | jump | 0.12 | 0.07% |
| 12.067 s | jump | 0.15 | 0.20% |
| 14.917 s | jump | 0.15 | 0.14% |
| 14.950 s | jump | 0.14 | 0.15% |
| 14.983 s | jump | 0.32 | 0.15% |
| 15.017 s | jump | 0.22 | 0.16% |
| 15.050 s | jump | 0.17 | 0.15% |
| 15.083 s | jump | 0.12 | 0.10% |
| 18.050 s | jump | 0.07 | 0.13% |

70 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 4.47 on the scale of `frames.csv`, against a median frame change of 0.076, a 95th percentile of 0.27 and a largest of 0.56 at 12.550 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

No audio stream.

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 4 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
