# Brief: Lesson 6's sound step (the sung examples, the bed, the effects, the mix, the captions)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film
P5 = $S/l5film (Lesson 5's film: read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

The film's scenes are finished but for group E's polish (s12 to s14, running while you work),
and a kit pass follows them. The film runs 531.54 s on today's clock; the end sting starts at
525.34. This step gives the film
its sound, which it has none of yet: the lab clips carry only the scratch voices
(`assets/audio/voice.wav`, local Kokoro). The owner's ElevenLabs voices come later and the film
re-times to them, as Lesson 5's did. Everything you place therefore keys off `cues.json` and the
facts' data, never a typed second, and one run of the tools after the re-time must rebuild all of
it with no hand edits.

## Read first (lean: the model budget is tight)
- SKILL_DIR/SKILL.md § 8 (Audio) and § 10's loudness line; SKILL_DIR/kit/business-motion-film/
  references/audio.md; SKILL_DIR/references/house-rules.md § Music and sound;
  SKILL_DIR/references/measurement.md (the audio measure).
- P/BRIEF.md § Assets and § Audio; P/FACTS.md 80 to 83 and 97; P/STORYBOARD.md § Sounds and
  captions, and the rows of any cue that carries a sound; P/tools/CHANGES.md § "Still Lesson 5's:
  each waits for its step" (it names what each tool still holds of Lesson 5's).
- P/tools/facts-check.py: `SOUNDS` holds every sound's notes, onsets and lengths (`--md` prints
  them). It is the one source for the notes; never type a note or an onset by hand.
- P/tools/mix.py, captions.py, chapters.py, sound-kit.mjs and sound-measure.py: Lesson 5's
  engines, still with Lesson 5's sounds. P/tools/gen-root.py (its `MIX` switch): read it, do not
  run it (below).
- For reference only: Lesson 5's finished sound step: P5/tools/mix.py, P5/DELIVERY.md and the
  numbers in P5/assets/audio/mix-report.json.

## The work
1. **The sung examples** (`sound_for` in mix.py): every sound cue in `cues.json` (`line-c` and
   `shape`, `line-fs`, `lines-c`, `fifth` and `fifth-2`, `tone`, `semitone`, `line-e`, `line-a`,
   `compare`, `swapped` and `swapped-q`, `auld`, `fourth-fifth`, `fourth` and `fourth-q`,
   `octave`, `sing-d`, `count-d`, `sing-f`, `count-f`).
   - One "ooh" for every note, as FACTS 81 gives it: the partials, the 2,600 Hz lowpass, the
     5.5 Hz vibrato of ±14 cents grown in over 0.35 s. Tavi's is the same an octave up. Each note
     is its own voice, so a repeated note is heard as two.
   - The notes, onsets and lengths are `facts-check.py`'s `SOUNDS`, read in code. Each sound's
     length must equal its cue's length on the cue sheet, or the run stops and names it.
   - `turn-d` and `turn-f` are pauses: room tone only.
   - **Sound and picture from the same numbers** (FACTS 82). Find where the scenes draw each
     sound's notes (the kit in `assets/lib/` and any scene that keeps its own note data). Read
     them in node, as `sound-kit.mjs` reads Lesson 5's kit, and check each sound's notes and
     onsets against `SOUNDS`. A difference stops the run and is named, with its file and line.
     Rewrite `sound-kit.mjs` for this film. Read the kit; never edit it.
   - Prove each sound: a pitch track (10 ms hop) against its notes, with the cents error (max
     and RMS) per note, each onset against `SOUNDS`, and the vibrato's rate, depth and growth.
     Put it all in one table, and rewrite `sound-measure.py` for this film to make it.
2. **The bed and the silences** (FACTS 83). The open fifth on C (C3, G3, C4) sounds only in the
   eight act transitions (`act1` to `act5`, `sing`, `recap`, `next`) and under `hook`, `q0`,
   `q1`, `break` and `card`.
   - It is silent under every line and every sound, and in the twelve pauses that keep only the
     room tone: `predict`, `q-jumps`, `q-slide`, `predict2`, `q-auld`, `rest`, `feel`, `q2`,
     `q3`, `lift`, `turn-d` and `turn-f`.
   - Room tone runs under the whole film.
   - Lesson 5's two landings in `break` are Lesson 5's. Give a beat a sound of its own only
     where this film's STORYBOARD rows give it one, and take its time from the rule its scene
     uses, never from a typed number.
3. **The effects and stings.** One soft whoosh per act change (the eight act marks). The title
   and end stings are Lesson 1's chimes exactly, the A major chord mix.py has. They are the
   series' sound, the same in Lessons 4 and 5, so do not transpose them to the C pad.
   - mix.py ends the pad at a chime's first note. Measure whether a chime's ring overlaps the
     pad's next swell. If it does, start that swell after the ring, and report it.
