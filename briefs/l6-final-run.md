# Brief: Lesson 6's final run: the hosts' final passes, the 60 fps render and the deliverables

The final voices are in, all but six. On 28 November the owner said yes to them.
- 66 of the 72 takes were generated and imported, and the film was re-timed to 9:19.7
  (559.67 s). See `L6/voice-takes/IMPORT.md` and `$S/l6-voices/NOTES.md`.
- The account's credits ran out before six lines: b48, b49, b50, b51, b53 and o14. Until the
  owner tops up, they stand in on their scratch takes. All six fall in S12 and S13 (515.73 to
  552.17 s), and S14 follows them.
- So the run goes in two parts:
  - **Part A, now:** S1 to S11, whose clock is settled.
  - **Part B, later:** S12 to S14, the render and the deliverables. Part B starts only when the
    director tells you the six takes are in.
- The director's call 147 in `L6/LEAD-ANSWERS.md` says this.
- If the owner asks for a retake of some line, the director will tell you. So keep each scene's
  passes able to be redone alone.

Lesson 5's final run did the same job on 26 and 27 November. Its tools are this film's (L6's
tools are copies: `tools/l5-tools.sha256`). Follow it wherever this brief does not say otherwise.

S   = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
L6  = $S/l6film (this film's HyperFrames project)
L5  = $S/l5film (Lesson 5's film: read only)
PY  = $L5/.venv/bin/python (only run it)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

## Read first (lean: the model budget is tight)
- `$S/briefs/l5-final-run.md`, and `L5/lab/final-run/NOTES.md` (how it went, and how to resume).
- `L5/lab/passes-proto/final60/plan.md`, and that folder's `PASSES.md`.
- `L5/DECISIONS.md` 245 (the accepted final-passes profile), and 262 to 266 (the render in
  pieces, the frames cache in memory, a root per piece).
- `L6/LEAD-ANSWERS.md` calls 127, 135, 136 and 141 to 147 (the hosts' items are below), and the
  "HOSTS' PASSES" lines in the BUILD-NOTES.md of S3, S4, S12, S13 and S14.
- The header of each tool and script before you run it. Read any script before you run it.

## The hosts' items for this film
On top of the profile of Lesson 5's DECISIONS 245:
1. **Merc's S3/S4 entrance and his b4a talk** come from the final passes, so the stand-in that
   the F-01 fix round put there retires (LEAD-ANSWERS 141 and 142, item 6). Every voiced line
   has its speaker on screen. b4, the promise, is the one exception 141 allows.
2. **A breath in before each of the hosts' sung or sounded cues.** In S10 and S11 that is the
   duet: `sing-d`, `count-d`, `sing-f` and `count-f`.
3. **The four end chunks on the new clock** (`merc-shots.py`, then `merc-pass.mjs`). They retire
   both stopgaps of 135: S14's `data-merc-lead="-0.900"` and S13's `-hold` tags. (Part B.)
4. **Tavi's end-card landing is a `hop` with no sparkles** (136, item 6). (Part B.)
5. **The holds are measured again on the final passes** (127). Report any scene still over about
   1 s per 30 s. The director decides whether it gets a motion tied to its words.

## Part A: S1 to S11 (start now)
1. **The new clock in place.**
   - Run `MIX=full python3 tools/gen-root.py` in place. It writes the scene lengths
     (`$S/l6-voices/NOTES.md` lists the twelve) and nothing else in the scene files. Prove that
     by a diff of the scene files.
   - Mark clock-lint's one false hit by exact replacement: `s12-recap.html:131`, a "1.70" that
     equals b43's "I". Then `clock-lint.py` must be silent.
   - `npx --yes hyperframes@0.8.97 check` through `$S/bin/heavy`: 0 errors.
2. **The shots.** Run `merc-shots.py --final` on the new clock with the accepted profile and the
   items above, for S1 to S11. Say which items the tool already does and which you added.
3. **The jobs.** Run the jobs for S1 to S11 at 60 fps, in the order of `merc-queue.py
   --order=final`, every one through `$S/bin/heavy`.
   - Then the joins (`merc-joins.py`) and `merc-tags.py --check`: 0 problems for S1 to S11.
   - Make a contact sheet of the passes, and look at it yourself.
4. **The checks on S1 to S11, with the final passes:**
   - Fresh 60 fps clips of each scene, and `measure.py` on them: holds per 30 s and the
     longest, against draft 03's numbers in `L6/review/film-03/COMPARE.md`.
   - Clearance (0 failures) and contrast.
   - The probes. A probe that still holds old film times is re-keyed to the new clock or to its
     words; it is a lab file, so you may change it.
   - Seek order on any new move.
5. **Hand back Part A** (below), then wait. The director resumes you for Part B.

## Part B: S12 to S14, the render and the deliverables (only on the director's word)
1. **The six takes.**
   - Run `$S/l6-voices/rerun-six.sh`. Read it first.
   - Then `gen-root.py` in place again, `check` (0 errors) and `clock-lint` (silent).
2. **S12 to S14.**
   - Their shots and jobs on the final clock, with items 3 and 4 above.
   - The joins, and `merc-tags.py --check`: 0 problems on every scene.
   - Their probes, clearance and holds.
3. **The final render.**
   - 1920x1080 at 60 fps, in pieces as Lesson 5's was (DECISIONS 265 and 266). Run `check`
     first (0 errors), and `--strict` on every piece.
   - Keep the frames cache in `/dev/shm` for each piece, and clear it when the piece ends,
     a failed piece included.
   - Join the pieces, prove the joins (`joincheck.py`), and mux `assets/audio/full.wav` onto the
     video, with the video stream copied. The result is `L6/renders/film-final-60.mp4`.
   - Frames 0 and 1 must be finished pictures: draft 03's first render once had a blank
     frame 1. Look at them, and at a frame from every scene.
4. **Measure the final.**
   - `SKILL_DIR/scripts/measure.py render` into `L6/review/final-measure/`: holds per 30 s and
     the longest, by time and scene; the events; loudness and true peak.
   - The cuts table (`tools/film-cuts.py`) and `tools/sync-check.py`, as draft 03 ran them
     (`L6/review/film-03/NOTES.md`).
5. **The deliverables** (SKILL § 12):
   - **The music-only version:** `L6/renders/film-final-60-music-only.mp4`, the final picture
     with `assets/audio/music-only.wav` muxed on. There is no second render (147).
   - **Contact sheets:** one every 2 s, and a small one every 6 s (JPEG, at most 2,000 px wide)
     for the owner.
   - **The captions and chapters** as regenerated on the final clock.
   - **A row in `L6/LEDGER.md`.**
   - **`L6/DELIVERY.md`:**
     - the licences for the music, the effects and the fonts;
     - the voice ledger: the owner's two ElevenLabs voices, Eleven v3, one take per line
       (`voice-takes/ledger.jsonl`);
     - what was measured;
     - what a person should still watch or listen to.

## Rules
- Never call ElevenLabs or any other voice, music, image or video service. Never production. No
  commits or pushes. No attribution, emojis or model names in any file.
- Edit the scene files only for this run's own steps: gen-root's lengths, the clock-lint mark,
  and the hosts' tags the passes rewrite. Never the kit, `script.json` or FACTS.
- Every heavy job goes through `$S/bin/heavy`. Run long jobs in the background, with a time limit
  long enough to finish, and wait for them rather than polling in a loop.
  - Keep a state file for every queue.
  - A worker restart kills background jobs. On resume, restart a queue from its state, and never
    run two copies of it at once.
- Disk is short: about 3 GB free, shared. Keep at least 1 GB free. If a step would take it lower,
  stop and report it.
  - Note `/tmp/hyperframes-extract-cache-0`'s entries before every render, and remove only those
    your render added.
  - Never delete anything you did not make.
- Log what you decide in `L6/tools/CHANGES.md`. Keep `L6/lab/final-run/NOTES.md` current, so the
  run can resume if you are stopped part-way.

## Hand back
- **Part A:**
  - the clock install (the diff's summary, check, clock-lint);
  - the shots' changes, and which of the hosts' items the tool did and which you added;
  - each job and its time; the joins; merc-tags;
  - the passes' contact sheet path;
  - the holds per scene, before and after, and any scene still over about 1 s per 30 s;
  - clearance, contrast and the probes, with any probe you re-keyed;
  - anything that departs from the plan.
- **Part B:**
  - the six re-run;
  - S12 to S14's passes;
  - the render: pieces, time, size, joins, frames 0 and 1;
  - measure.py's summary; the cuts and the sync check;
  - the deliverables' paths;
  - what still needs a person.
