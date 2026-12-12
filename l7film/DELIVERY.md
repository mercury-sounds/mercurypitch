# Lesson 7, "Slides, sirens and your range": delivery

12 December. The final run is the brief `briefs/l7-final-run.md` (Parts A, B and C) with the director's calls
LEAD-ANSWERS 183 to 187; its notes are in `lab/final-run/NOTES.md` and its decisions in `tools/CHANGES.md` ("11
December, the final run" and "12 December, LEAD-ANSWERS 187"). Two critic rounds watched the drafts (F-01 on
film-draft-01, F-02 on film-draft-02, both ONE MORE PASS, in `review/critic-F-01/` and `review/critic-F-02/`); by the
owner's rule there is no third. The final carries F-02's two fixes the lead called (187.1 and 187.2) and was checked
by measurement, not by a critic.

## The files

| What | Path | Details |
| --- | --- | --- |
| The film | `renders/film-final-60.mp4` | 560.900 s (9:20.90), 1920x1080, 60 fps, 33,654 frames, H.264 High, AAC 192 kb/s at 48 kHz stereo, 189,697,402 bytes (181 MiB). The sound sits 800 samples (one frame) later than `assets/audio/full.wav` (see the sync note below). sha256 `1133e3f4032877631d2f06e83f0fda407cce2a591caaace13206f11b13637e4f` |
| The music-only version | `renders/film-final-60-music-only.mp4` | the same picture with `assets/audio/music-only.wav` muxed on with the same 800-sample delay: the bed, the room tone and the stings; no voice, no sung examples, no whooshes. Muxed onto the one joined picture, not rendered a second time. 560.900 s. sha256 `4c59926cbbcde3522be1e965846575274678e289989b7ddd4999803072833fed` |
| Contact sheet, one frame every 2 s | `renders/film-final-60-contact-2s.jpg` | 1920x4896, each frame stamped with its time (also in `review/final-film/`) |
| Contact sheet, one frame every 6 s (for the owner) | `renders/film-final-60-contact-6s-small.jpg` | 1920x1080, 269 KB (also in `review/final-film/`) |
| The measure's sheets | `review/final-measure/sheet-01.jpg` to `sheet-12.jpg` | one frame every 2 s, larger; the measure itself is `review/final-measure/summary.md` |
| A frame from every scene | `review/final-film/scene-*.png` | 14 full-size frames, the frame number in each name |
| Frame 0 and the last frame | `review/final-measure/frame-0.png`, `frame-last.png` | the finished cold open (Lesson 6's last frame); the end card |
| S11's question, from the film | `review/final-film/fixB/` | the frames at 415.30, 415.45, 415.60 and 416.00 s and a sheet of the four |
| Captions | `captions/lesson-07.en.srt`, `captions/lesson-07.en.vtt` | 142 cues, 20 of them sound descriptions, regenerated on the final clock (12 December; the same bytes as 11 December's, as the clock did not move) |
| Chapters | `captions/chapters.json` | 12 chapters: 0:00 "How much of two octaves?", 1:02 "From Lesson 3", 1:16 "What a siren does", 1:50 "Lip trills and 'ng'", 2:51 "How many notes?", 3:16 "Why the middle?", 4:22 "Voice types", 5:14 "Sing it", 5:50 "Your turn", 7:41 "Quick check", 8:22 "Practise it", 9:02 "Next time" |
| The hosts' passes sheet | `merc/review/contact-sheet.png` | the final passes at 60 fps; their check is `merc/review/verify.md`, their table `merc/PASSES.md` |
| The ledger | `LEDGER.md` | the final run's rounds, with the two deleted drafts' sha256 |

## Licences

- **Music and effects.** Everything you hear apart from the voices is generated in code by `tools/mix.py`: the bed
  (Lesson 2's pad on E) and the room tone, every sung example (the app's own "ooh", "ng", lip trill and soft tone, from
  the page's sound code), the whooshes, the stings and Lesson 1's chimes. No music or sound was downloaded or licensed.
- **Fonts**, all under the SIL Open Font License 1.1, with their licence texts in `assets/fonts/`: Inter
  (`OFL-Inter.txt`), Outfit (`OFL-Outfit.txt`), Instrument Serif (`OFL-InstrumentSerif.txt`), JetBrains Mono
  (`OFL-JetBrainsMono.txt`) and Noto Music (`OFL-NotoMusic.txt`). They appear in the film only as rendered pixels.
- **Brand.** The MercuryPitch mark and lockup (`assets/brand/`) are the product's own.
- **The hosts.** Merc and Tavi are rendered from the project's own Three.js character (`tools/merc-pass.mjs`). No
  image or video model was used.

## The voice generation ledger

- **Who and how.** The owner's two ElevenLabs voices: Merc is "Merc V1 Gentle Whimsical D2" (`Ivp5Jej5rXt8Jl5NLW1B`)
  and Tavi is "Tavi - Orange Merc (recreated)" (`XYny48LKIm88HHO5LW6u`). The model was Eleven v3 (`eleven_v3`). One
  take per line, its prompt the line's text from `script.json`, `generations_count` 1, in one flow
  (`YmvpZYopfZwUxvEpeF4Q`, "Find Your Pitch, Lesson 7 final voices"), on 11 December.
- **The counts.** 79 lines (Merc 58, Tavi 21), 79 takes, none errored, none repeated: 2,806 credits. Then one retake,
  b54 "Next time.", which the director authorised (LEAD-ANSWERS 181) because the service cut the first take at both
  edges: 5 credits. 80 calls and 2,811 credits in all (Merc 2,404, Tavi 407). The first take of b54 is kept as
  `voice-takes/takes/b54.take1.mp3`; the film uses the retake.
- **The record.** `voice-takes/ledger.jsonl` has one row per call (line, host, flow, node, session, credits; row 80 is
  b54's retake, marked). The generation report is `voice-takes/report.md`, the import `voice-takes/IMPORT.md` and its
  decisions `voice-takes/DECISIONS.md`; the words check is `voice-takes/ASR.md`.
- **Nothing generated in this run.** The final run itself called no voice, music, image or video service.

## What was measured

All on `renders/film-final-60.mp4` unless named. The run's log is `tools/CHANGES.md`; the notes and every
check's output are under `lab/final-run/`.

- **The two fixes the lead called (LEAD-ANSWERS 187.1 and 187.2).**
  - *Fix A, no listening wink from 316.765 to 512.330 s and on b51.* `NO_WINK` in `tools/merc-shots.py` now covers
    both hosts through that stretch: Tavi idles through every Merc line in it and b51, Merc through o13a to o13d and
    o14. Nine of the hosts' pass chunks changed (Merc's S11 to S14, Tavi's S10 to S14) and were rendered again. The
    eye measure (`lab/final-run/eyes.py`, every frame; `lab/final-run/eyes-187/`, old chunks against new) finds 0 held
    one-eyed runs on either host in the stretch and on b51 (17 before: Tavi 1 in S10, 3 in S11, 7 in S12 and 1 on b51;
    Merc 4 in S11, o13a to o13d, and 1 in S12). The only short one-eyed runs left there are a blink's edges and Merc's
    hops before b53 (501.35 and 502.00 s, 0.15 and 0.17 s), where his turn hides an eye. `nowink-blinks.py`: 0 of 34
    lines with a listen, more than one blink or a blink over 0.25 s, and every line's speaker talks (`sing`) through
    it. The tags: 56, 0 stale, 0 problems. Outside the stretch the trait stays; two `listen` starts there moved with
    the blinks planned beside them (b50 from 512.930 to 513.105 s, b52 from 534.285 to 534.205 s), and one cue on b40
    (449.37 s) steps Tavi's idle breath 0.9 %.
  - *Fix B, "How did that feel?" on "How".* The question fades in from 415.30 s and is whole by 415.60 s ("How" is
    415.435 on the timeline, 415.45 in the film's sound). The leaving hill fades over the pull's first 0.6 s (414.815
    to 415.415, eased out); the care card is gone by 415.40 s. Three changes the call did not name were needed: the
    tag ("ng" and its sample, which ride the pull) leaves over 0.2 s instead of 0.3 s, so it is gone before the
    question's first frame (clearance had read 2 failures at 415.331 s); the hill's fade eases out, so no trace of it
    crosses "feel?" (a linear fade left 6 to 19 % of its ink there for five frames, 415.31 to 415.38 s); and "Your siren" fades over 0.6 s
    instead of 0.3 s, so the frame keeps moving inside "feel?" (it had added 0.3 s of holds). The question is HUD
    type and stands in one place on every frame of the pull: it does not smear. Checks on S11 (60 fps clip,
    `lab/final-run/checks-187/s11-your-turn/`): clearance 0 failures over 6,692 frames; contrast 58 of 58 and 49 of 49,
    0 findings; masked holds 19.9 s (draft-02's 19.9); measure.py 1.4 s inside the scene, longest 0.3 s; the seek rule
    at S11's four piece starts 0 px. The board's rule against a label landing inside a short camera move is waived
    for this one label by the lead; STORYBOARD and the board's data still land it on "feel?".
- **Which pieces were rendered again.** `lab/final-run/pieces-stale.py` hashed every scene file, pass, the root and
  the kit against each piece's record: pieces 10 to 18 (300.0 to 560.9 s) differed (10 by Tavi's S10 chunk; 11 to 15
  by S11 and its chunks; 15 to 18 by the S12 chunks; 18 also by S13 and S14's); pieces 0 to 9 matched and were kept
  from draft-02. The audio did not change (both WAVs' sha256 as draft-02's). `hyperframes check` before them: 0
  errors and the 25 standing warnings; each piece linted with 0 errors. 9 pieces, 02:36 to 03:07 UTC, 157 to 209 s of
  frames each, at most 8.4 GiB in use; no extract-cache entry added. After them every record matches.
- **The hosts' passes** (`merc/review/verify.md`): 28 files, 66,994 frames; 1 problem, the standing one of Part A
  (Merc's S9 chunk, decoded frame 12686 against rendered 12685: coding noise; that chunk did not change). The joins:
  24 of 24 chunk boundaries join.
- **Frames.** 33,654 frames from 19 pieces. Frame 0 is draft-01's frame 0 to the pixel (Lesson 6's last frame, as
  called); against the root's snapshot, mean luma change 1.38, 0.018 % of pixels over 24.
- **The joins** (`review/final-film/joins.md`, `joins-motion.md`): no join repeats or skips a frame. Every join is a
  key frame and carries a small step as the encoder re-codes the picture. Joins 1 to 10 read as draft-02's. The most
  changed pixels at a join is 17,402 at join 5 (150.0 s, S6's thin siren strokes), as draft-02. Join 16 (480.0 s)
  now falls in a near-still stretch, so its step (mean 0.228) is 35.7 times the steps around it, though the step
  itself is no larger than draft-01's there (0.251): across the join the picture reads 48.4 dB PSNR, against 57.1 to
  60.2 dB for the frame pairs either side (join 5: 42.3 dB across, 43.9 to 44.6 dB either side, as the lead read it
  on draft-02).
- **Holds** (`review/final-measure/summary.md`): 5.5 s inside the film, 0.3 per 30 s; the longest 0.4 s, at 443.60 s
  (S11). No final hold. As draft-02 in total; in S11 and S12 a few 0.1 s samples moved with the hosts.
- **Single-frame events.** 107 (23 pops), all small: the largest changes 0.59 % of pixels (171.70 s, a jump).
- **Cuts** (`review/final-film/cuts/cuts.md`): the 13 as draft-02's. The matched cut S11 into S12 carries the guide's
  25 lines in place (shift 0, 0) and the noticing line and its answer.
- **Sync, loudness and length:** below, under the sync note. -16.0 LUFS integrated, loudness range 4.3 LU, true peak
  -2.8 dBTP; the music-only version -30.6 LUFS. Both films 560.900 s.
- **Captions.** 142 cues, longest line 42 characters, at most 20 characters a second. Two cues are shorter than the
  limit: "MERC: Yes." (0.78 s at 151.15 s) and "MERC: Right." (0.73 s at 250.06 s). The cues are timed to the WAVs,
  so they run 16.7 ms ahead of the films' sound; they were not shifted.

## Notes the director asked to carry here

- **S3's first frame (LEAD-ANSWERS 183.3).** The landing drops leave a trace on S3's first frame (52.317 s) and are
  gone by 52.333 s: the floor carrying across the cut, for one frame. Ending them sooner would move the leap 0.25 s,
  which moves a board time, so it stands.
- **Erratum (LEAD-ANSWERS 183.4), no re-run.** The hosts' passes sheet (`merc/review/contact-sheet.png`) says "60 fps
  passes on the scratch clock" in its footer: they are on the final clock. And `merc/PASSES.md` says the leaps "open a
  little after the board's time" where they open 0.005 s before it (51.450 against the board's 51.455).
- **The audio delay and the sync (LEAD-ANSWERS 184; 185, item 9; 186.1).** The 60 fps picture shows most events one
  frame after the timeline does: on draft-01 the sound led the picture by a median 18.5 ms over 53 events (Lesson 6's
  final read +1.2 ms with the same tools, renderer and browser, so the frame comes from this film's own pages; which
  part is not measured, and is not chased because undoing it would re-open the seek-order fix). So both films carry
  their sound 800 samples (one 60 fps frame, 16.7 ms) later than the WAVs: 800 samples of silence at the head, and
  800 cut off the tail, so the length stays 560.900 s. Measured on draft-02 by the lead: +800 samples against the WAV
  at six test times in both films; on the muxed sound, 53 events, median -0.4 ms, range -51.7 to +24.9 ms; three over
  33 ms (twinkle notes 2, 3 and 5, at -36.5, -43.6 and -51.7 ms, the sound after the picture), which the lead keeps
  (186.4: each is inside EBU R37, and moving them would re-open S1 for under a frame); all 53 inside EBU R37 (sound at
  most 40 ms before the picture and at most 60 ms after it). On the final: the sound is +800 samples against the WAV at all six test times in both films (`review/final-film/mux-lag.txt`);
  on the muxed sound (`review/final-film/sync/film-final-60.md`), 53 events read, 0 not found, median -0.4 ms, range
  -51.7 to +24.9 ms; the same three over 33 ms (twinkle notes 2, 3 and 5); all 53 inside EBU R37; every row as
  draft-02's within 0.5 ms.
- **The music-only version** holds the bed, the room tone and the stings (the chimes): no voice, no sung examples and
  no whooshes, as Lesson 6's. It is `assets/audio/music-only.wav`, muxed with the same 800-sample delay.

## What a person should still watch or listen to

The look list and the listen list are the lead's (LEAD-ANSWERS 187.3 and 187.4): what critic F-02 raised that the
final does not change, with F-02's time, measure and proposed fix. The owner's polish pass decides them.

### The look list

1. **The wink, where it stays.** From b29's start (316.765 s) to b53's end (512.330 s), and on b51, neither host winks
   while the other speaks now (187.1). Elsewhere the trait stays as it was, and its frequency is the owner's call.
   F-02 counted Tavi winking on 45 lines (110 s) and Merc on 17 (30 s) in draft-02, and proposed capping it at about
   one line in five. After the fix, counted from the hosts' shots (the time in `listen` while the other host speaks):
   Tavi winks on 31 lines, 84.5 s in all (b1 to b8, b11 to b17 with b12a, b12b and b13a, b19 to b22, b24 to b28, b50,
   b52, b54 and b55); Merc on 12 lines, 26.0 s (o1a, o3 to o8 with o6a, o10a, o12, o13 and o15); none from 316.765 to
   512.330 s or on b51. The same count on draft-02's shots reads Tavi 44 lines / 119.4 s and Merc 17 / 35.3 s (F-02's
   eye tracker: 45 / 110 s and 17 / 30 s).
2. **Sparse frames (F-02 problem 2):** 41 to 43.4 s, 52.0 to 53.7 s, 64.4 to 66 s, 197 to 205 s, 317 to 406 s (one
   layout throughout) and 415.4 to 416.1 s. F-02 measured the subject at about 18 % of the width at 64.8 s and about
   25 % at 199 s, against Lesson 6's charts at about 70 %. Its fix: land the first label or drawing at each beat's first
   word, and split 317 to 406 s into three compositions (the care card full frame, then the model, then the guide).
   Kept: a layout and taste change across six beats, with no critic left to check it.
3. **The matched cut at `recap` (F-02 problem 3, 461.8 to 463.4 s).** F-02 read it as a fade through an empty frame:
   the hill fades, "Quick check." plays over a blank screen, and the chart builds from nothing. The build follows
   HANDOFFS and carries the guide's 25 lines across, but at 24 % ink (2.0:1), too faint to read as a carry. F-02's fix:
   keep the guide's lines on screen and slide them into the recap chart. Raising the carried lines to about 40 % would
   make it read, but changes the kit's `recap.js` across two scenes. Kept.
4. **The bands read as boxes until 310.6 s (F-02 problem 5).** From 268 to 310 s the six voice-type bands are separate
   boxes; the hatching and shared strips arrive at 310.6 s. F-02's fix: draw the overlap strips from 268 s. Kept as
   deliberate: the six boxes set up "a label, not a box", and the overlaps land on "the spans overlap" (185, item 3).
5. **The small ones (F-02's Small):** nothing lands from 40.6 to 43.4 s ("Put it where singing feels easiest"); the
   "ng" pair and the "oo" line sit at even spacing, so they can read as one triple line (around 150 s); "middle" and
   "the ends" leave at about 40.5 s while the column stays to 48.7 s; 184 to 195 s is a 10.9 s low-motion run in which
   only the bracket drifts; and the end card's mini clap grid (Lesson 6's end card does the same with a mini column).
6. **The whole film once, end to end, at 60 fps with sound.** No critic has seen the final: it was measured, not
   reviewed (by the owner's rule, two review rounds at most).
7. **The two fixes in motion.**
   - Fix A, 316.8 to 512.3 s and 527.1 to 534.0 s: the listener idles with both eyes open and one blink a line. Look
     at Tavi's breath at 449.37 s (b40), where one cue steps it 0.9 %, and at the two `listen` starts outside the
     stretch that moved (b50 at 513.105 s, b52 at 534.205 s).
   - Fix B, 414.8 to 416.4 s: the question comes in while the camera pulls back; the tag leaves a little faster (0.2
     s), "Your siren" fades over 0.6 s, and the hill eases out. Whether the question landing inside the pull reads
     well is the eye's: the board's rule was waived for it.
8. **Join 16 at 480.0 s, at full size.** It now sits in a near-still stretch, so the key frame's re-coding step (mean
   0.228, no larger than draft-01's; 48.4 dB PSNR across it against 57 to 60 dB either side) stands out against the
   frames around it more than before. At most a faint shimmer on one frame; the eye decides.
9. **Join 5 at 150.0 s**, S6's thin siren strokes, at full size: the encoder's noise along them, as in draft-02.

### The listen list (needs a person)

1. **The whooshes and the pad on phone speakers.** F-02 measured the whooshes' 2 to 8 kHz lift at +2.2 to +3.5 dB over
   the mix without them (+14 to +18.5 dB in their own band, over a near-silent bed). Whether they and the pad are heard
   on a phone is for the ear.
2. **The voice stem's gates.** The voice stem goes to digital silence between lines: 17 gaps in the first 120 s.
   Listen on headphones for whether any is audible.
3. **The wink trait's frequency** (look list, item 1).
4. **The coach's sign-off on the care, stop and doctor lines** (S11: the care card, "Stop immediately if anything feels
   uncomfortable", and the doctor lines).
5. **The voices, by ear.** The words check lists 20 lines to hear first (`voice-takes/ASR.md`: b2, o1a, o4, b11, o5,
   b13, b14, o10, b22, o12, o13, b29, b34, o13a, b41, b43, b48, b52, b54, o15). The import found 23 take edges where
   the voice was still sounding at the cut (`voice-takes/IMPORT.md`; b34 the closest). b54 "Next time." is the one
   authorised retake; its end is cut by the service in both takes.
6. **The sync by ear** at the twinkle (24 to 27.3 s): notes 2, 3 and 5 sound 36.5 to 51.7 ms after their light, inside EBU
   R37, kept by the lead (186.4).
