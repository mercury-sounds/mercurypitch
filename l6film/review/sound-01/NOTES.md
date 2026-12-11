# Sound step 01: working notes (resume from here)

Brief: $S/briefs/l6-sound.md. Status of each item below; newest first under each.

## Read so far
- SKILL § 8/10, audio.md, house-rules music, measurement audio; BRIEF assets/audio; FACTS 80-83, 97;
  STORYBOARD sounds and captions, scene table; CHANGES "Still Lesson 5's".

## Items
1. sung examples: tools/sound-kit.mjs REWRITTEN and runs (reads every sound cue's lit notes from the scenes in node via a
   const-statement resolver; writes assets/audio/kit-sound.json). Next: mix.py rewrite (sound_for from facts-check SOUNDS,
   compare with kit-sound.json). Python with numpy+soundfile: $S/l5film/.venv/bin/python (run only).
   DONE 13:20: mix.py rewritten and run (heavy, ~2.5 min). All 21 sound cues equal SOUNDS and the scenes' lights.
2-5. DONE in mix.py: bed windows (12 windows, 13 items), silent pauses solid, whooshes, chimes (no ring/swell overlap),
   overlaps on cue sheet: none. Voice limiter added (scratch takes crest 19.4 dB vs L5 15.6): most -6.8 dB at 277.48 (b25).
   Master: -16.0 LUFS, 5.1 LU, -1.5 dBTP (L5 -2.5: reason = the scratch voice's peaks). Stems FLAC: ~68 MB total.
   Bug fixed on the way: mono->stereo loudness read (aformat halves power) -> pan=stereo|c0=c0|c1=c0.
6. DONE: captions.py (139 captions, 34 sound descriptions, no breach; said() fix for 'MERC: Right.'), chapters.py (12).
7. sound-measure.py REWRITTEN, ran once OK (133 notes max 6.1 c, onsets +-0.3 ms, vib 5.50/13.99/0.35);
   whoosh table vs narration added after; RERUN at the end (heavy, ~4 min, with --measure-py).
8. sync-check.py DONE (mask by chroma rise; progress = colour-plane projection; first-frame onsets handled).
   Ran 7 scenes (script $S/sound-work/sync-all.sh + s06): 108 lights, all found, -12.4..+23.9 ms, 0 findings.
   UPDATED 13:50: fitted light shape (p 1..2: s12 beads fade in as they light) and post window inside short notes.
   All 8 scenes incl. s12 (clip-60 13:07, newer than its source 12:55): 117 lights, -21.9..+15.9 ms, 0 findings.
9. DONE: renders/listen/<sid>-listen.mp4 for s01 s02 s05 s06 s07 s08 s09 s11 s12 s14 ($S/sound-work/listen.sh). s14's clip (11:35) is older than its source (12:02).
DONE 14:05: final sound-measure run (audio/ from the --measure-py run; chime table fixed after), CHANGES.md entry.
ALL ITEMS DONE. Only the hand-back remains.
