# Brief: Lesson 7's film, group C's fix pass 01 (s08-middle, s09-types)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film

Group C's critic asked for one more pass: `P/review/critic-scenes-C-01/REPORT.md`. The lead's call
is `P/LEAD-ANSWERS.md` 157. It is your work list, and where it and the critic differ, the call wins.
A second and last critic round (verification) follows, and then the owner's look.

## What you may change, beyond your two scene files and their labs
- **The kit, one file:** `P/assets/lib/bands.js`, for call 157 item 3.
  - Make that change first.
  - Log it in `P/lab/KIT-NOTES.md` and `P/tools/CHANGES.md`.
  - Rerender the kit's bands lab page (`P/lab/kit-src/`) and look at it.
  - Re-prove S3's outline stills (57.9 and 58.6) on the changed kit. Group A has finished its
    pass by then. Do not edit `s03-promise.html`: if S3 needs a change, report it.
- **The board:** `P/STORYBOARD.md` and `P/HANDOFFS.md`, only in rows 8a to 9j, and only where call
  157 changes a time, a place, an alpha or a drawing.
  - Change `P/tools/board-geom.py` and `board-sweep.py` to match. Both must still report 0 failures.
  - Log every change in `P/tools/CHANGES.md`.
- **Not the passes** (`P/merc/`, `P/assets/merc/`).
- Group D (s10, s11) is building at the same time. Never edit its files.

## Prove what changed (the common brief's Prove section, for what changed)
- **The dips:**
  - the lit-pixel count frame by frame through 259.8 to 260.4, 274.3 to 275.0 and 299.9 to 300.8;
  - no frame below about 40 % of its neighbours'.
- **The cards' arrivals:** stills at cut + 0.05, + 0.15 and + 0.3 for both cards. Nothing reads
  through a title.
- **9j:** stills at 301.5 and at the last frame. The last frame still matches HANDOFFS' C-to-D cut.
- **The holds:**
  - the critic's method (hosts masked) and measure.py on fresh 30 fps drafts of both scenes;
  - no hold of 0.4 s or more inside speech;
  - about 1 s or less per 30 s.
- **The zoom's type:** the 60 fps climb clip again, with "the ends" tracked frame by frame. No
  whole-pixel snaps while the camera moves.
- **Checks:**
  - `tools/clearance.mjs` 0 failures on both scenes;
  - contrast at the moved or new labels' settled times;
  - seek order at the moved times;
  - the root check 0 errors, and clock-lint silent;
  - `merc-tags.py <scene-id> --check`, scene ids only.

## Rules
- Every heavy job goes through `$S/bin/heavy`.
- Keep BUILD-NOTES.md current: the container can restart without warning.
- No voice, image, video or music service. Never production. No commits or pushes.
- No attribution, emojis or model names in any file.
- Never delete anything you did not make. Delete your superseded clips.
- Usage is tight: work lean.

## Hand back
- Each item's result (call 157, items 1 to 8), with its numbers and the paths of its stills and
  clips.
- The kit's change, as a diff, and S3's re-proved stills.
- The disk your group uses.