4. **No voice over a sound** (BRIEF § Audio: no line over a tune, an interval or the viewer's
   turn; a slide is silent; a tune plays only once its line has landed). Check the cue sheet
   for any line that overlaps a sound or a turn, and name it. Do not move cues.
5. **The mix.** Balance the stems by loudness with the voice as the reference, as mix.py does,
   and change a target only for a reason you state.
   - Lesson 5's final film measured -16.0 LUFS integrated, 5.0 LU range and -2.5 dBTP true peak.
     Match it unless you name a reason, so that the series plays at one level.
   - True peak at -1 dBTP or lower, with no clipping.
   - Write `assets/audio/full.wav`, `music-only.wav` (as mix.py defines it: what the effects
     are measured against) and `stems/*.wav`.
   - **Disk is short** (about 3 GB free on a shared allowance). Lesson 5's stems came to 939 MB.
     Write the stems as FLAC, which is lossless and makes the long silences almost free, unless
     a tool that reads them needs WAV. Say what they weigh. Never
     delete anything you did not make in this step.
6. **The captions and chapters.**
   - `captions.py`: this film's `WORDS`, `KEEP`, `SOUNDS`, `QUIET` and `SUNG`, from STORYBOARD
     § Sounds and captions and FACTS 80. Write `captions/lesson-06.en.srt` and `.vtt`, with the
     limits clean: 42 characters a line, two lines, at most 20 characters a second, the speaker
     named only when it changes.
   - `chapters.py`: this film's chapters by scene id, from the storyboard's scene table and the
     act marks.
7. **Measure**, to `P/review/sound-01/`:
   - `python3 SKILL_DIR/scripts/measure.py audio` (the effects against the music-only mix);
   - the full mix's integrated loudness, loudness range and true peak;
   - item 1's table;
   - the pad's windows against FACTS 83's list, and the silence (room tone only) in each of the
     twelve pauses.
8. **Picture against sound.** Every critic so far has had to leave the beads lighting on the
   notes' onsets for a person to check. Write a read-only tool (`tools/sync-check.py`) that finds
   the frame where the picture shows each note (its bead, cell or path lighting) and sets it
   against the note's onset in the sound.
   - Run it on the newest 60 fps lab clip of each scene that plays a sound. Give each clip's
     time against its scene file's. Where a scene's source is newer than its clip, measure
     stills you render through `tools/lab.mjs` instead.
   - Any note whose light is more than 33 ms from its onset is a finding, named with its scene,
     cue and film time. Do not fix the picture.
   - The tool must run again, unchanged, on the film draft.
9. **Listening copies.** Group E's polish edits s12 to s14 while you work, so do their copies
   and their sync check last, from their newest clips, and say which clip each used. For each
   scene that plays a sound, mux the matching span of `full.wav`
   onto its newest 30 fps lab clip, copying the video stream (no re-render), into
   `renders/listen/`. Keep them small.

## Rules
- Every heavy job (synthesis, ffmpeg, measure.py, any render) goes through `$S/bin/heavy`, one at
  a time. Other agents render at the same time.
- Everything is synthesised in code. No downloaded music or sound, and no voice, music, image or
  video service.
- Never production. No attribution, emojis or model names in any file. Do not commit or push.
- Edit only: `tools/mix.py`, `captions.py`, `chapters.py`, `sound-kit.mjs`, `sound-measure.py`;
  new read-only tools under `tools/`; `assets/audio/` (never `voice.wav`); `captions/`;
  `renders/listen/`; and `review/sound-01/`. Log every tool change in `tools/CHANGES.md`.
- Do not run `gen-root.py` and do not edit `index.html`. The lead switches the root to the full
  mix at the film draft, after the kit pass.
- Do not edit the scenes, the kit, the cues, `script.json`, STORYBOARD, FACTS, HANDOFFS,
  BUILD-GUIDE, DECISIONS or LEAD-ANSWERS. Name any number a document should carry, and anything
  in the picture that does not match the sound, with its time.
- Keep `review/sound-01/NOTES.md` current as you go, so the work can resume if a usage limit or a
  worker restart stops you.

## Hand back
- Per item: what you built, with file and line.
- The tables:
  - pitch and onsets against `SOUNDS`;
  - the vibrato;
  - the pad's windows and the silent pauses;
  - the stems' levels;
  - the full mix's loudness, range and true peak;
  - the picture-against-sound sync.
- Any line that overlaps a sound.
- Anything that is not as FACTS or the brief says, and why.
- The paths of the mixes, the stems (with their size), the captions, the chapters and the
  listening copies.
- The one command sequence that rebuilds all of it after the re-time.
