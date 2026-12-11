# Lesson 6, "Intervals: the distance between notes": delivery

4 December. The final run is LEAD-ANSWERS 148 and the brief's Parts A and B; its notes are in
`lab/final-run/NOTES.md` and its decisions in `tools/CHANGES.md` ("3 December, the final run").

## The files

| What | Path | Details |
| --- | --- | --- |
| The film | `renders/film-final-60.mp4` | 562.117 s (9:22.12), 1920x1080, 60 fps, 33,727 frames, H.264, AAC at 48 kHz stereo, 182 MB |
| The music-only version | `renders/film-final-60-music-only.mp4` | the same picture with `assets/audio/music-only.wav` muxed on: the bed, the room tone and the stings, no voice and none of the effects. Muxed onto the one joined picture, not rendered a second time. |
| Contact sheet, one frame every 2 s | `renders/film-final-60-contact-2s.jpg` | 1920x4896, each frame stamped with its time |
| Contact sheet, one frame every 6 s (for the owner) | `renders/film-final-60-contact-6s-small.jpg` | 1920x1080, 288 KB |
| The measure's sheets | `review/final-measure/sheet-01.jpg` to `sheet-12.jpg` | one frame every 2 s, larger |
| A frame from every scene | `review/final-film/scene-*.png` | 14 full-size frames, the frame number in each name |
| Frame 0 and the last frame | `review/final-measure/frame-0.png`, `frame-last.png` | the finished cold open; the end card |
| Captions | `captions/lesson-06.en.srt`, `captions/lesson-06.en.vtt` | 139 cues, regenerated on the final clock (3 December) |
| Chapters | `captions/chapters.json` | 12 chapters: 0:00 "One tune, every note moved", 0:55 "From Lesson 4", 1:19 "The shape of a tune", 1:59 "How far: intervals", 2:57 "Slide the whole tune", 4:00 "Is it the ups and downs?", 5:07 "Names for the distances", 6:15 "Sing it", 6:47 "Your turn", 7:49 "Quick check", 8:35 "Practise it", 9:05 "Next time" |
| The hosts' passes sheet | `merc/review/contact-sheet.png` | the final passes at 60 fps on the final clock; their check is `merc/review/verify.md` |

## Licences

- **Music and effects.** Everything you hear apart from the voices is generated in code by
  `tools/mix.py`: the bed and the room tone, every sung note and example, the ticks, whooshes,
  landings and chimes. No music or sound was downloaded or licensed.
- **Fonts**, all under the SIL Open Font License 1.1, with their licence texts in `assets/fonts/`:
  Inter (`OFL-Inter.txt`), Outfit (`OFL-Outfit.txt`), Instrument Serif
  (`OFL-InstrumentSerif.txt`), JetBrains Mono (`OFL-JetBrainsMono.txt`) and Noto Music
  (`OFL-NotoMusic.txt`). They appear in the film only as rendered pixels.
- **Brand.** The MercuryPitch mark and lockup are the product's own.
- **The hosts.** Merc and Tavi are rendered from the project's own Three.js character
  (`tools/merc-pass.mjs`). No image or video model was used.

## The voice generation ledger

- **Who and how.** The owner's two ElevenLabs voices: Merc is "Merc V1 Gentle Whimsical D2" and
  Tavi is "Tavi - Orange Merc (recreated)". The model was Eleven v3 (`eleven_v3`). Each line had
  one take, and its prompt was the line's text from `script.json`. No generation was repeated.
- **The counts.** 72 takes, Merc 58 lines and Tavi 14, 4,789 credits in all:
  - 66 takes on 28 November, flow `7EY16QvGRpxvJAqAZuQ3`, voices `B4fBPRmasEsTgd6YlSok` (Merc)
    and `nIlUZMilnuQseg9riG4H` (Tavi): 4,349 credits. The account reached its credit quota before
    the last six.
  - Six takes on 3 December (b48, b49, b50, b51, b53, o14), flow `6dCDMBgOn9xuQpzkQprF`, in the
    account's other workspace (`73756a1b`), with copies of the same two voices made there: Merc
    `Ivp5Jej5rXt8Jl5NLW1B` and Tavi `XYny48LKIm88HHO5LW6u`: 440 credits.
  - Eight earlier rows for those six ids are refusals that were never charged.
- **One check, not a generation.** b49 was read once by ElevenLabs Speech to Text (Scribe) on
  3 December, in the same flow, for 0 credits (`voice-takes/b49-scribe.json`).
- **The record.** `voice-takes/ledger.jsonl` has one row per call (line, flow, node, session,
  credits, and for the six, `voice_id` and `workspace`); each id's last row is its take. The import
  is in `voice-takes/IMPORT.md` and the decisions in `voice-takes/DECISIONS.md`.
- **Nothing generated in this run.** The final run itself called no voice, music, image or video
  service.

## What was measured

All on `renders/film-final-60.mp4` unless named.

- **b49, two checks.** The words check (`voice-takes/ASR.md`) hears "Free: mercurypitch dot com
  slash pitch training" as "three mercury pitch god come slash pitch training" (the line's support
  -0.39, the sixth lowest). Scribe heard the take exactly, "Free: mercurypitch dot com slash
  pitch training.", with word times through 4.56 s of the 4.60 s take. The take stands; there was
  no retake.
