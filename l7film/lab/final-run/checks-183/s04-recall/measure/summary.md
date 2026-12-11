# Measurement

File: `lab/final-run/clips-183/s04-recall-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 13.700 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.3 s (0.7 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 1.30 s | 0.1 s |  |
| 3.10 s | 0.2 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.10 s | 0.4 s | 36 |  |
| 2.00 s | 0.8 s | 171 | small element moving |
| 2.90 s | 3.4 s | 213 | small element moving |
| 6.60 s | 1.7 s | 166 | small element moving |
| 8.40 s | 1.0 s | 152 | small element moving |
| 10.20 s | 1.1 s | 145 | small element moving |
| 11.50 s | 0.9 s | 140 | small element moving |
| 12.60 s | 1.0 s | 145 | small element moving, runs to the end |

2 shorter run(s) totalling 0.2 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.333 s | pop | 0.33 | 0.46% |
| 0.400 s | jump | 0.34 | 0.53% |
| 0.467 s | jump | 0.31 | 0.54% |
| 0.633 s | jump | 0.12 | 0.12% |
| 1.017 s | jump | 0.29 | 0.49% |
| 1.467 s | jump | 0.26 | 0.43% |

## Loop seam

From the last frame back to the first: 1.79 on the scale of `frames.csv`, against a median frame change of 0.069, a 95th percentile of 0.21 and a largest of 1.28 at 1.667 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -16.1 LUFS, loudness range 8.1 LU, true peak -2.9 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -18.9, 4s -17.5, 5s -16.1, 6s -16.0, 7s -16.2, 8s -18.1, 9s -23.2, 10s -24.3, 11s -17.7, 12s -16.6, 13s -15.7

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 3 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
