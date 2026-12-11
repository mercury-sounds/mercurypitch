# Sound step 01 (Lesson 7): working notes (resume from here)

Brief: $S/briefs/l7-sound.md. S = the session scratchpad, P = $S/l7film. Python with numpy and soundfile:
$S/l5film/.venv/bin/python. Every heavy job goes through $S/bin/heavy.

## Status (12-11 08:35): all nine items done; the hand-back is the only thing left

1. Sung examples: tools/sound-kit.mjs reads the picture's notes and paths in node -> assets/audio/kit-sound.json;
   tools/mix.py synthesises them from facts-check.py's SOUNDS and stops on any difference (none now; run without
   --let since the gauge fix, LEAD-ANSWERS 179). Pitch tables in SOUND.md section 1 (19 voices and notes, max 0.93
   cents, onsets -2.80 to +0.65 ms; the climb's 24 moves -0.04 to +0.02 ms).
2. Pad and room tone: 18 windows (8 act transitions, 11 pauses; next and card share one), none missing, none extra;
   room tone alone in the 5 quiet pauses (-55.5 to -55.7 dBFS, every other stem -inf). SOUND.md section 3.
3. One whoosh per act mark (8); Lesson 1's chimes; no chime ring meets a pad swell (title rings to 49.515, next
   swell 59.565; end rings to 548.146, no swell after). SOUND.md sections 4 and 8.
4. No line over a sound or the turn (cue sheet and voice stem: -inf inside each). The turn starts as b38a ends
   (0.0 s). SOUND.md section 5.
5. Mix: full -16.0 LUFS, LRA 4.5 LU, -1.8 dBTP, 0 clipped; stems in assets/audio/stems/*.flac. SOUND.md 6 and 7.
6. captions.py (142 captions, 20 sound captions) -> captions/lesson-07.en.srt, .vtt; chapters.py (12) ->
   captions/chapters.json.
7. tools/sound-measure.py -> review/sound-01/SOUND.md, sound.json, tracks/, audio/ (measure.py audio).
8. tools/sync-check.py rewritten; stills through tools/sync-stills.py (new). All six sound scenes measured on stills
   of the current scenes and kit (every scene's source is newer than its 60 fps clip, or no 60 fps clip covers its
   sound). Results and how to read them: review/sound-01/sync/SYNC.md. One reading over 33 ms: S1 note 3 (B3, film
   23.360) -38.7 ms, the line-tip confound (frames show nothing of the bead early).
9. Listening copies: tools/listen.py (new) -> renders/listen/ (8 files, 59.6 MB), each on the newest 30 fps whole-scene
   lab clip, video copied. S8's clip (12-04 06:14) predates the gauge fix: its climb shows late.

## Rebuild after the re-time (no --let)

    cd $S/l7film
    $S/bin/heavy $S/l5film/.venv/bin/python tools/mix.py        # runs node tools/sound-kit.mjs itself; stops on any difference
    $S/bin/heavy $S/l5film/.venv/bin/python tools/sound-measure.py --out review/sound-01 --measure-py $SKILL_DIR/scripts/measure.py
    python3 -I tools/captions.py && python3 -I tools/chapters.py
    for s in s01-cold-open s05-siren s06-sounds s08-middle s09-types s11-your-turn; do
      python3 -I tools/sync-check.py --scene $s --times > $S/sound-work-l7/t-$s.txt
      python3 -I tools/sync-stills.py $s $S/sound-work-l7/t-$s.txt
      $S/bin/heavy python3 -I tools/sync-check.py review/sound-01/sync/stills/$s --scene $s --stills
    done                       # or on a 60 fps clip: sync-check.py lab/<s>/<clip> --scene <s> [--from <cut>]
    python3 -I tools/listen.py # names and skips a scene with no 30 fps clip covering it (render it first)
    rm -rf assets/audio/cache  # mix.py's ffmpeg cache, 39 MB
    # on the film draft: python3 -I tools/sync-check.py <draft.mp4> --film   (unchanged tool)

## Findings (for the hand-back)
- Renders lag the timeline by one frame: in a lab clip's frame k the picture is the still's frame k-1 (S9 fresh
  30 fps render and its draft-30fps: +28.4 to +31.3 ms against -4.9 to -2.0 on stills; S8 climb-60fps +14.8 to
  +17.1 against +0.4 and -6.8 to +7.1). The film renders the same way: every event about 33 ms later than the
  stills' table (S6 siren-ng set-off near +64 ms). Picture side, for the director.
- Stills: hyperframes 0.8.97's snapshot floors each time to its canonical 30 fps (floor(30 t)/30).
- The climb (LEAD-ANSWERS 178) fixed (179): on stills of the fixed kit every move within 7.1 ms; the pre-fix
  60 fps clip read moves 9 to 23 at +266 ms (s08-middle-climb60-before-fix.md).
- measure.py audio flags every whoosh (in-band +17.9 to +19.3 dB over room tone only, 2-8 kHz lift +5.9 to
  +6.9 dB): over silence in their band, judge by ear.
- True peak -1.8 dBTP (Lesson 6 film -2.7); the voice limiter takes up to 6.6 dB at 50.225 s on the scratch takes.
- Nobody has listened.

## Disk (this step's new files, 12-11 08:35): 552.7 MB, under 600
full.wav 158.2, music-only.wav 158.2, stems 69.7, review/sound-01 106.4 (stills 105.7), renders/listen 59.6,
captions, kit-sound.json, mix-report.json and the two new tools 0.06, scratch 0.4. Deleted (mine): the audio cache,
the mirror's proj/snap, test outputs, the scratch helpers now in tools/.

## History
- 07:37 coordinator: climb finding confirmed (LEAD-ANSWERS 178); keep --let climb until the fix.
- 07:5x coordinator: gauge fix landed (LEAD-ANSWERS 179, gauge.js sha256 3507503972286e4c...). Done: sound-kit and
  mix.py without --let at 07:41 (kit-sound.json and mix-report.json record the new sha256); sound-measure re-run;
  S8 measured on stills of the fixed kit; rebuild sequence above without --let.
- 08:30 S9's stills made again by tools/sync-stills.py (the kit changed at 07:40 after the first ones): same table.
