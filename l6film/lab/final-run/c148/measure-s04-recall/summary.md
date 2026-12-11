# Measurement

File: `lab/final-run/clips/s04-recall-60-148.mp4`

| Property | Value |
| --- | --- |
| Duration | 23.517 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.5 s (0.6 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 7.70 s | 0.2 s |  |
| 13.30 s | 0.2 s |  |
| 18.20 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 0.4 s | 171 | small element moving |
| 1.20 s | 1.6 s | 168 | small element moving |
| 2.90 s | 4.0 s | 167 | small element moving |
| 7.40 s | 2.4 s | 193 | small element moving |
| 10.00 s | 4.0 s | 174 | small element moving |
| 14.10 s | 5.2 s | 165 | small element moving |
| 19.40 s | 4.1 s | 174 | small element moving, runs to the end |

1 shorter run(s) totalling 0.1 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 2.767 s | jump | 0.07 | 0.04% |
| 2.800 s | jump | 0.09 | 0.12% |
| 2.833 s | jump | 0.11 | 0.18% |
| 2.867 s | jump | 0.13 | 0.20% |
| 2.900 s | jump | 0.13 | 0.20% |
| 2.933 s | jump | 0.13 | 0.23% |
| 18.933 s | jump | 0.05 | 0.07% |
| 19.833 s | jump | 0.05 | 0.05% |
| 20.850 s | jump | 0.03 | 0.04% |
| 22.433 s | jump | 0.07 | 0.09% |

## Loop seam

From the last frame back to the first: 5.57 on the scale of `frames.csv`, against a median frame change of 0.036, a 95th percentile of 0.14 and a largest of 0.31 at 0.967 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -15.9 LUFS, loudness range 6.6 LU, true peak -2.8 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -15.8, 4s -16.7, 5s -17.5, 6s -19.9, 7s -25.2, 8s -24.6, 9s -18.8, 10s -16.8, 11s -15.5, 12s -15.8, 13s -15.8, 14s -17.2, 15s -16.5, 16s -17.4, 17s -15.8, 18s -16.0, 19s -15.9, 20s -16.4, 21s -17.7, 22s -17.3, 23s -17.7

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 5 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
