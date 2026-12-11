# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/s13-next/clip-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 10.217 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.9 s (2.6 s per 30 s), longest 0.5 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 1.60 s | 0.1 s |  |
| 2.70 s | 0.1 s |  |
| 6.40 s | 0.1 s |  |
| 7.20 s | 0.1 s |  |
| 9.40 s | 0.5 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 1.8 s | 207 | small element moving |
| 2.00 s | 1.6 s | 139 | small element moving |
| 4.00 s | 0.7 s | 158 | small element moving |
| 5.20 s | 0.6 s | 116 | small element moving |
| 6.00 s | 0.7 s | 63 | small element moving |
| 6.80 s | 1.2 s | 158 | small element moving |
| 8.10 s | 1.8 s | 144 | small element moving |

0 shorter run(s) totalling 0.0 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.583 s | jump | 0.11 | 0.08% |
| 0.617 s | jump | 0.13 | 0.09% |
| 0.650 s | jump | 0.12 | 0.08% |
| 0.683 s | jump | 0.14 | 0.11% |
| 0.717 s | jump | 0.11 | 0.09% |
| 3.933 s | jump | 0.13 | 0.08% |
| 4.983 s | jump | 0.21 | 0.14% |
| 5.017 s | jump | 0.20 | 0.13% |
| 5.050 s | jump | 0.18 | 0.10% |
| 5.083 s | jump | 0.16 | 0.09% |
| 5.117 s | jump | 0.16 | 0.08% |
| 5.183 s | jump | 0.10 | 0.08% |
| 5.217 s | jump | 0.10 | 0.08% |
| 5.250 s | jump | 0.09 | 0.08% |
| 7.950 s | jump | 0.14 | 0.15% |
| 7.983 s | jump | 0.14 | 0.17% |
| 8.017 s | jump | 0.15 | 0.16% |
| 8.050 s | jump | 0.14 | 0.16% |
| 8.083 s | jump | 0.13 | 0.12% |
| 8.117 s | jump | 0.09 | 0.08% |

31 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 1.23 on the scale of `frames.csv`, against a median frame change of 0.020, a 95th percentile of 0.22 and a largest of 0.66 at 10.183 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -20.0 LUFS, loudness range 2.3 LU, true peak -2.7 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -19.8, 4s -19.8, 5s -21.6, 6s -21.6, 7s -21.9, 8s -20.2, 9s -20.6, 10s -21.8

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 3 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
