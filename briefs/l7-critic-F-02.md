# Critic round: full film, Lesson 7's film (round F-02, verification, the last)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film (this film)
P6 = $S/l6film (Lesson 6's film, the one before it: read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer

Round type: **full-film round, verification** (the motion-designer skill, § 9), picture and sound.

You are a fresh critic. Nobody has told you what anyone believes about this film, and nobody will.

The film's first round (F-01) asked for one more pass, and a fix round followed. The owner allows
at most two review rounds for the film. This is the second and the last.

Your two jobs:
- Mark every item of F-01's report FIXED, PARTLY or STILL PRESENT, with your own measurement
  behind each mark.
- Hunt for anything new that broke.

The owner watches the film after you.

## The previous round
F-01's report is `P/review/critic-F-01/REPORT.md`. Read it whole. Its crops and measures are in the
same folder.

## The artifact
- **`P/renders/film-draft-02.mp4`:** the whole film with its full mix.
  - 1920x1080, 60 fps, 560.90 s (9:20.9).
  - Watch it with sound, then pull your own frames.
  - `P/renders/film-draft-01.mp4` is the draft F-01 judged, kept for comparison.
- **`P/renders/film-draft-02-music-only.mp4` and `P/assets/audio/music-only.wav`:** the series'
  music-only mix.
  - It holds the bed, the room tone and the stings.
  - It leaves out the voice, the sung examples and the whooshes. F-01's brief described it
    wrongly.
  - The stems are in `P/assets/audio/stems/` as FLAC (bed, examples, floor, fx, stings, voice), if
    you need one alone.
  - Use them to judge the effects against the music, with `SKILL_DIR/scripts/measure.py audio`.
- **Sync:** judge the picture against the sound track inside each MP4. The WAVs in
  `P/assets/audio/` are not aligned with the picture sample for sample.
- **Everything in it is final:** the owner's own voices for the two hosts, and the hosts' (Merc and
  Tavi) final animation.
  - Judge all of the picture: the hosts' placing, size, entrances, exits, faces and timing, and
    its sync with the voice and with the sung notes.
  - For the voices, judge their timing, level and clarity. How they are performed is the owner's
    to judge.

## What it is built to
- `P/BRIEF.md`, `P/FACTS.md` (the only source for anything on screen), `P/STORYBOARD.md`,
  `P/HANDOFFS.md` and `P/BUILD-GUIDE.md`.
- The series: `/home/user/mercurypitch/.claude/worktrees/fix/docs/plans/find-your-pitch/`
  (MERC-BIBLE.md, PRODUCTION-PIPELINE.md §§ 2 to 4).
- The reference study: `$S/l4film/study/` (RULES.md and the lesson folders).
- The quality bar: SKILL_DIR/SKILL.md § 10. The kit's critic prompts are under
  SKILL_DIR/kit/business-motion-film/.
- Lesson 6's finished film, for the series' standard: `P6/renders/film-final-60.mp4`. Look at it,
  but do not read P6's notes.

## The clock
- The film runs on the final voices' cue sheet, `P/cues.json`.
- The scene table, with each scene's start and end in film time, is `P/assets/scenes.js`.
- Some board tools keep their own frozen clock (`P/tools/board-cues.json`). Map a board time to
  the film by the cue or word the board names.

## What not to read
Judge from the frames, the sound, the spec and your own measurements. Do not read any of these:
- the builders' or the director's notes: any `BUILD-NOTES.md`, `NOTES.md`, `KIT-PASS.md`,
  `KIT-HYGIENE.md`, `merc/PASSES.md`, `tools/CHANGES.md`, `voice-takes/` reports, `probe*`,
  `*.log`, `P/DECISIONS.md` or `P/LEAD-ANSWERS.md`;
- any folder under `P/review/` except `critic-F-01/` and the claims named below;
- anything under `P/lab/`, `P/merc/`, `$S/briefs/`, `$S/l7-voices/`, `P6/review/`,
  `P6/DECISIONS.md` or `P6/LEAD-ANSWERS.md`.

These are claims: test them, do not trust them.
- the renders' measure folders, `P/review/film-01-measure/` and `P/review/film-02-measure/`;
- their cuts and sync reports, in `P/review/film-01/` and `P/review/film-02/`.

## What to do
- **First, F-01's items.** Take every item of F-01's report, the small ones and the needs-a-person
  ones included. For each:
  - mark it FIXED, PARTLY or STILL PRESENT;
  - give the film time and the measurement behind the mark.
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
- **Hunt for what the fixes broke:** a change in one place often moves a neighbour. Look hardest
  wherever draft-02 differs from draft-01.
- **The whole and the series.** Look for what no component round could see:
  - one layout repeated across chapters;
  - pacing from act to act;
  - whether the pad, whooshes and chimes sit right with the picture;
  - whether it stands next to Lesson 6's film and the references without looking weaker.
- **Keep your own renders lean.**
  - You may render a still or a short span through `P/tools/lab.mjs`, always through
    `$S/bin/heavy`, one job at a time.
  - HyperFrames' extract cache (`/tmp/hyperframes-extract-cache-0`) gains an entry for each host
    on every render. Note its entries before your render, and remove only the ones your render
    added.
  - Keep your work folder under 300 MB.

## Report
1. F-01's items, one line each: FIXED, PARTLY or STILL PRESENT, with the time and measurement.
2. A ranked list of the problems that remain or are new. Each gets its film time, what is wrong,
   why it matters to a viewer, your measurement, and a concrete fix.
3. The small ones.
4. What needs a person, to watch or to listen.
5. End with **SHIP** or **ONE MORE PASS**.

Keep what you measured separate from what needs a person.

Write it to `P/review/critic-F-02/REPORT.md`, with your crops and measurements in the same folder.
If you cannot write files, return the whole report as your final text, and it will be saved
verbatim.

## Rules
- Write nothing else in P or P6.
- No voice, music, image or video service.
- Never production.
- No commits or pushes.
- No attribution, emojis or model names in any file.
