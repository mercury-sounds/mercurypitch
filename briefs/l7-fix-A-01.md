# Brief: Lesson 7's film, group A's fix pass (s01 to s04)

Group A's build is done and proven, and its critic asked for one more pass.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film

## Read, lean
The week's usage is near its limit: read what you need, not everything.
- `$S/briefs/l7-film-scenes-common.md` (the rules, the standing rules and the Prove section) and
  `$S/briefs/l7-film-scenes-A.md`.
- `P/review/critic-scenes-A-01/REPORT.md` (the critic, verbatim).
- `P/LEAD-ANSWERS.md` call 150: the lead's call on each item. It is your work list; where it and the
  critic differ, the call wins. Calls 146 to 149 are the context.
- Your own groundwork: `P/lab/s0[1-4]*/BUILD-NOTES.md`.

## What you may change, beyond the four scene files and their labs
- **The kit, two changes only:**
  - `P/assets/lib/folds.js`: the shimmer's two rates (call 150, item 2).
  - `P/assets/lib/slice.js`: the beads drawn over the gold frame, each with a 2 px keyline in the
    ground colour (item 5).
  - Make both first, before any scene work: groups B and C render on the same kit.
  - Log each in `P/lab/KIT-NOTES.md` and `P/tools/CHANGES.md`.
  - Rerender the kit lab pages that show them (`P/lab/kit-src/`; the folds and the slice) and look
    at them.
- **The board:** `P/STORYBOARD.md` and `P/HANDOFFS.md`, only in rows 1a to 4d, and only where call
  150 changes a time, a place or a drawing.
  - Change `P/tools/board-geom.py` and `board-sweep.py` to match. Both must still report 0 failures.
  - Log every change in `P/tools/CHANGES.md`.
- **Not the passes** (`P/merc/`, `P/assets/merc/`): what call 150 puts on the passes' list stays
  there. Say what you found for item 6.
- Group B (s05 to s07) has its own fix pass on the same kit at the same time. Group C (s08, s09) is
  building. Never edit their scene files.

## Prove what changed (the common brief's Prove section, for what changed)
- **S2's first frame:** stills of S1's last frame and S2's first two frames: no note before its hop.
- **The shimmer:**
  - a 60 fps clip of S4's last 3 s, with measure.py on it;
  - the folds' gap frame by frame: a steady 6 a second, then 9 from "faster.", with no beat;
  - S4's last frame against S5's first (`P/compositions/s05-siren.html` on the changed kit), within
    2 px.
- **S3's outlines** on stills: soft ends, no edge at top or bottom.
- **The slice's beads** on a still at 30.0 and at 36.6: each bead whole over the frame.
- **Fresh 30 fps drafts** of every scene whose picture changed, with measure.py on each. A 60 fps
  clip of S1's 37.0 to 46.5 (the pull, the exit with its lean, the slice's hold).
- **Checks:**
  - `tools/clearance.mjs` 0 failures on all four scenes;
  - contrast at the moved labels' settled times;
  - the root check 0 errors, and clock-lint silent;
  - `merc-tags.py <scene-id> --check`, scene ids only.

## Rules
- Every heavy job goes through `$S/bin/heavy`. Lesson 6's final render runs on this machine at the
  same time, so expect to queue.
- Keep BUILD-NOTES.md current, so the work can resume if a worker restarts.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file. Never delete anything you did not make.

## Hand back
- Each item's result (call 150, items 1 to 13), with its numbers and the paths of its stills and
  clips.
- What you found for item 6.
- The kit's two changes, as diffs.
- The disk your group uses.

A second and last critic round (verification) follows, and then the owner's look.
