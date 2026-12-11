# Brief: Lesson 7's film, group E's last fix pass (s12-recap, s13-next, s14-end)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film

Group E's second and last critic round asked for one more pass:
`P/review/critic-scenes-E-02/REPORT.md`. The lead's call is `P/LEAD-ANSWERS.md` 174, and it is your
work list (items 1 to 5). Where it and the critic differ, the call wins. No critic round follows:
the kit pass comes next, then the owner's look. So prove each item as if no one else will.

## What you may change, beyond your three scene files and their labs
- **No kit file.** `recap.js` stays as it is.
- **The board:** `P/STORYBOARD.md` and `P/HANDOFFS.md`, only in rows 12a to 14 and their places.
  - Change `P/tools/board-geom.py` and `board-sweep.py` to match. Both must report 0 failures.
  - Log every change in `P/tools/CHANGES.md`.
- **Not the passes** (`P/merc/`, `P/assets/merc/`).
- Groups A to D are done. Never edit their files.

## Prove what changed
- **Item 1, seek order on the leaves:**
  - 0 px at 462.11, 474.91, 489.26, 489.34 and 535.995, and on every frame from 542.98 to 543.23;
  - 0 px at the middle of every other leave in the three scenes (list them);
  - each case rendered directly and after the frames before it.
  - The leaves still move smoothly: the type's position on every frame of two leaves, with no
    whole-pixel steps.
- **Item 2:** a still of the hook at 541.6, and the ink gaps between its words.
- **Item 3:**
  - stills at 530.10, 530.15, 530.20 and 530.30;
  - the alpha of the practise card's type wherever a grid line crosses it;
  - the lit-pixel count (luma over 40, hosts masked) on every frame from 529.8 to 531.6.
- **Item 4:** the brightest pixel outside the hosts on every frame from 451.36 to 453.0, and S12's
  first frame against S11's last (`P/lab/s11-your-turn/still-110.46.png`).
- **Item 5:** the holds method over 528.3 to 530.0.
- **Fresh 30 fps drafts of all three scenes with sound,** rendered after your last edit:
  - the critic's holds method (`P/review/critic-scenes-B-02/work/holds.py`, hosts masked) and
    measure.py on them;
  - no still run of 0.4 s or more inside a line;
  - about 1 s or less per 30 s.
- **60 fps clips** of the windows you changed, encoded at crf 10, preset slow.
- **The cuts:** S11 to S12, S12 to S13 and S13 to S14, all rendered after your last edit.
- **Checks:**
  - `tools/clearance.mjs`: 0 failures on all three scenes;
  - contrast at the moved labels' settled times;
  - clock-lint silent;
  - `merc-tags.py <scene-id> --check`, scene ids only;
  - the root check: 0 errors.

## Rules
- Every heavy job goes through `$S/bin/heavy`.
- Keep BUILD-NOTES.md current: the container can restart without warning.
- No voice, image, video or music service. Never production. No commits or pushes.
- No attribution, emojis or model names in any file.
- Never delete anything you did not make. Delete your superseded clips.
- Usage is tight: work lean.

## Hand back
- Each item's result (call 174, items 1 to 5), with its numbers and the paths of its stills and
  clips.
- Every board row and HANDOFFS place you changed.
- What the kit lacked and you built locally.
- The disk your group uses.
