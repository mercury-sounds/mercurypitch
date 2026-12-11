# Verification round: Lesson 7's film kit and the hosts' passes

Round type: **verification** (motion-designer skill, § 9), on the same artifact as a component
round (§ 5). You are a fresh critic. Nobody has told you what the builders believe, intended or
changed, and nobody will.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film (this film: "Slides, sirens and your range")
P6 = $S/l6film (Lesson 6's film, the one before it; read only)
SERIES = $S/series-main/docs/plans/find-your-pitch (the series documents; read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer

## The previous round
- **The first critic's report:** `P/review/critic-kit-01/REPORT.md`. Its evidence (sheets and
  `scan.csv`) is in `P/review/critic-kit-01/work/`.
- **Mark every item in it** FIXED, PARTLY or STILL PRESENT, with your own measurement for each.
  - The board can change between rounds. Judge each item against the board as it stands now.
  - Re-measure every item yourself. Do not carry over the first critic's numbers.
- **Then hunt for anything new,** above all anything those changes could have broken.

## The artifact
Every scene of this film will be built on two things.

**The kit:**
- the code in `P/assets/lib/` (load order in `scripts.txt`);
- its lab pages in `P/lab/kit-src/`;
- its stills and clips in `P/lab/kit-*/`;
- `P/BUILD-GUIDE.md`, which the scene builders will work from.

**The hosts' passes:**
- Merc's and Tavi's performances, pre-rendered as straight-alpha WebM in `P/assets/merc/`.
- They are rendered at 30 fps on the scratch clock. The final passes, at 60 fps, follow the final
  voices.
- Made from `P/merc/shots/*.json` by `P/tools/merc-*`, and described for the scene builders in
  `P/merc/PASSES.md`.
- Their contact sheet is `P/merc/review/contact-sheet.png`.

## What it is built to
- **The board:** P/STORYBOARD.md and P/HANDOFFS.md (the final board and its pixels), and
  P/tools/board-cues.json (the board's frozen clock).
- **The board's checks:** P/tools/board_lib.py, board-geom.py and board-sweep.py.
  - Read any script before you run it.
  - Run these with the system `python3 -I`.
- **The sources:** P/BRIEF.md, P/FACTS.md (the only source for anything on screen),
  P/SCRIPT.md (the clock, on scratch voices), P/script.json and P/cues.json.
- **The kit's starting point:** P/KIT-HYGIENE.md, what the kit was to carry over and fix from
  Lesson 6's.
- **The series:**
  - SERIES/MERC-BIBLE.md (the hosts);
  - SERIES/PRODUCTION-PIPELINE.md §§ 2 to 4;
  - SERIES/MASTER-PLAN.md § 5 (the colour code and type sizes);
  - SERIES/CURRICULUM.md's Lesson 7 entry.
- **The skill:**
  - SKILL_DIR/SKILL.md;
  - SKILL_DIR/references/shot-grammar.md (§ 4: a push needs parallax between depth layers);
  - the kit's critic prompts and quality bar under SKILL_DIR/kit/business-motion-film/.
- **Continuity:**
  - P6's kit (P6/assets/lib) and its hosts' passes (P6/assets/merc, P6/merc/PASSES.md);
  - its draft render P6/renders/film-draft-03.mp4, whose last three scenes, from about 8:30, are
    drafts.
  - This film's frame 0 must be Lesson 6's tease picture on its pixels, hosts included, with
    only the differences HANDOFFS lists.

## The series' standing rules (hold the kit and the passes to them)
- **Type and space:**
  - No type within 12 px of the floor horizon (y 840), of any stroke, or of other type, on any
    60 fps frame, moves and pulses included.
  - A plate is its text box plus 4 px.
  - Outside the cards, at most about 20 words stand at once.
- **Timing:**
  - Nothing lands within 0.4 s of another landing in the same place.
  - A fade shorter than 0.3 s is linear, never eased.
  - A block of lines on screen before it is said stands at ink-2 and lights line by line as said.
  - Every hold of 0.3 s or more falls in a pause, and pauses get the hosts' idle.
- **Motion and the camera:**
  - Type that moves slowly is drawn in a composited layer, at sub-pixel positions.
  - The lead subject fills 60 to 85 per cent of the frame in feature beats.
  - A push or a pull parts the room's layers; its slowest frame corner moves more than 8 px a
    second; a move with no parallax is named a zoom.
  - Every animated value is a function of timeline time only: any frame renders the same whether
    it is reached directly or after earlier frames.
- **The hosts:**
  - Every voiced line has its speaker on screen.
  - A host's sung sound has a breath in before it.
  - Only the host making a sound shows arcs.
- **The care:** nothing on screen scores, grades or celebrates a glide, and the guide and the
  voice-type bars carry no note names.
- It makes sense with the sound off.

## Do not read
They hold other people's opinions:
- in P: DECISIONS.md, LEAD-ANSWERS.md, NOTES.md, PACING.md, tools/CHANGES.md, lab/KIT-NOTES.md,
  merc/NOTES.md, and anything under P/review/ but your own folder and `critic-kit-01/`;
- in P6: DECISIONS.md, LEAD-ANSWERS.md, NOTES.md, and anything under review/ or lab/.

The builders' own result files are claims to test, not to trust:
- the kit's, in `P/lab/kit-*`: PROOFS.md, RESULTS.md, SEEK.md, COMPARE.md and the like;
- the passes', in `P/merc/review/`: joins.md, verify.md, extents.md, inputs.md and the like.

## What to do
**Verify first.** Take the first report's items in order and settle each one on pixels or
numbers you produce yourself.

**Then look, as a viewer.** Pull your own frames from every clip, and look at every still and the
contact sheet. Judge each module against the board:
- the three signature moments: the slice, the siren and its two returns, and the climb;
- the camera's framings and moves (each push and pull shows its parallax; a move without it is
  named a zoom on the board);
- the column, the range chart, the key, the workbench, the lips and the side view, the range
  bracket, the push gauge, the bands and the singers with the bar that parts, the guide and its
  head, the turn, the mix-up, the recap, the two cards, the grid and the folds;
- the hosts:
  - their places, sizes, entrances and exits;
  - their performances in the passes: talking and listening, each sung sound with its breath and
    arcs, each siren ridden, the pauses, and the viewer's turn;
- frame 0 against Lesson 6's frame.

**Then measure, as a builder would:**
- positions against HANDOFFS;
- clearances on rendered pixels;
- contrast;
- motion: frozen spans, eased short fades and determinism;
- whether the passes keep the board's host rows on the cues' times (board times map to cues.json
  through P/tools/board-clock.py);
- whether the passes join cleanly where one ends and the next begins;
- whether BUILD-GUIDE.md and PASSES.md let a scene builder build a scene, and place and scale its
  passes, without guessing.

**Rendering your own frames.** You may render a lab still or a short clip through
`P/tools/lab.mjs`, or grab frames from a pass or a render with ffmpeg.
- Every heavy job goes through `$S/bin/heavy`, one at a time.
- Set `HYPERFRAMES_EXTRACT_CACHE_DIR` to a folder of your own in /dev/shm, and delete that folder
  after each render.

**Work efficiently.** The account's usage is near a weekly limit: one careful pass per check, and
no repeated sweeps. Spend your effort where the first report found problems and on whatever its
fixes could have touched.

## The report
This is the stage's last critic round: the owner allows two. After it, the lead makes the calls,
one fix pass follows with no third critic, and the owner looks at the polish. So raise everything
now.
- **First, the first report's items,** in its order: FIXED, PARTLY or STILL PRESENT, and the
  measurement behind each.
- **Then new problems, ranked,** most severe first. Give each its module or pass, its board time
  and cue where it has one, what is wrong, why it matters to a viewer, and a concrete fix.
- Then the small ones.
- Then what needs a person (taste, sound, devices).
- End with **SHIP** or **ONE MORE PASS**.
- Write it to P/review/critic-kit-02/REPORT.md. If you cannot write files, return the whole
  report as your final text; it will be saved verbatim.

## Rules
- Write nothing else in P or P6. Scratch work goes in P/review/critic-kit-02/work/, under 100 MB:
  the disk is short and shared.
- No voice, music, image or video service. Never production. No commits or pushes.
- No attribution, emojis or model names in any file.
