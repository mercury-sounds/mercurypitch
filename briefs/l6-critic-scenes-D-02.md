# Component round 02 (verification, the last): Lesson 6's film, scene group D (s10-sing, s11-your-turn)

Round type: **component, verification** (motion-designer skill, § 5 and § 9). You are a fresh critic. Nobody
has told you what the builder believes or intended, and nobody will. The owner allows at most
two critic rounds for this group, and this is the second and last: mark every item of the
previous report FIXED, PARTLY or STILL PRESENT, and hunt for anything new that broke.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film (this film)
P5 = $S/l5film (Lesson 5's film, the one before it: read only)
SERIES = /home/user/mercurypitch/.claude/worktrees/fix/docs/plans/find-your-pitch (read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer

## The previous round
The first round's report is `P/review/critic-scenes-D-01/REPORT.md` (read it whole; it is the
only file under `P/review/` you may read besides your own folder). Every problem and small one
in it gets a mark, FIXED, PARTLY or STILL PRESENT, with your own measurement behind it.
Judge the newest clips in each lab folder. If a scene's source is newer than its clips, say so
and check stills rendered from the current source.

## The artifact
The film's sing-along, from the cut on `sing` (S9 to S10, 353.64) to the matched cut on `recap`
(S11 to S12, 442.66, group D to E):
- `P/compositions/s10-sing.html` and `s11-your-turn.html`, loaded by the root `P/index.html` on the
  kit in `P/assets/lib/` (load order in `scripts.txt`);
- each scene's lab folder `P/lab/<scene-id>/`: its stills, its clips with the voice at 60 and
  30 fps (S11's 30 fps draft also in two parts) and its sheets. List each folder; the builder
  named its files.

The clips carry the voice only (`P/assets/audio/voice.wav`). No music or sung guide exists yet,
so judge timing against the voice and the cue clock (`P/cues.json`, `P/script.json`).

## What it is built to
- `P/STORYBOARD.md`: § "Sing it and your turn [D]" (rows 10a to 11j), § Persistent actors, § Codes, § Type, § Build checks and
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
- Continuity: the scenes on either side. S9 (`P/compositions/s09-names.html`, lab
  `P/lab/s09-names/`) ends on the C-to-D cut; group C is finished. Judge S10's first frame against
  HANDOFFS § The cuts, "S9 to S10". S12 is built (`P/compositions/s12-recap.html`, lab `P/lab/s12-recap/`): judge S11's last
  frame against HANDOFFS § The cuts, "S11 to S12 (442.66, group D to E), a matched cut", and
  against S12's first frame as it renders when you look.
- Honesty: every word of the care block (the comfort line, the conditions, speaking volume, the
  stop line and the doctor lines) must be FACTS § 3's, word for word.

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
  the card "Sing it"; the rows gliding into the guide (thirteen rows), the amber path of the
  hosts' models and the plain chrome path of the viewer's turns, the names that ride it, the sweep
  and its counter; the care block, read as a viewer who may be hoarse or unwell would read it;
  the push to F-turn (does it show its parallax); the two turns (`rest` and `feel`) with both
  hosts idle and no arcs, the reading mark, "Resting? Just listen"; the feel capsules and their
  replacement; the hosts' placing, sizes and entrances; and every cut (S9 to S10, S10 to S11, and
  S11's last frame against HANDOFFS' matched cut into the recap).
- Then measure, as a builder would: positions against HANDOFFS; clearances on rendered pixels;
  contrast; each landing against its word in the voice; the 0.4 s rule; motion (holds and frozen
  spans with `SKILL_DIR/scripts/measure.py`, eased short fades, determinism: render one frame
  twice); whether a first-time viewer follows it with the sound off.
- You may render a lab still or a short clip yourself through `P/tools/lab.mjs`, always through
  `$S/bin/heavy`, one job at a time. Another group's builder renders at the same time, and the
  disk is limited: keep your work folder under 300 MB.
- No other builder edits s09 to s11 now. Group E's builder may edit s12 to s14 while you look.
  Judge the cuts against HANDOFFS.
- Raise everything, ranked, each with its scene and time, what is wrong, why it matters to a
  viewer, and a concrete fix. Then the small ones. Then what needs a person (sound, a phone).
  End with **SHIP** or **ONE MORE PASS**.
- Write your report to `P/review/critic-scenes-D-02/REPORT.md`. If you cannot write files,
  return the whole report as your final text; it will be saved verbatim.

## Rules
- Write nothing else in P or P5. Scratch work goes in `P/review/critic-scenes-D-02/work/`.
- No voice, music, image or video service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.
