# Brief: import Lesson 7's final voices, re-time the film, and cut a listening copy

The owner said yes to Lesson 7's final voices on 11 December. All 79 takes are in, from the owner's
ElevenLabs voices: Merc "Merc V1 Gentle Whimsical D2" (`Ivp5Jej5rXt8Jl5NLW1B`) and Tavi "Tavi -
Orange Merc (recreated)" (`XYny48LKIm88HHO5LW6u`). They use Eleven v3, one take per line, with the
prompt exactly the script line (`V/report.md`). Your job is to bring them into the film and re-time
the film on them. Lessons 5 and 6 did the same (`$S/briefs/l6-voices-import.md` and
`$S/l6-voices/NOTES.md`: read both), and their tools are already in this film's `tools/`, so this
is mostly running them on Lesson 7.

S   = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
L7  = $S/l7film (this film's HyperFrames project)
L6  = $S/l6film, L5 = $S/l5film (read only)
V   = $L7/voice-takes: `batch.json` (the 79 lines and their text), `ledger.jsonl` (the generation
      calls), `takes/<line id>.mp3` (44.1 kHz mono MP3) and `report.md`
PY  = $L5/.venv/bin/python (numpy, soundfile, onnxruntime, kokoro-onnx). Run tools with `-I`.
      Only run it; never install into it. The aligner's model: `W2V_MODEL=$L5/models/w2v` (never copy
      it: disk).

The film runs 549.435 s on the scratch voices today. Two other steps are finishing on it: a kit
pass on the scenes and the kit (`L7/KIT-PASS.md`), and the sound step (`L7/review/sound-01/`),
which builds the mix, the captions and the chapters on today's clock. The re-time moves the clock
both of them key off, so the work goes in two parts.

## Read first (lean: the model budget is tight)
- `$S/l6-voices/NOTES.md`: how Lesson 6's import went, its order and its traps.
- The headers of `L7/tools/import.py`, `ctc_align.py`, `cues.py` (its `--no-tts` contract),
  `gen-root.py`, `script-md.py` and `board-clock.py`, and of every other tool before you run it.
- `L7/tools/CHANGES.md`: its head, the row for `import.py`, `ctc_align.py` and
  `ctc-calibration.json` (the calibration is Lesson 6's, to be checked on this film's takes), and
  its newest entries.
- When Part 2 starts: `L7/review/sound-01/NOTES.md`, the sound step's rebuild sequence.

## Part 1: the calibration (start now)
It reads the scratch takes and writes only in `$S/l7-voices/`, `tools/ctc-calibration.json` and
`tools/CHANGES.md`, so it runs beside the other two steps.
1. Find the scratch takes and their `.words.json`: `L7/assets/voice/` holds the takes the film
   plays now, and `assets/voice-kokoro/` exists too. Say what each holds, and whether they are
   equal, since `import.py` reads the scratch takes from `assets/voice-kokoro/`.
2. **Check the calibration on Lesson 7's scratch takes.** Align them with today's constants and
   report the median and 90th-percentile error of word starts and ends. Lesson 6 met 10 and 45 ms
   for starts, 15 and 70 ms for ends, with Lesson 5's constants (+35.0 and +5.0 ms).
   `$S/l6-voices/work/calib_l6.py` did it for Lesson 6: copy it to `$S/l7-voices/work/` and adapt
   it, never run it in place.
3. If this film's own constants differ by more than 10 ms, calibrate on its takes
   (`ctc_align.py --calibrate`), use them, and say so. Log the result in `tools/CHANGES.md`.
4. Prepare the backup list and the exact command sequence for Part 2 in `$S/l7-voices/NOTES.md`.
   Then hand back Part 1 and wait. The director resumes you for Part 2 once the kit pass and the
   sound step are accepted.

## Part 2: all 79, the re-time and the listening copy (only on the director's word)
Before you change anything, copy into `L7/backup-pre-voices/`, with a `before.sha256` of each
file:
- `cues.json`, `assets/cues.js`, `assets/scenes.js`, `PACING.md`, `SCRIPT.md`, `captions/`,
  `index.html`, `assets/voice/`, `tools/board-cues.json`, and `compositions/*.html` as a guard;
- the small files in `assets/audio/` (`kit-sound.json`, `mix-report.json` and the like) and
  `voice.wav`, but not the mixes and stems, which `mix.py` rebuilds (disk);
