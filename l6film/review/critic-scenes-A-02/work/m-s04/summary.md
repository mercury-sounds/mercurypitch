# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/s04-recall/clip-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 17.217 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.4 s (2.4 s per 30 s), longest 0.3 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 2.20 s | 0.3 s |  |
| 3.10 s | 0.1 s |  |
| 3.80 s | 0.1 s |  |
| 7.20 s | 0.1 s |  |
| 10.10 s | 0.1 s |  |
| 10.80 s | 0.1 s |  |
| 13.30 s | 0.1 s |  |
| 13.70 s | 0.3 s |  |
| 16.90 s | 0.2 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.10 s | 1.5 s | 185 | small element moving |
| 2.70 s | 2.5 s | 171 | small element moving |
| 5.60 s | 0.8 s | 162 | small element moving |
| 6.80 s | 5.6 s | 181 | small element moving |
| 12.50 s | 2.8 s | 168 | small element moving |
| 15.60 s | 1.6 s | 161 | small element moving, runs to the end |

2 shorter run(s) totalling 0.3 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.250 s | jump | 0.16 | 0.09% |
| 5.600 s | jump | 0.15 | 0.15% |
| 5.633 s | jump | 0.14 | 0.14% |
| 5.667 s | jump | 0.10 | 0.09% |
| 5.733 s | jump | 0.10 | 0.09% |
| 5.767 s | jump | 0.08 | 0.07% |
| 6.517 s | jump | 0.12 | 0.08% |
| 9.283 s | jump | 0.12 | 0.12% |
| 9.317 s | jump | 0.12 | 0.13% |
| 9.350 s | jump | 0.13 | 0.13% |
| 9.383 s | jump | 0.11 | 0.11% |
| 9.417 s | jump | 0.09 | 0.08% |
| 12.550 s | jump | 0.08 | 0.07% |
| 15.317 s | jump | 0.13 | 0.11% |
| 15.350 s | jump | 0.12 | 0.13% |
| 15.383 s | jump | 0.13 | 0.14% |
| 15.417 s | jump | 0.13 | 0.13% |
| 15.450 s | jump | 0.10 | 0.11% |
| 15.483 s | jump | 0.08 | 0.07% |
| 16.000 s | jump | 0.07 | 0.09% |

58 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 6.68 on the scale of `frames.csv`, against a median frame change of 0.015, a 95th percentile of 0.16 and a largest of 0.56 at 5.467 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -20.0 LUFS, loudness range 5.9 LU, true peak -1.9 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -19.7, 4s -22.9, 5s -24.4, 6s -29.9, 7s -22.5, 8s -20.1, 9s -19.5, 10s -21.2, 11s -22.1, 12s -21.9, 13s -20.5, 14s -21.5, 15s -19.6, 16s -20.9, 17s -20.8

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 4 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
