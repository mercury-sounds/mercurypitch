# Brief: Lesson 7's film, group A's fix pass 02 (the last before the owner's look)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film

Group A's second and last critic round is back: `P/review/critic-scenes-A-02/REPORT.md`. The lead's
call is `P/LEAD-ANSWERS.md` 156. It is your work list, and where it and the critic differ, the call
wins. There is no third critic round: after this pass the owner looks.

## Do
- Items 2, 3 and 4 of call 156, in the scene files s01 to s04.
- Items 1, 5 and 6 stay on the passes' list. Do not touch the passes (`P/merc/`, `P/assets/merc/`).
  - Say whether S2 draws the landing sparkles itself. If it does, fade them out before the cut.
- **The board:** `P/STORYBOARD.md` and `P/HANDOFFS.md`, only in rows 1a to 4d, and only where call
  156 changes a time, a place, an alpha or a drawing.
  - Change `P/tools/board-geom.py` and `board-sweep.py` to match. Both must still report 0 failures.
  - Log every change in `P/tools/CHANGES.md`.
- **No kit change in this pass.** Set what you need through the kit's options, or build it locally
  and say so.

## Prove what changed
- **The bracket:**
  - stills at rest (7.9) and lit (8.6, 10.5, 12.6, 31.5);
  - frame 0 against Lesson 6's tease frame, with the same numbers as before (column, beads,
    bracket).
- **The type, dim then lit:**
  - S3: stills at 50.2, 51.6, 54.1 and 57.2;
  - S4: stills at 62.4, 63.0 and 65.2;
  - contrast of the dim type and of the lit type at their settled times.
- **S3's outlines:** stills at 57.9 and on "can't" (58.6). No hard edge anywhere.
- **Fresh 30 fps drafts** of every scene whose picture changed, with measure.py on each. S1 stays at
  or under 1.0 s of holds per 30 s.
- **Checks:**
  - `tools/clearance.mjs` 0 failures on all four scenes;
  - the root check 0 errors, and clock-lint silent;
  - `merc-tags.py <scene-id> --check`, scene ids only.

## Rules
As before:
- Every heavy job goes through `$S/bin/heavy`.
- Keep BUILD-NOTES.md current.
- No voice, image, video or music service. Never production. No commits or pushes.
- No attribution, emojis or model names in any file.
- Never delete anything you did not make. Delete your superseded clips.
- Usage is tight: work lean.

## Hand back
- Each item's result, with its numbers and the paths of its stills and clips.
- What you found about the sparkles.
- The disk your group uses.
