# Brief: Lesson 7's film, group B's fix pass 02 (the last before the owner's look)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film

Group B's second and last critic round is back: `P/review/critic-scenes-B-02/REPORT.md`. The lead's
call is `P/LEAD-ANSWERS.md` 158. It is your work list, and where it and the critic differ, the call
wins. There is no third critic round: after this pass the owner looks.

## What you may change, beyond your three scene files and their labs
- **The kit, one value pair:** `L.PLATE` in `P/assets/lib/marks.js` (call 158, item 4).
  - Make it first.
  - Log it in `P/lab/KIT-NOTES.md` and `P/tools/CHANGES.md`.
  - Rerender the kit's chart lab stills that show plates.
- **The board:** `P/STORYBOARD.md` and `P/HANDOFFS.md`, only in rows 5a to 7d, and only where call
  158 changes a time, a place, an alpha or a drawing.
  - Change `P/tools/board-geom.py` and `board-sweep.py` to match. Both must still report 0 failures.
  - Log every change in `P/tools/CHANGES.md`.
- **Not the passes** (`P/merc/`, `P/assets/merc/`).
- Never edit the other groups' files. Group A has its own last pass running now; group C's fix pass
  follows it; group D is building.

## Prove what changed
- **The cards:** stills at cut + 0.05, + 0.15 and + 0.3 for cards 02 and 03. Nothing reads through
  a title.
- **The holds:**
  - the critic's measure (hosts masked; its report gives the numbers to beat) on fresh 30 fps
    drafts with sound;
  - no run of 0.4 s or more inside a line;
  - measure.py on each draft.
- **The plate:** stills while the ends light (97.2 to 97.9), and contrast on every plated label.
- **6k:** the lit-pixel count frame by frame through 158.6 to 159.0. No empty frame.
- **The debris:** a still of the grown panel with nothing outside it.
- **Checks:**
  - `tools/clearance.mjs` 0 failures on all three scenes;
  - seek order at the moved times;
  - the root check 0 errors, and clock-lint silent;
  - `merc-tags.py <scene-id> --check`, scene ids only.
- S7's last frame still matches HANDOFFS' B-to-C cut.

## Rules
- Every heavy job goes through `$S/bin/heavy`.
- Keep BUILD-NOTES.md current: the container can restart without warning.
- No voice, image, video or music service. Never production. No commits or pushes.
- No attribution, emojis or model names in any file.
- Never delete anything you did not make. Delete your superseded clips.
- Usage is tight: work lean.

## Hand back
- Each item's result (call 158), with its numbers and the paths of its stills and clips.
- The kit's change, as a diff.
- The disk your group uses.
