# Import report: the final takes in assets/voice/

Written by `tools/import.py`. One row a take: what the service gave, what the film now holds, and the scratch take it replaces. Every take is 24 kHz mono 16-bit, from 0.02 s before its first sound to 0.02 s after its last, faded over 5 ms at each cut, at -22.8 LUFS under a peak of 0.97.

- Takes imported: 79; Merc 58; Tavi 21.
- Speech: 433.7 s against the scratch takes' 422.3 s (1.03 times).
- Aligner: wav2vec2-base-960h (ONNX, quantised), CTC forced alignment; constants +35 ms (starts) and +5 ms (ends) from 71 Kokoro takes, 1034 words (`tools/ctc-calibration.json`).

## Lines still on the scratch take (stand-ins)

A line batch.json lists with no take imported. `assets/voice/` keeps its scratch (Kokoro) take as a stand-in, and it is left out of `assets/voice/_elevenlabs.json`, so `tools/cues.py --no-tts` copies the scratch take in and the film plays every line. Importing the take later (`tools/import.py <id>`) replaces it.

None.

## Decisions for this import

Written by hand for this import (11 December) and copied here by `tools/import.py` on every run. The tools are logged in `tools/CHANGES.md`.

1. **The tools are this film's copies of Lesson 6's, unchanged.** `tools/ctc_align.py`, `tools/import.py` and `tools/ctc-calibration.json` came from Lesson 6 with the rest of the tools on 3 December (sha256 in `tools/l6-tools.sha256`); every path in them is this project's own. The aligner's model is Lesson 5's copy, named with `W2V_MODEL` (`$S/l5film/models/w2v`), not copied.
2. **The calibration's constants stand.** On this film's 79 Kokoro takes (1,032 words) the aligner's own constants come out at +35 ms for starts and +7 ms for ends, against the file's +35 and +5 ms (0 and 2 ms apart, under the 10 ms that would call for a new calibration). The line "Aligner" above names the file's calibration set, 71 takes and 1,034 words, because the file is Lesson 5's, kept by Lesson 6. Placed with the file's constants on this film's scratch takes: starts off by 10 ms for the median word and 47 ms for nine in ten; ends 17 ms and 67 ms (`$S/l7-voices/calibration-l7.json`).
3. **All 79 takes imported in one run; no stand-ins.** `voice-takes/report.md`: 79 of 79 generated and downloaded on 11 December, one generation per line, none repeated, none failed. They went in with `tools/import.py`, then `tools/cues.py --no-tts` and the rebuild that follows the clock (`$S/l7-voices/NOTES.md`).
4. **The words check is a prompt to listen.** Twenty lines are listed to hear first (b2, o1a, o4, b11, o5, b13, b14, o10, b22, o12, o13, b29, b34, o13a, b41, b43, b48, b52, b54, o15); none was re-taken or changed here, and no other service heard the takes. Hear first the three the model hears least of: o15, where it hears nothing for "Why does" (the line's weakest word, "Why", at -9.07); o1a "Most of it?" heard as "NOTO ET"; and b54 "Next time.", heard as "NEXT DOT" on the first take and "NEXT GOT" on the retake the film now plays (item 6), its end cut by the service in both. Most of the rest are the model's ear on "ng" (b13, b14, b29, b34, o5), as on the scratch takes' spelling.
5. **The pad is filled where the service cut.** Twenty-three edges in twenty-two takes have the voice above -30 dB at the file's edge (the table above; twenty-four before b54's retake, item 6); the importer fades 5 ms there and fills the 0.02 s pad with silence. Whether each word sounds whole is for the ear; b34 (-4 dB at its start) is the closest cut.
6. **b54 "Next time." retaken once; the retake kept.** The first take, the film's last line, was cut by the service at both edges: its first 10 ms at -10 dBFS (1.5 dB under its loudest frame: the file starts inside "Next"), its last 10 ms at -22 dBFS (15 dB under), 0.64 s of sound against the scratch take's 1.04 s, and the words check heard "NEXT DOT". The director authorised exactly one more call (LEAD-ANSWERS 181): same voice, model and flow, prompt "Next time.", one take, 5 credits (`report.md`, ledger row 80). Measured as this report measures a take (`$S/l7-voices/b54-edges.json`): the retake starts clean (35 ms of silence before "Next", its first 10 ms at -82 dBFS) and its end is cut a little lower (-17 dB under its loudest at the cut, its last 10 ms at -27 dBFS, against the first take's -15 dB and -22 dBFS). Its cleaner edges decide: `takes/b54.mp3` is the retake, and the first take stays as `takes/b54.take1.mp3`. The end is still cut in both: each file is exactly 0.640 s, and the service's own word times put the end of "time." at 0.80 s, so the cut is the service's, not the take's. The words check hears the retake as "NEXT GOT" (support -1.82 against the first take's -1.25): the line stays first on the listening list. No third call.

## Takes the service cut in the sound

A take that gives no silence at an edge, with the voice above -30 dB (under the take's loudest 5 ms) at the cut. The importer fades 5 ms there and fills the pad with silence; whether the word sounds whole is for the ear.

| Line | Host | Edge | Level at the cut (dB) | Word |
| --- | --- | --- | --- | --- |
| o1 | Tavi | end | -22 | singer? |
| b3 | Merc | start | -26 | Less |
| o2 | Tavi | end | -27 | note? |
| b7 | Merc | start | -16 | Stretched |
| b8 | Merc | end | -24 | down. |
| o4 | Tavi | start | -17 | One |
| o4 | Tavi | end | -21 | purpose? |
| b11 | Merc | end | -24 | easy. |
| o5 | Tavi | end | -24 | sound? |
| o6 | Tavi | start | -17 | So |
| b13a | Merc | end | -23 | Yes. |
| o10 | Tavi | start | -19 | Why |
| o12 | Tavi | end | -27 | alto? |
| b27 | Merc | end | -16 | metso-soprano. |
| o13 | Tavi | start | -23 | One |
| b30 | Merc | start | -13 | Sore, |
| b34 | Merc | start | -4 | Otherwise, |
| o13b | Tavi | start | -30 | What |
| b35 | Merc | start | -24 | Let |
| b36 | Merc | start | -16 | Stop |
| b52 | Merc | start | -20 | Free, |
| b54 | Merc | end | -17 | time. |
| o15 | Tavi | end | -20 | 3? |

## Takes with sound before the first word or after the last

The first word normally starts 0.02 s into its take, where the sound starts, and the last ends 0.02 s before its end. Here the aligner hears the word further in (a breath, a long first consonant, a tail after the last letter), so the word keeps the aligner's time and the take keeps the sound.

| Line | Host | First word starts at (s) | Last word ends before the end by (s) |
| --- | --- | --- | --- |
| b13 | Merc | 0.305 | 0.020 |

## Clicks counted as no sound

A loud run under 60 ms that stands 0.3 s or more from any other sound (trap 18), or that touches the file's first or last sample with 50 ms or more of silence between it and the rest. The trim leaves them out; one inside a take would be silenced and listed here.

| Line | At (s) | Length (ms) | Why | Silenced inside the take |
| --- | --- | --- | --- | --- |
| o1 | 0.000 | 5 | the file's first samples | no |
| b1 | 3.595 | 5 | the file's last samples | no |
| b3 | 6.075 | 5 | the file's last samples | no |
| b6 | 5.515 | 5 | a lone click | no |
| b12a | 1.595 | 5 | the file's last samples | no |
| b16 | 8.235 | 5 | the file's last samples | no |
| o10a | 1.190 | 10 | a lone click | no |
| b22 | 12.555 | 5 | the file's last samples | no |
| b28 | 8.235 | 5 | the file's last samples | no |
| b30 | 4.635 | 5 | the file's last samples | no |
| b31 | 18.875 | 5 | the file's last samples | no |
| o13a | 2.465 | 15 | the file's last samples | no |
| o13b | 2.065 | 15 | the file's last samples | no |
| b47 | 4.955 | 5 | the file's last samples | no |
| b48 | 0.000 | 5 | the file's first samples | no |

## Every take

Lead and tail: the silence the service gave before the first sound and after the last. Fill: silence added to make up the 0.02 s pad. Placed: word starts set by a silence, of the line's words. Take lag: this take's own median of (aligned start - the sound's start) at those words (the scratch voices: about 40 ms). Voiced: the mean level of the voiced frames after the gain.

| Line | Host | Source (s) | Lead | Tail | Fill in/out | Take (s) | Scratch (s) | Ratio | Words a minute | LUFS in | Gain (dB) | Peak | Voiced (dBFS) | Placed | Take lag (ms) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| o1 | Tavi | 3.68 | 0.06 | 0.00 | 0/20 ms | 3.67 | 3.49 | 1.05 | 196 | -16.4 | -6.4 | 0.41 | -22.8 | 3/12 | 65 |  |
| b1 | Merc | 3.60 | 0.03 | 0.23 | 0/0 ms | 3.38 | 2.80 | 1.21 | 142 | -15.7 | -7.1 | 0.38 | -22.7 | 2/8 | 27 |  |
| b2 | Merc | 12.72 | 0.12 | 0.15 | 0/0 ms | 12.49 | 11.13 | 1.12 | 120 | -15.8 | -7.0 | 0.39 | -22.3 | 9/25 | 25 |  |
| o1a | Tavi | 0.96 | 0.07 | 0.10 | 0/0 ms | 0.83 | 1.09 | 0.76 | 217 | -16.0 | -6.8 | 0.40 | -22.4 | 1/3 | 55 |  |
| b3 | Merc | 6.08 | 0.00 | 0.14 | 20/0 ms | 5.99 | 5.67 | 1.06 | 120 | -16.6 | -6.2 | 0.39 | -22.8 | 2/12 | 67 |  |
| b4 | Merc | 9.92 | 0.06 | 0.21 | 0/0 ms | 9.70 | 9.70 | 1.00 | 155 | -17.4 | -5.4 | 0.44 | -22.5 | 7/25 | 30 |  |
| o2 | Tavi | 2.80 | 0.07 | -0.00 | 0/20 ms | 2.77 | 2.73 | 1.01 | 195 | -14.2 | -8.6 | 0.34 | -23.2 | 2/9 | 47 |  |
| b5 | Merc | 10.00 | 0.05 | 0.10 | 0/0 ms | 9.88 | 9.29 | 1.06 | 164 | -15.9 | -6.9 | 0.36 | -22.2 | 10/27 | 35 |  |
| b6 | Merc | 5.52 | 0.00 | 0.32 | 20/0 ms | 5.25 | 5.41 | 0.97 | 172 | -16.9 | -5.9 | 0.46 | -22.3 | 3/15 | 30 |  |
| b7 | Merc | 3.92 | 0.00 | 0.16 | 20/0 ms | 3.80 | 3.38 | 1.13 | 111 | -16.1 | -6.7 | 0.42 | -22.7 | 3/7 | 40 |  |
| o3 | Tavi | 1.60 | 0.04 | 0.06 | 0/0 ms | 1.54 | 1.46 | 1.06 | 194 | -16.9 | -5.9 | 0.46 | -22.1 | 2/5 | 12 |  |
| b8 | Merc | 5.52 | 0.07 | -0.00 | 0/20 ms | 5.50 | 5.32 | 1.03 | 153 | -16.4 | -6.4 | 0.39 | -22.6 | 5/14 | 55 |  |
| o4 | Tavi | 8.40 | 0.00 | 0.00 | 20/20 ms | 8.44 | 6.59 | 1.28 | 114 | -17.9 | -4.9 | 0.45 | -22.2 | 5/16 | 60 |  |
| b11 | Merc | 11.04 | 0.05 | -0.00 | 0/20 ms | 11.03 | 11.97 | 0.92 | 158 | -17.2 | -5.6 | 0.41 | -22.2 | 9/29 | 50 |  |
| o5 | Tavi | 3.44 | 0.04 | 0.00 | 0/20 ms | 3.44 | 2.97 | 1.16 | 140 | -15.8 | -7.0 | 0.35 | -22.7 | 2/8 | 53 |  |
| b12 | Merc | 4.56 | 0.07 | 0.23 | 0/0 ms | 4.30 | 3.88 | 1.11 | 139 | -16.9 | -5.9 | 0.43 | -22.4 | 3/10 | 70 |  |
| b12a | Merc | 1.60 | 0.04 | 0.21 | 0/0 ms | 1.39 | 1.42 | 0.98 | 173 | -15.4 | -7.4 | 0.35 | -22.8 | 1/4 | 15 |  |
| b12b | Merc | 1.68 | 0.06 | 0.17 | 0/0 ms | 1.50 | 1.09 | 1.37 | 120 | -19.2 | -3.6 | 0.27 | -23.4 | 1/3 | 40 |  |
| b13 | Merc | 8.32 | 0.06 | 0.17 | 0/0 ms | 8.13 | 8.97 | 0.91 | 184 | -16.5 | -6.3 | 0.38 | -22.4 | 3/25 | 35 |  |
| o6 | Tavi | 4.00 | 0.00 | 0.00 | 20/20 ms | 4.04 | 4.02 | 1.00 | 178 | -19.3 | -3.5 | 0.45 | -23.0 | 4/12 | 37 |  |
| b13a | Merc | 0.64 | 0.12 | 0.00 | 0/20 ms | 0.56 | 0.68 | 0.83 | 107 | -15.0 | -7.8 | 0.22 | -23.6 | 1/1 | 40 |  |
| o6a | Tavi | 1.76 | 0.07 | 0.00 | 0/20 ms | 1.73 | 1.43 | 1.21 | 139 | -14.2 | -8.6 | 0.29 | -23.7 | 3/4 | -10 |  |
| b14 | Merc | 9.20 | 0.03 | 0.20 | 0/0 ms | 9.02 | 9.64 | 0.94 | 153 | -16.3 | -6.5 | 0.41 | -22.2 | 7/23 | 25 |  |
| o7 | Tavi | 1.44 | 0.12 | 0.03 | 0/0 ms | 1.33 | 1.39 | 0.96 | 180 | -17.3 | -5.5 | 0.45 | -23.4 | 1/4 | -20 |  |
| b15 | Merc | 6.24 | 0.06 | 0.03 | 0/0 ms | 6.19 | 6.44 | 0.96 | 145 | -17.1 | -5.7 | 0.44 | -22.7 | 4/15 | 40 |  |
| o8 | Tavi | 2.32 | 0.04 | 0.05 | 0/0 ms | 2.27 | 2.37 | 0.96 | 185 | -18.3 | -4.5 | 0.45 | -22.4 | 2/7 | 17 |  |
| b16 | Merc | 8.24 | 0.04 | 0.18 | 0/0 ms | 8.05 | 8.25 | 0.98 | 149 | -15.7 | -7.1 | 0.39 | -22.4 | 6/20 | 35 |  |
| b17 | Merc | 12.08 | 0.04 | 0.16 | 0/0 ms | 11.91 | 11.56 | 1.03 | 121 | -16.4 | -6.4 | 0.43 | -22.6 | 8/24 | 55 |  |
| o10 | Tavi | 5.76 | 0.00 | 0.02 | 20/0 ms | 5.78 | 5.13 | 1.13 | 145 | -17.4 | -5.4 | 0.45 | -22.8 | 5/14 | 0 |  |
| b19 | Merc | 14.88 | 0.05 | 0.00 | 0/20 ms | 14.87 | 14.97 | 0.99 | 145 | -16.7 | -6.1 | 0.41 | -22.2 | 11/36 | 70 |  |
| o10a | Tavi | 1.20 | 0.06 | 0.39 | 0/0 ms | 0.80 | 1.12 | 0.71 | 225 | -15.5 | -7.3 | 0.31 | -22.6 | 2/3 | 20 |  |
| b20 | Merc | 7.60 | 0.07 | 0.07 | 0/0 ms | 7.51 | 6.53 | 1.15 | 128 | -16.8 | -6.0 | 0.44 | -22.1 | 9/16 | 35 |  |
| b21 | Merc | 8.48 | 0.04 | 0.04 | 0/0 ms | 8.45 | 8.12 | 1.04 | 149 | -16.3 | -6.5 | 0.43 | -22.2 | 8/21 | 17 |  |
| o11 | Tavi | 3.60 | 0.09 | 0.01 | 0/5 ms | 3.54 | 3.40 | 1.04 | 153 | -19.0 | -3.8 | 0.51 | -22.6 | 4/9 | -10 |  |
| b22 | Merc | 12.56 | 0.00 | 0.14 | 20/0 ms | 12.46 | 13.52 | 0.92 | 159 | -16.6 | -6.2 | 0.39 | -22.2 | 10/33 | 50 |  |
| o12 | Tavi | 2.88 | 0.06 | 0.00 | 0/20 ms | 2.86 | 2.30 | 1.24 | 168 | -16.4 | -6.4 | 0.41 | -23.0 | 4/8 | 52 |  |
| b24 | Merc | 10.00 | 0.06 | 0.06 | 0/0 ms | 9.93 | 8.27 | 1.20 | 85 | -17.4 | -5.4 | 0.45 | -22.1 | 8/14 | 55 |  |
| b25 | Merc | 3.84 | 0.02 | 0.13 | 0/0 ms | 3.73 | 3.69 | 1.01 | 145 | -17.9 | -4.9 | 0.35 | -22.4 | 3/9 | 30 |  |
| b26 | Merc | 6.88 | 0.17 | 0.24 | 0/0 ms | 6.50 | 7.25 | 0.90 | 157 | -16.8 | -6.0 | 0.45 | -22.4 | 4/17 | 35 |  |
| b27 | Merc | 7.44 | 0.03 | 0.00 | 0/20 ms | 7.45 | 7.64 | 0.97 | 153 | -16.1 | -6.7 | 0.40 | -22.2 | 5/19 | 40 |  |
| o13 | Tavi | 4.32 | 0.00 | 0.01 | 20/15 ms | 4.36 | 3.48 | 1.25 | 96 | -17.9 | -4.9 | 0.39 | -22.2 | 4/7 | 35 |  |
| b28 | Merc | 8.24 | 0.04 | 0.17 | 0/0 ms | 8.07 | 7.97 | 1.01 | 141 | -16.6 | -6.2 | 0.41 | -22.2 | 6/19 | 48 |  |
| b29 | Merc | 5.84 | 0.03 | 0.00 | 0/20 ms | 5.86 | 4.47 | 1.31 | 102 | -16.2 | -6.6 | 0.40 | -21.8 | 4/10 | 108 |  |
| b30 | Merc | 4.64 | 0.00 | 0.20 | 20/0 ms | 4.48 | 3.87 | 1.16 | 107 | -15.8 | -7.0 | 0.34 | -22.1 | 4/8 | 68 |  |
| b31 | Merc | 18.88 | 0.07 | 0.23 | 0/0 ms | 18.62 | 17.85 | 1.04 | 126 | -16.5 | -6.3 | 0.41 | -22.2 | 20/39 | 58 |  |
| b32 | Merc | 3.76 | 0.07 | 0.01 | 0/5 ms | 3.72 | 3.57 | 1.04 | 145 | -17.4 | -5.4 | 0.44 | -22.1 | 3/9 | 55 |  |
| b34 | Merc | 12.80 | 0.00 | 0.20 | 20/0 ms | 12.64 | 13.03 | 0.97 | 142 | -16.3 | -6.5 | 0.39 | -22.2 | 10/30 | 68 |  |
| o13a | Tavi | 2.48 | 0.04 | 0.23 | 0/0 ms | 2.25 | 1.70 | 1.33 | 186 | -16.4 | -6.4 | 0.41 | -23.0 | 2/7 | 67 |  |
| b33 | Merc | 4.56 | 0.21 | 0.20 | 0/0 ms | 4.19 | 4.54 | 0.92 | 158 | -16.8 | -6.0 | 0.35 | -22.3 | 3/11 | 40 |  |
| o13b | Tavi | 2.08 | 0.00 | 0.12 | 20/0 ms | 2.00 | 2.44 | 0.82 | 271 | -15.6 | -7.2 | 0.37 | -22.2 | 1/9 | 80 |  |
| b35 | Merc | 6.96 | 0.00 | 0.18 | 20/0 ms | 6.82 | 7.04 | 0.97 | 150 | -17.3 | -5.5 | 0.43 | -22.4 | 6/17 | 47 |  |
| b36 | Merc | 3.68 | 0.00 | 0.17 | 20/0 ms | 3.56 | 3.52 | 1.01 | 101 | -16.2 | -6.6 | 0.33 | -22.4 | 4/6 | 95 |  |
| b37 | Merc | 1.20 | 0.04 | 0.06 | 0/0 ms | 1.15 | 1.25 | 0.92 | 104 | -15.9 | -6.9 | 0.33 | -23.5 | 1/2 | 65 |  |
| o13c | Tavi | 2.00 | 0.07 | 0.07 | 0/0 ms | 1.91 | 2.19 | 0.87 | 220 | -13.8 | -9.0 | 0.32 | -22.6 | 3/7 | 20 |  |
| b38 | Merc | 4.64 | 0.04 | 0.20 | 0/0 ms | 4.44 | 3.71 | 1.20 | 122 | -19.2 | -3.6 | 0.36 | -22.0 | 3/9 | 65 |  |
| b38a | Merc | 1.52 | 0.07 | 0.08 | 0/0 ms | 1.42 | 0.99 | 1.42 | 85 | -14.4 | -8.4 | 0.35 | -22.9 | 1/2 | 295 |  |
| b39 | Merc | 5.60 | 0.06 | 0.28 | 0/0 ms | 5.31 | 4.62 | 1.15 | 102 | -17.5 | -5.3 | 0.47 | -22.0 | 6/9 | 80 |  |
| b42 | Merc | 4.16 | 0.04 | 0.20 | 0/0 ms | 3.96 | 4.04 | 0.98 | 136 | -18.1 | -4.7 | 0.46 | -22.6 | 3/9 | 30 |  |
| b42a | Merc | 15.76 | 0.04 | 0.00 | 0/20 ms | 15.77 | 16.43 | 0.96 | 141 | -16.2 | -6.6 | 0.42 | -22.3 | 11/37 | 65 |  |
| o13d | Tavi | 1.92 | 0.03 | 0.00 | 0/20 ms | 1.93 | 1.78 | 1.08 | 155 | -17.8 | -5.0 | 0.51 | -22.3 | 3/5 | 70 |  |
| b41 | Merc | 3.04 | 0.04 | 0.03 | 0/0 ms | 3.02 | 3.08 | 0.98 | 159 | -16.9 | -5.9 | 0.44 | -22.5 | 3/8 | 25 |  |
| b40 | Merc | 5.28 | 0.04 | 0.15 | 0/0 ms | 5.12 | 4.33 | 1.18 | 105 | -16.5 | -6.3 | 0.42 | -22.4 | 5/9 | 110 |  |
| b40a | Merc | 2.40 | 0.04 | 0.07 | 0/0 ms | 2.33 | 2.17 | 1.08 | 154 | -17.1 | -5.7 | 0.46 | -22.5 | 2/6 | 75 |  |
| b40b | Merc | 2.16 | 0.06 | 0.16 | 0/0 ms | 1.98 | 2.13 | 0.93 | 152 | -16.0 | -6.8 | 0.42 | -22.6 | 2/5 | 40 |  |
| b43 | Merc | 0.96 | 0.04 | 0.19 | 0/0 ms | 0.77 | 0.91 | 0.85 | 156 | -18.1 | -4.7 | 0.40 | -22.5 | 1/2 | 20 |  |
| b44 | Merc | 2.64 | 0.05 | 0.10 | 0/0 ms | 2.52 | 2.46 | 1.02 | 214 | -17.8 | -5.0 | 0.41 | -22.8 | 3/9 | 30 |  |
| b45 | Merc | 4.64 | 0.06 | 0.17 | 0/0 ms | 4.46 | 3.29 | 1.36 | 135 | -17.4 | -5.4 | 0.44 | -22.2 | 5/10 | 65 |  |
| b46 | Merc | 6.16 | 0.12 | 0.03 | 0/0 ms | 6.05 | 5.78 | 1.05 | 149 | -17.1 | -5.7 | 0.40 | -22.9 | 3/15 | -10 |  |
| b47 | Merc | 4.96 | 0.10 | 0.23 | 0/0 ms | 4.68 | 4.98 | 0.94 | 167 | -16.4 | -6.4 | 0.41 | -22.3 | 4/13 | 60 |  |
| b48 | Merc | 4.88 | 0.07 | 0.20 | 0/0 ms | 4.66 | 5.09 | 0.92 | 167 | -17.4 | -5.4 | 0.42 | -22.7 | 2/13 | 40 |  |
| o14 | Tavi | 1.28 | 0.07 | 0.09 | 0/0 ms | 1.17 | 1.05 | 1.10 | 103 | -11.7 | -11.1 | 0.21 | -25.2 | 1/2 | 50 |  |
| b49 | Merc | 5.52 | 0.03 | 0.07 | 0/0 ms | 5.46 | 5.25 | 1.04 | 143 | -16.9 | -5.9 | 0.41 | -22.6 | 6/13 | 37 |  |
| b53 | Merc | 10.08 | 0.03 | 0.02 | 0/0 ms | 10.07 | 10.56 | 0.95 | 131 | -16.4 | -6.4 | 0.43 | -22.4 | 9/22 | 55 |  |
| b50 | Merc | 14.16 | 0.01 | 0.22 | 5/0 ms | 13.96 | 13.57 | 1.03 | 137 | -16.1 | -6.7 | 0.41 | -22.5 | 11/32 | 50 |  |
| b51 | Merc | 6.96 | 0.05 | 0.14 | 0/0 ms | 6.81 | 7.03 | 0.97 | 132 | -16.5 | -6.3 | 0.36 | -22.5 | 6/15 | 32 |  |
| b52 | Merc | 5.84 | 0.00 | 0.03 | 20/0 ms | 5.86 | 5.46 | 1.07 | 113 | -15.5 | -7.3 | 0.38 | -22.2 | 7/11 | 55 |  |
| b54 | Merc | 0.64 | 0.04 | 0.00 | 0/20 ms | 0.65 | 1.04 | 0.62 | 186 | -17.2 | -5.6 | 0.39 | -21.6 | 1/2 | 65 |  |
| b55 | Merc | 3.92 | 0.00 | 0.09 | 20/0 ms | 3.87 | 3.62 | 1.07 | 124 | -15.4 | -7.4 | 0.34 | -22.4 | 4/8 | 102 |  |
| o15 | Tavi | 5.92 | 0.09 | 0.00 | 0/20 ms | 5.87 | 5.92 | 0.99 | 194 | -17.9 | -4.9 | 0.41 | -22.3 | 6/19 | 50 |  |
