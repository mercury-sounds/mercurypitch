# Brief: Lesson 7's sound step (the sung examples, the bed, the effects, the mix, the captions)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film
P6 = $S/l6film (Lesson 6's film: read only; its sound step is the model for this one)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

The film's scenes are finished, and a kit pass is running on them while you work. The film runs
549.435 s on today's clock: the title sting is at 46.505 and the end sting at 543.235. This step
gives the film its sound, which it has none of yet: the lab clips carry only the scratch voices
(`assets/audio/voice.wav`, local Kokoro).

The owner's final ElevenLabs voices are already generated (`P/voice-takes/takes/`). Another step
imports them once the kit pass is done, and the film re-times to them, as Lessons 5 and 6 did. Do
not import them yourself. Everything you place therefore keys off `cues.json` and the facts' data,
never a typed second. One run of the tools after the re-time must rebuild all of it with no hand
edits.

## Read first (lean: the model budget is tight)
- SKILL_DIR/SKILL.md § 8 (Audio) and § 10's loudness line; SKILL_DIR/kit/business-motion-film/
  references/audio.md; SKILL_DIR/references/house-rules.md § Music and sound;
  SKILL_DIR/references/measurement.md (the audio measure).
- P/BRIEF.md § Assets and § Audio; P/FACTS.md 101 to 103 (the voices and the tone, the sounds'
  table, the bed and the silences); P/STORYBOARD.md § Sounds and captions, and the rows of every
  cue that carries a sound; the head of P/tools/CHANGES.md, which names what the tools still hold of
  Lesson 6's.
- P/tools/facts-check.py: `SOUNDS` holds every sound's notes, onsets and lengths (`--md` prints
  them). It is the one source for the notes; never type a note or an onset by hand.
- P/tools/mix.py, captions.py, chapters.py, sound-kit.mjs, sound-measure.py and sync-check.py:
  Lesson 6's engines, still with Lesson 6's sounds. P/tools/gen-root.py (its `MIX` switch): read
  it, do not run it (below).
- For reference only, Lesson 6's finished sound step: P6/review/sound-01/NOTES.md, P6/tools/mix.py
  and the numbers in P6/assets/audio/mix-report.json.

## The work
1. **The sung examples and the tone** (`sound_for` in mix.py): every sound cue in `cues.json`:
   `twinkle-col`, `siren`, `siren-trill`, `siren-ng`, `climb`, `band-notes`, `model-merc` and
   `model-tavi`.
   - Each voice and timbre exactly as FACTS 101 gives it: the "ooh" (its partials, lowpass and
     vibrato), Tavi's an octave up where FACTS says so, and the tone that is no voice. Each note is
     its own voice, so a repeated note is heard as two. A slide or siren glides as FACTS gives it.
   - The notes, glides, onsets and lengths are `facts-check.py`'s `SOUNDS`, read in code. Each
     sound's length must equal its cue's length on the cue sheet, or the run stops and names it.
   - A pause that is the viewer's turn (`turn` and any other FACTS names) is room tone only.
   - **Sound and picture from the same numbers.** Find where the scenes draw each sound's notes or
     path (the kit in `assets/lib/` and any scene that keeps its own note data). Read them in node,
     as `sound-kit.mjs` reads Lesson 6's kit, and check each sound's notes and onsets against
     `SOUNDS`. A difference stops the run and is named, with its file and line. Rewrite
     `sound-kit.mjs` for this film. Read the kit; never edit it.
   - Prove each sound: a pitch track (10 ms hop) against its notes or glide, with the cents error
     (max and RMS) per note, each onset against `SOUNDS`, and the vibrato's rate, depth and growth.
     Put it all in one table, and rewrite `sound-measure.py` for this film to make it.
2. **The bed and the silences** (FACTS 103): the quiet open fifth exactly where FACTS 103 puts it
   (the act transitions `act1` to `act5`, `sing`, `recap` and `next`, and the pauses it names), and
   silent under every line and every sound. Room tone runs under the whole film, and is all that
   sounds in the pauses FACTS 103 keeps for room tone only.
   - Lesson 6's beats are Lesson 6's. Give a beat a sound of its own only where this film's
     STORYBOARD rows give it one, and take its time from the rule its scene uses, never from a
     typed number.
