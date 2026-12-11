# Measurement

File: `clip-1d-1h-12.00.mp4`

| Property | Value |
| --- | --- |
| Duration | 18.300 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.8 s (1.3 s per 30 s), longest 0.4 s.
**Final hold:** 0.1 s.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 2.30 s | 0.4 s |  |
| 4.50 s | 0.1 s |  |
| 5.50 s | 0.1 s |  |
| 15.90 s | 0.1 s |  |
| 18.10 s | 0.1 s | final hold |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 0.4 s | 110 | small element moving |
| 2.10 s | 1.1 s | 159 | small element moving |
| 3.30 s | 2.8 s | 172 | small element moving |
| 6.20 s | 0.8 s | 187 | small element moving |
| 7.50 s | 3.2 s | 170 | small element moving |
| 12.00 s | 6.2 s | 196 | small element moving, runs to the end |

1 shorter run(s) totalling 0.1 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.417 s | jump | 0.13 | 0.09% |
| 0.483 s | jump | 0.19 | 0.08% |
| 3.150 s | jump | 0.10 | 0.09% |
| 3.183 s | jump | 0.12 | 0.12% |
| 3.217 s | jump | 0.13 | 0.14% |
| 3.250 s | jump | 0.14 | 0.14% |
| 3.283 s | jump | 0.14 | 0.13% |
| 3.317 s | jump | 0.09 | 0.08% |
| 7.150 s | jump | 0.13 | 0.11% |
| 7.183 s | jump | 0.09 | 0.08% |
| 9.750 s | jump | 0.09 | 0.09% |
| 9.783 s | jump | 0.08 | 0.08% |
| 15.050 s | jump | 0.09 | 0.07% |
| 15.350 s | jump | 0.13 | 0.14% |
| 15.383 s | jump | 0.10 | 0.11% |
| 15.417 s | jump | 0.10 | 0.09% |
| 16.283 s | jump | 0.10 | 0.07% |
| 16.917 s | jump | 0.11 | 0.08% |
| 16.950 s | jump | 0.12 | 0.10% |
| 16.983 s | jump | 0.10 | 0.07% |

50 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 7.53 on the scale of `frames.csv`, against a median frame change of 0.026, a 95th percentile of 0.47 and a largest of 1.96 at 11.383 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -20.7 LUFS, loudness range 7.2 LU, true peak -1.6 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -20.8, 4s -21.2, 5s -21.3, 6s -21.5, 7s -21.4, 8s -21.3, 9s -22.5, 10s -26.3, 11s -34.9, 12s nan, 13s nan, 14s nan, 15s nan, 16s nan, 17s -27.0, 18s -23.5

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 4 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
