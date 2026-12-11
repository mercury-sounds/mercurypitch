# Brief: Lesson 6's film, the scenes (common to every scene group)

You build one group of scenes of the film of Find Your Pitch, Lesson 6, "Intervals: the distance
between notes". Each scene is its own HyperFrames sub-composition on the film's one clock, built
on the shared kit and proven in its lab. Your group's own brief names your scenes and anything
particular to them.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
R = /home/user/mercurypitch/.claude/worktrees/fix (read-only checkout of main: never change it,
never run pnpm there)
P = $S/l6film (the film's HyperFrames project)
SKILL_DIR = R/.claude/skills/motion-designer

## Rules
- Write only your scenes' files: `P/compositions/<scene-id>.html` and `P/lab/<scene-id>/`
  (stills, clips, `BUILD-NOTES.md`). Another builder works on another group at the same time.
- Never edit any of these:
  - the kit (`P/assets/lib/`), the passes (`P/assets/merc/`, `P/merc/`) or the tools;
  - STORYBOARD, HANDOFFS, DECISIONS, LEAD-ANSWERS, BRIEF, FACTS, script.json or cues.
- If the kit lacks something, or the board cannot be built as written, build the smallest local
  version in your scene and say so in your hand-back, with the numbers. The director decides, and
  may promote it into the kit for everyone.
- Every heavy job (a lab render, a clip, a Chromium pass) goes through `$S/bin/heavy <command>`,
  one at a time.
- Every animated value is a function of timeline time only: no timers, no unseeded randomness, no
  `repeat: -1`.
- Every time comes from the clock (`L.at`, `L.word`, `L.cue`), never a typed second other than 0
  and the scene's length. `tools/clock-lint.py` must print nothing for your files.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.
- On screen only what FACTS and the board say: every number and claim is the board's.

## Read first
1. `P/BUILD-GUIDE.md`, all of it: the clock, your files, the scene skeleton, the rules that cost
   a render, the kit table and proving a scene.
2. From `P/STORYBOARD.md`:
   - your scenes' rows (the section your group brief names);
   - § Persistent actors, § Codes and § Type;
   - § Build checks for your rows, with their landing table and clearance list;
   - § The hosts' performances for your scenes.
3. From `P/HANDOFFS.md`:
   - your scenes' sections;
   - § Framings, the camera moves and the cuts (your first and last frames are fixed there);
   - the provisional values.
4. The board's checks: `P/tools/board_lib.py`, `board-geom.py` and `board-sweep.py`. Their numbers
   are the ones you build to (`--dump <row>` prints one still's boxes in screen pixels).
5. The kit:
   - the headers of the kit files you call (`P/assets/lib/*.js`: every option is documented
     there);
   - the kit's lab pages in `P/lab/kit-src/`, as working examples;
   - `P/merc/PASSES.md` for the hosts: which pass and chunk, how a scene places it, and
     `assets/merc/roots.js`. S12 cancels the root.
6. `SKILL_DIR/SKILL.md` § 3, § 5 and § 10, and `references/shot-grammar.md` for the shots your
   rows name.

## Build
- One sub-composition per scene, in the skeleton BUILD-GUIDE shows, loading the kit through the
  root's script list.
- Carried objects land on the same pixels on both sides of every cut. Prove it with stills of
  your first and last frames, within 2 px.
- Every framing your scene lands is where HANDOFFS puts it: take a still at each landed framing.
  Every camera move shows its tell: the layers part on a push or a pull.
- Hosts come from their passes, placed as PASSES.md says.
- The board's motion rules hold:
  - things land slowly enough to read and leave fast;
  - no two landings closer than 0.4 s;
  - fades under 0.3 s are linear;
  - every hold of 0.3 s or more falls in a pause, with the hosts' idle;
  - the frame never stops and starts all at once.

## Standing calls from the first groups (LEAD-ANSWERS 98 to 101)
- A label whose 12 px slide would pass within 12 px of a stroke or of other type comes in at its
  place by alpha alone: take the alpha, not the slide, from `L.swap` or `L.fade`, and say so in
  BUILD-NOTES (LEAD-ANSWERS 100).
- A text block whose lines land at different times sits in one element with
  `data-own="<block>"`, so the probe reads its lines as one block (LEAD-ANSWERS 101).
- The kit marks a chapter card's layer and every lit bead's halo `data-clear-skip`, so the probe
  does not pair them (LEAD-ANSWERS 102 and 103); the bead itself is still measured.
- Under every chapter card the drawing's strokes (the line, the beads, the measures) stand at
  10 % and its rows at 25 %, so nothing strikes through the title (LEAD-ANSWERS 114). A stroke
  that crosses the title's ink, or stands in a gap of it (a measure, a block's edge), stands at 0
  under the card (LEAD-ANSWERS 121).
- Every slow push or pull moves the frame's corners more than 8 px a second (LEAD-ANSWERS 115).
- Holds inside speech are not pauses, and a host talking at 240 px is not motion: give the frame
  a motion tied to the words being said, as LEAD-ANSWERS 113 does for S5 and S7.
- A line at alpha 0 keeps its old paths in the kit, and the stale paths change how a visible line's
  edges are drawn after a seek. Take a faded-out line (a ghost, a spent trace) out of the paint with
  `display: none` while it is out, as S7 does (LEAD-ANSWERS 120). Check that any frame renders the
  same whatever was rendered before it.
- Remaining holds of 0.1 to 0.2 s inside speech are measured again on the final passes; a hold of
  0.4 s or more inside speech still gets a motion tied to its word (LEAD-ANSWERS 113 and 120).
- The board measures outlines, stroked circles and echo rings to their ink (LEAD-ANSWERS 79 and
  98), and agrees with a render to within about 1 px. Where your render reads under 12 px and the
  board 12 or more, build the smallest local fix (a chip's pulse at 1.06, a ring at 1.9 times),
  and report both numbers.
- Group A's lab tools in `P/lab/s01-cold-open/` may save you time: `probe.mjs` with `probe-lib.js`
  (the DOM against HANDOFFS, and both sides of a cut at one film time), `prove.sh`, `contrast.sh`,
  `cuts.py` and `sheet.py`. They are not part of the kit and not yet reviewed. Read any script
  before you run it, and copy what you use into your own lab folder; never edit it there.

## Prove
BUILD-GUIDE § Proving a scene is the checklist, all of it, with its commands. For each scene:
- Lab stills at the times its build checks name, at its first and last frames, and at each landed
  framing.
- A 30 fps draft clip of the whole scene with its sound, or of each part for a scene over 40 s,
  for the critic.
- 60 fps clips of each camera move and of each signature moment, and `measure.py render` on them
  and on the draft clip (SKILL_DIR/scripts).
- `tools/clearance.mjs <scene-id>`: 0 failures over every second of the scene. Report any pair it
  lists under 12 px, unless it is lines of one text block, or a number and its own underline
  (LEAD-ANSWERS 96).
- Contrast at the times your labels settle (`check lab/<scene-id>/proj --at=...`): no settled
  label under 4.5:1.
- The root `check`: 0 errors.
- clock-lint silent.
- `merc-tags.py <scene-id> --check`.

Look at every still yourself before you hand back.

## After you hand back
The director sends your group's labs to a fresh critic (a component round, at most two rounds)
and gives you its report to fix. Keep your lab folders where a critic can find them.

## Hand back
Per scene:
- the file;
- the rows built, and the anchor (cue or word) each row keys off;
- the stills and clips, by path;
- the handoff and framing checks, with their numbers;
- measure.py's summary;
- what you could not build as written, with numbers;
- what you built locally that the kit might offer;
- any provisional HANDOFFS value you confirmed, with the still;
- open questions, each with your recommendation.
