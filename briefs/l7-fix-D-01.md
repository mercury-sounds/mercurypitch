# Brief: Lesson 7's film, group D's fix pass 01 (s10-sing, s11-your-turn)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film

Group D's critic asked for one more pass: `P/review/critic-scenes-D-01/REPORT.md`. The lead's calls
are `P/LEAD-ANSWERS.md` 163 and 164. Call 164 is your work list (items 1 to 11). Where it and the
critic differ, the call wins. A second and last critic round (verification) follows, then the
owner's look.

## What you may change, beyond your two scene files and their labs
- **No kit file.** If an item needs the kit (item 10, perhaps), report it for the kit pass.
- **The board:** `P/STORYBOARD.md` and `P/HANDOFFS.md`, only in rows 10a to 11n and their places.
  - Bring them up to date with every time you moved in the build (call 163, item 3) and in this
    pass, and with the feel block's new sizes (item 6).
  - Change `P/tools/board-geom.py` and `board-sweep.py` to match. Both must report 0 failures.
  - Log every change in `P/tools/CHANGES.md`.
- **Not the passes** (`P/merc/`, `P/assets/merc/`). Tavi's looks are on the passes' list.
- Groups C (s08, s09) and E (s12 to s14) are working at the same time. Never edit their files.

## Prove what changed (the common brief's Prove section, for what changed)
- **The card's arrival:**
  - stills at 308.03 + 0.05, + 0.15 and + 0.3;
  - the bands' fills under the title gone by 308.13;
  - nothing reads through the title.
- **The card clearing:**
  - the lit-pixel count frame by frame from 308.9 to 310.6;
  - stills at 309.5, 309.8 and 310.2;
  - no frame below about 40 % of its neighbours';
  - no half-drawn hatch-like box.
- **The exits under the pull:**
  - stills at 405.4, 405.8, 406.1, 406.3 and 406.6;
  - no empty outline, and never two serif titles at once;
  - the 60 fps pull clip again.
- **The amber lights:** the runs of lit amber pixels from 340.9 to 391.0. Only the board's three
  lights are left (355.6, 358.1, 374.5).
- **The lights:** each new light's measured rise, as the common brief asks. The `feel` light leaves
  no hold from 410.5 to 412.4.
- **The feel block:**
  - stills at 408.0, 420.0 and 440.0;
  - clearance on its new sizes.
- **The holds:**
  - the critic's method (`P/review/critic-scenes-B-02/work/holds.py`, hosts masked) and
    measure.py, on fresh 30 fps drafts of both scenes with sound;
  - no still run of 0.4 s or more inside a line;
  - about 1 s or less per 30 s.
- **The cuts:**
  - S10's last frame against S11's first;
  - S11's last frame against HANDOFFS' matched cut. The 25 rows are still on their whole pixel
    rows.
- **Checks:**
  - `tools/clearance.mjs`: 0 failures on both scenes;
  - contrast at the moved or new labels' settled times;
  - seek order at the moved times;
  - the root check: 0 errors;
  - clock-lint silent;
  - `merc-tags.py <scene-id> --check`, scene ids only.

## Rules
- Every heavy job goes through `$S/bin/heavy`.
- Keep BUILD-NOTES.md current: the container can restart without warning.
- No voice, image, video or music service. Never production. No commits or pushes.
- No attribution, emojis or model names in any file.
- Never delete anything you did not make. Delete your superseded clips.
- Usage is tight: work lean.

## Hand back
- Each item's result (call 164, items 1 to 11), with its numbers and the paths of its stills and
  clips.
- Every board row and HANDOFFS place you changed.
- Item 10: where the bokeh was moved, or what the kit pass needs.
- The disk your group uses.
