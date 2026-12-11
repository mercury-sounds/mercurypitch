# Critic round: full film, Lesson 7's film (round F-01)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film (this film)
P6 = $S/l6film (Lesson 6's film, the one before it: read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer

Round type: **full-film round** (the motion-designer skill, § 9), picture and sound. You are a
fresh critic. Nobody has told you what anyone believes about this film, and nobody will. Every
scene has passed its own component rounds, but nobody has yet watched the whole film with its
sound. The owner allows at most two review rounds for the film, so raise everything you find now.

## The artifact
- `P/renders/film-draft-01.mp4`: the whole film, 1920x1080, 60 fps, 560.90 s (9:20.9), with its full
  mix. Watch it with sound, then pull your own frames.
- `P/renders/film-draft-01-music-only.mp4` and `P/assets/audio/music-only.wav`: the mix without
  the voice. It holds the sung examples, the pad, the whooshes, the chimes and the room tone. Use
  it to judge the effects against the music, with `SKILL_DIR/scripts/measure.py audio`.
- **Everything in it is final:** the owner's own voices for the two hosts, and the hosts' (Merc
  and Tavi) final animation. Judge all of it: the hosts' placing, size, entrances, exits, faces
  and timing, and the picture's sync with the voice and with the sung notes. How the voices are
  performed is the owner's to judge; judge their timing, level and clarity.

## What it is built to
- `P/BRIEF.md`, `P/FACTS.md` (the only source for anything on screen), `P/STORYBOARD.md`,
  `P/HANDOFFS.md` and `P/BUILD-GUIDE.md`.
- The series: `/home/user/mercurypitch/.claude/worktrees/fix/docs/plans/find-your-pitch/`
  (MERC-BIBLE.md, PRODUCTION-PIPELINE.md §§ 2 to 4).
- The reference study: `$S/l4film/study/` (RULES.md and the lesson folders). The quality bar is
  SKILL_DIR/SKILL.md § 10, and the kit's critic prompts are under
  SKILL_DIR/kit/business-motion-film/.
- Lesson 6's finished film, for the series' standard: `P6/renders/film-final-60.mp4`. Look at it,
  but do not read P6's notes.

## The clock
- The film runs on the final voices' cue sheet, `P/cues.json`. The scene table (each scene's
  start and end in film time) is `P/assets/scenes.js`.
- Some board tools keep their own frozen clock (`P/tools/board-cues.json`). Map a board time to
  the film by the cue or word the board names.

## What not to read
Judge from the frames, the sound, the spec and your own measurements. Do not read any of these:
- the builders' or the director's notes: any `BUILD-NOTES.md`, `NOTES.md`, `KIT-PASS.md`,
  `KIT-HYGIENE.md`, `merc/PASSES.md`, `tools/CHANGES.md`, `voice-takes/` reports, `probe*`,
  `*.log`, `P/DECISIONS.md` or `P/LEAD-ANSWERS.md`;
- other folders under `P/review/`, or anything under `P/lab/`, `P/merc/`, `$S/briefs/`,
  `$S/l7-voices/`, `P6/review/`, `P6/DECISIONS.md` or `P6/LEAD-ANSWERS.md`.
The render's measure folder, `P/review/film-01-measure/`, and its cuts and sync reports in
`P/review/film-01/` are claims: test them, do not trust them.

## What to do
- **Watch as a first-time viewer**, with the sound on and then off:
  - does the lesson read;
  - does the film hold attention for its whole length;
  - do the chapters build;
  - are the care lines read as care?
- **Then measure, against the quality bar:**
  - frozen screen per 30 s and the longest still stretch;
  - frame one;
  - contrast;
  - collisions and type flying through type;
  - single-frame pops and snaps;
  - every cut, and whether a carried object keeps its pixels across it;
  - each landing against its word;
  - each sung note against the light that draws it;
  - the hosts: does each voiced line have its speaker on screen and talking, are their faces and
    eyes at rest across every cut, and does any blink, wink or glance read as something it is
    not;
  - loudness, true peak, and each effect against the music in its band.
- **The whole and the series.** Look for what no component round could see:
  - repetition of one layout across chapters;
  - pacing from act to act;
  - whether the pad, whooshes and chimes sit right with the picture;
  - whether it stands next to Lesson 6's film and the references without looking weaker.
- **Keep your own renders lean.** You may render a still or a short span through `P/tools/lab.mjs`,
  always through `$S/bin/heavy`, one job at a time. HyperFrames' extract cache
  (`/tmp/hyperframes-extract-cache-0`) gains an entry for each host on every render: note its
  entries before your render, and remove only the ones your render added. Keep your work folder
  under 300 MB.

## Report
- A ranked list of problems, each with its film time, what is wrong, why it matters to a viewer,
  your measurement, and a concrete fix.
- Then the small ones.
- Then what needs a person (to watch or to listen).
- End with **SHIP** or **ONE MORE PASS**.
- Separate what you measured from what needs a person.
- Write it to `P/review/critic-F-01/REPORT.md`, with your crops and measurements in the same
  folder. If you cannot write files, return the whole report as your final text; it will be saved
  verbatim.

## Rules
Write nothing else in P or P6. No voice, music, image or video service. Never production. No
commits or pushes. No attribution, emojis or model names in any file.
