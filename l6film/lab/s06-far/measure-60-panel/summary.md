# Measurement

File: `lab/s06-far/clip-60-panel.mp4`

| Property | Value |
| --- | --- |
| Duration | 5.500 s |
| Picture | 1920x1080 60.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.6 s (3.3 s per 30 s), longest 0.2 s.
**Final hold:** 0.1 s.

| Starts | Length | Note |
| --- | --- | --- |
| 1.20 s | 0.1 s |  |
| 1.40 s | 0.1 s |  |
| 1.70 s | 0.1 s |  |
| 3.00 s | 0.2 s |  |
| 5.10 s | 0.1 s |  |
| 5.30 s | 0.1 s | final hold |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 0.30 s | 2.9 s | 208 | small element moving |
| 3.40 s | 2.0 s | 155 | small element moving, runs to the end |

1 shorter run(s) totalling 0.1 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.017 s | jump | 0.05 | 0.05% |
| 0.050 s | jump | 0.04 | 0.04% |
| 0.617 s | jump | 0.05 | 0.04% |
| 0.650 s | jump | 0.06 | 0.05% |
| 0.683 s | jump | 0.06 | 0.05% |
| 0.783 s | jump | 0.07 | 0.05% |
| 0.817 s | jump | 0.06 | 0.05% |
| 0.850 s | jump | 0.06 | 0.04% |
| 1.850 s | jump | 0.09 | 0.05% |
| 2.200 s | pop | 0.04 | 0.04% |
| 2.300 s | pop | 0.05 | 0.04% |
| 3.417 s | jump | 0.10 | 0.04% |
| 3.450 s | jump | 0.07 | 0.08% |
| 3.483 s | jump | 0.08 | 0.09% |
| 3.517 s | jump | 0.09 | 0.09% |
| 3.550 s | jump | 0.09 | 0.08% |
| 3.583 s | jump | 0.07 | 0.06% |
| 3.617 s | jump | 0.05 | 0.04% |
| 4.650 s | jump | 0.11 | 0.06% |
| 4.683 s | jump | 0.07 | 0.05% |

8 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 3.27 on the scale of `frames.csv`, against a median frame change of 0.010, a 95th percentile of 0.08 and a largest of 0.12 at 0.183 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -20.1 LUFS, loudness range 1.8 LU, true peak -3.3 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -21.1, 4s -20.7, 5s -21.2

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 2 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
