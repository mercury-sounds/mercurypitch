# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/s11-your-turn/clip-30.mp4`

| Property | Value |
| --- | --- |
| Duration | 58.433 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 2.8 s (1.4 s per 30 s), longest 0.3 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 12.80 s | 0.2 s |  |
| 13.50 s | 0.1 s |  |
| 13.90 s | 0.1 s |  |
| 16.00 s | 0.3 s |  |
| 17.00 s | 0.1 s |  |
| 19.00 s | 0.1 s |  |
| 19.20 s | 0.1 s |  |
| 21.60 s | 0.2 s |  |
| 22.30 s | 0.2 s |  |
| 23.40 s | 0.1 s |  |
| 30.70 s | 0.1 s |  |
| 35.10 s | 0.3 s |  |
| 48.00 s | 0.1 s |  |
| 48.80 s | 0.1 s |  |
| 51.80 s | 0.1 s |  |
| 52.60 s | 0.1 s |  |
| 53.40 s | 0.3 s |  |
| 54.80 s | 0.1 s |  |
| 57.60 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.20 s | 0.4 s | 146 | small element moving |
| 0.80 s | 0.4 s | 141 | small element moving |
| 1.40 s | 0.4 s | 151 | small element moving |
| 2.00 s | 0.4 s | 131 | small element moving |
| 2.60 s | 0.4 s | 172 | small element moving |
| 3.20 s | 0.4 s | 147 | small element moving |
| 3.80 s | 1.0 s | 82 | small element moving |
| 5.30 s | 0.6 s | 141 | small element moving |
| 10.50 s | 0.5 s | 183 | small element moving |
| 11.20 s | 0.3 s | 32 |  |
| 11.80 s | 0.4 s | 119 | small element moving |
| 12.40 s | 4.9 s | 175 | small element moving |
| 18.10 s | 11.0 s | 174 | small element moving |
| 29.20 s | 2.6 s | 140 | small element moving |
| 32.50 s | 0.5 s | 140 | small element moving |
| 33.30 s | 0.8 s | 102 | small element moving |
| 35.10 s | 0.6 s | 100 | small element moving |
| 35.80 s | 0.4 s | 138 | small element moving |
| 36.40 s | 0.4 s | 125 | small element moving |
| 37.00 s | 0.4 s | 114 | small element moving |
| 37.60 s | 0.4 s | 116 | small element moving |
| 38.20 s | 0.4 s | 163 | small element moving |
| 38.80 s | 0.4 s | 128 | small element moving |
| 39.40 s | 1.0 s | 106 | small element moving |
| 40.90 s | 0.6 s | 75 | small element moving |
| 45.20 s | 0.3 s | 221 | small element moving |
| 46.10 s | 0.4 s | 191 | small element moving |
| 46.80 s | 0.3 s | 28 |  |
| 47.40 s | 0.4 s | 120 | small element moving |
| 48.00 s | 1.8 s | 126 | small element moving |
| 50.60 s | 3.2 s | 174 | small element moving |
| 54.20 s | 2.6 s | 160 | small element moving |
| 56.90 s | 1.0 s | 174 | small element moving |

8 shorter run(s) totalling 1.2 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 5.633 s | pop | 0.06 | 0.05% |
| 13.100 s | jump | 0.04 | 0.04% |
| 15.633 s | pop | 0.07 | 0.05% |
| 23.633 s | pop | 0.07 | 0.06% |
| 26.433 s | pop | 0.06 | 0.06% |
| 28.600 s | pop | 0.06 | 0.05% |
| 50.000 s | jump | 0.55 | 0.53% |
| 50.067 s | jump | 0.32 | 0.30% |
| 52.833 s | pop | 0.06 | 0.05% |
| 58.333 s | jump | 0.55 | 0.58% |
| 58.400 s | jump | 0.32 | 0.11% |

## Loop seam

From the last frame back to the first: 6.36 on the scale of `frames.csv`, against a median frame change of 0.055, a 95th percentile of 0.30 and a largest of 1.37 at 34.600 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -19.9 LUFS, loudness range 6.2 LU, true peak -2.1 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -172.3, 4s -172.3, 5s -172.3, 6s -172.3, 7s -172.3, 8s -172.3, 9s -172.3, 10s -172.3, 11s -172.3, 12s -23.8, 13s -23.0, 14s -21.1, 15s -22.2, 16s -20.4, 17s -21.1, 18s -20.1, 19s -20.0, 20s -19.2, 21s -19.1, 22s -20.2, 23s -19.9, 24s -20.7, 25s -21.4, 26s -24.9, 27s -36.0, 28s nan, 29s -34.9, 30s -23.6, 31s -22.4, 32s -19.8, 33s -20.4, 34s -19.7, 35s -21.3, 36s -23.2, 37s -27.3, 38s -88.8, 39s nan, 40s nan, 41s nan, 42s nan, 43s nan, 44s nan, 45s nan, 46s nan, 47s nan, 48s -24.2, 49s -21.9, 50s -20.6, 51s -20.7, 52s -20.9, 53s -22.3, 54s -23.0, 55s -22.3, 56s -20.7, 57s -20.1, 58s -21.7

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 12 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
