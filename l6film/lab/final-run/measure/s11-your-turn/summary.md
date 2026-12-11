# Measurement

File: `lab/final-run/clips/s11-your-turn-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 61.333 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.7 s (0.8 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 12.70 s | 0.2 s |  |
| 19.10 s | 0.1 s |  |
| 20.70 s | 0.1 s |  |
| 20.90 s | 0.1 s |  |
| 29.20 s | 0.1 s |  |
| 29.40 s | 0.1 s |  |
| 36.50 s | 0.1 s |  |
| 52.90 s | 0.2 s |  |
| 54.60 s | 0.2 s |  |
| 55.40 s | 0.1 s |  |
| 57.40 s | 0.1 s |  |
| 58.60 s | 0.1 s |  |
| 60.40 s | 0.2 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 5.30 s | 0.6 s | 184 | small element moving |
| 12.50 s | 5.4 s | 175 | small element moving |
| 18.60 s | 7.1 s | 168 | small element moving |
| 26.70 s | 2.8 s | 172 | small element moving |
| 30.70 s | 2.6 s | 137 | small element moving |
| 34.40 s | 0.8 s | 164 | small element moving |
| 36.20 s | 0.7 s | 136 | small element moving |
| 42.10 s | 0.6 s | 231 | small element moving |
| 49.10 s | 0.8 s | 74 | small element moving |
| 50.10 s | 1.1 s | 87 | small element moving |
| 52.80 s | 3.8 s | 163 | small element moving |
| 56.80 s | 4.0 s | 174 | small element moving |

12 shorter run(s) totalling 1.7 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 13.233 s | jump | 0.15 | 0.08% |
| 27.150 s | jump | 0.10 | 0.22% |
| 27.250 s | jump | 0.09 | 0.18% |
| 27.383 s | jump | 0.05 | 0.04% |
| 27.450 s | jump | 0.10 | 0.22% |
| 27.517 s | jump | 0.03 | 0.05% |
| 27.683 s | jump | 0.10 | 0.25% |
| 27.867 s | jump | 0.08 | 0.19% |
| 27.983 s | jump | 0.11 | 0.24% |
| 28.167 s | jump | 0.08 | 0.18% |
| 28.350 s | jump | 0.10 | 0.27% |
| 28.433 s | jump | 0.08 | 0.21% |
| 28.683 s | jump | 0.03 | 0.03% |
| 29.367 s | jump | 0.22 | 0.64% |
| 30.550 s | jump | 0.47 | 0.27% |
| 52.350 s | jump | 0.46 | 1.35% |
| 52.750 s | jump | 0.46 | 1.34% |
| 52.783 s | jump | 0.46 | 1.31% |

## Loop seam

From the last frame back to the first: 6.76 on the scale of `frames.csv`, against a median frame change of 0.180, a 95th percentile of 0.75 and a largest of 4.50 at 11.600 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -15.9 LUFS, loudness range 6.7 LU, true peak -2.8 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -15.8, 4s -15.6, 5s -15.5, 6s -15.8, 7s -17.9, 8s -21.4, 9s -52.8, 10s -52.8, 11s -52.8, 12s -21.7, 13s -19.3, 14s -17.4, 15s -18.6, 16s -18.8, 17s -17.2, 18s -16.9, 19s -16.3, 20s -16.8, 21s -15.6, 22s -15.9, 23s -17.5, 24s -17.1, 25s -16.3, 26s -15.8, 27s -18.5, 28s -23.3, 29s -52.8, 30s -52.9, 31s -22.4, 32s -18.5, 33s -16.9, 34s -17.0, 35s -16.4, 36s -15.6, 37s -16.3, 38s -16.7, 39s -16.9, 40s -15.5, 41s -15.1, 42s -15.6, 43s -15.9, 44s -18.4, 45s -21.3, 46s -52.7, 47s -52.7, 48s -52.8, 49s -20.0, 50s -19.3, 51s -16.6, 52s -16.1, 53s -16.4, 54s -17.5, 55s -22.3, 56s -22.3, 57s -22.0, 58s -19.3, 59s -17.8, 60s -16.4, 61s -17.6

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 13 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
