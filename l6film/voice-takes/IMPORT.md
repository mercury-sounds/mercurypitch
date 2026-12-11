# Import report: the final takes in assets/voice/

Written by `tools/import.py`. One row a take: what the service gave, what the film now holds, and the scratch take it replaces. Every take is 24 kHz mono 16-bit, from 0.02 s before its first sound to 0.02 s after its last, faded over 5 ms at each cut, at -22.8 LUFS under a peak of 0.97.

- Takes imported: 72; Merc 58; Tavi 14.
- Speech: 388.4 s against the scratch takes' 357.8 s (1.09 times).
- Aligner: wav2vec2-base-960h (ONNX, quantised), CTC forced alignment; constants +35 ms (starts) and +5 ms (ends) from 71 Kokoro takes, 1034 words (`tools/ctc-calibration.json`).

## Lines still on the scratch take (stand-ins)

A line batch.json lists with no take imported. `assets/voice/` keeps its scratch (Kokoro) take as a stand-in, and it is left out of `assets/voice/_elevenlabs.json`, so `tools/cues.py --no-tts` copies the scratch take in and the film plays every line. Importing the take later (`tools/import.py <id>`) replaces it.

None.

## Decisions for this import

Written by hand for this import (28 November) and copied here by `tools/import.py` on every run. The tools are logged in `tools/CHANGES.md`.

