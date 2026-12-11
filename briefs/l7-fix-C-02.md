# Brief: Lesson 7's film, group C's last fix pass (s08-middle, s09-types)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film

Group C's second and last critic round asked for one more pass:
`P/review/critic-scenes-C-02/REPORT.md`. The lead's call is `P/LEAD-ANSWERS.md` 166, and it is your
work list (items 1 to 4). Where it and the critic differ, the call wins. No critic round follows:
the owner looks next, after the kit pass and the passes. So prove each item as if no one else will.

## What you may change, beyond your two scene files and their labs
- **The kit, one file:** `P/assets/lib/bands.js`, and only if item 3 needs it.
  - Log the change in `P/lab/KIT-NOTES.md` and `P/tools/CHANGES.md`.
  - Rerender the kit's bands lab page and look at it.
  - S10 draws the same bands. Group D is told of item 2, and changes S10 itself. Never edit
    `s10-sing.html`.
- **FACTS 41's note** (the last column only), for item 2.
- **The board:** `P/STORYBOARD.md` and `P/HANDOFFS.md`, only in rows 9a to 9j and their places.
  - Change `P/tools/board-geom.py` and `board-sweep.py` to match. Both must report 0 failures.
  - Log every change in `P/tools/CHANGES.md`.
- **Not the passes** (`P/merc/`, `P/assets/merc/`).
- Groups D and E are working at the same time. Never edit their files.

## Prove what changed
- **Item 1:**
  - a 60 fps clip of scene 1.5 to 4.0 (the card clearing and the step-out);
  - the lit-pixel count on every frame from 259.8 to 260.4;
  - the bare outline's contrast against the ground: 3:1 or more.
- **Item 2:**
  - stills at 303.9, 304.3, 304.8 and 307.6, and the last frame;
  - the line's y against D4's row in `bands.js`, and each band's low and high against FACTS 41.
- **Item 3:** the same 60 fps clip, with each landed band checked for crossings from 260.9 to
  261.5.
- **The C-to-D cut:**
  - S9's last frame against S10's frame 0, both on the current kit and both rendered after your
    last edit (S10's into your own folder, as before);
  - if S10 still shows the overlaps, report it with the numbers.
- **Fresh 30 fps drafts of both scenes with sound,** rendered after your last edit:
  - the critic's holds method (hosts masked) and measure.py on them;
  - no still run of 0.4 s or more inside a line;
  - about 1 s or less per 30 s.
- **Checks:**
  - `tools/clearance.mjs`: 0 failures on both scenes;
  - contrast at the new marks' settled times;
  - seek order at 260.1, 261.1, 304.3 and 307.6;
  - clock-lint silent;
  - `merc-tags.py <scene-id> --check`, scene ids only;
  - the root check: report its errors, and say which are in your scenes. An error in S12 is group
    E's.

## Rules
- Every heavy job goes through `$S/bin/heavy`.
- Keep BUILD-NOTES.md current: the container can restart without warning.
- No voice, image, video or music service. Never production. No commits or pushes.
- No attribution, emojis or model names in any file.
- Never delete anything you did not make. Delete your superseded clips.
- Usage is tight: work lean.

## Hand back
- Each item's result (call 166, items 1 to 4), with its numbers and the paths of its stills and
  clips.
- The kit's change as a diff, if there is one.
- The cut's numbers.
- Every board row, HANDOFFS place and FACTS note you changed.
- The disk your group uses.
