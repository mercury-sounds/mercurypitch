# Measurement

File: `lab/final-run/clips/s13-next-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 12.500 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.3 s (0.7 s per 30 s), longest 0.1 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 1.60 s | 0.1 s |  |
| 2.70 s | 0.1 s |  |
| 11.60 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.60 s | 0.6 s | 172 | small element moving |
| 1.50 s | 0.4 s | 73 | small element moving |
| 2.30 s | 0.7 s | 64 | small element moving |
| 3.40 s | 0.9 s | 159 | small element moving |
| 4.40 s | 0.7 s | 127 | small element moving |
| 5.40 s | 0.8 s | 140 | small element moving |
| 6.60 s | 1.7 s | 171 | small element moving |
| 8.90 s | 0.3 s | 76 | small element moving |
| 9.50 s | 0.3 s | 137 | small element moving |
| 10.20 s | 0.8 s | 110 | small element moving |
| 11.20 s | 1.0 s | 143 | small element moving |

2 shorter run(s) totalling 0.4 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

None found.

## Loop seam

From the last frame back to the first: 1.54 on the scale of `frames.csv`, against a median frame change of 0.044, a 95th percentile of 0.16 and a largest of 1.14 at 12.450 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -16.1 LUFS, loudness range 2.5 LU, true peak -3.7 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -16.3, 4s -16.1, 5s -17.4, 6s -17.9, 7s -17.1, 8s -17.3, 9s -15.8, 10s -16.0, 11s -14.9, 12s -16.5

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 3 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
