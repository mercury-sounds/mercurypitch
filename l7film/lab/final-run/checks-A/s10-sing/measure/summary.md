# Measurement

File: `lab/final-run/clips/s10-sing-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 35.783 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.0 s (0.0 s per 30 s), longest 0.0 s.
**Final hold:** none.

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.70 s | 0.3 s | 164 | small element moving |
| 1.10 s | 0.3 s | 159 | small element moving |
| 1.80 s | 3.1 s | 199 | small element moving |
| 5.00 s | 3.0 s | 191 | small element moving |
| 8.40 s | 2.6 s | 199 | small element moving |
| 11.10 s | 4.2 s | 221 | small element moving |
| 15.40 s | 2.4 s | 177 | small element moving |
| 17.90 s | 4.1 s | 222 | small element moving |
| 22.10 s | 3.9 s | 192 | small element moving |
| 26.10 s | 1.5 s | 201 | small element moving |
| 27.70 s | 3.9 s | 168 | small element moving |
| 31.70 s | 0.4 s | 212 | small element moving |
| 32.20 s | 2.1 s | 153 | small element moving |
| 34.40 s | 1.3 s | 160 | small element moving, runs to the end |

1 shorter run(s) totalling 0.1 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 1.050 s | jump | 0.18 | 0.26% |
| 1.467 s | jump | 0.22 | 0.22% |

## Loop seam

From the last frame back to the first: 9.78 on the scale of `frames.csv`, against a median frame change of 0.021, a 95th percentile of 0.09 and a largest of 0.84 at 0.017 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -15.9 LUFS, loudness range 2.0 LU, true peak -2.9 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -18.5, 4s -17.5, 5s -16.0, 6s -16.4, 7s -15.5, 8s -17.6, 9s -17.6, 10s -18.3, 11s -16.8, 12s -15.8, 13s -15.7, 14s -16.1, 15s -16.4, 16s -16.5, 17s -15.4, 18s -17.0, 19s -16.3, 20s -15.9, 21s -15.5, 22s -17.1, 23s -16.9, 24s -15.5, 25s -14.9, 26s -16.4, 27s -17.2, 28s -16.1, 29s -15.6, 30s -15.7, 31s -16.5, 32s -16.3, 33s -15.9, 34s -17.0, 35s -16.3

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 8 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`, `sheet-04.jpg`, `sheet-05.jpg`, `sheet-06.jpg`, `sheet-07.jpg`, `sheet-08.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
