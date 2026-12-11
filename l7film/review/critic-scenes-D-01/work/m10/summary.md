# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/lab/s10-sing/clip.mp4`

| Property | Value |
| --- | --- |
| Duration | 32.867 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.2 s (0.2 s per 30 s), longest 0.1 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 6.50 s | 0.1 s |  |
| 8.00 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.70 s | 0.8 s | 163 | small element moving |
| 2.60 s | 2.3 s | 202 | small element moving |
| 5.00 s | 1.6 s | 198 | small element moving |
| 6.80 s | 1.5 s | 167 | small element moving |
| 8.40 s | 1.2 s | 154 | small element moving |
| 9.70 s | 1.0 s | 217 | small element moving |
| 10.90 s | 2.8 s | 166 | small element moving |
| 13.80 s | 11.1 s | 233 | small element moving |
| 25.00 s | 3.6 s | 171 | small element moving |
| 29.00 s | 3.8 s | 199 | small element moving, runs to the end |

2 shorter run(s) totalling 0.3 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.900 s | pop | 0.08 | 0.05% |
| 4.533 s | pop | 0.08 | 0.07% |
| 13.533 s | pop | 0.06 | 0.06% |
| 26.733 s | pop | 0.08 | 0.08% |

## Loop seam

From the last frame back to the first: 14.04 on the scale of `frames.csv`, against a median frame change of 0.043, a 95th percentile of 0.19 and a largest of 1.43 at 0.067 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -19.9 LUFS, loudness range 3.2 LU, true peak -1.2 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -22.8, 4s -20.7, 5s -19.7, 6s -20.9, 7s -20.8, 8s -20.5, 9s -21.0, 10s -21.1, 11s -21.1, 12s -19.9, 13s -19.8, 14s -19.9, 15s -21.1, 16s -22.1, 17s -20.6, 18s -19.9, 19s -19.7, 20s -21.8, 21s -21.6, 22s -21.2, 23s -20.9, 24s -20.8, 25s -19.4, 26s -18.3, 27s -18.7, 28s -20.3, 29s -22.0, 30s -21.3, 31s -20.3, 32s -20.3

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 7 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
