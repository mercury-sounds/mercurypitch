# Brief: Lesson 7's film, group E's fix pass 01 (s12-recap, s13-next, s14-end)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film

Group E's critic asked for one more pass: `P/review/critic-scenes-E-01/REPORT.md`. The lead's calls
are `P/LEAD-ANSWERS.md` 169 and 172. Call 172 is your work list (items 1 to 9). Where it and the
critic differ, the call wins. A second and last critic round (verification) follows, then a last
fix, then the owner's look.

## What you may change, beyond your three scene files and their labs
- **No kit file.** `recap.js` stays as it is (call 162). What the kit lacks, you build locally and
  report.
- **The board:** `P/STORYBOARD.md` and `P/HANDOFFS.md`, only in rows 12a to 14 and their places,
  plus the history row for 58 (3) (call 169, question 5).
  - Change `P/tools/board-geom.py` and `board-sweep.py` to match. Both must report 0 failures.
  - Log every change in `P/tools/CHANGES.md`.
- **Not the passes** (`P/merc/`, `P/assets/merc/`).
- Groups A to D are done. Never edit their files.

## Prove what changed
- **Item 1, the light runs:**
  - for every run the critic lists, the light's head and tail on every frame: it enters from
    the start, leaves past the end, never shows at both ends at once, and never stalls;
  - `measure.py` shows no pop at 515.49.
- **Item 2, 12h:**
  - stills at 491.0, 496.0, 500.5, 501.0, 501.5 and 502.0, and the share of the frame the card
    fills at rest;
  - a 60 fps clip of the move (500.60 to 502.60);
  - seek order mid-move.
- **Item 3, the dips:**
  - the lit-pixel counts (hosts masked) on every frame from 451.3 to 453.7 and from 529.8 to 531.6;
  - 60 fps clips of 451.20 to 453.20 (render S11's side too) and of 529.80 to 531.50.
- **Item 4, determinism:** seek order 0 px at 528.75, 529.26, 529.5, 530.16 and 530.3, each
  rendered directly and after the frames before it.
- **Item 6:** a still at the answer's settled time, its contrast, and the count of words standing
  outside the cards.
- **Item 7:** a still of the hook at 541.6.
- **Item 8:** each small item's numbers. Where a light was removed, the holds method over its
  window.
- **Fresh 30 fps drafts of all three scenes with sound,** rendered after your last edit:
  - the critic's holds method (`P/review/critic-scenes-B-02/work/holds.py`, hosts masked) and
    measure.py on them;
  - no still run of 0.4 s or more inside a line;
  - about 1 s or less per 30 s.
- **The 60 fps clips you hand over** are encoded at crf 10, preset slow (call 169, question 11).
- **The cuts:** S11's last frame against S12's first, S12's last against S13's first, and S13's
  last against S14's first, all rendered after your last edit.
- **Checks:**
  - `tools/clearance.mjs`: 0 failures on all three scenes;
  - contrast at the new or moved labels' settled times;
  - seek order at the moved times, mid-move as well as at rest;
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
- Each item's result (call 172, items 1 to 9), with its numbers and the paths of its stills and
  clips.
- Every board row and HANDOFFS place you changed.
- What the kit lacked and you built locally.
- The disk your group uses.
