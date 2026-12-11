# Component round 02 (verification, the last for this stage): Lesson 6's film kit

Round type: **component, verification** (motion-designer skill, § 5 and § 9). You are a fresh
critic. Nobody has told you what the builder believes or intended, and nobody will. The previous
round's report is P/review/critic-kit-01/REPORT.md: mark every one of its items, small ones
included, FIXED, PARTLY or STILL PRESENT by your own check, then hunt for anything new, above all
anything the fixes broke. This is the last critic round the owner allows for the kit: what you
leave unsaid will not be caught before the scenes are built on it.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film (this film)
P5 = $S/l5film (Lesson 5's film, the one before it: read only)
SERIES = /home/user/mercurypitch/.claude/worktrees/fix/docs/plans/find-your-pitch (read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer

## The artifact
The kit every scene of this film will be built on:
- the code in `P/assets/lib/` (load order in `scripts.txt`);
- its lab pages in `P/lab/kit-src/`;
- its stills and clips in `P/lab/kit-*/`;
- `P/BUILD-GUIDE.md`, which the scene builders will work from.

The hosts' passes it places are in `P/assets/merc/`, described in `P/merc/PASSES.md`.

## What it is built to
- P/STORYBOARD.md and P/HANDOFFS.md: the final board and its pixels.
- P/BRIEF.md and P/FACTS.md: the only source for anything on screen.
- The board's checks in P/tools/ (board_lib.py, board-geom.py, board-sweep.py). Read any script
  before you run it.
- SERIES/MERC-BIBLE.md, SERIES/PRODUCTION-PIPELINE.md §§ 2 to 4, SERIES/MASTER-PLAN.md § 5.
- SKILL_DIR/SKILL.md, SKILL_DIR/references/shot-grammar.md (§ 4: a dolly needs parallax between
  depth layers) and the kit's critic prompts and quality bar under
  SKILL_DIR/kit/business-motion-film/.
- Continuity: P5's kit (P5/assets/lib) and its render P5/renders/film-draft-02.mp4. This film's
  frame 0 must be Lesson 5's tease picture on its pixels, with the differences HANDOFFS lists.

## The series' standing rules (hold the kit to them)
- No type within 12 px of the floor horizon (y 840), of any stroke, or of other type, on any frame.
- A plate is its text box plus 4 px.
- Nothing lands within 0.4 s of another landing in the same place.
- A fade shorter than 0.3 s is linear, never eased.
- A block of lines on screen before it is said stands at ink-2 and lights line by line as said.
- Type that moves slowly is drawn in a composited layer, at sub-pixel positions.
- The lead subject fills 60 to 85 per cent of the frame in feature beats.
- Every animated value is a function of timeline time only; any frame renders the same every time.

## Do not read
P/DECISIONS.md, P/LEAD-ANSWERS.md, anything under P/review/ but your own folder and
P/review/critic-kit-01/ (its report and work/), P5/DECISIONS.md and anything under P5/review/. They hold other people's opinions. The kit's own result files in
`P/lab/kit-*` (RESULTS.md, COMPARE.md, WIDTHS.md, MOVES.md and the like) are the builder's claims:
test them, do not trust them.

## What to do
- Look first, as a viewer: pull your own frames from every clip, and look at every still. Judge
  each module against the board: the tune chart and **the lift** (signature 1), the camera's
  framings and moves (does each move show its parallax), the pass into the first bead, the hosts'
  placing, sizes and entrances, frame 0 against Lesson 5's frame, and every drawing the board
  names.
- Then measure, as a builder would: positions against HANDOFFS, clearances on rendered pixels,
  contrast, motion (frozen spans, eased short fades, determinism), and whether BUILD-GUIDE.md
  lets a scene builder build a scene without guessing.
- You may render a lab still or a short clip yourself through `P/tools/lab.mjs`, always through
  `$S/bin/heavy`, one job at a time.
- This is the second and last round for this stage. Raise everything now, ranked, each with its
  module, what is wrong, why it matters to a viewer, and a concrete fix. Then the small ones. Then
  what needs a person. End with **SHIP** or **ONE MORE PASS**.
- Write your report to P/review/critic-kit-02/REPORT.md. If you cannot write files, return the
  whole report as your final text; it will be saved verbatim.

## Rules
- Write nothing else in P or P5. Scratch work goes in P/review/critic-kit-02/work/.
- No voice, music, image or video service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.
