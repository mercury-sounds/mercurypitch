# Sound step 01 (Lesson 7): working notes (resume from here)

Brief: $S/briefs/l7-sound.md. S = the session scratchpad, P = $S/l7film. Status per item, newest first.
Python with numpy+soundfile: $S/l5film/.venv/bin/python (run only, through $S/bin/heavy for heavy jobs).

## Read so far
- SKILL § 8/10, audio.md, house-rules music, measurement audio; BRIEF assets/audio; FACTS 101-103;
  STORYBOARD sounds and captions, scene table; CHANGES "Still Lesson 6's"; facts-check SOUNDS (--md); mix.py (L6).

## Items
1. tools/sound-kit.mjs REWRITTEN, runs (node, ~1 s): 8 sound cues from 6 scenes, units column/guide/midi,
   writes assets/audio/kit-sound.json. Fix in its resolver: arrow params excluded from used() (s06 `const off`).
   Backups of L6's tools: $S/sound-work-l7/*.l6.*. Next: mix.py rewrite.

## Findings so far
- KIT vs SOUNDS (climb): assets/lib/gauge.js:47 `at(k)` = STEP*8 + HOLD + STEP*(k-8) for k>8 -> n9 at 3.00 s, n24 at 6.75 s
  (evaluated in node); SOUNDS/FACTS 102: n9 at 2.75, A4 at 6.5 (gauge.js's own header says 2.75 / 6.5). Picture 0.25 s late
  on the last 16 notes. Kit is read-only: name it; mix.py stops unless the cue is let through by name (flag), recorded.
