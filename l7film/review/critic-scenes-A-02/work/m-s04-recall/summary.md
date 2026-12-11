# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/lab/s04-recall/draft-30fps.mp4`

| Property | Value |
| --- | --- |
| Duration | 13.433 s |
| Picture | 1920x1080 30.00 fps h264 |
| Audio | aac 48000 Hz 2 ch |

## Holds

A hold is a 0.1 s sample where the mean change is below 0.1 and no pixel changes by 16 or more. Target: at most about 1 s per 30 s in total and none longer than about 0.5 s; a hold that runs to the end (the final call to action) is reported separately and exempt.

**Inside the film:** 0.3 s (0.7 s per 30 s), longest 0.1 s.
**Final hold:** none.

| Starts | Length | Note |
| --- | --- | --- |
| 1.30 s | 0.1 s |  |
| 3.30 s | 0.1 s |  |
| 5.70 s | 0.1 s |  |

## Low motion

Runs where the mean change is below 0.35. Not an automatic fail: a critic looks at each one. A large "largest change" means something small is visibly moving (a thin line drawing, a small object), which the mean hides.

| Starts | Length | Largest change | Note |
| --- | --- | --- | --- |
| 1.10 s | 0.3 s | 32 |  |
| 2.10 s | 3.2 s | 203 | small element moving |
| 5.50 s | 0.8 s | 175 | small element moving |
| 6.50 s | 0.3 s | 149 | small element moving |
| 6.90 s | 1.4 s | 153 | small element moving |
| 8.40 s | 0.3 s | 157 | small element moving |
| 8.80 s | 0.9 s | 169 | small element moving |
| 10.40 s | 0.4 s | 140 | small element moving |
| 10.90 s | 0.3 s | 105 | small element moving |
| 11.30 s | 1.3 s | 160 | small element moving |
| 12.70 s | 0.7 s | 120 | small element moving, runs to the end |

1 shorter run(s) totalling 0.2 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

None found.

## Loop seam

From the last frame back to the first: 1.82 on the scale of `frames.csv`, against a median frame change of 0.129, a 95th percentile of 0.42 and a largest of 2.01 at 1.667 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -19.9 LUFS, loudness range 5.6 LU, true peak -3.8 dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -23.0, 4s -21.1, 5s -19.8, 6s -20.2, 7s -20.4, 8s -22.7, 9s -26.3, 10s -24.7, 11s -21.6, 12s -20.3, 13s -21.3

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 3 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`, `sheet-03.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
