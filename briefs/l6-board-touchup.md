# Brief: finish Lesson 6's storyboard touch-up (after storyboard critic 02, the last)

Another agent started this touch-up and stopped on a usage limit before finishing. You finish it.
No critic reads the board after you (the owner allows two critic rounds, and both are done): the
director checks your diff and your check scripts' output, and then the kit step builds from the
board.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P6 = $S/l6film (the film's project)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

## What the touch-up applies
- **Storyboard critic 02's report**, saved verbatim at P6/review/storyboard-02/REPORT.md. Its
  scratch scripts are in P6/review/storyboard-02/work/: realfonts.py and realfonts.txt (the
  board's stills on real font metrics), fontm.py, widths.py, mine.py (transitions and pulses),
  wordcheck.py. Reuse what helps.
- **The director's calls 51 to 54** in P6/LEAD-ANSWERS.md. Read 25 to 54 for context. In short:
  - All nine items and the small ones are taken as the critic proposes.
  - Item 1: measured advances and ink heights from the four fonts in P6/assets/fonts/ go into
    tools/board_lib.py (PIL). Each counted pulse's peak becomes a still. Re-run the checks, and
    move what fails. A bead or its label pulses, never both.
  - Item 4: as proposed, with straight flights that fade out by 35 % of the way and in from 65 %.
  - Item 9: correct BRIEF.md (Intent and Practice link: no first-visit line; the guide's
    thirteen rows) and SCRIPT-DRAFT.md's s12 and s14 picture notes. Change notes only, never a
    line's words. Add the guide's thirteen rows to the board's "What the picture does not do".
  - Critic 01's item 4 (9b to 9e at 1.15x) stands.
  - No cue changes: tools/board-cues.json stays frozen. b29 stays as it is.

## Where the touch-up stands
- v2, the board before the touch-up, is kept in P6/review/storyboard-02/before/ (STORYBOARD.md,
  HANDOFFS.md, BRIEF.md, SCRIPT-DRAFT.md, DECISIONS.md and the three board scripts).
- Changed before the stop: STORYBOARD.md, tools/board_lib.py and tools/board-geom.py.
- Not yet changed: HANDOFFS.md, BRIEF.md, SCRIPT-DRAFT.md, DECISIONS.md and tools/CHANGES.md.
- First diff each changed file against before/ to see what is done. Read the board's head, its
  "what changed" table and § Build checks. Then finish every item.

## Read for the board's rules
- P6/STORYBOARD.md and P6/HANDOFFS.md in full.
- SKILL_DIR/SKILL.md § 4 and references/shot-grammar.md, as needed.
- The series' standing rules:
  - No type within 12 px of the floor horizon (y 840), any stroke or other type, on any frame.
  - A plate is its text box plus 4 px.
  - Nothing lands within 0.4 s of another landing in the same place.
  - Fades under 0.3 s are linear.
  - A block shown before it is said stands at ink-2 and lights line by line as said.
  - Slow-moving type sits in composited layers.
  - The lead subject fills 60 to 85 % of the frame in feature beats.
  - Holds fall in pauses, with the hosts' idle.

## Scope
- Edit STORYBOARD.md, HANDOFFS.md, DECISIONS.md (new entries from 109) and tools/board_lib.py,
  board-geom.py and board-sweep.py.
- Edit BRIEF.md and SCRIPT-DRAFT.md for item 9 only, and log tool changes in tools/CHANGES.md.
- Another agent works in P6/merc/ and tools/merc-*: do not touch those. Change no host
  placement, size, entrance or timing without saying so first in your hand-back.
- No rendering beyond any still you need; heavy jobs through $S/bin/heavy, one at a time.
- No voice, music, image or video service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Check, then hand back
Run both check scripts on the measured metrics, over the whole board including the new pulse
stills:

    python3 -I tools/board-geom.py
    python3 -I tools/board-geom.py --tight
    python3 -I tools/board-sweep.py

Hand back:
- What changed, item by item, with board times.
- The scripts' results: failures, and every clearance from 12 to 13 px.
- Anything not done, and why.
- Any new questions, each with your recommendation.
