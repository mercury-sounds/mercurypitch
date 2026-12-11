# Measurement

File: `lab/final-run/clips/s10-sing-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 32.767 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.3 s (0.3 s per 30 s), longest 0.1 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 1.50 s | 0.1 s |  |
| 3.20 s | 0.1 s |  |
| 11.90 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.70 s | 1.7 s | 171 | small element moving |
| 2.80 s | 0.9 s | 97 | small element moving |
| 4.30 s | 0.5 s | 80 | small element moving |
| 4.90 s | 3.0 s | 168 | small element moving |
| 8.00 s | 0.3 s | 102 | small element moving |
| 8.40 s | 2.5 s | 176 | small element moving |
| 11.00 s | 1.2 s | 172 | small element moving |
| 12.40 s | 0.5 s | 170 | small element moving |
| 13.10 s | 2.4 s | 180 | small element moving |
| 15.60 s | 0.8 s | 125 | small element moving |
| 16.70 s | 5.0 s | 167 | small element moving |
| 22.00 s | 1.4 s | 165 | small element moving |
| 24.00 s | 0.9 s | 154 | small element moving |
| 25.00 s | 1.8 s | 154 | small element moving |
| 27.00 s | 0.5 s | 160 | small element moving |
| 27.80 s | 1.3 s | 83 | small element moving |
| 29.20 s | 0.7 s | 73 | small element moving |
| 30.50 s | 0.9 s | 87 | small element moving |
| 32.40 s | 0.3 s | 142 | small element moving, runs to the end |

2 shorter run(s) totalling 0.2 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.333 s | jump | 0.36 | 0.03% |
| 3.967 s | jump | 0.19 | 0.09% |
| 4.400 s | jump | 0.08 | 0.04% |
| 4.583 s | jump | 0.07 | 0.07% |
| 4.750 s | jump | 0.08 | 0.06% |

## Loop seam

From the last frame back to the first: 11.27 on the scale of `frames.csv`, against a median frame change of 0.027, a 95th percentile of 0.32 and a largest of 1.34 at 23.600 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -15.9 LUFS, loudness range 2.5 LU, true peak -2.8 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -20.6, 4s -16.8, 5s -15.8, 6s -16.3, 7s -16.9, 8s -17.8, 9s -16.8, 10s -15.9, 11s -15.5, 12s -16.2, 13s -17.9, 14s -16.9, 15s -16.1, 16s -16.2, 17s -16.3, 18s -16.4, 19s -15.5, 20s -15.0, 21s -15.5, 22s -16.5, 23s -16.8, 24s -17.5, 25s -15.7, 26s -16.2, 27s -16.2, 28s -17.7, 29s -18.1, 30s -16.2, 31s -16.2, 32s -15.5

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 7 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
