# Brief: Lesson 6's film, pre-production (project, brief, facts, script, scratch clock)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P6 = $S/l6film (the new film project; create it)
P5 = $S/l5film (Lesson 5's film: the latest kit and the model for every document; read only)
SERIES = /home/user/mercurypitch/docs/plans/find-your-pitch (read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

"Find Your Pitch" is MercuryPitch's music theory and singing series. Each lesson has a written
lesson, a web page and an explainer film with two hosts: Merc (blue) teaches and Tavi (orange)
asks. Films for Lessons 1, 2, 4 and 5 are built (Lesson 5's is finishing). This step starts Lesson
6's film, "Intervals: the distance between notes", and takes it to a script with a scratch-voice
clock. The director (me) reads your script, then a fresh critic reads it, before any storyboard.

## Read first, in this order
1. SKILL_DIR/SKILL.md (the pipeline) and SKILL_DIR/BRIEF-TEMPLATE.md.
2. SERIES/MASTER-PLAN.md, SERIES/PRODUCTION-PIPELINE.md (§§ 1 to 4: the layout, the steps, the
   decisions a teaching film adds, the traps), SERIES/TEACHING-PLAYBOOK.md, SERIES/MERC-BIBLE.md, and
   SERIES/CURRICULUM.md's Lesson 6 entry.
3. Lesson 6 as written: SERIES/lessons/06-intervals/LESSON.md, FACTS.md and WEB-SPEC.md.
4. Lesson 5's film as the model: P5/BRIEF.md, P5/FACTS.md, P5/SCRIPT.md (and `script.json`),
   P5/PACING.md, the first DECISIONS (to about 60) and P5/LEAD-ANSWERS.md. Its tease (S14, cues
   `next` to the end) hands over to this film: Lesson 6's cold open picks up its question.

## The work
1. **Scaffold P6** as Lesson 5's project without its lesson: copy P5's `tools/`, `assets/lib/`,
   `assets/fonts/`, `assets/brand/`, `assets/vendor/`, `assets/merc-lib/`, `package.json`,
   `hyperframes.json`, `meta.json`, `CLAUDE.md` and `AGENTS.md`. Leave out the scenes, cues, script,
   documents, voices, audio, passes, lab, review and renders. Use P5's Python environment
   (`P5/.venv`) by its path; install nothing. Mark every tool that still carries Lesson 5's
   specifics (as P5's own tools marked Lesson 4's) in `P6/tools/CHANGES.md`.
2. **BRIEF.md**, from the template and the model of P5's: the audience, the one idea, the
   objectives, the misconception, the signature, the checkpoint, the practise card, the hosts'
   roles, the assets, the audio and "must never appear". Target length about 9 minutes (Lessons 4
   and 5 run 9:11 and 9:09; the owner allows up to 10).
3. **FACTS.md**: every number, name and claim the film will show or say, each with its source
   (the lesson's FACTS, the app's code or the web spec; code beats prose). Include the film's
   sounds at their exact pitches and contours, as P5's FACTS 79 to 81 do, and the tunes as
   public-domain melodies only, with their sources.
4. **The script**, `script.json` in P5's form (lines, sung notes, examples, pauses, marks), and
   `SCRIPT.md` from `tools/script-md.py`:
   - the cold open picks up Lesson 5's tease;
   - a predict before every reveal, with a dressed pause;
   - the misconception voiced by Tavi and answered;
   - the signature: a tune's contour lifted off the chart and slid up and down while it keeps its
     shape;
   - the viewer's checkpoint (sing a short phrase from two starting notes);
   - three recap questions, the practise card, and a tease for Lesson 7;
   - every coach-dependent line marked `[coach]`, as P5 does.
   Keep to the series' voice: short spoken sentences, no claims beyond FACTS, nothing in "must
   never appear".
5. **The scratch clock**: the scratch voices (local Kokoro, as `script.json`'s `voices` in P5) and
   `tools/cues.py`, so the script has a real length. Report the length and each act's.

## Rules
- Every heavy job (voices, `check`, any render) through `$S/bin/heavy`, one at a time; Lesson 5's
  work may be rendering beside you. Read any script before you run it.
- No voice, music, image or video service (no ElevenLabs, no Higgsfield): scratch voices are local.
- Never production. Never open or grep `.env` files or anything holding secrets. No attribution,
  emojis or model names in any file. Do not commit or push.
- Write only in P6. Do not edit P5, the series documents or the repository.

## Hand back
- The documents' paths.
- The script's shape: acts, beats, lines per host, length per act and in total.
- The questions the director must answer before the storyboard, each with your recommendation.
- Every `[coach]` line.
- Every fact you could not source, and what you did instead.
