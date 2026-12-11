# Brief: Lesson 6's film-draft-02 (the whole film again, after the film fix round)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

Film-draft-01 (`P/renders/film-draft-01-full.mp4`) had its first film review round (critic
F-01), and the film fix round has made the lead's call 141 on both halves of the film
(LEAD-ANSWERS 141 and 142, and the side B call after them). No builder is editing now. This is
the second render of the whole film, for the film's last review round (F-02). The hosts are still their draft passes, with a stopgap on the last two scenes
(LEAD-ANSWERS 135), and the voices are the scratch voices. Both are replaced later, so judge
neither. Lesson 5's draft brief (`$S/briefs/l5-film-draft-02.md`) did the same job, and its tools
are this film's.

## Steps
0. **The mix, again.** Call 141 raises the sung examples by 2 dB (`tools/mix.py`'s target, already
   changed). Run the sound step's rebuild sequence as `P/review/sound-01/NOTES.md` and its
   hand-back give it (read each tool first): `facts-check.py`, `mix.py` (it runs
   `sound-kit.mjs` first and stops on any sound or picture difference: report one, do not fix
   it), `captions.py`, `chapters.py` and `sound-measure.py`. Report the stems' levels and the
   full mix's loudness and true peak against the sound step's.
1. **The root.**
   - Read `P/tools/gen-root.py`; it must leave every scene file as it is. Then run
     `MIX=full python3 tools/gen-root.py`, so the root plays `assets/audio/full.wav`.
   - Then run `merc-tags.py --check` over all scenes, and `check` (0 errors).
2. **The render.** Render the root (`index.html`) at 1920x1080 and 30 fps, through `$S/bin/heavy`
   (holding both slots), to `P/renders/film-draft-02.mp4`.
   - The film must be 531.54 s long. Give its frame count.
   - HyperFrames' own mix of the sound came out 0.85 dB low on draft-01, so mux `full.wav` onto
     the render with the video stream copied, to `P/renders/film-draft-02-full.mp4`, and
     measure that file.
   - Lesson 5's draft rendered frame 0 blank once, so check frame 0 against a snapshot of the root
     at 0. If it is blank, re-render.
3. **Measure.** Run `python3 SKILL_DIR/scripts/measure.py render` on it, to
   `P/review/film-02-measure/`. Report:
   - holds per 30 s and the longest hold, for the film and for each scene (`assets/scenes.js`);
   - every hold of 0.3 s or more, with its scene and the words around it;
   - the events;
   - the full mix's loudness and true peak.
4. **Every cut**, to `P/review/film-02/cuts/cuts.md`: one table with one row per cut, and the
   frames either side. Name any cut that does not hold the picture its HANDOFFS row says.
5. **Sound against picture.** Run the sound step's `tools/sync-check.py` on the draft (read it
   first). Report every note whose light is more than 33 ms from its onset. Draft-01's run
   flagged four notes where the tool caught other pixels (the hosts, other stretches); check
   any flag the same way, by region, before you call it a fault.
5b. **Against draft-01**, to `P/review/film-02/COMPARE.md`: holds per 30 s and the longest hold,
   for the film and for each scene, both drafts side by side; the events, each draft-01 event
   gone, moved or still there, and every new one with what it is.
6. **Contact sheets:**
   - one frame every 2 s, to `P/review/film-02/contact-sheet.jpg`;
   - a small one for the owner (one frame every 6 s, at most 2,000 px wide, JPEG), to
     `P/review/film-02/contact-sheet-small.jpg`.

## Rules
- Every heavy job goes through `$S/bin/heavy`, one at a time. Disk is short (about 4 GB free).
  HyperFrames' shared extract cache (`/tmp/hyperframes-extract-cache-0`) gains an entry per host
  video on every render; the kit pass found 3.8 GB of its own there. Note the cache's entries
  before your render, and afterwards remove only the entries your render added (as the kit
  pass's `bin/clips.sh` does; read it).
  Keep only the draft, the measure folder, the cuts' frames and the two sheets. Remove only files
  you made.
- Edit nothing in the scenes, the kit, the passes or the documents; the audio only through the
  rebuild sequence of step 0. If something is
  wrong, name it with its time and a crop; do not fix it.
- Never production. No voice, image, video or music service. No attribution, emojis or model
  names in any file. Do not commit or push.

## Hand back
- The mix's numbers (step 0).
- The film's length and frame count, and the frame-0 check.
- `check`'s result.
- measure.py's summary: holds per 30 s, the longest, the events and loudness, and COMPARE.md's
  main lines.
- The cuts table's path, and any cut that does not hold.
- The sync check's findings.
- The contact sheets' paths.
- Anything that did not go as written.
