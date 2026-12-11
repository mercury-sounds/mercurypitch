# Brief: Lesson 7's film, group B's fix pass (s05 to s07)

Group B's build is done and proven, and its critic asked for one more pass.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film

## Read, lean
The week's usage is near its limit: read what you need, not everything.
- `$S/briefs/l7-film-scenes-common.md` (the rules, the standing rules and the Prove section) and
  `$S/briefs/l7-film-scenes-B.md`.
- `P/review/critic-scenes-B-01/REPORT.md` (the critic, verbatim).
- `P/LEAD-ANSWERS.md` calls 147 and 151: the lead's call on each item. They are your work list; where
  they and the critic differ, the calls win. Calls 146 to 150 are the context.
- Your own groundwork: `P/lab/s0[5-7]*/BUILD-NOTES.md`.

## What you may change, beyond the three scene files and their labs
- **The kit, three changes only:**
  - `P/assets/lib/range.js`: the drift's schedule (call 151, item 1).
  - `P/assets/lib/marks.js`: `L.plate`'s feathered edge (item 5).
  - `P/assets/lib/bench.js`: the trill's gap rate (item 11).
  - Make all three first, before any scene work: groups A and C render on the same kit.
  - Log each in `P/lab/KIT-NOTES.md` and `P/tools/CHANGES.md`.
  - Rerender the kit lab pages that show them (`P/lab/kit-src/`) and look at them.
- **Group A's kit changes:** group A's fix pass, at the same time, changes `folds.js` (the
  shimmer, 6 then 9 a second) and `slice.js` (the beads' keyline). S5's folds pick up the new rates.
  Before you render S5's clips, check that group A's `folds.js` change is in (`P/lab/KIT-NOTES.md`).
  Then prove the A-to-B cut on stills: S4's last frame against S5's first.
- **The board:** `P/STORYBOARD.md` and `P/HANDOFFS.md`, only in rows 5a to 7d, and only where calls
  147 and 151 change a time, a place or a drawing.
  - Change `P/tools/board-geom.py` and `board-sweep.py` to match. Both must still report 0 failures.
  - Log every change in `P/tools/CHANGES.md`.
- **Fixed:** S7's last frame stays exactly as HANDOFFS fixes the B-to-C cut. Group C (s08, s09) is
  building on it now.
- **Not the passes** (`P/merc/`, `P/assets/merc/`). Never edit another group's scene files.

## Prove what changed (the common brief's Prove section, for what changed)
- **The drift:** stills of every visit's ends, and a 60 fps clip of 7d.
- **6g:** stills at 126.9, 127.2 and 127.5.
- **Holds:** the hosts-masked count again for each scene (the critic's method), and measure.py on
  fresh 30 fps drafts. List every stretch of 0.4 s or more inside speech that is left, with its
  words.
- **The cuts:** S4 to S5, S5 to S6, S6 to S7 and S7's last frame, within 2 px.
- **Seek order** "29.8,25" in S6 reads 0 px, and so does every pair you ran before.
- **60 fps clips** of 5b to 5d and of the second slow zoom, rendered fresh on the changed kit.
- **Checks:**
  - `tools/clearance.mjs` 0 failures on all three scenes;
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
- Each item's result (calls 147 and 151), with its numbers and the paths of its stills and clips.
- The kit's three changes, as diffs.
- The disk your group uses.

A second and last critic round (verification) follows, and then the owner's look.
