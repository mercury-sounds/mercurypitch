# Brief: Lesson 7's film, the scenes (common to every scene group)

You build one group of scenes of the film of Find Your Pitch, Lesson 7, "Slides, sirens and your
range". Each scene is its own HyperFrames sub-composition on the film's one clock, built on the
shared kit and proven in its lab. Your group's own brief names your scenes and anything
particular to them.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
R = /home/user/mercurypitch/.claude/worktrees/fix (a read-only checkout of main: never change it,
never run pnpm there)
P = $S/l7film (the film's HyperFrames project)
SKILL_DIR = R/.claude/skills/motion-designer

## Rules
- **Where you write:** only your scenes' files, `P/compositions/<scene-id>.html` and
  `P/lab/<scene-id>/` (stills, clips, `BUILD-NOTES.md`). Another builder works on another group
  at the same time.
- **Never edit any of these:**
  - the kit (`P/assets/lib/`), the passes (`P/assets/merc/`, `P/merc/`) or the tools;
  - STORYBOARD, HANDOFFS, BUILD-GUIDE, DECISIONS, LEAD-ANSWERS, BRIEF, FACTS, script.json or
    cues.json.
- **If the kit lacks something, or the board cannot be built as written:**
  - build the smallest local version in your scene;
  - say so in your hand-back, with the numbers.

  The director decides, and may promote it into the kit for everyone.
- **Heavy jobs:** every one (a lab render, a clip, a Chromium pass) goes through
  `$S/bin/heavy <command>`, one at a time.
  - Give each render its own `HYPERFRAMES_EXTRACT_CACHE_DIR` in /dev/shm, and delete that folder
    after the render.
- **Time:**
  - Every animated value is a function of timeline time only: no timers, no unseeded randomness,
    no `repeat: -1`.
  - Every time comes from the clock (`L.at`, `L.word`, `L.cue`), never a typed second other than
    0 and the scene's length. `tools/clock-lint.py` must print nothing for your files.
- **Disk:** the machine's disk is short and shared. Keep your group under 400 MB.
  - Keep each scene's latest stills and clips, the ones a critic needs.
  - Delete superseded clips and renders as you replace them.
  - Never delete anything you did not make.
- **Usage:** the account's weekly usage is near its limit. Work lean: one careful pass per check,
  no repeated sweeps.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.
- On screen only what FACTS and the board say: every number and claim is the board's.

## Read first
1. `P/BUILD-GUIDE.md`, all of it: the clock, your files, the scene skeleton, the rules that cost
   a render, motion, the kit table, proving a scene and the builder splits.
2. From `P/STORYBOARD.md`:
   - your scenes' rows (the section your group brief names);
   - § Camera plan, § Persistent actors, § Signature moments, § Codes and § Type;
   - § Build checks for your rows;
   - § The hosts' performances for your scenes.
3. From `P/HANDOFFS.md`:
   - your scenes' sections;
   - § Framings, the camera moves and § The cuts (your first and last frames are fixed there);
   - the provisional values.
4. The board's checks: `P/tools/board_lib.py`, `board-geom.py` and `board-sweep.py`.
   - Their numbers are the ones you build to (`--dump <row>` prints one still's boxes in screen
     pixels).
   - Run them with the system `python3 -I`.
5. The kit:
   - the headers of the kit files you call (`P/assets/lib/*.js`: every option is documented
     there);
   - the kit's lab pages in `P/lab/kit-src/`, as working examples;
   - `P/KIT-HYGIENE.md`, for what the kit carries from Lesson 6's builds;
   - `P/merc/PASSES.md` for the hosts: which pass and chunk, how a scene places and scales it
     (`L.mercGate`, both gates, both boxes in `keep`), and `assets/merc/roots.js`.
6. `SKILL_DIR/SKILL.md` § 3, § 5 and § 10, and `references/shot-grammar.md` for the shots your
   rows name.

## Build
- **One sub-composition per scene,** in the skeleton BUILD-GUIDE shows, loading the kit through
  the root's script list.
- **Cuts:** carried objects land on the same pixels on both sides of every cut. Prove it with
  stills of your first and last frames, within 2 px.
- **Framings:** every framing your scene lands is where HANDOFFS puts it. Take a still at each
  landed framing.
- **Camera moves:**
  - A push or a pull parts the room's layers.
  - The three slow moves over the sounds (5c, 6e and 8f) are zooms. Their slowest frame corner
    moves more than 8 px a second, and nothing is brightened to show a parting.
- **The hosts** come from their passes, placed as PASSES.md says.
  - The passes are the scratch clock's at 30 fps. The final passes follow the final voices, on
    the same placement.
  - Every voiced line has its speaker on screen.
- **The board's motion rules:**
  - things land slowly enough to read and leave fast;
  - no two landings in the same place closer than 0.4 s;
  - fades under 0.3 s are linear;
  - every hold of 0.3 s or more falls in a pause, with the hosts' idle;
  - the frame never stops and starts all at once.

## Standing rules from Lesson 6's builds
The kit now does most of what Lesson 6's builders were told: KIT-HYGIENE 1 to 14 lists what
moved. Four rules stay with you:
- **A label whose 12 px slide would pass within 12 px of a stroke or other type** comes in at its
  place by alpha alone. Take the alpha, not the slide, from `L.swap` or `L.fade`, and say so in
  BUILD-NOTES.
- **Holds inside speech are not pauses,** and a host talking is not motion. A hold of 0.4 s or more
  inside speech gets a motion tied to the word being said.
- **A line you build locally that fades out** leaves the paint with `display: none` while it is
  out. Check that any frame renders the same whatever was rendered before it (seek order).
- **The board measures strokes to their ink,** and agrees with a render to within about 1 px.
  Where your render reads under 12 px and the board 12 or more, build the smallest local fix and
  report both numbers.

## Prove
BUILD-GUIDE § Proving a scene is the checklist, all of it, with its commands. For each scene:
- Lab stills at the times its build checks name, at its first and last frames, and at each landed
  framing.
- **A 30 fps draft clip** of the whole scene with its sound, or of each part for a scene over
  40 s, for the critic.
- **60 fps clips** of each camera move and of each signature moment, and `measure.py render` on
  them and on the draft clip (SKILL_DIR/scripts).
- **`tools/clearance.mjs <scene-id>`:** 0 failures over every 1/60 s of the scene.
  - Report any pair it lists under 12 px, unless it is lines of one text block, or a number and
    its own underline.
  - It pairs a panel's own type with its own outline.
- **Contrast** at the times your labels settle: no settled label under 4.5:1.
- **Checks:** the root `check` gives 0 errors, clock-lint is silent, and `merc-tags.py <scene-id>`
  passes `--check`.

Look at every still yourself before you hand back.

## After you hand back
The director sends your group's labs to a fresh critic (a component round; the owner allows two
rounds), and gives you its report to fix. Keep your lab folders where a critic can find them.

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
- open questions, each with your recommendation;
- the disk your group uses.
