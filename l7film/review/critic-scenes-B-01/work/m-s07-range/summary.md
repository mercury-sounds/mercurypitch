# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/lab/s07-range/clip.mp4`

| Property | Value |
| --- | --- |
| Duration | 24.833 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 1.8 s (2.2 s per 30 s), longest 0.2 s.
**Final hold:** 0.1 s.

| Starts | Length | Note |
| --- | --- | --- |
| 5.40 s | 0.1 s |  |
| 5.60 s | 0.2 s |  |
| 5.90 s | 0.1 s |  |
| 9.20 s | 0.1 s |  |
| 10.40 s | 0.1 s |  |
| 10.60 s | 0.1 s |  |
| 10.80 s | 0.1 s |  |
| 12.70 s | 0.2 s |  |
| 14.90 s | 0.2 s |  |
| 17.40 s | 0.2 s |  |
| 18.70 s | 0.1 s |  |
| 22.10 s | 0.1 s |  |
| 23.50 s | 0.2 s |  |
| 24.70 s | 0.1 s | final hold |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.10 s | 0.3 s | 47 |  |
| 3.10 s | 1.6 s | 134 | small element moving |
| 4.80 s | 3.5 s | 185 | small element moving |
| 8.40 s | 4.6 s | 156 | small element moving |
| 13.20 s | 11.6 s | 215 | small element moving, runs to the end |

0 shorter run(s) totalling 0.0 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 7.100 s | pop | 0.05 | 0.03% |

## Loop seam

From the last frame back to the first: 7.66 on the scale of `frames.csv`, against a median frame change of 0.025, a 95th percentile of 0.56 and a largest of 2.05 at 1.667 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -19.9 LUFS, loudness range 2.3 LU, true peak -1.5 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -22.6, 4s -21.1, 5s -19.4, 6s -20.1, 7s -19.7, 8s -21.1, 9s -20.5, 10s -21.0, 11s -20.6, 12s -20.6, 13s -21.3, 14s -20.0, 15s -22.0, 16s -19.0, 17s -19.4, 18s -19.1, 19s -20.5, 20s -21.0, 21s -19.8, 22s -20.7, 23s -20.7, 24s -21.8

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 5 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
