# Effects against music

Mix: `review/sound-01/music-fx.flac`
Music only: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l7film/assets/audio/music-only.wav`

## Effects in their own band

Each effect is found where the mix carries more than the music in some octave, 50 ms at a time. Its band holds the middle 60 per cent of its energy over the music. Inside that band, as the kit measures: the loudest 50 ms of the mix over the loudest 50 ms of the music (target about +3 to +4 dB; a whoosh +2 to +3 dB), and the body, the loudest 150 ms of the mix over the music in the same 150 ms. Then the 50 ms lift in 2-8 kHz (at most about 4 dB) and the sample peak over the music's local peak (at most about 6 dB, 8 for a signature hit). Music peaks are floored at -50 dBFS in band and -20 dBFS for samples, as in the kit's mixer.

| Time | Band | In-band peak | Body | 2-8 kHz | Sample peak | Note |
| --- | --- | --- | --- | --- | --- | --- |
| 59.48-60.12 s | 596-1344 Hz | +19.3 dB | +18.5 dB | +6.0 dB | +1.4 dB | over silence in its band: judge by ear; harsh: 2-8 kHz lift over 4 dB |
| 105.60-106.25 s | 637-1381 Hz | +18.7 dB | +18.1 dB | +6.9 dB | +1.8 dB | over silence in its band: judge by ear; harsh: 2-8 kHz lift over 4 dB |
| 166.93-167.58 s | 611-1346 Hz | +19.1 dB | +18.5 dB | +6.4 dB | +2.3 dB | over silence in its band: judge by ear; harsh: 2-8 kHz lift over 4 dB |
| 191.75-192.40 s | 597-1363 Hz | +19.2 dB | +18.3 dB | +6.0 dB | +1.2 dB | over silence in its band: judge by ear; harsh: 2-8 kHz lift over 4 dB |
| 258.00-258.65 s | 586-1351 Hz | +18.6 dB | +18.1 dB | +5.9 dB | +2.5 dB | over silence in its band: judge by ear; harsh: 2-8 kHz lift over 4 dB |
| 307.75-308.40 s | 586-1349 Hz | +19.1 dB | +18.4 dB | +6.0 dB | +2.4 dB | over silence in its band: judge by ear; harsh: 2-8 kHz lift over 4 dB |
| 451.12-451.73 s | 584-1361 Hz | +17.9 dB | +18.5 dB | +6.6 dB | +2.5 dB | over the +3-4 dB in-band target; harsh: 2-8 kHz lift over 4 dB |
| 530.23-530.88 s | 671-1351 Hz | +18.6 dB | +18.0 dB | +6.3 dB | +1.7 dB | over silence in its band: judge by ear; harsh: 2-8 kHz lift over 4 dB |

## Loudness lift, 400 ms

Every 0.1 s, the momentary loudness (400 ms) of the mix minus the music alone, in full band and in 2-8 kHz, with the music floored at -50 LUFS so a sparse or silent bed still gives a number. A stretch is listed where the mix is more than 0.5 LU louder than the music. Full band shows what an effect does to the loudness of the whole film; the 400 ms window smears and delays short effects, so judge levels by the table above.

| From | To | Full-band lift | 2-8 kHz lift | Note |
| --- | --- | --- | --- | --- |
| 59.6 s | 60.3 s | +11.7 LU | +3.3 dB | effect far above the music |
| 105.8 s | 106.4 s | +12.9 LU | +3.7 dB | effect far above the music |
| 167.1 s | 167.7 s | +12.9 LU | +3.3 dB | effect far above the music |
| 191.9 s | 192.6 s | +11.7 LU | +3.6 dB | effect far above the music |
| 258.2 s | 258.8 s | +12.6 LU | +3.4 dB | effect far above the music |
| 307.9 s | 308.6 s | +12.0 LU | +3.3 dB | effect far above the music |
| 451.4 s | 452.0 s | +4.1 LU | +3.7 dB |  |
| 530.4 s | 531.1 s | +12.3 LU | +3.1 dB | effect far above the music |

The music is at or below the floor at 5079 sample(s), from 0.4 s: effects there sit over silence, so check them by ear.
