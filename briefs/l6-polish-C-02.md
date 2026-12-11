# Brief: Lesson 6's film, group C's polish pass (s08-swap, s09-names), after its last critic round

Group C's second and last critic round left a few mechanical items. The lead's call 126 lists
them. No critic round follows: the owner looks at the film next, so make each change exact and
prove it yourself.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film

## Read, lean (the model budget is tight: read what you need, not everything)
- `P/LEAD-ANSWERS.md` call 126, with 124 and 125 for the background.
- `P/review/critic-scenes-C-02/REPORT.md`: its problems 1, 3, 4 and 5, and the small ones.
- The fix round's sections of `P/lab/s08-swap/BUILD-NOTES.md` and `P/lab/s09-names/BUILD-NOTES.md`,
  and its scripts in `$S/l6-C-fix-work/`.

## What you may change
- The two scene files and their labs.
- `P/HANDOFFS.md` and `P/STORYBOARD.md` in rows 8a to 9n, by exact replacement only. The
  S9-to-S10 handoff must not change.
- The board tools, to match. Both must still report 0 failures.
- Nothing in the kit.
- Log every change in `P/tools/CHANGES.md`, and back up every file first into
  `$S/l6-pre-C-polish/`.

## Prove what changed
- **295.0 to 295.7:** every frame, showing the frame never empties.
- **8f, 246.8 to 255.2:**
  - the measured contrast of each evidence label and of "+2" and "+7";
  - the predict block's new place, with its gap to "every up and down the same";
  - clearance.
- **The card:** its baseline steps, and row 3's underline against row 4.
- **The small ones:** frame-exact stills of each.
- **Clips:** fresh 60 and 30 fps clips of both scenes, with measure.py on the 60 fps ones.
- **Checks:**
  - the probe;
  - `tools/clearance.mjs`: 0 failures;
  - contrast;
  - the root check: 0 errors;
  - clock-lint: silent;
  - merc-tags `--check`;
  - the board tools: 0 failures;
  - the cuts S7 to S8, S8 to S9, and S9's last frame against HANDOFFS.

## Rules
- **Memory and heavy jobs:** Lesson 5's final render runs in pieces until about 08:00 UTC and
  holds the heavy slots. Until then:
  - do your editing and planning;
  - run every browser, render, ffmpeg or frame-loading job through `$S/bin/heavy` (it waits for
    a slot), and nothing of that kind outside it;
  - run long jobs in the background and wait for them, rather than polling.
- Keep BUILD-NOTES.md current as you go, so the work can resume if it is stopped.
- **Disk:** about 4 GB is free and it is shared. Keep it lean, and never delete anything you did
  not make.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Hand back
Each item of 126, with its numbers and the paths of its stills and clips.
