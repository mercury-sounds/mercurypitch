# Brief: Lesson 6's film, group D's fix round (s10-sing, s11-your-turn)

Group D's two scenes are built and proven. Their first critic asked for one more pass, and the
lead's call 129 says what changes. You make that pass. A second and last critic round
(verification) follows, so leave nothing in 129 undone or unmeasured.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film

## Read, lean (the model budget is tight)
- `$S/briefs/l6-film-scenes-common.md`: the rules, the standing calls and the Prove section.
- `P/review/critic-scenes-D-01/REPORT.md` (the critic, verbatim), and `P/LEAD-ANSWERS.md` calls 129
  and 128.
- `P/lab/s10-sing/BUILD-NOTES.md`, which covers both scenes.

## What you may change
- The two scene files and their labs.
- `P/HANDOFFS.md` and `P/STORYBOARD.md`, in rows 10a to 11j and the sections those rows touch (the
  framings, the camera moves, the S11-to-S12 cut's row level), by exact replacement only. Group E's
  builder edits its own rows of the same files at the same time.
- S11's last frame is fixed at `L.RECAP.FROM`, except for the rows' level that 129 item 5 raises.
  Tell the lead the exact level as soon as it is set, so group E can match it.
- The doctor lines' 2 px move (128) goes into HANDOFFS and `board-geom.py` now.
- `P/tools/board-geom.py` and `board-sweep.py`, to match; both report 0 failures.
- Nothing in the kit. Log every change in `P/tools/CHANGES.md`, and back up every file first into
  `$S/l6-pre-D-fix/`.

## Prove what changed
For each item of 129, give its numbers and frame-exact stills where timing is the point:
- 10b's handover, every frame from 353.9 to 358.5;
- the share of the frame the guide fills in each turn;
- the push's layer rates;
- the rows' contrast at the cut;
- the gaps of items 6 and 7;
- the lit states;
- the reading mark's lines;
- every state change from 401.7 to 402.0, 416.2 to 416.9 and 434.2 to 434.5.

Then:
- fresh 60 and 30 fps clips of both scenes, with measure.py;
- the probe;
- clearance 0;
- contrast;
- the root check 0;
- clock-lint;
- merc-tags;
- board tools 0;
- seek order after the pushes, with the type re-laid out (128);
- the cuts S9 to S10, S10 to S11, and S11's last frame.

## Rules
- Every heavy job goes through `$S/bin/heavy`. Run long jobs in the background, and keep
  BUILD-NOTES.md current so the work can resume.
- Disk is shared and about 3.5 GB is free, so keep it lean. Never delete anything you did not make.
- No voice, image, video or music service. Never production. No commits or pushes. No attribution,
  emojis or model names in any file.

## Hand back
- Each item of 129, with its numbers and paths.
- measure.py's numbers, before and after.
- The S11-to-S12 rows' level.
- The docs and tools you changed.
- Anything you decided.
