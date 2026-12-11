# Brief: Lesson 6's film, group C (s08-swap, s09-names): finish the build and prove it

Group C's builder stopped on a usage limit on 26 November, near the end of its build. You take
over and finish it, so that group C's first critic round can judge it. You are not starting over:
most of the work is on disk.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film

## What is on disk (the lead's reading; check it)
- The scenes were last edited at 19:48 (S8) and 19:51 (S9) on 26 November.
- `PROBE.md` reads 78 of 78 and 58 of 58, and `CLEARANCE.md` 0 failures, both from 19:51-19:52.
- The 60 and 30 fps clips date from 20:03 and 20:13.
- The `measure-clip-60/` folders date from 14:06 and 14:14, so they are older than the scenes.
- No `CUTS`, `CONTRAST` or root-check file is in either lab folder.
- Mid-build, the builder was told that calls 113 to 115 apply to group C. Its notes do not say
  whether it applied them.

## What changed since
- Group B's fix round (27 November) changed S7 and these sections of `P/HANDOFFS.md`:
  - § Shared formulas: a slow push may now go up to 12 %;
  - § Framings;
  - chapters 1 to 3.
  B's probe says S7's last frame still matches HANDOFFS' B-to-C cut.
- Call 120 adds a standing rule: a faded-out line goes out of the paint (`display: none`) while
  it is out, and any frame must render the same whatever was rendered before it.

## Read, lean (the model budget is tight: read what you need, not everything)
- `$S/briefs/l6-film-scenes-common.md`: the rules, the standing calls (now including 120) and the
  Prove section.
- `$S/briefs/l6-film-scenes-C.md`: your group's brief.
- `P/lab/s08-swap/BUILD-NOTES.md` and `P/lab/s09-names/BUILD-NOTES.md`.
- The newest entries of `P/tools/CHANGES.md`.
- `P/LEAD-ANSWERS.md` calls 113 to 116 and 120.

## The work
1. Bring each BUILD-NOTES.md up to date with what is on disk before you change anything.
2. Hold both scenes to every standing call, and apply what is missing:
   - **114:** chapters 4 and 5's cards, with the strokes at 10 % and the rows at 25 %.
   - **115:** the slow push-and-return under `compare`, and any other slow push or pull: the
     frame's corners must move more than 8 px a second (report the travel).
   - **113 and 120:** every hold of 0.4 s or more inside speech gets a motion tied to its word.
   - **120:** a faded line out of the paint. Render one late frame of each scene first, then
     after two earlier frames, and report the pixel difference.
   - **100 and 101:** alpha landings, and `data-own` blocks.
3. Prove it, by the common brief's Prove section:
   - fresh 60 and 30 fps clips of both scenes, with measure.py on the 60 fps ones: holds per
     30 s, the longest hold, and each hold of 0.4 s or more with its word;
   - the probe, `tools/clearance.mjs` (0 failures) and contrast;
   - the root check (0 errors), clock-lint (silent) and merc-tags `--check`;
   - `board-geom.py` and `board-sweep.py` (0 failures);
   - the cuts: S7 to S8, rendered on both sides against B's fixed S7; S8 to S9; and S9's last
     frame against HANDOFFS' C-to-D cut.

## What you may change
- The two scene files and their labs.
- `P/HANDOFFS.md` and `P/STORYBOARD.md`, only in rows 8a to 9n and the sections their changes
  touch. Edit those two files with exact replacements and never rewrite them whole: the kit pass
  will edit them later, and other groups' text is in them.
- `P/tools/board-geom.py` and `board-sweep.py`, to match.
- Log every change in `P/tools/CHANGES.md`. Change nothing in the kit.

## Rules
- Every heavy job goes through `$S/bin/heavy`.
  - Lesson 5's final render will hold both slots for an hour or more, some time after about
    05:00 UTC, so start your renders early.
  - Run long jobs in the background and wait for them, rather than polling.
  - Keep BUILD-NOTES.md current as you go, so the work can resume if a limit or a worker restart
    stops you.
- Disk is shared and about 4.5 GB is free. Keep your clips and stills lean, and never delete
  anything you did not make.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Hand back
- What you found already done, and what you did.
- Each standing call's result, with its numbers.
- measure.py's numbers.
- The checks.
- Anything you decided.
