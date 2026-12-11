# Sound step 01 (Lesson 7): working notes (resume from here)

Brief: $S/briefs/l7-sound.md. S = the session scratchpad, P = $S/l7film. Status per item, newest first.
Python with numpy+soundfile: $S/l5film/.venv/bin/python (run only, through $S/bin/heavy for heavy jobs).

## Read so far
- SKILL § 8/10, audio.md, house-rules music, measurement audio; BRIEF assets/audio; FACTS 101-103;
  STORYBOARD sounds and captions, scene table; CHANGES "Still Lesson 6's"; facts-check SOUNDS (--md); mix.py (L6).

## Items
1. tools/sound-kit.mjs REWRITTEN, runs (node, ~1 s): 8 sound cues from 6 scenes, units column/guide/midi,
   writes assets/audio/kit-sound.json. Fix in its resolver: arrow params excluded from used() (s06 `const off`).
   Backups of L6's tools: $S/sound-work-l7/*.l6.*. 
2-5. mix.py REWRITTEN (12:xx) and run once: `$S/bin/heavy $S/l5film/.venv/bin/python tools/mix.py --let climb` (~2 min).
   Stops without --let on climb (the gauge.js finding). 18 pad windows, no line over a sound, chimes no ring overlap.
   Balance: voice -23.8->-18, examples -22.6->-19, fx -30.3->-30 (then -6 dB + shelf), bed -39.5->-34, stings -22.9->-26,
   floor -> -55. Master expected -16.0 LUFS, -1.8 dBTP (before: -15.6, LRA 4.5, TP -1.4).
1,7. sound-measure.py REWRITTEN (demod along the drawn path, lag, climb crossings), run with --measure-py (heavy, ~4 min):
   19 voices/notes max 0.93 c (trill), onsets -2.80..+0.65 ms, lag 0.00, climb moves -0.04..+0.02 ms, vib 5.50/13.98/0.35.
   Full -16.0 LUFS, 4.5 LU, -1.8 dBTP, 0 clipped. measure.py audio: whooshes +18-19 dB in band over room tone only,
   2-8k +5.9..+6.9 (flagged; over silence: judge by ear; L6 pre-trim read +15). Pad: 18 windows, none missing, silent 5 ok.
   Voice limiter on scratch takes: most -6.6 dB at 50.225 (owner takes will change it).
6. DONE: captions.py (142 captions, 20 sound descriptions, longest line 42, peak 20.0 c/s, no warning) ->
   captions/lesson-07.en.srt/.vtt; chapters.py (12, matches STORYBOARD) -> captions/chapters.json.
8. IN PROGRESS: stills via $S/sound-work-l7/stills.py <scene> <times-file> (heavy lab.mjs snapshots, ~1.4 s a still,
   shrunk to 640x360 in review/sound-01/sync/stills/<scene>/, lab snap/proj backed up + restored). s09 done (139).
   All six scenes' sources are newer than their 60 fps clips (or no 60 fps clip covers the sound): stills for all.
   NEXT: stills s01 s05 s06 s08 s11; rewrite sync-check.py; listen copies (9); CHANGES.md entry.

## Coordinator (07:37): climb finding CONFIRMED by the director (LEAD-ANSWERS 178; brief briefs/l7-fix-gauge.md,
   a separate step fixes gauge.js:47). Do not touch gauge.js or S8. Keep `mix.py --let climb`; the rebuild sequence
   must say: run mix.py WITHOUT --let once the kit fix lands. Sync: climb notes 9-24 ~250 ms late on existing S8
   clips/stills = this known kit finding, not a new one.

## Findings so far
- KIT vs SOUNDS (climb): assets/lib/gauge.js:47 `at(k)` = STEP*8 + HOLD + STEP*(k-8) for k>8 -> n9 at 3.00 s, n24 at 6.75 s
  (evaluated in node); SOUNDS/FACTS 102: n9 at 2.75, A4 at 6.5 (gauge.js's own header says 2.75 / 6.5). Picture 0.25 s late
  on the last 16 notes. Kit is read-only: name it; mix.py stops unless the cue is let through by name (flag), recorded.
