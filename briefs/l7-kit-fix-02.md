# Brief: Lesson 7's film, the kit and the hosts' passes, fix pass 02 (the last)

The kit and the hosts' passes for Lesson 7, "Slides, sirens and your range", went to a second
critic. It asked for one more pass. The lead has decided what changes. You make those changes,
prove them, and hand back. **No critic follows you:** the owner allows two critic rounds, and both
are spent. Your proofs are what the lead checks before the scene builds start, so make each one
something the lead can read in a minute.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film (this film)
P6 = $S/l6film (Lesson 6's film; read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

## Read first
- **What to do:** `P/LEAD-ANSWERS.md` calls 120 to 140, and the report they answer,
  `P/review/critic-kit-02/REPORT.md`.
  - The calls are your instructions. Where a call and the report differ, the call wins.
  - The critic's evidence is in `P/review/critic-kit-02/work/`, including `pscan.csv`, its scan
    of every pass frame.
- **How the last round worked:** the "Fix round 01" sections of `P/lab/KIT-NOTES.md` and
  `P/merc/NOTES.md`, and `P/tools/CHANGES.md`. They say how the kit is proved
  (`lab/kit-src/prove.sh`) and how the passes are made, queued, joined and checked.
- **The board, for the numbers:** `P/STORYBOARD.md` and `P/HANDOFFS.md`. The lead has already
  made the board changes calls 133 and 134 name.
- Read each tool before you run it. The pin (`assets/merc-lib/BUILD.json`) stays as it is.

## Do, in this order
1. **The floor light (call 128), then the re-renders, started first so the machine renders while
   you work.**
   - Find where the leaps (S2) and the hops (S12) lift a host, and which chunks hold them.
   - Read the pinned renderer far enough to choose between call 128's two ways, and say why.
   - Make the shots and the kit change for the way you choose. Fold in call 129: the hops' carry
     ends at touchdown, with no slide along the floor.
   - Re-render only the chunks with leaps or hops, with the detached queue
     (`tools/merc-queue.py --jobs=...`, as `merc/NOTES.md` describes).
   - Never run two queues at once. A worker restart kills a detached render: if the queue is gone
     with jobs left, start it again once.
2. **The kit, while the renders run:**
   - **130:** the `b13` grow carries no drawing. The lips leave with "brrr" by 126.75, and the
     side view draws on at its grown size from 127.50.
   - **131:** the drawings scale about the point that centres `b14`'s pair in the grown panel,
     and "partly closed" goes back under the two. Compute the point from the kit's boxes.
   - **132:** the one range bar's semitone rows; the spans fill their own rows; contrast
     re-measured. Make stills of 9e and 9i beside the column.
   - **133:** `L.MOVES`' names and comments become zooms.
   - **134:** PASSES § Placing's roots.js line (through `tools/merc-passes.py`), `hosts.js`
     line 61, and `board-geom.py`'s stale comment.
   - **135:** the hops lab's first draw and its clip. Check every lab page for a drawn frame 0.
   - **136:** "no steps" and "turns round here" leave before "never the whole range" lands.
     Choose the words and report the times.
   - **139 (call 124):** run the corrected `tools/clearance.mjs` on the column, slice, range,
     gauge, turn, cards, room and legacy pages, and fix what it finds.

   Prove each changed module the kit's way:
   - its stills against `board-geom.py`;
   - 12 px clearance on every 60 fps frame of its moves, with the corrected clearance tool;
   - contrast;
   - seek order;
   - `check`, 0 errors.

   Make one 60 fps clip through `measure.py` for each changed move: the `b13` grow and the
   `b14` grow with the ease back, the singers' split, and each leap and hop with its pass placed.
   Run the board's tools with the system `python3 -I`.
3. **After the renders:**
   - Run the join tools on every changed boundary, then verify, roots, extents and passes.
   - Regenerate the contact sheet.
   - Look once at each changed moment: take-off, apex and landing of every leap and hop, beside
     the raw pass.

## Rules
- **Where you write:** only in P.
  - Allowed: `assets/lib/`, `lab/`, `tools/` (every tool change logged in `tools/CHANGES.md`),
    `merc/`, `assets/merc/`, `BUILD-GUIDE.md`, `lab/KIT-NOTES.md`, and DECISIONS.md from the
    next free number.
  - In HANDOFFS.md, only where a call names it: § The workbench (131), § The singers (132),
    § Chapter 1's marks (136).
  - Not allowed: STORYBOARD, BRIEF, FACTS, LEAD-ANSWERS, script.json, cues.json. Where a fix
    needs one of those to change, give the lead the exact new text in your hand-back.
- **Heavy jobs:** every one (a render, a Chromium run, a sheet, measure.py) goes through
  `$S/bin/heavy`, one at a time. Clear the HyperFrames extract-cache entries your renders add.
- **Notes for a restart:** keep `lab/KIT-NOTES.md` and `merc/NOTES.md` current, each with a "Fix
  round 02" section listing every call and its state, so a stop can resume from the files.
- **Disk:** about 2.3 GB free, shared, and the scene builds need most of it.
  - Keep this pass's growth under 150 MB.
  - Delete your own intermediates. Keep the pass dumps the join tools read.
  - Never delete anything you did not make or that the notes say to keep. If space runs short,
    stop and report.
- **Usage:** the account's weekly usage is near its limit. Work lean: one careful pass per
  check, no repeated sweeps, and re-render nothing beyond the leap and hop chunks unless a proof
  shows it is wrong.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Hand back
- **Calls 128 to 136 and 139:** for each, what changed, in which files, and its proof numbers.
- **The floor light:** which way you chose and why, and the take-off, apex and landing numbers
  beside the raw pass.
- **The re-renders:** chunks, frames, time per frame and disk; the joins.
- **For the lead's board edits:** the exact new numbers and times for STORYBOARD 6g and 6j (131)
  and 5e and 5f (136), and anything else the storyboard now contradicts.
- The contact sheet's path, and the stills of 9e and 9i beside the column.
- The disk this pass used.
- Anything a call asks that could not be done as written, with numbers and your recommendation.
