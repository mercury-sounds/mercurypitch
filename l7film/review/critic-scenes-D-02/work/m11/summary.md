# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/lab/s11-your-turn/clip.mp4`

| Property | Value |
| --- | --- |
| Duration | 110.500 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 2.8 s (0.8 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 1.50 s | 0.1 s |  |
| 2.40 s | 0.2 s |  |
| 16.40 s | 0.2 s |  |
| 16.90 s | 0.1 s |  |
| 23.70 s | 0.2 s |  |
| 26.90 s | 0.1 s |  |
| 33.40 s | 0.1 s |  |
| 54.40 s | 0.1 s |  |
| 54.60 s | 0.1 s |  |
| 54.90 s | 0.2 s |  |
| 62.50 s | 0.1 s |  |
| 63.40 s | 0.2 s |  |
| 66.00 s | 0.2 s |  |
| 69.10 s | 0.1 s |  |
| 71.40 s | 0.2 s |  |
| 73.60 s | 0.1 s |  |
| 93.20 s | 0.1 s |  |
| 97.60 s | 0.1 s |  |
| 100.60 s | 0.1 s |  |
| 102.90 s | 0.1 s |  |
| 107.40 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.30 s | 1.7 s | 231 | small element moving |
| 3.10 s | 10.5 s | 221 | small element moving |
| 14.20 s | 0.5 s | 72 | small element moving |
| 14.80 s | 0.3 s | 115 | small element moving |
| 16.00 s | 2.2 s | 160 | small element moving |
| 18.30 s | 1.4 s | 171 | small element moving |
| 20.30 s | 1.6 s | 114 | small element moving |
| 22.60 s | 1.5 s | 169 | small element moving |
| 24.70 s | 0.8 s | 142 | small element moving |
| 25.70 s | 3.8 s | 175 | small element moving |
| 30.00 s | 2.8 s | 169 | small element moving |
| 33.00 s | 0.9 s | 74 | small element moving |
| 34.40 s | 0.7 s | 159 | small element moving |
| 35.40 s | 7.5 s | 169 | small element moving |
| 43.10 s | 7.0 s | 171 | small element moving |
| 52.40 s | 0.4 s | 93 | small element moving |
| 53.30 s | 0.4 s | 68 | small element moving |
| 53.80 s | 1.5 s | 161 | small element moving |
| 56.00 s | 8.2 s | 234 | small element moving |
| 65.30 s | 1.7 s | 110 | small element moving |
| 67.10 s | 0.6 s | 146 | small element moving |
| 67.90 s | 0.6 s | 123 | small element moving |
| 68.70 s | 1.9 s | 173 | small element moving |
| 70.80 s | 0.9 s | 69 | small element moving |
| 72.30 s | 1.6 s | 88 | small element moving |
| 75.20 s | 0.5 s | 107 | small element moving |
| 76.00 s | 3.0 s | 168 | small element moving |
| 79.10 s | 14.3 s | 171 | small element moving |
| 93.80 s | 0.5 s | 136 | small element moving |
| 95.10 s | 0.6 s | 133 | small element moving |
| 96.10 s | 1.0 s | 102 | small element moving |
| 97.20 s | 0.3 s | 135 | small element moving |
| 97.60 s | 0.3 s | 147 | small element moving |
| 98.00 s | 0.6 s | 142 | small element moving |
| 98.80 s | 0.4 s | 129 | small element moving |
| 99.30 s | 0.5 s | 169 | small element moving |
| 100.20 s | 2.0 s | 158 | small element moving |
| 102.30 s | 1.1 s | 169 | small element moving |
| 104.70 s | 0.4 s | 95 | small element moving |
| 106.10 s | 1.5 s | 162 | small element moving |
| 108.40 s | 0.4 s | 81 | small element moving |

20 shorter run(s) totalling 2.6 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 2.867 s | pop | 0.08 | 0.06% |
| 6.933 s | pop | 0.08 | 0.06% |
| 9.633 s | pop | 0.07 | 0.06% |
| 12.133 s | pop | 0.08 | 0.05% |
| 52.133 s | jump | 0.12 | 0.05% |
| 62.767 s | pop | 0.06 | 0.05% |
| 64.000 s | pop | 0.06 | 0.06% |
| 66.900 s | jump | 0.05 | 0.06% |
| 84.900 s | pop | 0.06 | 0.03% |
| 98.333 s | pop | 0.07 | 0.05% |
| 103.267 s | pop | 0.08 | 0.06% |

## Loop seam

From the last frame back to the first: 5.24 on the scale of `frames.csv`, against a median frame change of 0.047, a 95th percentile of 0.36 and a largest of 2.16 at 51.567 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -20.8 LUFS, loudness range 5.7 LU, true peak -1.5 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -20.1, 4s -22.4, 5s -20.5, 6s -20.1, 7s -20.3, 8s -21.2, 9s -21.5, 10s -21.8, 11s -23.8, 12s -23.1, 13s -22.5, 14s -21.2, 15s -21.8, 16s -20.1, 17s -20.5, 18s -20.3, 19s -21.7, 20s -22.2, 21s -21.0, 22s -21.0, 23s -19.2, 24s -19.7, 25s -20.0, 26s -21.7, 27s -22.2, 28s -22.7, 29s -22.5, 30s -22.2, 31s -19.9, 32s -20.5, 33s -20.8, 34s -23.3, 35s -23.2, 36s -25.2, 37s -27.3, 38s nan, 39s nan, 40s nan, 41s nan, 42s -25.5, 43s -23.2, 44s -22.3, 45s -25.1, 46s -29.3, 47s nan, 48s nan, 49s nan, 50s nan, 51s -23.8, 52s -21.1, 53s -20.6, 54s -22.2, 55s -26.1, 56s -24.4, 57s -26.7, 58s -26.7, 59s -55.6, 60s nan, 61s nan, 62s nan, 63s nan, 64s nan, 65s -27.1, 66s -23.8, 67s -21.8, 68s -20.9, 69s -21.1, 70s -22.6, 71s -26.9, 72s -28.2, 73s -24.1, 74s -21.9, 75s -21.0, 76s -21.3, 77s -19.0, 78s -19.3, 79s -19.1, 80s -22.3, 81s -20.9, 82s -21.7, 83s -21.8, 84s -24.0, 85s -22.5, 86s -22.6, 87s -21.4, 88s -22.2, 89s -21.8, 90s -21.5, 91s -21.5, 92s -20.5, 93s -22.2, 94s -21.8, 95s -22.4, 96s -22.4, 97s -23.0, 98s -21.8, 99s -21.8, 100s -21.6, 101s -23.2, 102s -21.4, 103s -20.9, 104s -20.6, 105s -20.7, 106s -21.6, 107s -23.7, 108s -24.2, 109s -22.9, 110s -22.2

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 23 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`, `sheet-09.jpg`, `sheet-10.jpg`, `sheet-11.jpg`, `sheet-12.jpg`, `sheet-13.jpg`, `sheet-14.jpg`, `sheet-15.jpg`, `sheet-16.jpg`, `sheet-17.jpg`, `sheet-18.jpg`, `sheet-19.jpg`, `sheet-20.jpg`, `sheet-21.jpg`, `sheet-22.jpg`, `sheet-23.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
