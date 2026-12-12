# Effects against music

Mix: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/critic-f02-tools/nonvoice.flac`
Music only: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/critic-f02-tools/nofx.flac`

## Effects in their own band

Each effect is found where the mix carries more than the music in some octave, 50 ms at a time. Its band holds the middle 60 per cent of its energy over the music. Inside that band, as the kit measures: the loudest 50 ms of the mix over the loudest 50 ms of the music (target about +3 to +4 dB; a whoosh +2 to +3 dB), and the body, the loudest 150 ms of the mix over the music in the same 150 ms. Then the 50 ms lift in 2-8 kHz (at most about 4 dB) and the sample peak over the music's local peak (at most about 6 dB, 8 for a signature hit). Music peaks are floored at -50 dBFS in band and -20 dBFS for samples, as in the kit's mixer.

| Time | Band | In-band peak | Body | 2-8 kHz | Sample peak | Note |
| --- | --- | --- | --- | --- | --- | --- |
| 62.30-62.92 s | 538-1269 Hz | +18.5 dB | +17.2 dB | +2.7 dB | -0.5 dB | over silence in its band: judge by ear |
| 109.85-110.47 s | 562-1301 Hz | +17.1 dB | +16.5 dB | +3.5 dB | +0.1 dB | over silence in its band: judge by ear |
| 170.85-171.50 s | 556-1276 Hz | +17.9 dB | +17.1 dB | +2.5 dB | +0.7 dB | over silence in its band: judge by ear |
| 195.75-196.40 s | 538-1282 Hz | +17.4 dB | +16.9 dB | +2.2 dB | -0.1 dB | over silence in its band: judge by ear |
| 262.62-263.25 s | 531-1272 Hz | +17.0 dB | +16.6 dB | +2.3 dB | +0.5 dB | over silence in its band: judge by ear |
| 314.65-315.30 s | 531-1272 Hz | +17.8 dB | +16.9 dB | +2.4 dB | +0.9 dB | over silence in its band: judge by ear |
| 461.75-462.35 s | 525-1280 Hz | +13.8 dB | +14.4 dB | +3.0 dB | +2.2 dB | over the +3-4 dB in-band target |
| 541.90-542.55 s | 592-1285 Hz | +17.4 dB | +16.8 dB | +2.6 dB | +0.2 dB | over silence in its band: judge by ear |

## Loudness lift, 400 ms

Every 0.1 s, the momentary loudness (400 ms) of the mix minus the music alone, in full band and in 2-8 kHz, with the music floored at -50 LUFS so a sparse or silent bed still gives a number. A stretch is listed where the mix is more than 0.5 LU louder than the music. Full band shows what an effect does to the loudness of the whole film; the 400 ms window smears and delays short effects, so judge levels by the table above.

| From | To | Full-band lift | 2-8 kHz lift | Note |
| --- | --- | --- | --- | --- |
| 62.5 s | 63.1 s | +10.7 LU | -0.4 dB | effect far above the music |
| 110.0 s | 110.6 s | +10.5 LU | +0.2 dB | effect far above the music |
| 171.0 s | 171.7 s | +10.4 LU | -0.3 dB | effect far above the music |
| 195.9 s | 196.6 s | +9.9 LU | -0.1 dB | effect far above the music |
| 262.8 s | 263.4 s | +11.3 LU | -0.2 dB | effect far above the music |
| 314.8 s | 315.5 s | +10.5 LU | -0.2 dB | effect far above the music |
| 462.1 s | 462.6 s | +5.0 LU | +0.0 dB |  |
| 542.1 s | 542.8 s | +10.4 LU | -0.5 dB | effect far above the music |

The music is at or below the floor at 4726 sample(s), from 0.4 s: effects there sit over silence, so check them by ear.
