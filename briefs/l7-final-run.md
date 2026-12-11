# Brief: Lesson 7's final run: the hosts' final passes, the 60 fps film in pieces, and the deliverables

The final voices are in. All 79 of the owner's takes are imported and the film is re-timed on them
(`L7/voice-takes/IMPORT.md`, `$S/l7-voices/NOTES.md`). The scenes, the kit pass and the sound step
are done (`L7/KIT-PASS.md`, `L7/review/sound-01/`). What is left is the hosts' final passes on the
final clock, then the film itself. Lesson 6's final run did the same job on 28 November to 4
December (`$S/briefs/l6-final-run.md`, and how it went: `L6/lab/final-run/NOTES.md`). This film's
tools are copies of Lesson 6's (`tools/l6-tools.sha256`). Follow Lesson 6's run wherever this
brief does not say otherwise.

This run differs from Lesson 6's in one way. Lesson 6 judged its drafts at 30 fps with draft
hosts, and then rendered the final film. Here the hosts' final passes come first, so the film is
judged once with everything final. The 60 fps render in pieces is the critics' draft, and a fix
re-renders only the pieces it changes. So the run goes in three parts, and you hand back after
each one. The director resumes you for the next.

S   = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
L7  = $S/l7film (this film's HyperFrames project)
L6  = $S/l6film, L5 = $S/l5film (read only)
PY  = $L5/.venv/bin/python (only run it)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

## Read first (lean: the model budget is tight)
- `$S/briefs/l6-final-run.md` and `L6/lab/final-run/NOTES.md`: the order, the scripts and the
  traps.
- `L5/DECISIONS.md` 245 (the accepted final-passes profile), and 262 to 268 (the render in pieces,
  the frames cache in memory, a root per piece).
- `L7/merc/NOTES.md` and `L7/merc/PASSES.md`: this film's passes on the scratch clock (the rides,
  the turns, the sung breath, Tavi's six looks).
- `L7/tools/merc-shots.py`'s docstring: `--final` still stops with Lesson 6's profile, which this
  run adapts to this film. Compare `L6/tools/merc-shots.py` as Lesson 6's final run left it.
- `L7/LEAD-ANSWERS.md` calls 141, 150, 152, 156, 159, 164, 170 and 172 (the hosts' items below),
  and the director's call on the voice import (the newest).
- The header of each tool and script before you run it. Read any script before you run it.

## The hosts' items for this film
On top of Lesson 5's DECISIONS 245 profile and what this film's scratch passes already do:
1. **`floorOff` under `--final`** (call 141): the jumps the scene lifts are drawn without the floor
   light, as the scratch path has it.
2. **Merc stays `idle`, turned to Tavi, through `o1` and `o2`** (calls 150, item 8; 156, item 1),
   not in `listen`'s wink. Whether the wink is a series trait is on the owner's look list.
3. **The faces across the S2 to S3 cut** (calls 150, item 6; 152; 159). The jump at the cut is the
   pass's own change of expression (celebrate turning to talk for `b5`). Move it off the cut. The
   landing sparkles in S2's chunks (`m-{blue,orange}-s02-merc.webm`) go with the faces: they end
   before the cut.
4. **Tavi's blink at the cut into S4** (call 156, item 5; the cut is at 59.74 on the scratch
   clock): it starts on S4's first frame. Move it at least 0.2 s off the cut (critic A-02, item 5).
   No blink or glance crosses a cut (Lesson 5's CUT_CLEAR).
5. **Tavi's two turns in S1** (calls 150, items 12 and 13; 156, item 6): her turn at the start
   (0.15 to 0.55), with her eyes starting up-left, on the top bead; and her turn to the right at
   the hosts' exit. The 0.15 s lean before the slide is S1's own and stays.
6. **Tavi's looks to the card in S10** (calls 164 and 170). She is out of `listen` before her first
   look. The first look, a lean, starts on the ring's fill, with both eyes open, so it never reads
   as a wink (it started 0.7 s early on the scratch clock: 320.20 against 320.93). All six looks
   turn her head, not only her pupils.
7. **The passes at 60 fps** (call 172): the 30 fps scratch passes stutter in a 60 fps render.
8. **A breath in before each host's own sung or sounded cue**, as Lesson 6's final profile has it:
   this film's sung breath (0.3 s, `merc/NOTES.md`), on this film's sung cues.
9. **The holds are measured again on the final passes.** Report any scene over about 1 s per 30 s.
   The director decides whether it gets a motion tied to its words. Report S4's still run inside
   "note, what are your" in particular (0.7 s with the hosts masked before the re-time; LEAD-ANSWERS
   177): if it is still 0.4 s or more, the director keys a motion to "what".

Times above are on the scratch clock. On the final clock, find each item by its words and cues,
never by a typed second.

## Part A: the final passes on S1 to S14 (start now)
1. **The clock.** The import ran `gen-root.py` in place, and every scene holds its new length.
   - Mark any clock-lint coincidence the import reported (a typed number equal to a new cue time),
     by exact replacement, as Lesson 6 marked `s12-recap.html:131`. Then `clock-lint.py` is silent.
   - `npx --yes hyperframes@0.8.97 check` through `$S/bin/heavy`: 0 errors.
2. **The shots.** Adapt `merc-shots.py --final` to this film:
   - keep Lesson 5's 245 profile;
   - drop or rename what is only Lesson 6's (its `MERC_IN` entrance, its sung cues, its chunk
     sizes) where this film has no such thing;
   - add the items above.
   Then run it on the final clock. Prove that the tool without `--final` still writes today's
   shots byte for byte. Say which items the tool already did and which you added. Log it in
   `tools/CHANGES.md`.
3. **The jobs.** Run every job at 60 fps, in the order of `merc-queue.py --order=final`, each
   through `$S/bin/heavy`, from a queue script with a state file and a lock, as Lesson 6's
   `run-passes-A.sh` did. Then:
   - the roots, the joins (`merc-joins.py`), `merc-verify.py`, and the extents;
   - the tags, and `merc-tags.py --check`: 0 problems on every scene;
   - a contact sheet of the passes. Look at it yourself, at items 3 to 6 above in particular.
4. **The checks, with the final passes:**
   - fresh 60 fps clips of each scene, and `measure.py` on them: holds per 30 s and the longest,
     against the scene drafts' numbers;
   - clearance (0 failures) and contrast;
   - the probes. A probe that holds an old film time is re-keyed to the new clock or to its words;
     it is a lab file, so you may change it. A probe that fails on the new clock's word timing is
     a finding for the director, not a probe fault. Two rows from LEAD-ANSWERS 179: S8's "not
     least" row starts at n 8's arrival (the climb's start + 2.02 s), and the kit probe runs the
     gauge lab page's row the lead moved to 8.7 s. Both must pass;
   - seek order on any new move.
5. **Hand back Part A**, then wait.

## Part B: the 60 fps film in pieces, as the critics' draft (on the director's word)
1. **The render.** Copy Lesson 6's `render-pieces.sh`, `piece-root.py`, `piece.mjs`,
   `finish-film.sh`, `joincheck.py` and `straddle.sh` into `L7/lab/final-run/`, change only their
   paths and this film's numbers, and read each before it runs.
   - 1920x1080 at 60 fps, in pieces of 1,800 frames. `check` first (0 errors), and lint with
     errors blocking on every piece.
   - The frames cache in `/dev/shm` for each piece, cleared when the piece ends, a failed piece
     included.
   - Keep the pieces in `L7/renders/pieces/`, with each piece's frame span and the sha256 of every
     scene file it shows, so a later fix re-renders only the pieces it changes.
   - Two scenes have known seek residuals, where a frame reached directly differs from the same
     frame reached after the frames before it. No piece may start inside either. If one would, move
     that piece boundary and say so, or prove that join against a continuous render.
     - S7: 18 px on the range beads' rims at 12.7 and 13.1 s into the scene (LEAD-ANSWERS 177): no
       piece starts between 12.5 and 13.3 s into S7.
     - S8: the zoomed type's edges (up to 110 levels) from the moment the climb's zoom lands
       (33.075 s into S8 on the scratch clock; LEAD-ANSWERS 179). Measure how long it lasts first
       (until the type is next laid out or the camera next moves), and keep piece starts out of it.
2. **The film.** Join the pieces, prove every join (`joincheck.py`), and mux
   `assets/audio/full.wav` onto the video with the video stream copied:
   `L7/renders/film-draft-01.mp4`. Mux `assets/audio/music-only.wav` the same way:
   `L7/renders/film-draft-01-music-only.mp4`.
   - Frames 0 and 1 must be finished pictures: look at them, and at a frame from every scene.
3. **Measure** (Lesson 6's `finish-film.sh` steps):
   - `SKILL_DIR/scripts/measure.py render` into `L7/review/film-01-measure/`: holds per 30 s and
     the longest, by time and scene; the events; loudness and true peak;
   - the cuts table (`tools/film-cuts.py`), to `L7/review/film-01/cuts/`, naming any cut that does
     not hold what its HANDOFFS row says;
   - `tools/sync-check.py --film` (the sound step's; read `review/sound-01/sync/SYNC.md` first):
     every note whose light is more than 33 ms from its onset. The sound step found that a 30 fps
     render shows the picture one frame after its stills (LEAD-ANSWERS 180). Measure that lag on
     this 60 fps draft, event by event, and report it. Do not shift the audio: if the picture is
     late by a whole frame everywhere, the director decides whether it is muxed one frame later;
   - two contact sheets: one frame every 2 s, and a small one every 6 s (JPEG, at most 2,000 px
     wide), in `L7/review/film-01/`.
4. **Hand back Part B**, then wait. A fresh critic watches the draft, and a fix step may change
   some scenes.

## Part C: the changed pieces again, and the deliverables (on the director's word)
1. **Re-render only the pieces a fix changed.** A piece is changed when any scene file, kit file,
   pass or audio it reads differs from what it was rendered with. Prove which pieces those are
   from the hashes, then render them, join, prove every join again, and mux:
   `L7/renders/film-final-60.mp4` and `film-final-60-music-only.mp4`.
2. **Measure the final**, as in Part B, into `L7/review/final-measure/` and
   `L7/review/final-film/`.
3. **The deliverables** (SKILL § 12):
   - the two films above;
   - the captions and chapters as regenerated on the final clock (`L7/captions/`);
   - the contact sheets: one every 2 s, and a small one every 6 s for the owner;
   - a row in `L7/LEDGER.md`;
   - `L7/DELIVERY.md`:
     - the licences for the music, the effects and the fonts;
     - the voice ledger: the owner's two ElevenLabs voices, Eleven v3, one take per line
       (`voice-takes/ledger.jsonl`);
     - what was measured;
     - what a person should still watch or listen to.
4. Delete your own pieces and piece projects only once the final film is proved, and say so.

## Rules
- Never call ElevenLabs or any other voice, music, image or video service. Never production. No
  commits or pushes. No attribution, emojis or model names in any file.
- Edit the scene files only for this run's own steps: the clock-lint marks, and the hosts' tags
  that the passes rewrite. Never the kit, `script.json`, FACTS, STORYBOARD or HANDOFFS.
- Every heavy job goes through `$S/bin/heavy`. Run long jobs in the background, from scripts with
  a state file and a lock, with a time limit long enough to finish. Wait for them rather than
  polling in a loop.
  - A worker restart kills background jobs. On resume, restart a queue from its state, and never
    run two copies of it at once.
- Disk is short: about 4 GB free, shared. Keep at least 1 GB free. If a step would take it lower,
  stop and report it.
  - Note `/tmp/hyperframes-extract-cache-0`'s entries before every render, and remove only those
    your render added.
  - Never delete anything you did not make.
- Log what you decide in `L7/tools/CHANGES.md`. Keep `L7/lab/final-run/NOTES.md` current, with a
  table of steps and states as Lesson 6's has, so the run can resume if you are stopped part-way.

## Hand back
- **Part A:**
  - the clock (the clock-lint marks, check);
  - the shots' changes: which items the tool did and which you added, and the byte-for-byte proof
    without `--final`;
  - each job and its time; the joins, verify and tags;
  - the passes' contact sheet path, and what you saw at items 3 to 6;
  - the holds per scene, before and after, and any scene still over about 1 s per 30 s;
  - clearance, contrast and the probes, with any probe you re-keyed and any finding;
  - anything that departs from the plan.
- **Part B:** the pieces (count, time, size); the joins; frames 0 and 1; measure.py's summary; the
  cuts table; the sync check; the films' and sheets' paths.
- **Part C:** which pieces were rendered again and why; the joins; the final's measures; the
  deliverables' paths; what still needs a person.
