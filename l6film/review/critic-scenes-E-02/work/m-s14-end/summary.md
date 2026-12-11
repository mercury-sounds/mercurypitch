# Measurement

File: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/lab/s14-end/clip-60.mp4`

| Property | Value |
| --- | --- |
| Duration | 6.200 s |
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
| 1.20 s | 4.9 s | 173 | small element moving, runs to the end |

0 shorter run(s) totalling 0.0 s are not listed; `motion.csv` has every sample.

## Single-frame events

From every frame at the film's own rate, by the share of pixels that change by more than 24 (at 960 px wide) against the changes either side. A jump changes once and stays: a large one is a cut, a small one is usually a whole-pixel snap in a slow move, and equal snaps come out as equal jumps. A pop differs from both of its neighbours: a flash, a missing element or a one-frame glitch. Look at each on a frame-exact sheet.

| Time | Kind | Mean change | Pixels changed |
| --- | --- | --- | --- |
| 0.750 s | jump | 0.57 | 0.37% |
| 0.783 s | jump | 0.30 | 0.28% |
| 0.817 s | jump | 0.19 | 0.16% |
| 0.850 s | jump | 0.24 | 0.19% |
| 0.883 s | jump | 0.20 | 0.17% |
| 0.917 s | jump | 0.18 | 0.16% |
| 0.950 s | jump | 0.15 | 0.11% |
| 1.117 s | jump | 0.15 | 0.07% |
| 1.950 s | jump | 0.12 | 0.09% |
| 1.983 s | jump | 0.11 | 0.08% |
| 2.517 s | jump | 0.08 | 0.06% |
| 2.550 s | jump | 0.11 | 0.09% |
| 2.817 s | jump | 0.11 | 0.09% |
| 2.850 s | jump | 0.10 | 0.07% |
| 4.750 s | jump | 0.12 | 0.09% |
| 4.783 s | jump | 0.11 | 0.08% |
| 5.017 s | jump | 0.09 | 0.07% |
| 5.050 s | jump | 0.11 | 0.08% |
| 5.217 s | jump | 0.13 | 0.12% |
| 5.250 s | jump | 0.10 | 0.09% |

36 weaker event(s) are in `events.csv`.

## Loop seam

From the last frame back to the first: 10.02 on the scale of `frames.csv`, against a median frame change of 0.020, a 95th percentile of 0.84 and a largest of 1.18 at 0.250 s. If the film plays on a loop (feeds, landing pages, README embeds), the seam reads as a jump. Compare `frame-last.png` with `frame-0.png`; ignore this for a film that never loops.

## Loudness

Integrated -70.0 LUFS, loudness range 0.0 LU, true peak -inf dBTP.

Targets: about -14 LUFS for punchy pieces, -16 to -19 LUFS for calm ones, true peak at most -1 dBTP. Momentary loudness needs a 400 ms window and short-term loudness a 3 s window, so the first samples read -120.7 by definition. Ignore the loudness range on clips shorter than about 10 s. Compare effects with the music using `measure.py audio`.

Short-term per second: 1s -120.7, 2s -120.7, 3s -172.3, 4s -172.3, 5s -172.3, 6s -172.3

## Look at these

- `frame-0.png`: must be a finished composition. `frame-last.png`: the end card.
- 2 contact sheet(s), one frame every 0.2 s, each stamped with its own time: `sheet-01.jpg`, `sheet-02.jpg`
- Every transition and every single-frame event: `measure.py dense`, at 20 fps and frame-exact (`--fps <film fps>`, `--window` covering the whole transition).
