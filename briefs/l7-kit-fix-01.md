# Brief: Lesson 7's film, the kit and the hosts' passes, fix round 01

The kit and the hosts' passes for Lesson 7, "Slides, sirens and your range", went to their first
critic. It asked for one more pass. The lead has decided what changes. You make those changes,
prove them, and hand back. A second critic follows you, and it is this stage's last round.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film (this film)
P6 = $S/l6film (Lesson 6's film; read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

## Read first
- **What to do:** `P/LEAD-ANSWERS.md` calls 101 to 119, and the report they answer,
  `P/review/critic-kit-01/REPORT.md`.
  - The calls are your instructions. Where a call and the report differ, the call wins.
  - The critic's evidence (its sheets and `scan.csv`) is in `P/review/critic-kit-01/work/`.
- **How the kit is made and proved:** `P/BUILD-GUIDE.md` and `P/lab/KIT-NOTES.md`.
  `lab/kit-src/prove.sh` runs a page's proofs.
- **How the passes are made:** `P/merc/NOTES.md` and `P/merc/PASSES.md`. The tools are
  `P/tools/merc-shots.py`, `merc-pass.mjs`, `merc-queue.py`, `merc-joins.py`, `merc-verify.py`,
  `merc-roots.py`, `merc-extents.py`, `merc-passes.py` and `merc-sheet.py`.
  - Read each tool before you run it.
  - The pin (`assets/merc-lib/BUILD.json`) stays as it is.
- **The board, for the numbers:** `P/STORYBOARD.md` and `P/HANDOFFS.md`. The lead has already
  made the board changes the calls name.

## Do, in this order
1. **The shots, then the re-renders, started first so the machine renders while you work.**
   Change `tools/merc-shots.py` and write the shots for:
   - **m01-blue** (calls 101 and 108): Merc turned to Tavi from frame 0, on the turn Lesson 6's
     own S13 shot gives at its last frame (P6/merc/shots/). He holds on her through `o1`, with
     no turn at 0.60.
   - **m01-orange** (call 116): Tavi turns to the right from 45.2, and slides out facing her
     way.
   - **A talker's arcs are out by the first frame of each breath** before a sung sound (call
     116; the critic found 80.20, 135.70, 375.90 and 384.70).
   - **m-blue S6** (calls 105 and 110): the trill with `buzz`, the "ng" with the closed smile.
     Either split the chunk between the two sirens and join the parts, or give S6 a second
     render: whichever proves its joins byte for byte.
   - **m-blue S12** (call 111): the hops without the renderer's dotted trail.

   Then re-render only those chunks: m01-blue, m01-orange, m-blue S5, S6, S11 and S12, and
   m-orange S11.
   - Use the detached queue as `merc/NOTES.md` describes. Teach `merc-queue.py` to take a list
     of jobs if it cannot already, and log that in `tools/CHANGES.md`.
   - Never run two queues at once.
   - A worker restart kills a detached render: if the queue is gone with jobs left, start it
     again once.
2. **The kit, while the renders run** (calls 109, 111, 112, 114, 115 and 116):
   - the workbench grow;
   - `tools/clearance.mjs` pairing a panel's own type with its own outline;
   - the hops' `lift` arc in `L.mercGate`;
   - BUILD-GUIDE.md and its skeleton (both gates, both boxes to `keep`);
   - the singers' comfortable spans filled in chrome. Pick the tint by measuring, and record it
     in HANDOFFS § Chapter 5.
   - the folds' strokes scaling with their ring;
   - "turns round here" re-placed to clear the band's edge by 12 px (HANDOFFS, then
     `board-geom.py --tight`);
   - the key's trill sample on the path's dash;
   - `hosts.js`'s comments;
   - the guide lab's stills.

   Prove each changed module the kit's way:
   - its stills against `board-geom.py`;
   - 12 px clearance on every 60 fps frame of its moves, with the corrected clearance tool;
   - contrast;
   - seek order;
   - `check`, 0 errors.

   Make one 60 fps clip through `measure.py` for each changed move: the workbench grow, the
   folds' grow, and the hops (placed with the S12 pass once it is rendered). Run the board's
   tools with the system `python3 -I`.
3. **After the renders:** run the join tools on every changed boundary (S6's new one too), then
   verify, roots, extents and passes.
   - PASSES.md says how a pass is scaled (call 116) and how the hosts face at frame 0.
   - Regenerate the contact sheet, and look once at each changed moment.
4. **Frame 0 with the hosts shown** (call 108): extend `lab/kit-frame0/` so it compares this
   film's frame 0, hosts and all, with Lesson 6's own frame, and report the numbers.

## Rules
- **Where you write:** only in P.
  - Allowed: `assets/lib/`, `lab/`, `tools/` (every tool change logged in `tools/CHANGES.md`),
    `merc/`, `assets/merc/`, `BUILD-GUIDE.md`, HANDOFFS.md where a call names it, DECISIONS.md
    from 116, `lab/KIT-NOTES.md`.
  - Not allowed: STORYBOARD, BRIEF, FACTS, LEAD-ANSWERS, script.json, cues.json. If a fix needs
    one of those to change, stop and report it.
- **Heavy jobs:** every one (a render, a Chromium run, a sheet, measure.py) goes through
  `$S/bin/heavy`, one at a time. Clear the HyperFrames extract-cache entries your renders add.
- **Notes for a restart:** keep `lab/KIT-NOTES.md` and `merc/NOTES.md` current, each with a "Fix
  round 01" section listing every call and its state, so a stop can resume from the files.
- **Disk:** about 2.4 GB free, shared, and the scene builds need most of it.
  - Keep this round's growth under 150 MB.
  - Delete your own intermediates. Keep the pass dumps the join tools read.
  - Never delete anything you did not make or that the notes say to keep. If space runs short,
    stop and report.
- **Usage:** the account's weekly usage is near its limit. Work lean: one careful pass per
  check, no repeated sweeps, and re-render nothing beyond the list above unless a proof shows it
  is wrong.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Hand back
- **Calls 108 to 116:** for each, what changed, in which files, and its proof numbers.
- **The re-renders:** frames, time per frame and disk.
- The joins.
- The contact sheet's path.
- The frame-0 comparison.
- The disk this round used.
- Anything a call asks that could not be done as written, with numbers and your recommendation.
