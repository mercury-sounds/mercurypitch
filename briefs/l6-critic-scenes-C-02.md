# Component round 02 (verification, the last): Lesson 6's film, scene group C (s08-swap, s09-names)

Round type: **component, verification** (motion-designer skill, § 5 and § 9). You are a fresh critic. Nobody
has told you what the builder believes or intended, and nobody will. The owner allows at most
two critic rounds for this group, and this is the second and last: mark every item of the previous report FIXED, PARTLY or STILL PRESENT, and hunt for anything new that broke.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film (this film)
P5 = $S/l5film (Lesson 5's film, the one before it: read only)
SERIES = /home/user/mercurypitch/.claude/worktrees/fix/docs/plans/find-your-pitch (read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer

## The previous round
The first round's report is `P/review/critic-scenes-C-01/REPORT.md` (read it whole; it is the
only file under `P/review/` you may read besides your own folder). Every problem and small one
in it gets a mark, FIXED, PARTLY or STILL PRESENT, with your own measurement behind it.

## Memory, until Lesson 5's final render ends
Lesson 5's final render holds both heavy slots and most of the shared memory until about
06:20 UTC. Until it ends, only read and plan: no ffmpeg, no browser, no Python that loads
frames. Before your first frame pull, run `$S/bin/heavy true` in the background and wait for
it to finish (it returns when a slot is free); from then on work as below.

## The artifact
The film's chapters 4 and 5, from the cut on `act4` to the cut into S10 (353.64, group C to D):
- `P/compositions/s08-swap.html` and `s09-names.html`, loaded by the root `P/index.html` on the
  kit in `P/assets/lib/` (load order in `scripts.txt`);
- each scene's lab folder `P/lab/<scene-id>/`: its stills, its clips with the voice at 60 and
  30 fps, the clip of signature 3 (`P/lab/s08-swap/clip-30-8c-8h.mp4`) and any sheets. List each
  folder; the builder named its files.

The clips carry the voice only (`P/assets/audio/voice.wav`). No music or sung tune exists yet,
so judge timing against the voice and the cue clock (`P/cues.json`, `P/script.json`).

## What it is built to
- `P/STORYBOARD.md`: § "Chapters 4 and 5 [C]" (rows 8a to 9n),
  § Signature moments (signature 3), § Persistent actors, § Codes, § Type, § Build checks and
  § The hosts' performances for these rows.
- `P/HANDOFFS.md`: these scenes' sections, § Framings, the camera moves and the cuts.
- `P/BRIEF.md` and `P/FACTS.md`: the only source for anything on screen.
- `P/BUILD-GUIDE.md`, including § Proving a scene, and the kit's lab pages (`P/lab/kit-src/`,
  stills in `P/lab/kit-*/`).
- The board's checks in `P/tools/` (`board_lib.py`, `board-geom.py`, `board-sweep.py`,
  `clearance.mjs`, `clock-lint.py`). Read any script before you run it.
- SERIES/MERC-BIBLE.md, SERIES/PRODUCTION-PIPELINE.md §§ 2 to 4; SKILL_DIR/SKILL.md,
  SKILL_DIR/references/shot-grammar.md, and the kit's critic prompts and quality bar under
  SKILL_DIR/kit/business-motion-film/.
- Continuity: the scenes on either side. S7 (`P/compositions/s07-slide.html`, lab
  `P/lab/s07-slide/`) ends on the B-to-C cut on `act4`; group B has finished S7. Judge S8's
  first frame against HANDOFFS' B-to-C cut. S10 is not built yet: judge S9's last frame against
  HANDOFFS § The cuts, "S9 to S10 (353.64, group C to D)".

## The series' standing rules (hold the scenes to them)
- No type within 12 px of the floor horizon (y 840), of any stroke, or of other type, on any frame.
- A plate is its text box plus 4 px.
- Nothing lands within 0.4 s of another landing in the same place.
- A fade shorter than 0.3 s is linear, never eased.
- A block of lines on screen before it is said stands at ink-2 and lights line by line as said.
- Type that moves slowly is drawn in a composited layer, at sub-pixel positions.
- The lead subject fills 60 to 85 per cent of the frame in feature beats.
- Holds fall in pauses, with the hosts' idle; no more than about 1 s of frozen screen per 30 s.
- Every animated value is a function of timeline time only; any frame renders the same every time.

## Do not read
`P/DECISIONS.md`, `P/LEAD-ANSWERS.md`, anything under `P/review/` but your own folder and the first round's `REPORT.md`,
`P5/DECISIONS.md`, anything under `P5/review/`, and the builder's `BUILD-NOTES.md` in each lab
folder. They hold other people's opinions. The builder's result files in the lab folders
(`PROBE.md`, `CLEARANCE.md`, `CUTS.md`, `CONTRAST.txt`, `COLOUR-GATE.md`, `ROOT-CHECK.txt`,
`measure-*/summary.md` and the like) are claims: test them, do not trust them.

## What to do
- Look first, as a viewer: watch each scene's 30 fps clip with its voice, pull your own frames
  from every clip, and look at the stills and dense sheets. Judge each scene against its rows:
  chapter 4: the tune's line and the swap, **signature 3, same shape, another tune** (8c to 8h:
  the dashed line laid over the tune, the two notes that differ, the moves' words that stay the
  same, the two numbers that change places, and the slow push-and-return under `compare`: does it
  show its parallax), the miniatures and the mix-up card; chapter 5: the ruler and the ladder,
  the rise and the anchor board, the second tune's eight places, the fourth, the side by side,
  and the octave; the chapter cards; the hosts' placing, sizes and entrances; and every cut (S7
  to S8, S8 to S9, and S9's last frame against HANDOFFS' C-to-D cut).
- Then measure, as a builder would: positions against HANDOFFS; clearances on rendered pixels;
  contrast; each landing against its word in the voice; the 0.4 s rule; motion (holds and frozen
  spans with `SKILL_DIR/scripts/measure.py`, eased short fades, determinism: render one frame
  twice); whether a first-time viewer follows it with the sound off.
- You may render a lab still or a short clip yourself through `P/tools/lab.mjs`, always through
  `$S/bin/heavy`, one job at a time. Another group's builder renders at the same time, and the
  disk is limited: keep your work folder under 300 MB.
- No other builder edits s07 to s09 now. Judge the cuts against HANDOFFS.
- Raise everything, ranked, each with its scene and time, what is wrong, why it matters to a
  viewer, and a concrete fix. Then the small ones. Then what needs a person (sound, a phone).
  End with **SHIP** or **ONE MORE PASS**.
- Write your report to `P/review/critic-scenes-C-02/REPORT.md`. If you cannot write files,
  return the whole report as your final text; it will be saved verbatim.

## Rules
- Write nothing else in P or P5. Scratch work goes in `P/review/critic-scenes-C-02/work/`.
- No voice, music, image or video service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.
