# Brief: Lesson 7's film, pre-production (project, brief, facts, script, scratch clock)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P7 = $S/l7film (the new film project; create it)
P6 = $S/l6film (Lesson 6's film: the latest kit and the model for every document; read only)
P5 = $S/l5film (Lesson 5's film; read only. Its Python environment, `P5/.venv`, is the one to use)
SERIES = $S/series-main/docs/plans/find-your-pitch (the series documents as on origin/main
         d6394254e, 2 December; read only. The repository checkout's copy is older: do not use it)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

"Find Your Pitch" is MercuryPitch's music theory and singing series. Each lesson has a written
lesson, a web page and an explainer film with two hosts: Merc (blue) teaches and Tavi (orange)
asks. The films for Lessons 1 to 4 are published; Lesson 5's is delivered and Lesson 6's is
finishing. This step starts Lesson 7's film, "Slides, sirens and your range", and takes it to a
script with a scratch-voice clock. The director (me) reads your script, then a fresh critic reads
it, before any storyboard.

## Read first, in this order
1. SKILL_DIR/SKILL.md (the pipeline) and SKILL_DIR/BRIEF-TEMPLATE.md.
2. SERIES/MASTER-PLAN.md, SERIES/PRODUCTION-PIPELINE.md (§§ 1 to 4: the layout, the steps, the
   decisions a teaching film adds, the traps), SERIES/TEACHING-PLAYBOOK.md, SERIES/MERC-BIBLE.md,
   and SERIES/CURRICULUM.md's Lesson 7 entry.
3. Lesson 7 as written: SERIES/lessons/07-slides-sirens-range/LESSON.md, FACTS.md and
   WEB-SPEC.md.
4. Lesson 6's film as the model: P6/BRIEF.md, P6/FACTS.md, P6/SCRIPT.md (and `script.json`),
   P6/PACING.md, P6/DECISIONS.md to about 60, and P6/LEAD-ANSWERS.md up to "The script is locked
   for the storyboard" (the director's calls on its script).
   - Its tease (scene `s13-next`) hands over to this film. Merc: "Books often give a voice type
     two octaves." Tavi: "Why is your comfortable middle worth more than your highest note?"
   - Lesson 7's cold open picks up that question.

## The work
1. **Scaffold P7** as Lesson 6's project without its lesson.
   - Copy P6's `tools/`, `assets/lib/`, `assets/fonts/`, `assets/brand/`, `assets/vendor/`,
     `assets/merc-lib/`, `package.json`, `hyperframes.json`, `meta.json`, `CLAUDE.md`,
     `AGENTS.md` and `KIT-HYGIENE.md`.
   - Leave out the scenes, cues, script, documents, voices, voice takes, audio, passes, lab,
     review, renders and backups.
   - Use P5's Python environment by its path; install nothing.
   - In `P7/tools/CHANGES.md`, mark every tool that still carries Lesson 6's specifics, as P6's
     own log marked Lesson 5's.
   - `KIT-HYGIENE.md` lists what this film's first build step moves into the kit. Do not act on it
     now.
2. **BRIEF.md**, from the template and the model of P6's:
   - the audience, the one idea, the objectives, the misconception, the signature, the
     checkpoint, the practise card, the hosts' roles, the assets, the audio and "must never
     appear";
   - the target length: about 8:45 on the scratch clock. The final voices made Lesson 6's film
     1.05 times its scratch length (8:51.5 to 9:19.7), and the owner allows up to 10 minutes.
3. **FACTS.md**: every number, name and claim the film will show or say, each with its source
   (the lesson's FACTS, the app's code or the web spec; code beats prose).
   - Include the film's sounds at their exact pitches, contours and lengths, as P6's FACTS 82
     does in its table of sounds (and 56 and 58 for its sing-along).
   - Tunes are public-domain melodies only, with their sources.
   - This lesson is about the voice itself. Make no health claim. Keep the evidence for
     semi-occluded warm-ups as modest as SERIES says it is. Never reward the widest span (the
     app's guided-voice rules).
4. **The script**, `script.json` in P6's form (lines, sung notes, examples, pauses, marks), and
   `SCRIPT.md` from `tools/script-md.py`:
   - the cold open picks up Lesson 6's tease;
   - a predict before every reveal, with a dressed pause;
   - the misconception, "A good singer has the widest range", voiced by Tavi and answered;
   - the signature: the siren's glowing line sweeping the chart, with the comfortable band lit
     and the edges dimmed;
   - the viewer's checkpoint: one gentle siren up and down on "ng", after the "Sore, hoarse or
     unwell today?" line;
   - three recap questions, the practise card, and a tease for Lesson 8 ("Beat, tempo and the
     backbeat");
   - every coach-dependent line marked `[coach]`, as P6 does. CURRICULUM says this lesson's voice
     lines wait on the vocal coach's sign-off, so expect most of the voice instructions to carry
     the mark.
   - **The hosts' own sounds.** A siren, a lip trill or an "ng" glide made by a host must be a
     sound this pipeline can make, as Lesson 6's sung cues were made. Say how each one is made.
     If one cannot be made, raise it as a question with your recommendation.
   - Keep to the series' voice: short spoken sentences, no claims beyond FACTS, nothing in "must
     never appear".
5. **The scratch clock**: the scratch voices (local Kokoro, as `script.json`'s `voices` in P6) and
   `tools/cues.py`, so the script has a real length. Report the length and each act's.

## Rules
- Every heavy job (voices, `check`, any render) goes through `$S/bin/heavy`, one at a time.
  Lesson 6's final run may be rendering beside you. Read any script before you run it.
- No voice, music, image or video service (no ElevenLabs, no Higgsfield): scratch voices are
  local.
- Never production. Never open or grep `.env` files or anything holding secrets. No attribution,
  emojis or model names in any file. Do not commit or push.
- Write only in P7. Do not edit P6, P5, the series copy or the repository.
- Disk is short: about 2.7 GB free, shared. Keep P7 under 300 MB. Never delete anything you did
  not make. If space runs short, stop and report it.
- Keep a short `P7/NOTES.md` of the steps done, so that a restart can resume.

## Hand back
- The documents' paths.
- The script's shape: acts, beats, lines per host, and the length per act and in total.
- How each of the hosts' own sounds is made.
- The questions the director must answer before the storyboard, each with your recommendation.
- Every `[coach]` line.
- Every fact you could not source, and what you did instead.
