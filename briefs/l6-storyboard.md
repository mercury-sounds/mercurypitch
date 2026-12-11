# Brief: Lesson 6's storyboard (STORYBOARD.md and HANDOFFS.md)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P6 = $S/l6film (this film)
P5 = $S/l5film (Lesson 5's film: the model for every document and the kit; read only)
SERIES = /home/user/mercurypitch/.claude/worktrees/fix/docs/plans/find-your-pitch (main; read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

The script is locked for the storyboard: `P6/SCRIPT.md` (8:50.6 on the scratch clock),
`P6/script.json`, `P6/SCRIPT-DRAFT.md` (each line's picture notes and facts), `P6/BRIEF.md`,
`P6/FACTS.md` and the director's calls in `P6/LEAD-ANSWERS.md`. Two script critics read it
(`P6/review/script-01/`, `script-02/`). This step writes the board that the scene builders build
to. A fresh critic reads it next, at most twice (the owner's rule), so make it complete.

## Read first
- SKILL_DIR/SKILL.md §§ 3 to 5 (motion principles, the storyboard, the build) and
  SKILL_DIR/references/shot-grammar.md (name every shot in its vocabulary).
- SERIES/MERC-BIBLE.md (the hosts' performances), SERIES/PRODUCTION-PIPELINE.md §§ 3 and 4.
- P5/STORYBOARD.md and P5/HANDOFFS.md as the model of form and depth; the film kit in
  P5/assets/lib (what already exists: the room, the band chart, the chapter card, the hosts'
  gates, the tease, the end card); P5's board clock (`tools/board-cues.json`, `board-clock.py`).

## What the board must hold
1. One table, scene by scene and shot by shot: time | shot line (size, angle, lens, move, light,
   composition, time, the transition out) | what is on screen | what the moment is for | how it
   leaves | which object carries into the next shot. Times are on the scratch clock, each keyed to
   its cue or word, never a bare second.
2. Three signature moments you can describe without effect names. The tune's contour lifted off
   the chart and slid up and down while it keeps its shape is one of them.
3. A camera plan, the framings with their numbers, the hosts' performances per scene (who talks,
   listens, sings, idles; their sizes and places), the sounds and captions table (as P5's), and
   the scene table with one composition per scene.
4. HANDOFFS.md: the exact pixel place of every object carried across a cut, both sides.
5. Lesson 5's rules, learned from its critics, from the start:
   - no type within 12 px of the floor horizon, of any stroke or of other type, on any frame;
   - a plate is its text box plus 4 px;
   - nothing lands within 0.4 s of another landing in the same place;
   - a fade shorter than 0.3 s is linear, never eased (an eased short fade reads as a pop);
   - a block of lines on screen before it is said stands at ink-2 and lights line by line as each
     line is said;
   - type that moves slowly is drawn in a composited layer, at sub-pixel positions;
   - the lead subject fills the frame in feature beats (60 to 85 per cent), never a thin strip in
     a dark frame;
   - every hold of 0.3 s or more falls in a pause, and pauses get the hosts' idle;
   - Lesson 5's last frame is this film's first: the cold open starts on Lesson 5's tease picture.
6. Freeze the board's clock as P5 did (`tools/board-cues.json`), so later voice changes map to it.

## Rules
- Write only in P6: STORYBOARD.md, HANDOFFS.md, the board clock, `assets/scenes.js` and the root
  through `tools/gen-root.py` (read it first), and notes in P6/DECISIONS.md.
- No rendering beyond `check` on the root and any still you need to place an object; every heavy
  job through `$S/bin/heavy`, one at a time.
- No voice, music, image or video service. Never production. No attribution, emojis or model names
  in any file. Do not commit or push.

## Hand back
- The documents' paths and the scene table: scenes, lengths, and the cuts with what each carries.
- The three signature moments.
- The questions the director must answer before the build, each with your recommendation.
- Anything in the script the picture cannot do as written.