1. **The tools are Lesson 5's.** `tools/ctc_align.py`, `tools/import.py` and `tools/ctc-calibration.json` were copied from Lesson 5; every path in them is this project's own. The model is Lesson 5's copy, named with `W2V_MODEL` (`$S/l5film/models/w2v`), not copied.
2. **Lesson 5's constants stand.** On this film's 72 Kokoro takes (911 words) the aligner's own constants come out at +35 ms for starts and +5 ms for ends, Lesson 5's exactly (the line "Aligner" above names Lesson 5's calibration set, 71 takes and 1034 words, because the file is Lesson 5's). Placed with them on this film's scratch takes: starts off by 10 ms for the median word and 45 ms for nine in ten; ends 15 ms and 70 ms.
3. **All 72 takes imported; no stand-ins are left.** The account reached its credit quota before b48, b49, b50, b51, b53 and o14 on 28 November (`report.md`). Those six were made on 3 December in the account's other workspace (the first had no credits left), Eleven v3, one take per line, flow 6dCDMBgOn9xuQpzkQprF, with copies of the same two voices made there: Merc `Ivp5Jej5rXt8Jl5NLW1B` in place of `B4fBPRmasEsTgd6YlSok`, and Tavi `XYny48LKIm88HHO5LW6u` in place of `nIlUZMilnuQseg9riG4H`. Each id's last row in `ledger.jsonl` is its take, with `voice_id` and `workspace` keys; the earlier rows for these ids are refusals that were never charged. They went in with `tools/import.py b48 b49 b50 b51 b53 o14`, `tools/cues.py --no-tts` and the rebuild that follows the clock (`$S/l6-voices/rerun-six.sh`, 3 December). Hear b49 first: the words check hears "Free: mercurypitch dot com" as "three mercury pitch god come" (the line's mean -0.39).
4. **The words check is a prompt to listen.** Twelve lines are listed to hear first; none was re-taken or changed here.

## Takes the service cut in the sound

A take that gives no silence at an edge, with the voice above -30 dB (under the take's loudest 5 ms) at the cut. The importer fades 5 ms there and fills the pad with silence; whether the word sounds whole is for the ear.

| Line | Host | Edge | Level at the cut (dB) | Word |
| --- | --- | --- | --- | --- |
| o1 | Tavi | end | -25 | tune? |
| o2 | Tavi | start | -15 | So |
| o2 | Tavi | end | -26 | tune? |
| b5a | Merc | start | -23 | Four |
| o4 | Tavi | start | -12 | What |
| o4 | Tavi | end | -19 | tune? |
| b8 | Merc | start | -16 | Same, |
| o5 | Tavi | start | -27 | So |
| o5 | Tavi | end | -7 | finger? |
| o6 | Tavi | end | -24 | notes? |
| b12 | Merc | start | -3 | One. |
| b12 | Merc | end | -27 | G. |
| o7 | Tavi | end | -25 | down? |
| b16a | Merc | end | -18 | E. |
| b18 | Merc | end | -21 | interval. |
| o8 | Tavi | end | -21 | too? |
| o9 | Tavi | start | -17 | So |
| b21 | Merc | start | -28 | Here's |
| b22 | Merc | end | -15 | seven. |
| b23 | Merc | end | -20 | tune. |
| o10 | Tavi | start | -23 | So |
| b26 | Merc | end | -28 | note. |
| b28 | Merc | start | -18 | Seven |
| o12 | Tavi | end | -20 | like? |
| o12a | Tavi | start | -4 | Narrower? |
| b34 | Merc | start | -18 | Sore, |
| b36 | Merc | start | -16 | Sing |
| b37 | Merc | start | -14 | Stop |
| b38 | Merc | end | -12 | yours. |
| b46 | Merc | end | -24 | auld". |
| b47 | Merc | end | -24 | too. |
| b49 | Merc | start | -30 | Free: |
| b52 | Merc | start | -17 | Next |

## Takes with sound before the first word or after the last

The first word normally starts 0.02 s into its take, where the sound starts, and the last ends 0.02 s before its end. Here the aligner hears the word further in (a breath, a long first consonant, a tail after the last letter), so the word keeps the aligner's time and the take keeps the sound.

| Line | Host | First word starts at (s) | Last word ends before the end by (s) |
| --- | --- | --- | --- |
| b35 | Merc | 0.020 | 0.360 |

## Clicks counted as no sound

A loud run under 60 ms that stands 0.3 s or more from any other sound (trap 18), or that touches the file's first or last sample with 50 ms or more of silence between it and the rest. The trim leaves them out; one inside a take would be silenced and listed here.

| Line | At (s) | Length (ms) | Why | Silenced inside the take |
| --- | --- | --- | --- | --- |
| b4a | 4.475 | 5 | the file's last samples | no |
| b5 | 9.115 | 5 | the file's last samples | no |
| b5a | 6.875 | 5 | the file's last samples | no |
| b8 | 8.715 | 5 | the file's last samples | no |
| b10 | 7.595 | 5 | the file's last samples | no |
| b11 | 5.275 | 5 | the file's last samples | no |
| b13 | 3.515 | 5 | the file's last samples | no |
| b15 | 8.315 | 5 | the file's last samples | no |
| b17 | 10.155 | 5 | the file's last samples | no |
| b18 | 0.000 | 5 | the file's first samples | no |
| b20 | 8.870 | 10 | the file's last samples | no |
| b21 | 3.755 | 5 | the file's last samples | no |
| b26 | 0.000 | 5 | the file's first samples | no |
| b28 | 3.435 | 5 | the file's last samples | no |
| b29 | 0.000 | 5 | the file's first samples | no |
| b29 | 5.115 | 5 | the file's last samples | no |
| b33 | 5.435 | 5 | the file's last samples | no |
| b35 | 8.955 | 5 | the file's last samples | no |
| b37 | 3.275 | 5 | the file's last samples | no |
| b40a | 6.235 | 5 | the file's last samples | no |
| b42 | 1.015 | 25 | the file's last samples | no |
| b43 | 7.835 | 5 | a lone click | no |
| o13a | 0.000 | 30 | the file's first samples | no |
| b46a | 1.995 | 5 | the file's last samples | no |

## Every take

Lead and tail: the silence the service gave before the first sound and after the last. Fill: silence added to make up the 0.02 s pad. Placed: word starts set by a silence, of the line's words. Take lag: this take's own median of (aligned start - the sound's start) at those words (the scratch voices: about 40 ms). Voiced: the mean level of the voiced frames after the gain.

| Line | Host | Source (s) | Lead | Tail | Fill in/out | Take (s) | Scratch (s) | Ratio | Words a minute | LUFS in | Gain (dB) | Peak | Voiced (dBFS) | Placed | Take lag (ms) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| b1 | Merc | 3.52 | 0.04 | 0.16 | 0/0 ms | 3.36 | 3.17 | 1.06 | 161 | -15.9 | -6.9 | 0.40 | -22.3 | 3/9 | 60 |  |
| o1 | Tavi | 3.68 | 0.00 | 0.00 | 20/20 ms | 3.72 | 3.54 | 1.05 | 145 | -18.0 | -4.8 | 0.51 | -22.3 | 5/9 | 60 |  |
| b2 | Merc | 9.36 | 0.00 | 0.22 | 20/0 ms | 9.18 | 8.24 | 1.11 | 150 | -16.7 | -6.1 | 0.42 | -22.2 | 7/23 | 70 |  |
| b3 | Merc | 1.92 | 0.02 | 0.14 | 0/0 ms | 1.80 | 1.63 | 1.11 | 133 | -15.7 | -7.1 | 0.41 | -22.1 | 1/4 | 40 |  |
| o2 | Tavi | 5.68 | 0.00 | 0.00 | 20/20 ms | 5.72 | 5.95 | 0.96 | 178 | -16.3 | -6.5 | 0.41 | -22.5 | 6/17 | 35 |  |
| b3a | Merc | 2.64 | 0.04 | 0.04 | 0/0 ms | 2.60 | 2.31 | 1.13 | 162 | -18.8 | -4.0 | 0.47 | -22.4 | 2/7 | 60 |  |
| b4 | Merc | 9.36 | 0.06 | 0.17 | 0/0 ms | 9.17 | 8.87 | 1.03 | 170 | -16.9 | -5.9 | 0.42 | -22.2 | 8/26 | 40 |  |
| b4a | Merc | 4.48 | 0.04 | 0.16 | 0/0 ms | 4.32 | 3.76 | 1.15 | 139 | -16.5 | -6.3 | 0.44 | -22.0 | 4/10 | 60 |  |
| b5 | Merc | 9.12 | 0.07 | 0.19 | 0/0 ms | 8.90 | 5.55 | 1.60 | 115 | -17.1 | -5.7 | 0.36 | -22.3 | 10/17 | 90 |  |
| b5a | Merc | 6.88 | 0.00 | 0.17 | 20/0 ms | 6.75 | 4.35 | 1.55 | 80 | -16.7 | -6.1 | 0.46 | -21.8 | 6/9 | 97 |  |
| o4 | Tavi | 1.68 | 0.00 | 0.00 | 20/20 ms | 1.72 | 1.61 | 1.07 | 174 | -18.0 | -4.8 | 0.44 | -22.5 | 3/5 | 100 |  |
| b6 | Merc | 9.76 | 0.04 | 2.12 | 0/0 ms | 7.63 | 7.84 | 0.97 | 141 | -15.3 | -7.5 | 0.35 | -22.4 | 6/18 | 38 |  |
| b7 | Merc | 3.04 | 0.03 | 0.15 | 0/0 ms | 2.90 | 3.13 | 0.93 | 166 | -16.2 | -6.6 | 0.40 | -22.6 | 3/8 | 30 |  |
| b8 | Merc | 8.72 | 0.00 | 0.20 | 20/0 ms | 8.56 | 7.64 | 1.12 | 140 | -16.5 | -6.3 | 0.42 | -22.3 | 10/20 | 87 |  |
| o5 | Tavi | 6.40 | 0.00 | 0.00 | 20/20 ms | 6.44 | 6.28 | 1.03 | 177 | -16.9 | -5.9 | 0.48 | -22.1 | 8/19 | 30 |  |
| b9 | Merc | 4.56 | 0.07 | 0.17 | 0/0 ms | 4.37 | 3.84 | 1.14 | 137 | -15.9 | -6.9 | 0.39 | -22.6 | 4/10 | 27 |  |
| o6 | Tavi | 2.24 | 0.14 | 0.00 | 0/20 ms | 2.15 | 2.33 | 0.92 | 196 | -16.0 | -6.8 | 0.34 | -23.3 | 2/7 | 12 |  |
| b10 | Merc | 7.60 | 0.04 | 0.18 | 0/0 ms | 7.42 | 7.07 | 1.05 | 129 | -16.2 | -6.6 | 0.38 | -22.5 | 6/16 | 55 |  |
| b11 | Merc | 5.28 | 0.04 | 0.21 | 0/0 ms | 5.07 | 4.67 | 1.08 | 166 | -16.9 | -5.9 | 0.38 | -22.4 | 4/14 | 12 |  |
| b12 | Merc | 7.84 | 0.00 | 0.00 | 20/20 ms | 7.88 | 6.58 | 1.20 | 129 | -16.8 | -6.0 | 0.43 | -22.1 | 7/17 | 30 |  |
| b13 | Merc | 3.52 | 0.05 | 0.11 | 0/0 ms | 3.40 | 3.06 | 1.11 | 159 | -17.3 | -5.5 | 0.42 | -21.8 | 4/9 | 55 |  |
| b14 | Merc | 3.60 | 0.06 | 0.18 | 0/0 ms | 3.40 | 2.67 | 1.27 | 124 | -16.7 | -6.1 | 0.39 | -22.0 | 4/7 | 93 |  |
| b15 | Merc | 8.32 | 0.05 | 0.10 | 0/0 ms | 8.21 | 7.42 | 1.11 | 146 | -17.6 | -5.2 | 0.41 | -21.8 | 9/20 | 85 |  |
| o7 | Tavi | 6.08 | 0.04 | 0.00 | 0/20 ms | 6.08 | 5.34 | 1.14 | 138 | -16.4 | -6.4 | 0.46 | -22.3 | 9/14 | 35 |  |
| b16 | Merc | 5.60 | 0.06 | 0.19 | 0/0 ms | 5.39 | 5.52 | 0.98 | 145 | -17.8 | -5.0 | 0.42 | -22.2 | 5/13 | 40 |  |
| b16a | Merc | 6.32 | 0.04 | 0.00 | 0/20 ms | 6.33 | 5.61 | 1.13 | 161 | -16.1 | -6.7 | 0.36 | -22.6 | 5/17 | 65 |  |
| b17 | Merc | 10.16 | 0.09 | 0.14 | 0/0 ms | 9.97 | 10.14 | 0.98 | 138 | -16.5 | -6.3 | 0.44 | -22.5 | 6/23 | 60 |  |
| b18 | Merc | 5.92 | 0.06 | 0.00 | 0/20 ms | 5.91 | 5.45 | 1.08 | 122 | -16.9 | -5.9 | 0.35 | -22.1 | 5/12 | 45 |  |
| o8 | Tavi | 5.84 | 0.05 | 0.00 | 0/20 ms | 5.83 | 5.37 | 1.09 | 134 | -18.4 | -4.4 | 0.52 | -22.5 | 8/13 | 18 |  |
| b19 | Merc | 7.60 | 0.04 | 0.05 | 0/0 ms | 7.55 | 6.84 | 1.10 | 151 | -16.0 | -6.8 | 0.42 | -22.6 | 4/19 | 37 |  |
| o9 | Tavi | 3.68 | 0.00 | 0.01 | 20/5 ms | 3.71 | 4.00 | 0.93 | 178 | -16.5 | -6.3 | 0.38 | -22.0 | 5/11 | 30 |  |
| b20 | Merc | 8.88 | 0.07 | 0.10 | 0/0 ms | 8.75 | 8.86 | 0.99 | 151 | -16.8 | -6.0 | 0.43 | -22.5 | 10/22 | 62 |  |
| b21 | Merc | 3.76 | 0.00 | 0.17 | 20/0 ms | 3.63 | 3.79 | 0.96 | 165 | -17.3 | -5.5 | 0.49 | -22.1 | 4/10 | 45 |  |
| b22 | Merc | 5.28 | 0.05 | 0.00 | 0/20 ms | 5.27 | 5.58 | 0.94 | 159 | -18.0 | -4.8 | 0.42 | -22.5 | 6/14 | 53 |  |
| b23 | Merc | 2.96 | 0.07 | 0.00 | 0/20 ms | 2.94 | 3.04 | 0.97 | 164 | -16.6 | -6.2 | 0.38 | -22.3 | 2/8 | 30 |  |
| o10 | Tavi | 8.16 | 0.00 | 0.00 | 20/20 ms | 8.20 | 8.06 | 1.02 | 154 | -17.7 | -5.1 | 0.48 | -22.1 | 9/21 | 60 |  |
| b25 | Merc | 8.40 | 0.06 | 0.13 | 0/0 ms | 8.25 | 8.77 | 0.94 | 175 | -16.3 | -6.5 | 0.40 | -22.4 | 10/24 | 40 |  |
| b26 | Merc | 5.60 | 0.10 | -0.00 | 0/20 ms | 5.54 | 5.87 | 0.94 | 184 | -16.6 | -6.2 | 0.41 | -22.4 | 5/17 | 25 |  |
| o11 | Tavi | 2.00 | 0.07 | 0.04 | 0/0 ms | 1.94 | 1.99 | 0.97 | 155 | -20.3 | -2.5 | 0.43 | -22.8 | 1/5 | -5 |  |
| b27 | Merc | 15.20 | 0.04 | 0.05 | 0/0 ms | 15.15 | 10.87 | 1.39 | 99 | -16.5 | -6.3 | 0.42 | -22.1 | 14/25 | 45 |  |
| b28 | Merc | 3.44 | 0.00 | 0.14 | 20/0 ms | 3.33 | 2.72 | 1.23 | 126 | -17.9 | -4.9 | 0.46 | -22.3 | 3/7 | 45 |  |
| o12 | Tavi | 3.28 | 0.04 | -0.00 | 0/20 ms | 3.28 | 3.54 | 0.93 | 183 | -17.5 | -5.3 | 0.45 | -22.7 | 3/10 | 30 |  |
| b29 | Merc | 5.12 | 0.08 | 0.17 | 0/0 ms | 4.91 | 4.46 | 1.10 | 135 | -17.0 | -5.8 | 0.42 | -21.9 | 6/11 | 38 |  |
| b30 | Merc | 6.32 | 0.08 | 0.19 | 0/0 ms | 6.09 | 5.58 | 1.09 | 148 | -15.9 | -6.9 | 0.35 | -22.3 | 5/15 | 55 |  |
| o12a | Tavi | 0.96 | 0.00 | 0.04 | 20/0 ms | 0.96 | 0.84 | 1.14 | 62 | -12.5 | -10.3 | 0.28 | -25.0 | 1/1 | 140 |  |
| b31 | Merc | 8.08 | 0.06 | 0.14 | 0/0 ms | 7.92 | 7.21 | 1.10 | 121 | -16.5 | -6.3 | 0.41 | -22.1 | 10/16 | 70 |  |
| b32 | Merc | 5.60 | 0.08 | 0.20 | 0/0 ms | 5.37 | 4.44 | 1.21 | 112 | -16.3 | -6.5 | 0.42 | -22.2 | 5/10 | 50 |  |
| b33 | Merc | 5.44 | 0.05 | 0.19 | 0/0 ms | 5.24 | 4.67 | 1.12 | 126 | -16.7 | -6.1 | 0.45 | -22.2 | 5/11 | 40 |  |
| b34 | Merc | 4.32 | 0.00 | 0.15 | 20/0 ms | 4.21 | 3.87 | 1.09 | 114 | -16.1 | -6.7 | 0.42 | -22.2 | 5/8 | 55 |  |
| b35 | Merc | 8.96 | 0.04 | 0.14 | 0/0 ms | 8.81 | 7.12 | 1.24 | 136 | -15.5 | -7.3 | 0.38 | -21.7 | 10/20 | 68 |  |
| b36 | Merc | 2.24 | 0.00 | 0.17 | 20/0 ms | 2.12 | 2.23 | 0.95 | 142 | -15.5 | -7.3 | 0.35 | -22.9 | 1/5 | 100 |  |
| b37 | Merc | 3.28 | 0.00 | 0.15 | 20/0 ms | 3.17 | 3.52 | 0.90 | 114 | -15.4 | -7.4 | 0.34 | -22.7 | 2/6 | 87 |  |
| b38 | Merc | 4.88 | 0.05 | 0.00 | 0/20 ms | 4.87 | 4.84 | 1.01 | 185 | -16.8 | -6.0 | 0.38 | -22.2 | 5/15 | 20 |  |
| b39 | Merc | 14.48 | 0.04 | 0.20 | 0/0 ms | 14.28 | 12.77 | 1.12 | 126 | -17.0 | -5.8 | 0.46 | -22.1 | 11/30 | 35 |  |
| b40 | Merc | 6.00 | 0.05 | 0.14 | 0/0 ms | 5.85 | 6.14 | 0.95 | 154 | -16.2 | -6.6 | 0.38 | -22.3 | 5/15 | 50 |  |
| b40a | Merc | 6.24 | 0.04 | 0.20 | 0/0 ms | 6.04 | 4.47 | 1.35 | 99 | -18.0 | -4.8 | 0.43 | -22.0 | 4/10 | 58 |  |
| b41 | Merc | 3.92 | 0.03 | 0.17 | 0/0 ms | 3.75 | 3.65 | 1.03 | 112 | -16.0 | -6.8 | 0.40 | -22.4 | 3/7 | 20 |  |
| b42 | Merc | 1.04 | 0.04 | 0.17 | 0/0 ms | 0.88 | 0.91 | 0.97 | 136 | -17.9 | -4.9 | 0.42 | -22.5 | 2/2 | 47 |  |
| b43 | Merc | 7.84 | 0.00 | 2.29 | 20/0 ms | 5.59 | 4.84 | 1.15 | 150 | -16.7 | -6.1 | 0.36 | -22.5 | 4/14 | 65 |  |
| b44 | Merc | 4.16 | 0.09 | 0.09 | 0/0 ms | 4.02 | 3.56 | 1.13 | 134 | -16.6 | -6.2 | 0.40 | -22.0 | 4/9 | 23 |  |
| b45 | Merc | 5.20 | 0.04 | 0.10 | 0/0 ms | 5.10 | 4.23 | 1.21 | 153 | -18.1 | -4.7 | 0.50 | -21.9 | 6/13 | 53 |  |
| o13a | Tavi | 0.88 | 0.09 | 0.00 | 0/20 ms | 0.83 | 0.83 | 1.00 | 144 | -21.6 | -1.2 | 0.33 | -22.8 | 1/2 | 115 |  |
| b46 | Merc | 5.04 | 0.04 | 0.00 | 0/20 ms | 5.04 | 4.41 | 1.15 | 119 | -16.5 | -6.3 | 0.36 | -22.1 | 6/10 | 55 |  |
| b46a | Merc | 2.00 | 0.06 | 0.21 | 0/0 ms | 1.77 | 1.86 | 0.95 | 136 | -19.2 | -3.6 | 0.45 | -21.5 | 3/4 | 50 |  |
| b47 | Merc | 5.92 | 0.02 | 0.00 | 0/20 ms | 5.94 | 6.70 | 0.89 | 162 | -16.4 | -6.4 | 0.42 | -22.2 | 5/16 | 10 |  |
| b48 | Merc | 7.52 | 0.09 | 0.10 | 0/0 ms | 7.38 | 6.63 | 1.11 | 130 | -16.0 | -6.8 | 0.43 | -21.9 | 7/16 | 10 |  |
| b49 | Merc | 4.56 | 0.00 | -0.00 | 20/20 ms | 4.60 | 3.41 | 1.35 | 91 | -17.7 | -5.1 | 0.47 | -22.2 | 6/7 | 32 |  |
| b50 | Merc | 9.28 | 0.03 | 0.09 | 0/0 ms | 9.21 | 9.85 | 0.93 | 130 | -16.0 | -6.8 | 0.39 | -22.4 | 8/20 | 75 |  |
| b51 | Merc | 5.20 | 0.00 | 0.22 | 20/0 ms | 5.02 | 3.95 | 1.27 | 131 | -16.4 | -6.4 | 0.35 | -22.5 | 5/11 | 80 |  |
| b52 | Merc | 0.72 | 0.00 | 0.02 | 20/0 ms | 0.74 | 1.04 | 0.71 | 162 | -18.1 | -4.7 | 0.50 | -23.1 | 1/2 | 80 |  |
| b53 | Merc | 3.12 | 0.06 | 0.17 | 0/0 ms | 2.94 | 2.90 | 1.01 | 163 | -15.6 | -7.2 | 0.38 | -22.4 | 2/8 | 48 |  |
| o14 | Tavi | 4.00 | 0.02 | 0.02 | 0/0 ms | 4.00 | 3.96 | 1.01 | 165 | -17.1 | -5.7 | 0.42 | -22.2 | 3/11 | 50 |  |
