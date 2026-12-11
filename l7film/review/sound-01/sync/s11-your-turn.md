# Picture against sound: s11-your-turn

Source: `review/sound-01/sync/stills/s11-your-turn` (163 stills), made 12-11 08:10 to 12-11 08:13; its time 0 is film 340.890 s. Against it: scene file `compositions/s11-your-turn.html` 12-04 12:15 (older than the source); kit (newest) `assets/lib/gauge.js` 12-11 07:40 (older than the source).

Sound: `assets/audio/full.wav`. Shown less heard over 33 ms is a finding. Light: where the picture starts lighting the note against its onset. Sets off: where a head that moves at once starts along its path, against the onset. Turn: the corner of the head's height against the corner of the pitch. Move: the k-th jump of the head against the k-th move of the pitch, each half-way.

| Cue | Kind | What | SOUNDS (film s) | Heard (s) | Shown (s) | Shown less heard (ms) | Detail | Verdict |
| --- | ---- | ---- | --------------- | --------- | --------- | --------------------- | ------ | ------- |
| `model-merc` | sets off | path from E3 | 376.140 | 376.1391 | 376.1495 | 10.4 | the head's distance from where it waited, 17 frames, rms 0.12 px; the stroke first lit +100 ms | ok |
| `model-merc` | turn | E3 up to C♯4, level | 378.940 | 378.937 | 378.9485 | 11.5 | 28 frames, rms 0.16 px; sound rms 2.2 c | ok |
| `model-merc` | turn | leaves C♯4 down | 379.340 | 379.343 | 379.3605 | 17.5 | 28 frames, rms 0.32 px; sound rms 2.2 c | ok |
| `model-tavi` | sets off | path from E4 | 384.925 | 384.9243 | 384.9355 | 11.2 | the head's distance from where it waited, 16 frames, rms 0.09 px; the stroke first lit +15 ms | ok |
| `model-tavi` | turn | E4 up to C♯5, level | 387.725 | 387.722 | 387.735 | 13.0 | 27 frames, rms 0.12 px; sound rms 2.2 c | ok |
| `model-tavi` | turn | leaves C♯5 down | 388.125 | 388.128 | 388.1405 | 12.5 | 27 frames, rms 0.26 px; sound rms 2.2 c | ok |

6 read (sets off 2: +10.4 to +11.2 ms; turn 4: +11.5 to +17.5 ms); 0 over 33 ms, 0 not found