- whatever else the tools below rewrite.

Then:
1. **Import all 79 takes** with `import.py`.
   - The words check (a greedy CTC transcript against the script line) on all 79, into `V/ASR.md`.
     A difference is a prompt for a person to listen, not a verdict.
   - `V/IMPORT.md`'s table: the takes the service cut at an edge, and each take's length against
     its scratch take.
2. **`PY -I tools/cues.py --no-tts`**: the film re-timed on the takes. Report its new length
   against the scratch voices' 549.435 s, and PACING.md's summary.
3. **The root and the scene lengths, in place.** No other step edits the scenes now.
   - Run `MIX=full python3 -I tools/gen-root.py` (Lesson 5's DECISIONS 252: before `mix.py`,
     `chapters.py` and `script-md.py`, because `sound-kit.mjs` reads `assets/scenes.js`).
   - It writes each scene's new length (`data-duration`) and nothing else in the scene files. Prove
     that with a diff of every scene file against the backup, and list the lengths, old and new.
4. **The rest of the clock**, each tool read before it runs:
   - the sound step's rebuild sequence from `review/sound-01/NOTES.md`, with `sound-measure.py`'s
     output in `$S/l7-voices/sound-measure/`, so the sound step's record stays as it is;
   - `script-md.py`.
5. **The checks:**
   - `npx --yes hyperframes@0.8.97 check`, through `$S/bin/heavy`: 0 errors.
   - `tools/clock-lint.py` on every scene: silent. A typed number that equals a new cue time by
     coincidence is reported with its file and line, not marked: the next step marks it.
   - `tools/merc-tags.py --check`: report what it says. The hosts' passes are still on the old
     clock; they move to the new one in the next step.
   - The board tools keep their own frozen clock (`tools/board-cues.json`). Read
     `board-clock.py`'s header and run it read-only as its header says (Lesson 6 found it must not
     be regenerated). Then run `board-geom.py` and `board-sweep.py`, and report their failures. Do
     not fix them.
6. **The listening copies:**
   - `L7/renders/voices-final-listen.mp3`: the full mix at 192 kbps;
   - `L7/renders/voices-final-voice-only.mp3`: the voice alone.
   Measure the full mix's integrated loudness, true peak and loudness range, and compare them with
   the sound step's mix (`review/sound-01/`).
7. **Stop there.** Do not run the hosts' passes, and do not render the film. Both are the next
   step, after the director checks your work.

## Rules
- Never call ElevenLabs or any other voice, music, image or video service. The takes are given.
- Write only in L7 (the files the tools above write, the backup, `tools/CHANGES.md`, and the
  scene lengths that `gen-root.py` writes), `V/ASR.md`, `V/IMPORT.md`, `V/import.json` and
  `$S/l7-voices/`.
  - Never edit a scene file otherwise, the kit, `script.json`, `voice-takes/takes/`, FACTS,
    STORYBOARD, HANDOFFS, DECISIONS, LEAD-ANSWERS or KIT-PASS.
  - Never production. No commits or pushes. No attribution, emojis or model names in any file.
- Every heavy job (`check`, the aligner over all takes, the mix) goes through `$S/bin/heavy`, one
  at a time. Other agents render at the same time.
- Disk is short: about 4 GB free, shared. Keep your own new files under 300 MB. Never delete
  anything you did not make. If space runs short, stop and report it.
- Log what you decide in `L7/tools/CHANGES.md` and in `V/IMPORT.md`, which `import.py` writes.
- Keep `$S/l7-voices/NOTES.md` current as you go, so a usage limit or a worker restart can resume:
  the steps done, the commands and the log paths.

## Hand back
- Part 1:
  - what `assets/voice/` and `assets/voice-kokoro/` hold;
  - the calibration numbers on Lesson 7's scratch takes (median and 90th-percentile error of
    word starts and ends), and which constants you used.
- Part 2:
  - all 79 imported;
  - the words check's flags by line, with both texts;
  - the takes the service cut at an edge;
  - each take's length against its scratch take, and the speech in all;
  - the film's new length and PACING's summary;
  - the scene lengths, old and new, and the diff's proof;
  - each tool you ran and its result (check, clock-lint, merc-tags, the board tools);
  - the listening copies' paths and their loudness;
  - anything that did not go as written.