3. **The effects and stings.** One soft whoosh per act change (the eight act marks). The title
   and end stings are Lesson 1's chimes exactly, the A major chord mix.py has. They are the
   series' sound, the same in Lessons 4 to 6, so do not transpose them to the E pad.
   - mix.py ends the pad at a chime's first note. Measure whether a chime's ring overlaps the
     pad's next swell. If it does, start that swell after the ring, and report it.
4. **No voice over a sound** (BRIEF § Audio). Check the cue sheet for any line that overlaps a
   sound or the viewer's turn, and name it. Do not move cues.
5. **The mix.** Balance the stems by loudness with the voice as the reference, as mix.py does,
   and change a target only for a reason you state.
   - Lesson 6's final film measured -16.0 LUFS integrated and -2.7 dBTP true peak (its range is in
     P6's measures). Match it unless you name a reason, so that the series plays at one level.
   - True peak at -1 dBTP or lower, with no clipping.
   - Write `assets/audio/full.wav`, `music-only.wav` (as mix.py defines it: what the effects are
     measured against) and the stems, as FLAC where no tool that reads them needs WAV, as Lesson 6
     did. Say what they weigh.
   - **Disk:** about 4 GB is free, shared with the kit pass and the films' uploads. Keep this
     step's new files under 600 MB. Never delete anything you did not make in this step.
6. **The captions and chapters.**
   - `captions.py`: this film's `WORDS`, `KEEP`, `SOUNDS`, `QUIET` and `SUNG`, from STORYBOARD
     § Sounds and captions and FACTS. Write `captions/lesson-07.en.srt` and `.vtt`, with the limits
     clean: 42 characters a line, two lines, at most 20 characters a second, the speaker named
     only when it changes.
   - `chapters.py`: this film's chapters by scene id, from the storyboard's scene table and the
     act marks, written to `captions/chapters.json` as Lesson 6's are.
7. **Measure**, to `P/review/sound-01/`:
   - `python3 SKILL_DIR/scripts/measure.py audio` (the effects against the music-only mix);
   - the full mix's integrated loudness, loudness range and true peak;
   - item 1's table;
   - the pad's windows against FACTS 103, and the silence (room tone only) in each pause it keeps
     for room tone.
8. **Picture against sound.** Rewrite `tools/sync-check.py` (read-only, Lesson 6's) for this film:
   it finds the frame where the picture shows each note (its bead, cell, light or path) and sets it
   against the note's onset in the sound.
   - Run it on the newest 60 fps lab clip of each scene that plays a sound, giving each clip's time
     against its scene file's. Where a scene's source is newer than its clip (the kit pass may
     change some), measure stills you render through `tools/lab.mjs` instead.
   - Any note whose light is more than 33 ms from its onset is a finding, named with its scene,
     cue and film time. Do not fix the picture.
   - The tool must run again, unchanged, on the film draft.
9. **Listening copies.** For each scene that plays a sound, mux the matching span of `full.wav`
   onto its newest 30 fps lab clip, copying the video stream (no re-render), into
   `renders/listen/`. Keep them small, and say which clip each used.

## Rules
- Every heavy job (synthesis, ffmpeg, measure.py, any render) goes through `$S/bin/heavy`, one at
  a time. Other agents render at the same time.
- Everything is synthesised in code. No downloaded music or sound, and no voice, music, image or
  video service.
- Never production. No attribution, emojis or model names in any file. Do not commit or push.
- Edit only: `tools/mix.py`, `captions.py`, `chapters.py`, `sound-kit.mjs`, `sound-measure.py`,
  `sync-check.py`; new read-only tools under `tools/`; `assets/audio/` (never `voice.wav`);
  `captions/`; `renders/listen/`; and `review/sound-01/`. Log every tool change in
  `tools/CHANGES.md`.
- Do not run `gen-root.py` and do not edit `index.html`. The lead switches the root to the full
  mix at the film draft, after the kit pass and the voices.
- Do not edit the scenes, the kit, the cues, `script.json`, `voice-takes/`, STORYBOARD, FACTS,
  HANDOFFS, BUILD-GUIDE, DECISIONS, LEAD-ANSWERS or KIT-PASS. Name any number a document should
  carry, and anything in the picture that does not match the sound, with its time.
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
