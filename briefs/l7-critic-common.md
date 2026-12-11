# Component round: Lesson 7's film, what every scene critic shares

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film (this film)
P6 = $S/l6film (Lesson 6's film, the one before it: read only)
SERIES = /home/user/mercurypitch/.claude/worktrees/fix/docs/plans/find-your-pitch (read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer

Round type: **component** (motion-designer skill, § 5 and § 9). You are a fresh critic. Nobody
has told you what the builder believes or intended, and nobody will. The owner allows at most
two critic rounds for each group, so raise everything you find now.

## What the scenes are built to
- `P/STORYBOARD.md`:
  - your group's rows (your brief names the section);
  - § Persistent actors, § Camera plan, § Signature moments, § Codes and § Type;
  - § Build checks and § The hosts' performances, for these rows.
- `P/HANDOFFS.md`:
  - these scenes' sections, § Framings, the camera moves and § The cuts;
  - § Provisional values: several of them wait on a component round's eye, and you decide those
    for your scenes.
- `P/BRIEF.md` and `P/FACTS.md`: the only source for anything on screen.
- `P/BUILD-GUIDE.md`, including § Proving a scene, and the kit's lab pages (`P/lab/kit-src/`,
  stills in `P/lab/kit-*/`).
- `P/merc/PASSES.md`: the hosts' passes and how a scene places them.
- The board's checks in `P/tools/` (`board_lib.py`, `board-geom.py`, `board-sweep.py`,
  `clearance.mjs`, `clock-lint.py`). Read any script before you run it.
  - `merc-tags.py` writes into every scene file when it is run without `--check`. Run it only as
    `python3 -I tools/merc-tags.py <scene-id> --check`.
- SERIES/MERC-BIBLE.md, SERIES/PRODUCTION-PIPELINE.md §§ 2 to 4; SKILL_DIR/SKILL.md,
  SKILL_DIR/references/shot-grammar.md, and the kit's critic prompts and quality bar under
  SKILL_DIR/kit/business-motion-film/.

The drafts carry only the scratch voice (`P/assets/audio/voice.wav`): no music, sung tune or sound
effects exist yet. Judge timing against the voice and the cue clock (`P/cues.json`, `P/script.json`).

## The series' standing rules (hold the scenes to them)
- No type within 12 px of the floor horizon (y 840), of any stroke, or of other type, on any frame.
- A plate is its text box plus 4 px.
- Nothing lands within 0.4 s of another landing in the same place.
- A fade shorter than 0.3 s is linear, never eased.
- A block of lines on screen before it is said stands at ink-2 and lights line by line as said.
- Type that moves slowly is drawn in a composited layer, at sub-pixel positions.
- The lead subject fills 60 to 85 per cent of the frame in feature beats.
- Holds fall in pauses, with the hosts' idle. A hold of 0.4 s or more inside speech is a fault
  unless something moves with the word being said. No more than about 1 s of frozen screen per 30 s.
- Every voiced line has its speaker on screen.
- Every animated value is a function of timeline time only; any frame renders the same every time,
  whatever was rendered before it.
- At most 20 words stand at once outside the cards (the rest, practise and end cards are exempt).
- A chapter card arrives over nothing. From the cut, what stands hides linearly over about 0.1 s;
  the card's alpha starts at the cut + 0.15; nothing crosses the title's ink.
- No frame dips to an empty room inside a scene. When one figure gives way to another, neither
  falls below about 40 % at the midpoint.
  - Count lit pixels above luma 40 (the ground is about 18), with the hosts masked.
  - At every handover's midpoint, something outside the hosts reads at 3:1 or more against the
    ground (about luma 95). The exception is a frame the board leaves empty on purpose for a
    host's move.
- A light is seen on a phone: a fill lit, a stroke taken well past its rest, or type taken from
  ink-2 to ink.

## Do not read
`P/DECISIONS.md`, `P/LEAD-ANSWERS.md`, anything under `P/review/` but your own folder, anything
under `P6/review/`, and the builder's `BUILD-NOTES.md` in each lab folder. They hold other people's
opinions. The builder's result files in the lab folders (`CLEARANCE.md`, `clearance.json`,
`measure-*/summary.md` and the like) are claims: test them, do not trust them.

## What to do
- **Look first, as a viewer.**
  - Watch each scene's 30 fps draft with its voice.
  - Pull your own frames from every clip, and look at the stills and sheets.
  - Judge each scene against its rows, its signature moment and every cut your brief names.
- **Then measure, as a builder would:**
  - positions against HANDOFFS;
  - clearances on rendered pixels, and contrast;
  - each landing against its word in the voice, and the 0.4 s rule;
  - motion: holds and frozen spans with `SKILL_DIR/scripts/measure.py`, and eased short fades;
  - determinism: render one frame twice, and one after another frame;
  - whether a first-time viewer follows it with the sound off.
- **You may render a lab still or a short clip yourself** through `P/tools/lab.mjs`.
  - Every render goes through `$S/bin/heavy`, one job at a time, with its own
    `HYPERFRAMES_EXTRACT_CACHE_DIR` in /dev/shm, deleted afterwards.
  - The machine is shared with another critic, a scene builder and Lesson 6's final render. Keep
    your renders few.
  - Keep your work folder under 300 MB.
- **Raise everything, ranked.** Give each finding its scene and time, what is wrong, why it matters
  to a viewer, and a concrete fix. Then the small ones. Then what needs a person (sound, a phone).
  End with **SHIP** or **ONE MORE PASS**.
- **Write your report** to the path your brief gives. If you cannot write files, return the whole
  report as your final text; it will be saved verbatim.

## Rules
- Write nothing in P or P6 outside your review folder. Scratch work goes in its `work/`.
- No voice, music, image or video service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.
