# Brief: Lesson 6's film, group D's polish pass (s10-sing, s11-your-turn), after its last critic round

Group D's second and last critic round left a few mechanical items. The lead's call 133 lists
them. No critic round follows: the owner looks at the film next, so make each change exact and
prove it yourself.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film

## Read, lean (the model budget is tight: read what you need, not everything)
- `P/LEAD-ANSWERS.md` call 133, with 129 and 132 for the background.
- `P/review/critic-scenes-D-02/REPORT.md`: its problem 2 and the small ones.
- The fix round's sections of `P/lab/s10-sing/BUILD-NOTES.md` (it covers both scenes), and its
  run scripts `P/lab/s10-sing/fix-chain.sh` and `fix-chain2.sh`.

## What you may change
- The two scene files and their labs.
- `P/HANDOFFS.md` and `P/STORYBOARD.md` in rows 10a to 11j, by exact replacement only. S11's
  last frame (the matched cut into S12) and the S9-to-S10 handoff must not change. Group E's
  builder edits its own rows of the same files at the same time. It is also moving the end
  sting 0.9 s later (131 item 4), replacing the cue sheet and the voice track in one move each.
  Nothing before `end` changes; if a render of yours fails while those files are swapped, run it
  again.
- The board tools, to match. Both must still report 0 failures.
- Nothing in the kit.
- Log every change in `P/tools/CHANGES.md`, and back up every file first into
  `$S/l6-pre-D-polish/`.

## Prove what changed
- **The block swaps** (401.6 to 402.0, 416.0 to 416.6, 434.0 to 434.5): the replaced region's
  ink per 60 fps frame against its settled value, and the outgoing block's rise, tracked.
- **11h:** the doctor lines' glide, with every clearance after it.
- **11g:** "Your turn." against "la" at F-sing: the clear space and the baselines.
- **11e:** the reading band at three moments.
- **Clips:** fresh 60 and 30 fps clips of both scenes, with measure.py on the 60 fps ones.
- **Checks:**
  - the probe;
  - `tools/clearance.mjs`: 0 failures;
  - contrast;
  - the root check: 0 errors;
  - clock-lint: silent;
  - merc-tags `--check`;
  - the board tools: 0 failures;
  - the cuts S9 to S10 and S10 to S11, and S11's last frame against S12's first.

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
Each item of 133, with its numbers and the paths of its stills and clips, and measure.py's
numbers before and after.