- **`hyperframes check`** before the pieces: 0 errors and the 24 standing warnings (the hosts'
  reflection tags read as duplicate media). Runtime and motion clean, layout 0 issues across 9
  samples, contrast 94 of 94 at WCAG AA. Each of the 19 pieces linted with 0 errors.
- **S1 to S11 unchanged.** Nothing before 469.24 s moved with the six takes, and
  `lab/final-run/prove-shots.py` proved the hosts' shots there give the same frames.
- **The hosts' passes** (`merc/review/verify.md`): 6 jobs, 11,162 frames; 26 chunks, 22 of 22
  joins and 14 of 14 tags clean. One finding: Tavi holds 4 identical frames (67 ms) at 548.383 s
  in S13, in her `listen` state. It is the slow turn of her lean in that pass, not the retired
  stopgap; at 60 fps it is 2 frames at 30 fps, under the rule's 3, and needs nothing.
- **S12 to S14, the scenes the six re-timed.** Probes 65 of 65, 18 of 18 and 13 of 13 (two S12 rows
  re-keyed to the final clock). Clearance 0 failures after one fix: S12's "+7" came 10.4 px from
  the upper line's leap at scene 14.500 s, and now drifts 4 px aside as it leaves. Contrast 69 of
  69 and 61 of 61 (S12), 18 of 18 (S13), 12 of 12 (S14). Seek order clean in S13 and S14; in S12
  a seek to 14.6 s then back to 14.30 s draws "the intervals" 0.35 px higher, which a forward
  render never does.
- **Frames.** 33,727 frames from 19 pieces. Frame 0 against the root's snapshot: mean luma change
  1.41, 0.002 % of pixels over 24. At the 18 joins (`review/final-film/joins.md`,
  `joins-motion.md`): no join repeats or skips a frame. Each piece is one group of pictures, so
  every join is a key frame, and each carries a one-frame step of a level or two as the encoder
  re-codes the picture. The largest is at 450.000 s (join 15), on the edges of S11's static safety
  text.
- **Holds** (`review/final-measure/summary.md`; by scene in `review/final-film/holds-by-scene.md`):
  12.4 s inside the film, 0.7 per 30 s. The longest are 0.4 s, at 460.70 s (S11) and 516.60 s
  (S12). There is no final hold. Every scene is under 1.0 per 30 s except S14, the end card, at
  1.9 (0.4 s in 6.2 s).
- **Single-frame events.** 93, all small: the largest changes 1.4 % of pixels (460.28 s, S11).
- **Cuts** (`review/final-film/cuts/cuts.md`): at all 13 scene cuts the frame outside the hosts
  changes no more than it did one frame earlier, and the hosts' own step at each cut is within
  the steps either side. The two matched cuts (S2 into S3, the bead; S11 into S12, the guide's
  empty rows) land in place.
- **Sync** (`review/final-film/sync/film-final-60.md`): 117 lights, 117 found; light less sound
  -32.0 to +6.3 ms, median +1.2 ms; none over 33 ms.
- **Loudness.** -16.0 LUFS integrated, loudness range 5.1 LU, true peak -2.7 dBTP. The
  music-only version reads -30.4 LUFS.
- **Memory and time.** 19 pieces, each a fresh process with one browser: 5,528 s of rendering, at
  most 10.2 GiB in use.

## What a person should still watch or listen to

- **The whole film once, end to end, at 60 fps with sound.** No critic has seen this render: it
  was measured, not reviewed.
- **The six new takes, by ear**, from 469.24 s on: b48, b49, b50, b51, b53 and o14. They were made
  with copies of the voices in another workspace; listen that each sounds like the same host as
  the lines around it. b49 ("Free: mercurypitch dot com slash pitch training") stays on the list
  like every line, though Scribe heard it exactly.
- **The rest of the voices, by ear.** The import found 33 take edges where the voice was still
  sounding at the cut (`voice-takes/IMPORT.md`), and the words check lists 12 lines to hear first
  (`voice-takes/ASR.md`: o1, o2, o4, o5, o7, o9, o10, b35, b42, b43, o13a, b47).
- **The hosts at the end, in motion.** S13 without its stopgap (545.9 to 555.9 s), Tavi's short
  still at 548.38 s, and Tavi's hop into the end card in S14 (555.9 to 562.1 s).
- **S12's "+7" as it leaves**, at about 483.7 s: it now drifts 4 px aside.
- **Join 15 at 450.0 s**, at full size: the static safety text sharpens by a hair on the key
  frame.
- **The long low-motion runs** in `review/final-measure/summary.md`: 243.5 s for 18.5 s (S8),
  197.7 s for 14.3 s (S7), 288.5 s for 13.9 s (S8), 345.1 s for 10.1 s (S9), 518.9 s for 9.9 s
  and 532.0 s for 9.4 s (S12). Most are a small element moving, which the mean hides.
- **S14, the end card**, holds more than the rest (1.9 per 30 s).
