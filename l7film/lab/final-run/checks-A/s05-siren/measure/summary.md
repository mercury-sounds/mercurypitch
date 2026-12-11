# Measurement

File: `lab/final-run/clips/s05-siren-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 33.867 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.1 s (0.1 s per 30 s), longest 0.1 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 15.70 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.30 s | 0.4 s | 136 | small element moving |
| 2.30 s | 1.5 s | 181 | small element moving |
| 4.20 s | 0.6 s | 177 | small element moving |
| 4.90 s | 2.4 s | 187 | small element moving |
| 9.80 s | 0.3 s | 164 | small element moving |
| 15.10 s | 1.5 s | 113 | small element moving |
| 17.10 s | 2.7 s | 176 | small element moving |
| 20.50 s | 0.3 s | 176 | small element moving |
| 20.90 s | 1.6 s | 184 | small element moving |
| 23.00 s | 1.9 s | 151 | small element moving |
| 25.00 s | 1.1 s | 159 | small element moving |
| 26.20 s | 0.3 s | 48 | small element moving |
| 26.70 s | 0.7 s | 165 | small element moving |
| 27.50 s | 1.6 s | 123 | small element moving |
| 29.20 s | 4.6 s | 179 | small element moving, runs to the end |

15 shorter run(s) totalling 1.7 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.017 s | pop | 0.13 | 0.17% |
| 0.350 s | pop | 0.15 | 0.17% |
| 0.683 s | pop | 0.18 | 0.19% |
| 0.850 s | pop | 0.26 | 0.17% |
| 1.850 s | pop | 0.15 | 0.14% |
| 2.517 s | pop | 0.17 | 0.18% |
| 2.683 s | pop | 0.15 | 0.18% |
| 2.850 s | pop | 0.15 | 0.18% |
| 3.517 s | pop | 0.13 | 0.14% |
| 3.683 s | pop | 0.08 | 0.11% |
| 3.733 s | pop | 0.06 | 0.09% |
| 8.150 s | jump | 0.18 | 0.06% |
| 10.283 s | jump | 0.16 | 0.06% |
| 10.650 s | jump | 0.18 | 0.06% |
| 13.600 s | jump | 0.06 | 0.08% |
| 14.000 s | jump | 0.18 | 0.21% |
| 14.033 s | jump | 0.18 | 0.17% |
| 21.733 s | jump | 0.07 | 0.12% |
| 23.483 s | jump | 0.11 | 0.12% |
| 33.417 s | jump | 0.06 | 0.11% |

4 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 8.49 on the scale of `frames.csv`, against a median frame change of 0.055, a 95th percentile of 0.26 and a largest of 0.75 at 1.250 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -15.6 LUFS, loudness range 2.8 LU, true peak -2.8 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -16.8, 4s -17.5, 5s -15.8, 6s -15.0, 7s -16.1, 8s -17.5, 9s -17.3, 10s -15.6, 11s -14.7, 12s -14.7, 13s -14.7, 14s -15.3, 15s -14.6, 16s -15.5, 17s -14.5, 18s -16.4, 19s -15.9, 20s -17.8, 21s -17.6, 22s -17.5, 23s -16.1, 24s -16.2, 25s -15.0, 26s -15.9, 27s -16.0, 28s -16.5, 29s -16.4, 30s -15.5, 31s -17.1, 32s -16.0, 33s -16.3

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 7 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
