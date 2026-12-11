# Component round 02 (verification, the last): Lesson 6's film, scene group A (s01-cold-open, s02-title, s03-promise, s04-recall)

Round type: **component, verification** (motion-designer skill, § 5 and § 9). You are a fresh critic. Nobody
has told you what the builder believes or intended, and nobody will. The owner allows at most
two critic rounds for this group, and this is the second and last: mark every item of the previous report FIXED, PARTLY or STILL PRESENT, and hunt for anything new that broke.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film (this film)
P5 = $S/l5film (Lesson 5's film, the one before it: read only)
SERIES = /home/user/mercurypitch/.claude/worktrees/fix/docs/plans/find-your-pitch (read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer

## The previous round
The first round's report is `P/review/critic-scenes-A-01/REPORT.md` (read it whole; it is the
only file under `P/review/` you may read besides your own folder). Every problem and small one
in it gets a mark, FIXED, PARTLY or STILL PRESENT, with your own measurement behind it. S4 was
kept as it stood; check that nothing in it or its cuts broke.

## The artifact
The film's first four scenes, from its first frame to the cut on `act1`:
- `P/compositions/s01-cold-open.html`, `s02-title.html`, `s03-promise.html`, `s04-recall.html`,
  loaded by the root `P/index.html` on the kit in `P/assets/lib/` (load order in `scripts.txt`);
- each scene's lab folder `P/lab/<scene-id>/`: stills (`clip-still-<t>.png`), a whole-scene clip
  at 60 fps (`clip-60.mp4`) and at 30 fps (`clip-30.mp4`), 60 fps clips of the moves
  (`clip-push-*`, `clip-lift-*`, `clip-pass-*`, `clip-1d-1h-*` in s01) and dense sheets.

The clips carry the voice only (`P/assets/audio/voice.wav`). No music or sung tune exists yet,
so judge timing against the voice and the cue clock (`P/cues.json`, `P/script.json`).

## What it is built to
- `P/STORYBOARD.md`: § "Cold open, title, promise and recall [A]" (rows 1a to 4d), § Persistent
  actors, § Codes, § Type, § Build checks and § The hosts' performances for these rows.
- `P/HANDOFFS.md`: these scenes' sections, § Framings, the camera moves and the cuts.
- `P/BRIEF.md` and `P/FACTS.md`: the only source for anything on screen.
- `P/BUILD-GUIDE.md`, including § Proving a scene, and the kit's lab pages (`P/lab/kit-src/`,
  stills in `P/lab/kit-*/`). The frame-0 reference is `P/lab/kit-frame0/`.
- The board's checks in `P/tools/` (`board_lib.py`, `board-geom.py`, `board-sweep.py`,
  `clearance.mjs`, `clock-lint.py`). Read any script before you run it.
- SERIES/MERC-BIBLE.md, SERIES/PRODUCTION-PIPELINE.md §§ 2 to 4; SKILL_DIR/SKILL.md,
  SKILL_DIR/references/shot-grammar.md, and the kit's critic prompts and quality bar under
  SKILL_DIR/kit/business-motion-film/.
- Continuity: Lesson 5's render `P5/renders/film-draft-02.mp4`. This film's frame 0 must be
  Lesson 5's tease picture on its pixels, with the differences HANDOFFS lists.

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
  frame 0 against Lesson 5's last picture; the push; **the lift** (signature 1); the hook and the
  hosts' exit; the pass into the first bead and the title; the promise and Tavi's leap; the
  recall's stairs, question, answer and chips; the hosts' placing, sizes and entrances; and
  every cut (S1 to S2, S2 to S3, S3 to S4, and S4's last frame against HANDOFFS' A-to-B cut).
- Then measure, as a builder would: positions against HANDOFFS; clearances on rendered pixels;
  contrast; each landing against its word in the voice; the 0.4 s rule; motion (holds and frozen
  spans with `SKILL_DIR/scripts/measure.py`, eased short fades, determinism: render one frame
  twice); whether a first-time viewer follows it with the sound off.
- You may render a lab still or a short clip yourself through `P/tools/lab.mjs`, always through
  `$S/bin/heavy`, one job at a time. Another group's builder renders at the same time, and the
  disk is limited: keep your work folder under 300 MB.
- Group B (s05 to s07) is being revised now; its files may change while you look. Judge S4's last
  frame against HANDOFFS, not against s05.
- Raise everything, ranked, each with its scene and time, what is wrong, why it matters to a
  viewer, and a concrete fix. Then the small ones. Then what needs a person (sound, a phone).
  End with **SHIP** or **ONE MORE PASS**.
- Write your report to `P/review/critic-scenes-A-02/REPORT.md`. If you cannot write files,
  return the whole report as your final text; it will be saved verbatim.

## Rules
- Write nothing else in P or P5. Scratch work goes in `P/review/critic-scenes-A-02/work/`.
- No voice, music, image or video service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.
