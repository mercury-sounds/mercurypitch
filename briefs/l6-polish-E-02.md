# Brief: Lesson 6's film, group E's polish pass (s12-recap, s13-next, s14-end), after its last critic round

Group E's second and last critic round left a few mechanical items. The lead's call 136 lists
them. No critic round follows: the owner looks at the film next, so make each change exact and
prove it yourself.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film

## Read, lean (the model budget is tight: read what you need, not everything)
- `P/LEAD-ANSWERS.md` call 136, with 131 and 135 for the background.
- `P/review/critic-scenes-E-02/REPORT.md`: its problems and the small ones.
- The fix round's sections of `P/lab/s12-recap/BUILD-NOTES.md`, and its scripts in
  `$S/l6-E-fix-work/`.
- The critic's own render rewrote `P/lab/s14-end/proj`; your next render through `tools/lab.mjs`
  rebuilds it. Check that it does before you trust an S14 clip.

## What you may change
- The two scene files and their labs.
- `P/HANDOFFS.md` and `P/STORYBOARD.md` in rows 12a to 13b and the end card, by exact replacement
  only. S12's first frame (the matched cut from S11) must not change. Group D's builder edits its
  own rows of the same files at the same time.
- `P/FACTS.md`: only the one addition call 136 names, by exact replacement.
- The hosts' tags and passes stay as they are (the stopgap of 135); do not re-render the hosts.
- The board tools, to match. Both must still report 0 failures.
- Nothing in the kit.
- Log every change in `P/tools/CHANGES.md`, and back up every file first into
  `$S/l6-pre-E-polish/`.

## Prove what changed
- **12e:** the seven rings at 470.27, and each fill against its onset.
- **12c:** the move from 460.855, with the clearances at 1.4x.
- **The leaves:** two of them tracked per frame (rise and alpha).
- **12h:** every frame from 487.0 to 487.6.
- **The Leap beads:** their gap and radii per frame from 514.2 to 514.8, and every frame from
  514.3 to 516.2.
- **FACTS:** the addition, and `facts-check.py`'s result.
- **Clips:** fresh 60 and 30 fps clips of both scenes, with measure.py on the 60 fps ones.
- **Checks:**
  - the probe;
  - `tools/clearance.mjs`: 0 failures;
  - contrast;
  - the root check: 0 errors;
  - clock-lint: silent;
  - merc-tags `--check`;
  - the board tools: 0 failures;
  - the cuts S11 to S12 (the matched cut), S12 to S13 and S13 to S14, rendered from the root.

## Rules
- Every browser, render, ffmpeg or frame-loading job goes through `$S/bin/heavy` (it waits for a
  slot), and nothing of that kind outside it. Run long jobs in the background and wait for them,
  rather than polling.
- Keep BUILD-NOTES.md current as you go, so the work can resume if it is stopped.
- **Disk:** about 3.3 GB is free and it is shared. Keep it lean, and never delete anything you did
  not make.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Hand back
Each item of 136, with its numbers and the paths of its stills and clips, and measure.py's
numbers before and after.
