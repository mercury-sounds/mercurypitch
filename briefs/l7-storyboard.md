# Brief: Lesson 7's storyboard (STORYBOARD.md and HANDOFFS.md)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P7 = $S/l7film (this film)
P6 = $S/l6film (Lesson 6's film: the model for every document and the kit; read only)
SERIES = $S/series-main/docs/plans/find-your-pitch (origin/main d6394254e; read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)
PY = $S/l5film/.venv/bin/python (run it with -I; install nothing)

The script is locked for the storyboard:
- `P7/SCRIPT.md` (9:09.4 on the scratch clock), `P7/script.json` and `P7/cues.json`;
- `P7/SCRIPT-DRAFT.md` (each scene's picture notes and each line's facts);
- `P7/BRIEF.md` and `P7/FACTS.md`;
- the director's calls in `P7/LEAD-ANSWERS.md` (1 to 40).

Two script critics read it (`P7/review/script-01/`, `script-02/`). This step writes the board that
the scene builders build to. A fresh critic reads it next, at most twice (the owner's rule), so
make it complete.

## Read first
- SKILL_DIR/SKILL.md §§ 3 to 5 (motion principles, the storyboard, the build), and
  SKILL_DIR/references/shot-grammar.md: name every shot in its vocabulary.
- SERIES/MERC-BIBLE.md (the hosts' performances), and SERIES/PRODUCTION-PIPELINE.md §§ 3 and 4.
- **Lesson 6 as the model of form and depth:**
  - P6/STORYBOARD.md and P6/HANDOFFS.md;
  - P6/BUILD-GUIDE.md and P6/KIT-PASS.md;
  - P6/LEAD-ANSWERS.md's sections on the storyboard: "Calls on storyboard v1's questions",
    "Calls on storyboard critic 01" and "Calls on the board's fix round".
- **The kit you have** (copied from Lesson 6) in P7/assets/lib: the room, the chart and its
  bands, the chapter card, the hosts' gates, the camera rig and its moves, the guide, the tease
  and the end card.
- P7/KIT-HYGIENE.md: what the build's first step moves into the kit. Board against the kit as it
  will be after that step, and say where a shot needs a hygiene item.
- Lesson 6's board clock: `P6/tools/board-cues.json` and `P6/tools/board-clock.py`.

## What the board must hold
1. **One table, scene by scene and shot by shot:**
   - time | shot line | what is on screen | what the moment is for | how it leaves | which
     object carries into the next shot;
   - the shot line gives size, angle, lens, move, light, composition, time and the transition
     out;
   - every time is on the scratch clock and keyed to its cue or word, never a bare second.
2. **Three signature moments** you can describe without effect names. One is CURRICULUM's: the
   siren's glowing line sweeping the chart, with the band lit and the edges dimmed. The band is
   labelled "middle" (call 38).
3. **The plans and tables, as Lesson 6's:**
   - a camera plan, with the framings and their numbers;
   - the hosts' performances, scene by scene: who talks, listens, sings and idles, and their
     sizes and places;
   - the sounds and captions table;
   - the scene table, with one composition per scene.
4. **HANDOFFS.md:** the exact pixel place of every object carried across a cut, on both sides.
5. **The series' rules from the start** (Lessons 5 and 6 learned them from their critics):
   - **Clearance:**
     - no type within 12 px of the floor horizon, of any stroke or of other type;
     - this holds on every 60 fps frame, in motion too (Lesson 6, 148 and 149);
     - a plate is its text box plus 4 px.
   - **Landings and fades:**
     - nothing lands within 0.4 s of another landing in the same place;
     - a fade shorter than 0.3 s is linear, never eased;
     - a block of lines on screen before it is said stands at ink-2, and lights line by line as
       each line is said.
   - **Type and the frame:**
     - type that moves slowly is drawn in a composited layer, at sub-pixel positions;
     - outside the cards, at most about 20 words stand at once (call 34);
     - the lead subject fills the frame in feature beats (60 to 85 per cent), never a thin strip
       in a dark frame.
   - **Holds:** every hold of 0.3 s or more falls in a pause, and pauses get the hosts' idle.
   - **The hosts:** every voiced line has its speaker on screen (Lesson 6, 141). A host's sung
     sound has a breath in before it.
   - **The camera:**
     - a push or a pull parts the room's layers at the turn's rates (Lesson 6, 132);
     - its slowest frame corner moves more than 8 px a second (Lesson 6, 115);
     - name it a zoom if it has no parallax.
   - **Seek order:** any frame renders the same whether it is reached directly or after earlier
     frames.
   - **The first frame:** Lesson 6's last frame is this film's first. The cold open starts on
     Lesson 6's tease picture (its scene `s13-next`) as a finished frame.
   - **The care:**
     - the care frame holds the comfort line and the stop line only (call 23);
     - the doctor lines are type at full size through their voiced line, and 1 s after;
     - nothing on screen scores, grades or celebrates a glide;
     - no note names on the guide or on the voice-type bars.
6. **Freeze the board's clock** as Lesson 6 did (`tools/board-cues.json`), so that later voice
   changes map to it.

## Rules
- Write only in P7:
  - STORYBOARD.md and HANDOFFS.md;
  - the board clock;
  - `assets/scenes.js`, and the root through `tools/gen-root.py` (read it first);
  - notes in P7/DECISIONS.md.
- No rendering beyond `check` on the root and any still you need to place an object. Every heavy
  job goes through `$S/bin/heavy`, one at a time. Lesson 6's final run may need the machine
  beside you.
- No voice, music, image or video service. Never production.
- No attribution, emojis or model names in any file. Do not commit or push.
- Disk is short: about 2.6 GB free, shared. Keep your new files under 100 MB.
- Keep `P7/NOTES.md` current, so that a restart can resume.

## Hand back
- The documents' paths, and the scene table: the scenes, their lengths, and the cuts with what
  each carries.
- The three signature moments.
- Which KIT-HYGIENE items the board relies on.
- The questions the director must answer before the build, each with your recommendation.
- Anything in the script that the picture cannot do as written.
