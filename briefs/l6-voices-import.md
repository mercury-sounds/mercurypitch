# Brief: import Lesson 6's final voices, re-time the film, and cut a listening copy

The owner said yes to Lesson 6's final voices on 28 November. The takes come from the owner's
ElevenLabs voices: Merc "Merc V1 Gentle Whimsical D2" and Tavi "Tavi - Orange Merc (recreated)".
They use Eleven v3, one take per line, with the prompt exactly the script line. Your job is to
bring them into the film and re-time the film on them. Lesson 5 did the same on 26 November
(`$S/briefs/l5-voices-import.md`, read it), and its tools exist now, so this is mostly running
them on Lesson 6.

S   = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
L6  = $S/l6film (this film's HyperFrames project)
L5  = $S/l5film (Lesson 5's film: read only)
V   = $L6/voice-takes: `batch.json` (the 72 lines and their text), `ledger.jsonl` (the
      generation calls) and `takes/<line id>.mp3` (44.1 kHz mono MP3)
PY  = $L5/.venv/bin/python (numpy, soundfile, onnxruntime, kokoro-onnx). Run tools with `-I`.
      Only run it; never install into it.
SERIES = /home/user/mercurypitch/.claude/worktrees/fix/docs/plans/find-your-pitch (read only)

Another agent is generating and downloading the takes now. They are all in when `V/report.md`
exists.

## Read first (lean: the model budget is tight)
- `L5/voice-takes/IMPORT.md`: the head and one table, to see what import.py reports.
- The headers of `L5/tools/ctc_align.py` and `L5/tools/import.py`.
- `L6/tools/tts.py`, for the take format, and `L6/tools/cues.py`'s `--no-tts` contract.
- `L6/review/sound-01/NOTES.md`: the rebuild sequence (facts-check, `mix.py`, `captions.py`,
  `chapters.py`, `sound-measure.py`).
- The newest sections of `L6/tools/CHANGES.md`, and the header of each tool before you run it.
- If you need the background: SERIES/PRODUCTION-PIPELINE.md § 3 "Voices", and § 4 traps 18 to 21.

## Phase 1: the tools on Lesson 6 (start now)
1. Copy `ctc_align.py`, `import.py` and `ctc-calibration.json` from `L5/tools/` into `L6/tools/`.
   - Point the model at Lesson 5's copy with `W2V_MODEL=$L5/models/w2v`. Do not copy the model
     (disk).
   - Change only what Lesson 6 needs (its paths), and log the copy in `L6/tools/CHANGES.md`.
2. **Check the calibration on Lesson 6's scratch takes.**
   - Find where the Kokoro takes and their `.words.json` are (`L6/assets/voice/` holds the
     scratch takes the film plays now; `assets/voice-kokoro/` exists too).
   - Align them with Lesson 5's constants, and report the median and the 90th-percentile error
     of word starts and ends. Lesson 5 met 5 ms for the median word and 60 ms for nine in ten.
   - If Lesson 6's own constants differ by more than 10 ms, calibrate on Lesson 6's takes, use
     its constants, and say so.
3. If `V/report.md` exists when Phase 1 is done, go straight on to Phase 2. Otherwise wait for
   it: check every few minutes with a short `sleep` in a background job, for up to 90 minutes.

## Phase 2: all 72, the re-time and the listening copy
Before you change anything, copy into `L6/backup-pre-voices/`:
- `cues.json`, `assets/cues.js`, `PACING.md`, `SCRIPT.md`, `captions/`, `chapters.json`,
  `index.html` and `assets/voice/` as it stands;
- whatever else the tools below rewrite, except the large WAVs in `assets/audio/`, which
  `mix.py` rebuilds (disk).

Then:
1. **Import all 72 takes** with `import.py`, with the Kokoro takes kept in
   `assets/voice-kokoro/`, as Lesson 5 did.
   - Run the words check (a greedy CTC transcript against the script line) on all 72, into
     `V/ASR.md`.
   - A difference is a prompt for a person to listen, not a verdict.
2. **`PY -I tools/cues.py --no-tts`**: the film re-timed on the takes. Report its new length
   against the scratch voices' 531.54 s, and PACING.md's summary.
3. **The rest of the clock**, each tool read before it runs:
   - the rebuild sequence from the sound step's notes;
   - `script-md.py`;
   - `MIX=full gen-root.py`, which must leave every scene file as it is.
   Write `sound-measure.py`'s output to `$S/l6-voices/sound-measure/`, so the sound step's record
   in `review/sound-01/` stays as it is.
4. **The checks:**
   - `npx --yes hyperframes@0.8.97 check`, through `$S/bin/heavy`: 0 errors;
   - `tools/clock-lint.py` on every scene: silent;
   - `tools/merc-tags.py --check`: report what it says. The hosts' tags move to the new clock in
     the next step.
   - The board tools keep their own frozen clock (`tools/board-cues.json`, made by
     `tools/board-clock.py`). Read `board-clock.py`'s header. If its job is to refresh that clock
     from `cues.json`, run it now, so the board tools check the final clock. Then run
     `board-geom.py` and `board-sweep.py`, and report their failures. Do not fix them.
5. **The listening copies for the owner:**
   - `L6/renders/voices-final-listen.mp3`: the full mix at 192 kbps;
   - `L6/renders/voices-final-voice-only.mp3`: the voice alone.
   Measure the full mix's integrated loudness, true peak and loudness range, and compare them
   with the last mix: -16.0 LUFS, 4.4 LU, -1.8 dBTP.
6. **Stop there.** Do not run the hosts' passes, and do not render the film. Both are the next
   step, after the director checks your work.

## Rules
- Never call ElevenLabs or any other voice, music, image or video service. The takes are given.
- Write only in L6, `V/ASR.md` and `$S/l6-voices/`.
  - Never edit a scene file, the kit, `script.json` or FACTS.
  - Never production. No commits or pushes. No attribution, emojis or model names in any file.
- Every heavy job (`check`, a render, a long batch) goes through `$S/bin/heavy`, one at a time.
- Disk is short: about 3 GB free, shared. Keep your own new files under 300 MB. Never delete
  anything you did not make. If space runs short, stop and report it.
- Log what you decide in `L6/tools/CHANGES.md` and in `V/IMPORT.md`, which `import.py` writes.
- Keep `$S/l6-voices/NOTES.md` current as you go, so that a restart can resume: the steps done,
  the commands and the log paths.

## Hand back
- Phase 1: the calibration numbers on Lesson 6's scratch takes (median and 90th-percentile error
  of word starts and ends), and which constants you used.
- Phase 2:
  - all 72 imported;
  - the words check's flags by line, with both texts;
  - the takes the service cut at an edge (`IMPORT.md`'s table);
  - each take's length against its scratch take, and the speech in all;
  - the film's new length and PACING's summary;
  - each tool you ran and its result (check, clock-lint, merc-tags, the board tools);
  - the listening copies' paths and their loudness;
  - anything that did not go as written.
