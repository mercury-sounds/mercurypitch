# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/lab/s13-next/draft-30fps.mp4`

| Property | Value |
| --- | --- |
| Duration | 12.700 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.3 s (0.7 s per 30 s), longest 0.2 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 9.80 s | 0.2 s |  |
| 11.80 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.00 s | 0.3 s | 206 | small element moving |
| 0.70 s | 0.9 s | 122 | small element moving |
| 1.90 s | 0.4 s | 88 | small element moving |
| 2.70 s | 0.4 s | 133 | small element moving |
| 3.40 s | 1.3 s | 157 | small element moving |
| 4.80 s | 0.5 s | 113 | small element moving |
| 5.90 s | 0.6 s | 94 | small element moving |
| 6.90 s | 1.6 s | 171 | small element moving |
| 8.70 s | 0.3 s | 81 | small element moving |
| 9.60 s | 0.6 s | 142 | small element moving |
| 10.60 s | 0.3 s | 99 | small element moving |
| 11.40 s | 1.0 s | 130 | small element moving |

3 shorter run(s) totalling 0.4 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 2.067 s | jump | 0.06 | 0.03% |
| 8.133 s | pop | 0.09 | 0.06% |

## Loop seam

From the last frame back to the first: 2.05 on the scale of `frames.csv`, against a median frame change of 0.083, a 95th percentile of 0.29 and a largest of 1.84 at 12.600 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -20.0 LUFS, loudness range 1.7 LU, true peak -4.1 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -20.7, 4s -20.4, 5s -20.2, 6s -21.0, 7s -20.7, 8s -20.7, 9s -20.5, 10s -21.6, 11s -20.0, 12s -21.2

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 3 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
