# Brief: Lesson 7's film, the hosts' passes on the scratch clock

You render Merc's and Tavi's performances for the film of Find Your Pitch, Lesson 7, "Slides,
sirens and your range". They are pre-rendered WebGL passes (straight-alpha WebM, chunked per
scene), as Lessons 5 and 6 made them, so that the kit critic and the scene builders see the hosts
acting.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film (this film: its `tools/merc-*`, `assets/merc-lib/` and the scratch clock are in place)
P6 = $S/l6film (Lesson 6's film: the model; read only)
SERIES = $S/series-main/docs/plans/find-your-pitch (read only)

## Rules
- Write only in P:
  - `merc/`, `assets/merc/` and `tools/merc-*`, with every tool change logged in
    `tools/CHANGES.md`;
  - DECISIONS.md from its next free number.
- Do not edit STORYBOARD, HANDOFFS, BRIEF, FACTS, LEAD-ANSWERS, script.json, cues.json or
  `assets/lib/`. The kit is built, and its critic comes after you.
- Every heavy job (every pass, every Chromium run) goes through `$S/bin/heavy <command>`, one at a
  time.
- **Disk:** about 2.5 GB free, shared, and the scene builds need most of it. Keep the passes,
  chunks and sheets under 250 MB (Lesson 6's took about 155 MB). Delete your own intermediates,
  and clear the cache entries your renders add. Never delete anything you did not make.
- The account's weekly usage is near its limit: work lean, and do not repeat a render that
  passed.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Read first
- Lesson 6's step: its brief `$S/briefs/l6-film-merc.md`, P6/merc/PASSES.md and P6/merc/shots/.
- SERIES/PRODUCTION-PIPELINE.md §§ 3 and 4 (the Merc traps) and SERIES/MERC-BIBLE.md.
- This film:
  - STORYBOARD § The hosts' performances, § The world (where the hosts stand, their sizes and
    entrances) and the host rows in the shot tables;
  - HANDOFFS' host places and sizes;
  - `cues.json`. Board times map to it through `tools/board-clock.py`.

## What to do
1. **Shots.** Adapt `tools/merc-shots.py` to this film's performances (STORYBOARD § The hosts'
   performances), and write `merc/shots/*.json`.
   - **Places and moves:**
     - frame 0: both right of the column at 300 px, turned toward it, as Lesson 6's tease
       leaves them; Tavi turns to Merc over 0.15 to 0.55;
     - the slide out to the right at the hook;
     - both absent through the title, then both leap in from opposite edges as it leaves;
     - the corners from then on, with the size changes in place (240 px under chapters 2 to 5,
       300 px from "Sing it", 400 px on the end card);
     - Merc's two hops in the recap's break, and the end card.
   - **Singing:**
     - Merc sings the tune, with a breath in before it;
     - the singer rides each siren with `ride`, which is in the pinned bundle;
     - the two models go in turn, each with a breath in;
     - neither host sings the climb or the six notes of chapter 5.
   - **Talking and the pauses:**
     - hosts talk on their own lines and listen while the other talks;
     - in the pauses the board names, both idle with no arcs;
     - in the viewer's turn both stand still and never `listen`;
     - Tavi's looks to the care card in 10d rest on the guide between them.
   - Time everything from cues, never from typed seconds.
2. **Chunks**, at scene boundaries, each rendered at the largest size it is shown at. Prove that
   the chunks join at two boundaries (`tools/merc-joins.py`).
3. **Render** the passes at **30 fps**, longest first (trap 9), on the pinned Chromium,
   Playwright and bundle (`assets/merc-lib/BUILD.json`); say if anything differs from Lesson
   6's pin. The final 60 fps passes come after the final voices re-time the film. Log each
   pass's frames, size and time per frame.
4. **Look** at stills on one contact sheet (`tools/merc-sheet.py`):
   - frame 0 and Tavi's turn;
   - the slide-out;
   - both leaps, in the air and settled;
   - the corner pair talking and listening;
   - each sung line with its arcs: the tune, the three sirens ridden, the two models;
   - both idle with no arcs in a pause, and both still in the viewer's turn;
   - the size changes, Merc's hops, and the last frame.
5. **For the scene builders**, write `merc/PASSES.md`: each pass and chunk (file, frames, size,
   and the first and last cue it covers), where the feet sit in a pass's frame, and how a scene
   places and scales a pass.

## Hand back
- The passes, chunks and render times, and the disk they use.
- The join proof.
- The contact sheet's path.
- PASSES.md.
- Anything a scene builder must know.
- What in the board the passes cannot do as written, with numbers.
- Open questions, each with your recommendation.
