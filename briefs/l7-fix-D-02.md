# Brief: Lesson 7's film, group D's last fix pass (s10-sing, s11-your-turn)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film

Group D's second and last critic round passed the scenes with three small items:
`P/review/critic-scenes-D-02/REPORT.md`. The lead's call is `P/LEAD-ANSWERS.md` 170, and it is your
work list (items 1 to 5). Where it and the critic differ, the call wins. No critic round follows:
the owner looks next, after the kit pass and the passes. So prove each item as if no one else will.

## What you may change, beyond your two scene files and their labs
- **No kit file.**
- **The board:** `P/STORYBOARD.md` and `P/HANDOFFS.md`, only in rows 10a to 11n and their places.
  - Change `P/tools/board-geom.py` and `board-sweep.py` to match. Both must report 0 failures.
  - Log every change in `P/tools/CHANGES.md`.
- **Not the passes** (`P/merc/`, `P/assets/merc/`). Tavi's looks are on the passes' list.
- Group E (s12 to s14) is working at the same time. Never edit its files. For item 4, read its
  side and report; change nothing of it.

## Prove what changed
- **Item 1:**
  - the amber pixels on Merc's hill on every frame from 318.5 to 325.0: no light, and no step at
    324.70;
  - the holds method (hosts masked) from 318.5 to 320.0;
  - if the rings cover a hold, their measured rise and a still at its peak.
- **Item 2:** stills at 308.03 + 0.05, + 0.10 and + 0.20, and the lit-pixel count inside the
  title's box from 308.03 to 308.40. No bare stroke frames the title.
- **Item 3:** the holds method from 354.3 to 355.3, with the light removed. Say whether it
  stayed, and why.
- **The cuts:** S9's last frame (`P/lab/s09-types/fix02/cut-s09/t49.75.png`) against S10's
  frame 0, and S11's last frame against S12's first (`P/lab/s12-recap/still-0.00.png`), both
  rendered after your last edit.
- **Fresh 30 fps drafts of both scenes with sound,** rendered after your last edit:
  - the critic's holds method (`P/review/critic-scenes-B-02/work/holds.py`, hosts masked) and
    measure.py on them;
  - no still run of 0.4 s or more inside a line;
  - about 1 s or less per 30 s.
- **Checks:**
  - `tools/clearance.mjs`: 0 failures on both scenes;
  - seek order at 308.10, 308.20, 319.0 and 354.8;
  - clock-lint silent;
  - `merc-tags.py <scene-id> --check`, scene ids only;
  - the root check: report its errors, and say which are in your scenes. An error in S12 to S14
    is group E's.

## Rules
- Every heavy job goes through `$S/bin/heavy`.
- Keep BUILD-NOTES.md current: the container can restart without warning.
- No voice, image, video or music service. Never production. No commits or pushes.
- No attribution, emojis or model names in any file.
- Never delete anything you did not make. Delete your superseded clips.
- Usage is tight: work lean.

## Hand back
- Each item's result (call 170, items 1 to 5), with its numbers and the paths of its stills and
  clips.
- Every board row and HANDOFFS place you changed.
- The cuts' numbers.
- The disk your group uses.
