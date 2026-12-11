# Measurement

File: `lab/final-run/clips-185/s01-cold-open-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 48.717 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.4 s (0.2 s per 30 s), longest 0.1 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 0.00 s | 0.1 s |  |
| 1.50 s | 0.1 s |  |
| 27.60 s | 0.1 s |  |
| 35.70 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 3.4 s | 180 | small element moving |
| 3.50 s | 1.0 s | 142 | small element moving |
| 5.70 s | 1.6 s | 205 | small element moving |
| 7.70 s | 0.5 s | 206 | small element moving |
| 8.60 s | 0.9 s | 173 | small element moving |
| 9.90 s | 1.3 s | 237 | small element moving |
| 11.30 s | 3.0 s | 193 | small element moving |
| 14.60 s | 3.4 s | 199 | small element moving |
| 18.10 s | 5.8 s | 222 | small element moving |
| 24.10 s | 4.1 s | 170 | small element moving |
| 28.30 s | 1.7 s | 170 | small element moving |
| 30.70 s | 1.5 s | 170 | small element moving |
| 32.50 s | 0.8 s | 194 | small element moving |
| 33.40 s | 0.3 s | 40 |  |
| 34.10 s | 4.0 s | 176 | small element moving |
| 38.90 s | 0.5 s | 170 | small element moving |
| 41.60 s | 1.8 s | 197 | small element moving |
| 43.60 s | 1.1 s | 154 | small element moving |
| 44.90 s | 0.5 s | 172 | small element moving |
| 45.60 s | 1.7 s | 183 | small element moving |
| 48.10 s | 0.6 s | 207 | small element moving, runs to the end |

2 shorter run(s) totalling 0.3 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 18.933 s | jump | 0.04 | 0.06% |
| 20.000 s | jump | 0.04 | 0.09% |

## Loop seam

From the last frame back to the first: 7.85 on the scale of `frames.csv`, against a median frame change of 0.024, a 95th percentile of 0.57 and a largest of 1.62 at 40.700 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -16.0 LUFS, loudness range 3.3 LU, true peak -2.7 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -17.2, 4s -17.5, 5s -16.5, 6s -15.1, 7s -15.6, 8s -16.7, 9s -16.7, 10s -16.7, 11s -15.9, 12s -17.5, 13s -18.7, 14s -17.7, 15s -16.3, 16s -15.7, 17s -17.8, 18s -18.9, 19s -17.6, 20s -16.2, 21s -17.2, 22s -19.6, 23s -23.7, 24s -21.4, 25s -18.8, 26s -16.9, 27s -16.8, 28s -16.2, 29s -16.8, 30s -16.9, 31s -16.2, 32s -15.3, 33s -14.6, 34s -16.1, 35s -17.8, 36s -17.3, 37s -16.4, 38s -16.2, 39s -17.5, 40s -17.2, 41s -17.0, 42s -15.3, 43s -16.0, 44s -15.5, 45s -17.3, 46s -16.3, 47s -16.0, 48s -17.4

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 10 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
