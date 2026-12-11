# Storyboard round 01: Lesson 6, "Intervals: the distance between notes"

Round type: **storyboard** (motion-designer skill, § 4 and § 9). You are a fresh critic. Nobody
has told you what the builder believes or intended, and nobody will.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P6 = $S/l6film (this film)
P5 = $S/l5film (Lesson 5's film, the one before it: read only)
SERIES = /home/user/mercurypitch/.claude/worktrees/fix/docs/plans/find-your-pitch (read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer

## The artifact
- P6/STORYBOARD.md and P6/HANDOFFS.md (the board and its pixels), P6/tools/board-cues.json (the
  board's frozen clock).

## What it is built to
- P6/BRIEF.md, P6/FACTS.md (the only source for anything on screen), P6/SCRIPT.md (the clock, on
  scratch voices), P6/SCRIPT-DRAFT.md (each line's picture notes), P6/script.json, P6/cues.json.
  The script's words are locked: judge the picture. Anything wrong in the words goes in a short
  separate list at the end.
- The series: SERIES/MERC-BIBLE.md (the hosts), SERIES/PRODUCTION-PIPELINE.md §§ 3 and 4,
  SERIES/MASTER-PLAN.md § 5 (the colour code).
- Continuity: Lesson 5's board (P5/STORYBOARD.md, P5/HANDOFFS.md), its kit (P5/assets/lib), and
  its draft render P5/renders/film-draft-02.mp4. This film's frame 0 must be Lesson 5's tease
  picture: pull Lesson 5's own frames to check it. No reference study folder exists; the bar is
  the skill's quality bar and the best of the kit's launch-film notes.
- SKILL_DIR/SKILL.md, SKILL_DIR/references/shot-grammar.md, and the kit's critic prompts and
  quality bar under SKILL_DIR/kit/business-motion-film/.

## The series' standing rules (hold the board to them)
- No type within 12 px of the floor horizon (y 840), of any stroke, or of other type, on any frame.
- A plate is its text box plus 4 px.
- Nothing lands within 0.4 s of another landing in the same place.
- A fade shorter than 0.3 s is linear, never eased.
- A block of lines on screen before it is said stands at ink-2 and lights line by line as said.
- Type that moves slowly is drawn in a composited layer, at sub-pixel positions.
- The lead subject fills 60 to 85 per cent of the frame in feature beats.
- Every hold of 0.3 s or more falls in a pause, and pauses get the hosts' idle.
- It makes sense with the sound off.

## Do not read
P6/DECISIONS.md, P6/LEAD-ANSWERS.md, anything under P6/review/ but your own folder, P5/DECISIONS.md
and anything under P5/review/. They hold other people's opinions.

## What to do
- Read the board as a viewer would watch it, scene by scene, then check it as a builder would build
  it: the clearances, the landings, the handoffs and the frame fill by your own arithmetic from
  HANDOFFS, and every time against board-cues.json.
- The owner allows two storyboard rounds in all. Raise now everything you would raise in a second
  round: be complete, not polite.
- Return a ranked list of problems, most severe first, each with its board time and cue, what is
  wrong, why it matters to a viewer, and a concrete fix. Then the small ones. Then what needs a
  person (taste, sound, devices). End with **SHIP** or **ONE MORE PASS**.
- Write your report to P6/review/storyboard-01/REPORT.md. If you cannot write files, return the
  whole report as your final text; it will be saved verbatim.

## Rules
- Write nothing else in P6 or P5. Scratch work goes in P6/review/storyboard-01/work/.
- No rendering. A few ffmpeg frame grabs from Lesson 5's render are fine; anything heavier goes
  through $S/bin/heavy, one job at a time.
- No voice, music, image or video service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.
