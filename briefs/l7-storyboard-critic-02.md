# Storyboard round 02 (verification, the last): Lesson 7, "Slides, sirens and your range"

Round type: **storyboard, verification** (motion-designer skill, § 4 and § 9). You are a fresh
critic. Nobody has told you what the builder believes or intended, and nobody will. The previous
round's report is P7/review/storyboard-01/REPORT.md, and the board it judged (v1) is kept in
P7/review/storyboard-01/before/. Mark every one of its items, small ones included, FIXED, PARTLY
or STILL PRESENT, by your own check. Then hunt for anything new, above all anything the changes
broke. This is the last critic round the owner allows: what you leave unsaid will not be caught
before the build.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P7 = $S/l7film (this film)
P6 = $S/l6film (Lesson 6's film, the one before it: read only)
SERIES = $S/series-main/docs/plans/find-your-pitch (the series documents; read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer

## The artifact
- P7/STORYBOARD.md and P7/HANDOFFS.md (the board and its pixels, v2), P7/tools/board-cues.json
  (the board's frozen clock).
- The board names its own check scripts (P7/tools/board-geom.py, board-sweep.py, board_lib.py).
  Read them before you run them, and check their arithmetic against your own rather than
  trusting their verdicts. Run them with `$S/l5film/.venv/bin/python -I`.
- The board's own tables of what changed, what was decided and what is open are claims, like the
  rest of it.

## What it is built to
- P7/BRIEF.md, P7/FACTS.md (the only source for anything on screen), P7/SCRIPT.md (the clock, on
  scratch voices), P7/SCRIPT-DRAFT.md (each line's picture notes), P7/script.json, P7/cues.json.
  The script's words are locked: judge the picture. Anything wrong in the words goes in a short
  separate list at the end.
- P7/KIT-HYGIENE.md and the kit in P7/assets/lib: what the build starts from.
- The series: SERIES/MERC-BIBLE.md (the hosts), SERIES/PRODUCTION-PIPELINE.md §§ 3 and 4,
  SERIES/MASTER-PLAN.md § 5 (the colour code and type sizes), and SERIES/CURRICULUM.md's Lesson 7
  entry (its signature moment).
- Continuity: Lesson 6's board (P6/STORYBOARD.md, P6/HANDOFFS.md), its kit (P6/assets/lib), and
  its draft render P6/renders/film-draft-03.mp4 (its last three scenes, from about 8:30, are
  drafts). This film's frame 0 must be Lesson 6's tease picture: pull Lesson 6's own frames to
  check it. The board's reference still is in P7/review/storyboard-00/. No reference study folder
  exists; the bar is the skill's quality bar and the best of the kit's launch-film notes.
- SKILL_DIR/SKILL.md, SKILL_DIR/references/shot-grammar.md, and the kit's critic prompts and
  quality bar under SKILL_DIR/kit/business-motion-film/.

## The series' standing rules (hold the board to them)
- No type within 12 px of the floor horizon (y 840), of any stroke, or of other type, on any
  60 fps frame, moves and pulses included.
- A plate is its text box plus 4 px.
- Nothing lands within 0.4 s of another landing in the same place.
- A fade shorter than 0.3 s is linear, never eased.
- A block of lines on screen before it is said stands at ink-2 and lights line by line as said.
- Type that moves slowly is drawn in a composited layer, at sub-pixel positions.
- Outside the cards, at most about 20 words stand at once.
- The lead subject fills 60 to 85 per cent of the frame in feature beats.
- Every hold of 0.3 s or more falls in a pause, and pauses get the hosts' idle.
- Every voiced line has its speaker on screen; a host's sung sound has a breath in before it.
- A push or a pull parts the room's layers; its slowest frame corner moves more than 8 px a
  second; a move with no parallax is named a zoom.
- Any frame renders the same whether it is reached directly or after earlier frames.
- The care: nothing on screen scores, grades or celebrates a glide, and the guide and the
  voice-type bars carry no note names.
- It makes sense with the sound off.

## Do not read
P7/DECISIONS.md, P7/LEAD-ANSWERS.md, P7/NOTES.md, P7/PACING.md, P7/tools/CHANGES.md, anything
under P7/review/ but your own folder, storyboard-00 and storyboard-01 (its report, its work/ and
before/), and in P6: DECISIONS.md, LEAD-ANSWERS.md, NOTES.md, and anything under review/ or lab/.
They hold other people's opinions.

## What to do
- Read the board as a viewer would watch it, scene by scene, then check it as a builder would
  build it: the clearances, the landings, the handoffs and the frame fill by your own arithmetic
  from HANDOFFS, and every time against board-cues.json.
- The owner allows two storyboard rounds in all, and this is the second: raise everything now,
  be complete, not polite. Rank what must change before the build above what a component round's
  stills can settle.
- Work efficiently (the account's usage is near a weekly limit): one careful pass per check, no
  repeated sweeps.
- Return a ranked list of problems, most severe first, each with its board time and cue, what is
  wrong, why it matters to a viewer, and a concrete fix. Then the small ones. Then what needs a
  person (taste, sound, devices). End with **SHIP** or **ONE MORE PASS**.
- Write your report to P7/review/storyboard-02/REPORT.md. If you cannot write files, return the
  whole report as your final text; it will be saved verbatim.

## Rules
- Write nothing else in P7 or P6. Scratch work goes in P7/review/storyboard-02/work/ (under
  100 MB: the disk is short).
- No rendering. A few ffmpeg frame grabs from Lesson 6's render are fine; anything heavier goes
  through $S/bin/heavy, one job at a time.
- No voice, music, image or video service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.
