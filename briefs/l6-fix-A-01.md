# Brief: Lesson 6's film, group A's fix round (s01 to s04), taking over

You take over group A's fix round from a builder that stopped on a usage limit part-way through
it. The build itself is done and proven; its critic asked for one more pass on S1, S2 and S3, and
S4 passed as it stands.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film

## Read, lean (the model budget is tight: read what you need, not everything)
- `$S/briefs/l6-film-scenes-common.md` (the rules, the standing calls and the Prove section) and
  `$S/briefs/l6-film-scenes-A.md`.
- `P/review/critic-scenes-A-01/REPORT.md` (the critic, verbatim) and `P/LEAD-ANSWERS.md` calls 104
  to 110, and 115 (every slow push moves the frame's corners more than 8 px a second: check S1's
  push at 12.2 to 14.4).
- What the last builder did: `P/lab/s0*/BUILD-NOTES.md`, the newest entries of
  `P/tools/CHANGES.md`, and a diff of `P/assets/lib/frames.js`, `P/HANDOFFS.md`,
  `P/STORYBOARD.md`, `P/tools/board-geom.py` and `board-sweep.py` against the backups in
  `$S/l6-pre-A-fix/`. Bring BUILD-NOTES.md up to date with what is done before you go on.

## What you may change, beyond the four scene files and their labs
- `L.approach` in `P/assets/lib/frames.js`, for call 104 only (only S1 calls it). Nothing else in
  the kit.
- `P/HANDOFFS.md` and `P/STORYBOARD.md`, only in rows 1a to 4d and only where calls 104 to 109
  change a time, a place or a drawing; and `P/tools/board-geom.py` and `board-sweep.py` to match.
  Both must still report 0 failures.
- Log every one of these in `P/tools/CHANGES.md`.

## Prove what changed (the common brief's Prove section)
- a 60 fps clip of the pass (S1 39.5 to S2's first second) with measure.py on it, and the frame's
  mean luma through the pass (it must rise steadily, about 26 to 42, with no sag);
- stills at 28.6, 29.0, 30.0, 37.1 and 37.4 in S1, and across S2's last second into S3's first;
- a fresh 30 fps clip of S3, and of any other scene whose picture changed;
- `tools/clearance.mjs` 0 failures on S1, S2 and S3; contrast at the new labels' settled times;
  the root check 0 errors; clock-lint silent; merc-tags current.

## Rules
- Every heavy job through `$S/bin/heavy`; Lesson 5's final render queue runs on this machine at
  the same time, so expect to queue. A worker restart kills long background jobs: keep
  BUILD-NOTES.md current so the work can resume.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file. Never delete anything you did not make.

## Hand back
Each call's result (104 to 110, and 115 for S1's push), with its numbers and the paths of its
stills and clips. A second and last critic round (verification) follows.
