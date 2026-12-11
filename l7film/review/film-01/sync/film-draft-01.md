# Picture against sound: film-draft-01

Source: `renders/film-draft-01.mp4` (60 fps, 560.90 s), made 12-11 17:13; its time 0 is film 0.000 s. Against it: kit (newest) `assets/lib/gauge.js` 12-11 07:40 (older than the source).

Sound: `assets/audio/full.wav`. Shown less heard over 33 ms is a finding. Light: where the picture starts lighting the note against its onset. Sets off: where a head that moves at once starts along its path, against the onset. Turn: the corner of the head's height against the corner of the pitch. Move: the k-th jump of the head against the k-th move of the pitch, each half-way.

| Cue | Kind | What | SOUNDS (film s) | Heard (s) | Shown (s) | Shown less heard (ms) | Detail | Verdict |
| --- | ---- | ---- | --------------- | --------- | --------- | --------------------- | ------ | ------- |
| `twinkle-col` | light | note 1 E3 | 24.215 | 24.2151 | 24.2215 | 6.4 | chroma, 34 px, rise 216 ms, shape 1.15 | ok |
| `twinkle-col` | light | note 2 E3 | 24.715 | 24.7149 | 24.6941 | -20.8 | chroma, 30 px, rise 238 ms, shape 1.35 | ok |
| `twinkle-col` | light | note 3 B3 | 25.215 | 25.2148 | 25.1935 | -21.2 | chroma, 38 px, rise 243 ms, shape 1.2 | ok |
| `twinkle-col` | light | note 4 B3 | 25.715 | 25.7148 | 25.7103 | -4.6 | chroma, 32 px, rise 228 ms, shape 1.1 | ok |
| `twinkle-col` | light | note 5 C♯4 | 26.215 | 26.2151 | 26.1806 | -34.5 | chroma, 34 px, rise 257 ms, shape 1.35 | FINDING |
| `twinkle-col` | light | note 6 C♯4 | 26.715 | 26.7153 | 26.7058 | -9.6 | chroma, 28 px, rise 232 ms, shape 1.1 | ok |
| `twinkle-col` | light | note 7 B3 | 27.215 | 27.2146 | 27.208 | -6.6 | chroma, 37 px, rise 223 ms, shape 1.35 | ok |
| `siren` | sets off | path from E3 | 83.780 | 83.7796 | 83.7875 | 7.9 | the head's distance from where it waited, 33 frames, rms 0.16 px; the stroke first lit +45 ms | ok |
| `siren` | turn | E3 up to C♯4, level | 86.580 | 86.5775 | 86.6025 | 25.0 | 54 frames, rms 0.06 px; sound rms 2.1 c | ok |
| `siren` | turn | leaves C♯4 down | 86.980 | 86.983 | 87.0115 | 28.5 | 54 frames, rms 0.31 px; sound rms 2.1 c | ok |
| `siren-trill` | sets off | path from E3 | 124.130 | 124.1282 | 124.173 | 44.8 | the head's distance from where it waited, 33 frames, rms 0.17 px; the stroke first lit +28 ms | FINDING |
| `siren-trill` | turn | E3 up to C♯4, level | 126.930 | 126.9275 | 126.955 | 27.5 | 54 frames, rms 0.10 px; sound rms 2.2 c | ok |
| `siren-trill` | turn | leaves C♯4 down | 127.330 | 127.333 | 127.359 | 26.0 | 54 frames, rms 0.33 px; sound rms 2.2 c | ok |
| `siren-ng` | sets off | path from E3 | 140.610 | 140.6101 | 140.664 | 53.9 | the head's distance from where it waited, 32 frames, rms 0.24 px; the stroke first lit +32 ms | FINDING |
| `siren-ng` | turn | E3 up to C♯4, level | 143.410 | 143.407 | 143.429 | 22.0 | 54 frames, rms 0.13 px; sound rms 2.2 c | ok |
| `siren-ng` | turn | leaves C♯4 down | 143.810 | 143.813 | 143.8335 | 20.5 | 54 frames, rms 0.31 px; sound rms 2.2 c | ok |
| `climb` | light | path from A2 | 222.315 | 222.3144 | 222.3305 | 16.1 | grey, 16 px, rise 191 ms, shape 1.0 | ok |
| `climb` | move | A2 to A♯2 | 222.575 | 222.5757 | 222.5916 | 15.9 | jump 1 of 24 the picture makes, +7.1 px | ok |
| `climb` | move | A♯2 to B2 | 222.825 | 222.8247 | 222.8416 | 16.9 | jump 2 of 24 the picture makes, +7.1 px | ok |
| `climb` | move | B2 to C3 | 223.075 | 223.0752 | 223.0917 | 16.5 | jump 3 of 24 the picture makes, +7.2 px | ok |
| `climb` | move | C3 to C♯3 | 223.325 | 223.3249 | 223.3417 | 16.7 | jump 4 of 24 the picture makes, +7.2 px | ok |
| `climb` | move | C♯3 to D3 | 223.575 | 223.575 | 223.5916 | 16.6 | jump 5 of 24 the picture makes, +7.2 px | ok |
| `climb` | move | D3 to D♯3 | 223.825 | 223.8251 | 223.8415 | 16.5 | jump 6 of 24 the picture makes, +7.4 px | ok |
| `climb` | move | D♯3 to E3 | 224.075 | 224.0752 | 224.0917 | 16.6 | jump 7 of 24 the picture makes, +7.3 px | ok |
| `climb` | move | E3 to F3 | 224.325 | 224.3248 | 224.3416 | 16.8 | jump 8 of 24 the picture makes, +7.4 px | ok |
| `climb` | move | F3 to F♯3 | 225.075 | 225.0747 | 225.0918 | 17.0 | jump 9 of 24 the picture makes, +7.5 px | ok |
| `climb` | move | F♯3 to G3 | 225.325 | 225.3252 | 225.3417 | 16.5 | jump 10 of 24 the picture makes, +7.5 px | ok |
| `climb` | move | G3 to G♯3 | 225.575 | 225.575 | 225.5916 | 16.6 | jump 11 of 24 the picture makes, +7.6 px | ok |
| `climb` | move | G♯3 to A3 | 225.825 | 225.8249 | 225.8416 | 16.7 | jump 12 of 24 the picture makes, +7.6 px | ok |
| `climb` | move | A3 to A♯3 | 226.075 | 226.075 | 226.0917 | 16.6 | jump 13 of 24 the picture makes, +7.7 px | ok |
| `climb` | move | A♯3 to B3 | 226.325 | 226.3246 | 226.3416 | 17.1 | jump 14 of 24 the picture makes, +7.7 px | ok |
| `climb` | move | B3 to C4 | 226.575 | 226.5751 | 226.5916 | 16.6 | jump 15 of 24 the picture makes, +7.8 px | ok |
| `climb` | move | C4 to C♯4 | 226.825 | 226.8248 | 226.8416 | 16.8 | jump 16 of 24 the picture makes, +7.8 px | ok |
| `climb` | move | C♯4 to D4 | 227.075 | 227.0749 | 227.0917 | 16.8 | jump 17 of 24 the picture makes, +7.8 px | ok |
| `climb` | move | D4 to D♯4 | 227.325 | 227.3249 | 227.3416 | 16.7 | jump 18 of 24 the picture makes, +7.7 px | ok |
| `climb` | move | D♯4 to E4 | 227.575 | 227.5749 | 227.5917 | 16.8 | jump 19 of 24 the picture makes, +8.0 px | ok |
| `climb` | move | E4 to F4 | 227.825 | 227.8249 | 227.8417 | 16.8 | jump 20 of 24 the picture makes, +7.9 px | ok |
| `climb` | move | F4 to F♯4 | 228.075 | 228.0751 | 228.0917 | 16.6 | jump 21 of 24 the picture makes, +8.0 px | ok |
| `climb` | move | F♯4 to G4 | 228.325 | 228.3251 | 228.3417 | 16.6 | jump 22 of 24 the picture makes, +8.1 px | ok |
| `climb` | move | G4 to G♯4 | 228.575 | 228.5751 | 228.5917 | 16.6 | jump 23 of 24 the picture makes, +8.1 px | ok |
| `climb` | move | G♯4 to A4 | 228.825 | 228.825 | 228.8417 | 16.7 | jump 24 of 24 the picture makes, +8.1 px | ok |
| `band-notes` | light | note 1 E3 | 278.005 | 278.0066 | 278.025 | 18.4 | grey, 27 px, a step between frames (± 8 ms) | ok |
| `band-notes` | light | note 2 G3 | 278.505 | 278.504 | 278.525 | 21.0 | grey, 28 px, a step between frames (± 8 ms) | ok |
| `band-notes` | light | note 3 C4 | 279.005 | 279.0047 | 279.025 | 20.3 | grey, 32 px, a step between frames (± 8 ms) | ok |
| `band-notes` | light | note 4 F4 | 279.505 | 279.5047 | 279.525 | 20.3 | grey, 29 px, a step between frames (± 8 ms) | ok |
| `band-notes` | light | note 5 A4 | 280.005 | 280.0052 | 280.025 | 19.8 | grey, 28 px, a step between frames (± 8 ms) | ok |
| `band-notes` | light | note 6 C5 | 280.505 | 280.5048 | 280.525 | 20.2 | grey, 29 px, a step between frames (± 8 ms) | ok |
| `model-merc` | sets off | path from E3 | 385.055 | 385.0546 | 385.082 | 27.4 | the head's distance from where it waited, 32 frames, rms 0.14 px; the stroke first lit +103 ms | ok |
| `model-merc` | turn | E3 up to C♯4, level | 387.855 | 387.852 | 387.8765 | 24.5 | 54 frames, rms 0.16 px; sound rms 2.2 c | ok |
| `model-merc` | turn | leaves C♯4 down | 388.255 | 388.258 | 388.2855 | 27.5 | 54 frames, rms 0.28 px; sound rms 2.2 c | ok |
| `model-tavi` | sets off | path from E4 | 393.560 | 393.5594 | 393.589 | 29.6 | the head's distance from where it waited, 32 frames, rms 0.10 px; the stroke first lit +32 ms | ok |
| `model-tavi` | turn | E4 up to C♯5, level | 396.360 | 396.357 | 396.391 | 34.0 | 54 frames, rms 0.13 px; sound rms 2.2 c | FINDING |
| `model-tavi` | turn | leaves C♯5 down | 396.760 | 396.763 | 396.788 | 25.0 | 54 frames, rms 0.35 px; sound rms 2.2 c | ok |

53 read (light 14: -34.5 to +21.0 ms; sets off 5: +7.9 to +53.9 ms; turn 10: +20.5 to +34.0 ms; move 24: +15.9 to +17.1 ms); 4 over 33 ms, 0 not found

Findings: `twinkle-col` light note 5 C♯4 at film 26.215 s (FINDING, -34.5 ms); `siren-trill` sets off path from E3 at film 124.130 s (FINDING, +44.8 ms); `siren-ng` sets off path from E3 at film 140.610 s (FINDING, +53.9 ms); `model-tavi` turn E4 up to C♯5, level at film 396.360 s (FINDING, +34.0 ms)
