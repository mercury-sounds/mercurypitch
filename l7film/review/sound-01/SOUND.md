# Sound 01: the sung examples, the bed, the effects and the mix (Lesson 7)

Measured by `tools/sound-measure.py` from `assets/audio/` (549.435 s). Every number below is read from the
written files; nobody has listened yet.

## 1. Pitch and timing against `SOUNDS`

Per sound, its worst voice or note. "Max" and "RMS" are the cents error of the measured pitch against the drawn one
(the note or path with FACTS 101's vibrato round it; the soft tone with none), "centre" the worst mean error, "onset" the
worst measured onset less `SOUNDS`'s (ms), "lag" a path's best-fit shift against `SOUNDS`'s path (ms, + late).

| Cue | Sound | Starts | Voices or notes | Max (cents) | RMS (cents) | Centre (cents) | Onset (ms) | Lag (ms) | Picture |
| --- | ----- | ------ | --------------- | ----------- | ----------- | -------------- | ---------- | -------- | ------- |
| `twinkle-col` | `twinkle` | 22.360 | 7 | 0.18 | 0.04 | +0.002 | +0.14 |  | same notes, paths and onsets |
| `siren` | `siren-oo` | 80.445 | 1 | 0.15 | 0.02 | -0.000 | -0.10 | -0.00 | same notes, paths and onsets |
| `siren-trill` | `siren-trill` | 119.035 | 1 | 0.93 | 0.23 | +0.001 | -2.80 | -0.00 | same notes, paths and onsets |
| `siren-ng` | `siren-ng` | 135.955 | 1 | 0.14 | 0.02 | -0.000 | -0.11 | -0.00 | same notes, paths and onsets |
| `climb` | `climb` | 218.105 | 1 | 0.59 | 0.04 | -0.000 | -0.09 | -0.00 | differs: see differences |
| `band-notes` | `band-notes` | 271.190 | 6 | 0.15 | 0.02 | -0.001 | +0.65 |  | same notes, paths and onsets |
| `model-merc` | `siren-ng` | 376.140 | 1 | 0.14 | 0.02 | -0.000 | -0.11 | -0.00 | same notes, paths and onsets |
| `model-tavi` | `siren-ng-tavi` | 384.925 | 1 | 0.12 | 0.01 | +0.000 | -0.14 | -0.00 | same notes, paths and onsets |

All 19 voices and notes: max error 0.93 cents, RMS over all 0.06 cents, worst centre 0.002 cents, onsets -2.80 to +0.65 ms. Each one:

| Cue | Voice | Timbre | Note or voice | From | Onset (s) | Measured (s) | Onset (ms) | Length (s) | Max | RMS | Centre | Lag (ms) |
| --- | ----- | ------ | ------------- | ---- | --------- | ------------ | ---------- | ---------- | --- | --- | ------ | -------- |
| `twinkle-col` | merc | ooh | 1 E3 | E3 | 22.360 | 22.3599 | -0.09 | 0.5 | 0.18 | 0.05 | +0.001 |  |
| `twinkle-col` | merc | ooh | 2 E3 | E3 | 22.860 | 22.8599 | -0.07 | 0.5 | 0.18 | 0.05 | +0.001 |  |
| `twinkle-col` | merc | ooh | 3 B3 | B3 | 23.360 | 23.3599 | -0.12 | 0.5 | 0.16 | 0.04 | +0.002 |  |
| `twinkle-col` | merc | ooh | 4 B3 | B3 | 23.860 | 23.8599 | -0.07 | 0.5 | 0.16 | 0.04 | +0.002 |  |
| `twinkle-col` | merc | ooh | 5 C♯4 | C♯4 | 24.360 | 24.3601 | +0.12 | 0.5 | 0.16 | 0.03 | +0.002 |  |
| `twinkle-col` | merc | ooh | 6 C♯4 | C♯4 | 24.860 | 24.8599 | -0.07 | 0.5 | 0.16 | 0.03 | +0.002 |  |
| `twinkle-col` | merc | ooh | 7 B3 | B3 | 25.360 | 25.3601 | +0.14 | 1 | 0.05 | 0.01 | +0.000 |  |
| `siren` | merc | ooh | voice | E3 | 80.445 | 80.4449 | -0.10 | 6 | 0.15 | 0.02 | -0.000 | -0.00 |
| `siren-trill` | merc | trill | voice | E3 | 119.035 | 119.0322 | -2.80 | 6 | 0.93 | 0.23 | +0.001 | -0.00 |
| `siren-ng` | merc | ng | voice | E3 | 135.955 | 135.9549 | -0.11 | 6 | 0.14 | 0.02 | -0.000 | -0.00 |
| `climb` | no host | ooh | voice | A2 | 218.105 | 218.1049 | -0.09 | 7 | 0.59 | 0.04 | -0.000 | -0.00 |
| `band-notes` | no host | soft | 1 E3 | E3 | 271.190 | 271.1907 | +0.65 | 0.5 | 0.15 | 0.03 | -0.001 |  |
| `band-notes` | no host | soft | 2 G3 | G3 | 271.690 | 271.6901 | +0.09 | 0.5 | 0.13 | 0.03 | -0.000 |  |
| `band-notes` | no host | soft | 3 C4 | C4 | 272.190 | 272.1906 | +0.57 | 0.5 | 0.05 | 0.01 | -0.000 |  |
| `band-notes` | no host | soft | 4 F4 | F4 | 272.690 | 272.6906 | +0.62 | 0.5 | 0.01 | 0.00 | -0.000 |  |
| `band-notes` | no host | soft | 5 A4 | A4 | 273.190 | 273.1906 | +0.64 | 0.5 | 0.00 | 0.00 | -0.000 |  |
| `band-notes` | no host | soft | 6 C5 | C5 | 273.690 | 273.6906 | +0.64 | 0.5 | 0.00 | 0.00 | -0.000 |  |
| `model-merc` | merc | ng | voice | E3 | 376.140 | 376.1399 | -0.11 | 6 | 0.14 | 0.02 | -0.000 | -0.00 |
| `model-tavi` | tavi | ng | voice | E4 | 384.925 | 384.9249 | -0.14 | 6 | 0.12 | 0.01 | +0.000 | -0.00 |

Each glide by its parts (a siren's rise, top and fall; the climb's every held note), cents against the drawn:

| Cue | Part | From (s) | To (s) | Max | RMS |
| --- | ---- | -------- | ------ | --- | --- |
| `siren` | rise | 0 | 2.8 | 0.08 | 0.01 |
| `siren` | top | 2.8 | 3.2 | 0.02 | 0.01 |
| `siren` | fall | 3.2 | 6 | 0.15 | 0.02 |
| `siren-trill` | rise | 0 | 2.8 | 0.93 | 0.22 |
| `siren-trill` | top | 2.8 | 3.2 | 0.50 | 0.19 |
| `siren-trill` | fall | 3.2 | 6 | 0.69 | 0.24 |
| `siren-ng` | rise | 0 | 2.8 | 0.07 | 0.01 |
| `siren-ng` | top | 2.8 | 3.2 | 0.02 | 0.01 |
| `siren-ng` | fall | 3.2 | 6 | 0.14 | 0.02 |
| `climb` | A2 | 0 | 0.25 | 0.59 | 0.17 |
| `climb` | A♯2 | 0.27 | 0.5 | 0.11 | 0.04 |
| `climb` | B2 | 0.52 | 0.75 | 0.07 | 0.03 |
| `climb` | C3 | 0.77 | 1 | 0.07 | 0.03 |
| `climb` | C♯3 | 1.02 | 1.25 | 0.05 | 0.02 |
| `climb` | D3 | 1.27 | 1.5 | 0.03 | 0.01 |
| `climb` | D♯3 | 1.52 | 1.75 | 0.05 | 0.02 |
| `climb` | E3 | 1.77 | 2 | 0.04 | 0.02 |
| `climb` | F3 | 2.02 | 2.75 | 0.04 | 0.01 |
| `climb` | F♯3 | 2.77 | 3 | 0.04 | 0.02 |
| `climb` | G3 | 3.02 | 3.25 | 0.03 | 0.01 |
| `climb` | G♯3 | 3.27 | 3.5 | 0.04 | 0.02 |
| `climb` | A3 | 3.52 | 3.75 | 0.03 | 0.01 |
| `climb` | A♯3 | 3.77 | 4 | 0.04 | 0.01 |
| `climb` | B3 | 4.02 | 4.25 | 0.03 | 0.01 |
| `climb` | C4 | 4.27 | 4.5 | 0.02 | 0.01 |
| `climb` | C♯4 | 4.52 | 4.75 | 0.02 | 0.01 |
| `climb` | D4 | 4.77 | 5 | 0.04 | 0.01 |
| `climb` | D♯4 | 5.02 | 5.25 | 0.03 | 0.02 |
| `climb` | E4 | 5.27 | 5.5 | 0.03 | 0.01 |
| `climb` | F4 | 5.52 | 5.75 | 0.03 | 0.01 |
| `climb` | F♯4 | 5.77 | 6 | 0.04 | 0.01 |
| `climb` | G4 | 6.02 | 6.25 | 0.03 | 0.01 |
| `climb` | G♯4 | 6.27 | 6.5 | 0.03 | 0.01 |
| `climb` | A4 | 6.52 | 7 | 0.03 | 0.01 |
| `model-merc` | rise | 0 | 2.8 | 0.07 | 0.01 |
| `model-merc` | top | 2.8 | 3.2 | 0.02 | 0.01 |
| `model-merc` | fall | 3.2 | 6 | 0.14 | 0.02 |
| `model-tavi` | rise | 0 | 2.8 | 0.03 | 0.01 |
| `model-tavi` | top | 2.8 | 3.2 | 0.02 | 0.01 |
| `model-tavi` | fall | 3.2 | 6 | 0.12 | 0.02 |

The climb's 24 moves, each timed where the measured pitch crosses half-way between its two notes, against
the middle of `SOUNDS`'s 0.02 s slide: -0.04 to +0.02 ms (0 not found).

| Move | Drawn middle (s) | Measured (s) | Off (ms) |
| ---- | ---------------- | ------------ | -------- |
| A2 to A♯2 | 0.260 | 0.2600 | -0.03 |
| A♯2 to B2 | 0.510 | 0.5100 | -0.04 |
| B2 to C3 | 0.760 | 0.7600 | -0.01 |
| C3 to C♯3 | 1.010 | 1.0100 | +0.00 |
| C♯3 to D3 | 1.260 | 1.2600 | -0.00 |
| D3 to D♯3 | 1.510 | 1.5100 | +0.02 |
| D♯3 to E3 | 1.760 | 1.7600 | +0.01 |
| E3 to F3 | 2.010 | 2.0100 | +0.01 |
| F3 to F♯3 | 2.760 | 2.7600 | +0.00 |
| F♯3 to G3 | 3.010 | 3.0100 | +0.00 |
| G3 to G♯3 | 3.260 | 3.2600 | -0.00 |
| G♯3 to A3 | 3.510 | 3.5100 | +0.00 |
| A3 to A♯3 | 3.760 | 3.7600 | -0.00 |
| A♯3 to B3 | 4.010 | 4.0100 | -0.00 |
| B3 to C4 | 4.260 | 4.2600 | +0.00 |
| C4 to C♯4 | 4.510 | 4.5100 | -0.00 |
| C♯4 to D4 | 4.760 | 4.7600 | +0.00 |
| D4 to D♯4 | 5.010 | 5.0100 | +0.00 |
| D♯4 to E4 | 5.260 | 5.2600 | -0.00 |
| E4 to F4 | 5.510 | 5.5100 | +0.00 |
| F4 to F♯4 | 5.760 | 5.7600 | -0.00 |
| F♯4 to G4 | 6.010 | 6.0100 | +0.00 |
| G4 to G♯4 | 6.260 | 6.2600 | +0.00 |
| G♯4 to A4 | 6.510 | 6.5100 | -0.00 |

## 2. The vibrato

Fitted on every "ooh", "ng" or trill voice or note of 0.6 s or more (FACTS 101: 5.5 Hz, 14 cents, grown in over 0.35 s,
round the note or the path). The soft tone has none: its largest measured wobble is 0.15 cents over its 6 notes.

| | Rate (Hz) | Depth (cents) | Grown in over (s) | Fit residual (cents RMS) |
| - | --------- | ------------- | ----------------- | ------------------------ |
| FACTS 101 | 5.5 | 14.0 | 0.35 | |
| median | 5.50 | 13.98 | 0.35 | 0.010 |
| range | 5.50 to 5.50 | 13.98 to 13.98 | 0.35 to 0.35 | 0.007 to 0.226 |

| Cue | Voice | Timbre | Note or voice | Length (s) | Rate | Depth | Grown in | Residual |
| --- | ----- | ------ | ------------- | ---------- | ---- | ----- | -------- | -------- |
| `twinkle-col` | merc | ooh | 7 B3 | 1 | 5.50 | 13.98 | 0.35 | 0.010 |
| `siren` | merc | ooh | voice | 6 | 5.50 | 13.98 | 0.35 | 0.011 |
| `siren-trill` | merc | trill | voice | 6 | 5.50 | 13.98 | 0.35 | 0.226 |
| `siren-ng` | merc | ng | voice | 6 | 5.50 | 13.98 | 0.35 | 0.010 |
| `climb` | no host | ooh | voice | 7 | 5.50 | 13.98 | 0.35 | 0.035 |
| `model-merc` | merc | ng | voice | 6 | 5.50 | 13.98 | 0.35 | 0.010 |
| `model-tavi` | tavi | ng | voice | 6 | 5.50 | 13.98 | 0.35 | 0.007 |

## 3. The pad's windows against FACTS 103, and the five silences

The open fifth on E (E3, B3, E4: 164.81, 246.94, 329.63 Hz). FACTS 103's nineteen places (eight act transitions, eleven pauses) with no window: none; windows on anything else: none. The pad's stem outside every window's swell peaks at -inf dBFS; under the lines at -inf and under the sounds at -inf.

| Holds | Sounds (from, to) | Full (from, to) | After | Before | Peak (dBFS) | RMS (dBFS) | Meets a line, sound or silence |
| ----- | ----------------- | --------------- | ----- | ------ | ----------- | ---------- | ------------------------------ |
| predict | 18.645, 20.895 | 18.995, 20.545 | `b2` | `o1a` | -20.5 | -33.0 | none |
| hook | 45.380, 46.680 | 45.730, 46.330 | `o2` | `title` | -20.5 | -29.6 | none |
| act1 | 59.565, 61.515 | 59.915, 61.165 | `b5` | `b6` | -20.5 | -32.4 | none |
| q0 | 67.170, 69.220 | 67.520, 68.870 | `b6` | `b7` | -20.5 | -32.6 | none |
| act2 | 105.690, 107.640 | 106.040, 107.290 | `b11` | `o5` | -20.5 | -32.4 | none |
| q-trill | 116.610, 118.710 | 116.960, 118.360 | `b12a` | `siren-trill` | -20.5 | -32.7 | none |
| act3 | 167.020, 168.970 | 167.370, 168.620 | `b15` | `o8` | -20.5 | -32.4 | none |
| act4 | 191.850, 193.800 | 192.200, 193.450 | `b17` | `o10` | -20.5 | -32.4 | none |
| predict2 | 214.360, 216.610 | 214.710, 216.260 | `b19` | `o10a` | -20.5 | -33.0 | none |
| act5 | 258.095, 260.045 | 258.445, 259.695 | `b22` | `o12` | -20.5 | -32.4 | none |
| predict3 | 278.355, 280.605 | 278.705, 280.255 | `b25` | `b26` | -20.5 | -33.0 | none |
| sing | 307.855, 309.805 | 308.205, 309.455 | `b28` | `b29` | -20.5 | -32.4 | none |
| recap | 450.785, 451.735 | 451.135, 451.385 | `b40b` | `b43` | -20.5 | -28.5 | none |
| q1 | 455.605, 457.855 | 455.955, 457.505 | `b44` | `b45` | -20.5 | -33.0 | none |
| q2 | 467.420, 469.670 | 467.770, 469.320 | `b46` | `b47` | -20.5 | -33.0 | none |
| q3 | 480.240, 482.490 | 480.590, 482.140 | `b48` | `o14` | -20.5 | -33.0 | none |
| break | 489.240, 490.590 | 489.590, 490.240 | `b49` | `b53` | -20.5 | -29.8 | none |
| next, card | 528.570, 530.820 | 528.920, 530.470 | `b52` | `b54` | -20.5 | -33.0 | none |

The five pauses that keep only the room tone: the peak of every other stem summed, the room tone's level, and
full.wav there (and full.wav less the room tone, which differs from the other stems only by 24-bit rounding).

| Pause | From | To | Other stems, peak (dBFS) | Room tone, RMS (dBFS) | full.wav, RMS (dBFS) | full less room tone, peak (dBFS) |
| ----- | ---- | -- | ------------------------ | --------------------- | -------------------- | -------------------------------- |
| `breathe` | 394.930 | 396.030 | -inf | -55.6 | -55.6 | -138.5 |
| `turn` | 397.025 | 405.025 | -inf | -55.7 | -55.7 | -138.5 |
| `feel` | 410.550 | 412.350 | -inf | -55.6 | -55.6 | -138.5 |
| `rest` | 433.265 | 434.265 | -inf | -55.5 | -55.5 | -138.5 |
| `notice` | 446.780 | 448.280 | -inf | -55.6 | -55.6 | -138.5 |

## 4. The chimes against the pad

| Sting | First note | Notes | Rings to (-60 dB) | Pad's next swell | Pad sounds from | Overlap (s) |
| ----- | ---------- | ----- | ----------------- | ---------------- | --------------- | ----------- |
| `title` | 46.555 | A3 E4 A4 C#5 E5 | 49.515 | 59.565 | 59.592 | 0.000 |
| `end` | 543.335 | A3 E4 A4 C#5 A5 | 548.146 | none | none | 0.000 |

## 5. No line over a sound or the viewer's turn

On the cue sheet: 0 lines overlap a sound or the turn.
In the voice stem, its peak inside each sound and the turn, and the line and the quiet either side:

| Cue | From | To | Voice peak inside (dBFS) | After the line (line, s) | Before the line (line, s) |
| --- | ---- | -- | ------------------------ | ------------------------ | ------------------------- |
| `twinkle-col` | 22.360 | 26.360 | -inf | ['o1a', 0.3] | ['b3', 0.3] |
| `siren` | 80.445 | 86.445 | -inf | ['b8', 0.3] | ['o4', 0.3] |
| `siren-trill` | 119.035 | 125.035 | -inf | ['b12a', 2.6] | ['b12b', 0.3] |
| `siren-ng` | 135.955 | 141.955 | -inf | ['b13', 0.3] | ['o6', 0.3] |
| `climb` | 218.105 | 225.105 | -inf | ['o10a', 0.3] | ['b20', 0.3] |
| `band-notes` | 271.190 | 274.190 | -inf | ['b24', 0.3] | ['b25', 0.3] |
| `model-merc` | 376.140 | 382.140 | -inf | ['b37', 0.3] | ['o13c', 0.3] |
| `model-tavi` | 384.925 | 390.925 | -inf | ['o13c', 0.3] | ['b38', 0.3] |
| `turn` | 397.025 | 405.025 | -inf | ['b38a', 0.0] | ['b39', 0.6] |

## 6. The stems' levels

Integrated loudness as one channel (how `mix.py` balances them) and as the stereo file; peaks of the file. The stems add up to
full.wav to -132.5 dBFS (24-bit rounding).

| Stem | Target (LUFS, one channel) | One channel (LUFS) | File (LUFS) | True peak (dBTP) | Sample peak (dBFS) | Size (MB) |
| ---- | -------------------------- | ------------------ | ----------- | ---------------- | ------------------ | --------- |
| voice | -18.0 | -18.9 | -15.9 | -1.8 | -2.4 | 36.6 |
| examples | -19.0 | -19.4 | -16.4 | -10.4 | -10.5 | 2.1 |
| fx | -30.0 | -37.2 | -34.1 | -21.6 | -21.6 | 0.3 |
| bed | -34.0 | -34.4 | -31.4 | -20.5 | -20.5 | 0.8 |
| stings | -26.0 | -26.4 | -23.4 | -11.1 | -11.1 | 0.3 |
| floor | -55.0 | -55.4 | -52.4 | -40.7 | -40.7 | 29.7 |

## 7. The full mix

| Mix | Integrated (LUFS) | Range (LU) | True peak (dBTP) | Sample peak (dBFS) | Clipped samples | Size (MB) |
| --- | ----------------- | ---------- | ---------------- | ------------------ | --------------- | --------- |
| Lesson 6 final film (the brief) | -16.0 | | -2.7 | | | |
| full | -16.0 | 4.5 | -1.8 | -2.4 | 0 | 158.2 |
| music-only | -30.1 | 18.7 | -11.0 | -11.0 | 0 | 158.2 |

The voice's own limiter (ceiling -2.0 dBFS, release 0.05 s): most -6.62 dB at 50.225 s, 69.753 s under it, 13.675 s over 1 dB, 3.451 s over 3 dB.
The bus limiter (ceiling -2.0 dBFS): most -0.05 dB at 302.353 s, 19.804 s under it, 0.0 s over 1 dB. The master gain: -0.40 dB.

## 8. The whooshes

`measure.py audio` (in `audio/`: music-only.wav with the fx stem, against music-only.wav) reads each whoosh against the
music in its own band; this film's music there is the room tone and, where a whoosh meets a pad window, the pad's three
sines (E3, B3, E4, all under 330 Hz). Against the narration, as Lessons 5 and 6 judged them: a line's loudest 50 ms reads
-10.9 dBFS RMS (median), -17.3 in 2 to 8 kHz.

| Whoosh | From, to | Peak at | Cut | Next line | Sample peak (dBFS) | Loudest 50 ms (dBFS) | Under the narration (dB) | In 2-8 kHz, under (dB) | Under 150 Hz | Over 6 kHz | Rise 10-90 % |
| ------ | -------- | ------- | --- | --------- | ------------------ | -------------------- | ------------------------ | ---------------------- | ------------ | ---------- | ------------ |
| `act1` | 59.440 to 60.140 | 59.839 | 59.740 | 61.590 | -22.2 | -32.0 | 21.1 | 32.6 | 0.0 % | 0.0 % | 249 ms |
| `act2` | 105.565 to 106.265 | 105.900 | 105.865 | 107.715 | -23.0 | -32.2 | 21.3 | 32.2 | 0.0 % | 0.0 % | 199 ms |
| `act3` | 166.895 to 167.595 | 167.247 | 167.195 | 169.045 | -22.1 | -32.0 | 21.2 | 32.3 | 0.0 % | 0.0 % | 253 ms |
| `act4` | 191.725 to 192.425 | 192.098 | 192.025 | 193.875 | -22.9 | -32.3 | 21.4 | 32.9 | 0.0 % | 0.0 % | 232 ms |
| `act5` | 257.970 to 258.670 | 258.310 | 258.270 | 260.120 | -22.2 | -32.7 | 21.9 | 32.8 | 0.0 % | 0.0 % | 211 ms |
| `sing` | 307.730 to 308.430 | 308.076 | 308.030 | 309.880 | -21.6 | -32.0 | 21.2 | 32.3 | 0.0 % | 0.0 % | 200 ms |
| `recap` | 451.060 to 451.760 | 451.389 | 451.360 | 451.810 | -22.0 | -32.0 | 21.2 | 32.0 | 0.0 % | 0.0 % | 210 ms |
| `next` | 530.195 to 530.895 | 530.582 | 530.545 | 530.895 | -22.0 | -32.6 | 21.7 | 32.1 | 0.0 % | 0.0 % | 284 ms |

## 9. Sounds whose picture differs (mixed with `--let`; the sound follows `SOUNDS`)

- `climb`: voice 1: the path differs over 1 span(s), 4.019 s in all, at most 1.00 semitones: 2.751 to 6.769 s (at 4.760: SOUNDS MIDI 61.50, the picture 60.50); the first point that differs is point 18: SOUNDS MIDI 53 at 2.75 s, the picture MIDI 53 at 3 s (compositions/s08-middle.html:20, compositions/s08-middle.html:23, compositions/s08-middle.html:67, compositions/s08-middle.html:348, assets/lib/gauge.js:46, assets/lib/gauge.js:47, assets/lib/gauge.js:43)
