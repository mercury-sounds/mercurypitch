# Brief: Lesson 6's film-draft-03 (the whole film, polished, for the owner's look)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

The film has had its two review rounds (critics F-01 and F-02) and the polish after the last
(LEAD-ANSWERS 145 and 146). No builder is editing now. This is the render the
owner watches. The hosts are still their draft passes, with a stopgap on the last two scenes
(LEAD-ANSWERS 135), and the voices are the scratch voices. Both are replaced later, so judge
neither. Lesson 5's draft brief (`$S/briefs/l5-film-draft-03.md`) did the same job, and its tools
are this film's.

## Steps
0. **The mix.** The polish ran the mix after its changes. Check that `assets/audio/full.wav` is
   newer than every scene file and than `tools/mix.py`. If it is not, run the sound step's
   rebuild sequence as `P/review/sound-01/NOTES.md` gives it, and report why.
1. **The root.**
   - Read `P/tools/gen-root.py`; it must leave every scene file as it is. Then run
     `MIX=full python3 tools/gen-root.py`, so the root plays `assets/audio/full.wav`.
   - Then run `merc-tags.py --check` over all scenes, and `check` (0 errors).
2. **The render.** Render the root (`index.html`) at 1920x1080 and 30 fps, through `$S/bin/heavy`
   (holding both slots), to `P/renders/film-draft-03.mp4`.
   - The film must be 531.54 s long. Give its frame count.
   - HyperFrames' own mix of the sound came out 0.85 dB low on draft-01, so mux `full.wav` onto
     the render with the video stream copied, to `P/renders/film-draft-03-full.mp4`, and
     measure that file.
   - Lesson 5's draft rendered frame 0 blank once, so check frame 0 against a snapshot of the root
     at 0. If it is blank, re-render.
3. **Measure.** Run `python3 SKILL_DIR/scripts/measure.py render` on it, to
   `P/review/film-03-measure/`. Report:
   - holds per 30 s and the longest hold, for the film and for each scene (`assets/scenes.js`);
   - every hold of 0.3 s or more, with its scene and the words around it;
   - the events;
   - the full mix's loudness and true peak.
4. **Every cut**, to `P/review/film-03/cuts/cuts.md`: one table with one row per cut, and the
   frames either side. Name any cut that does not hold the picture its HANDOFFS row says.
5. **Sound against picture.** Run the sound step's `tools/sync-check.py` on the draft (read it
   first). Report every note whose light is more than 33 ms from its onset. Draft-01's run
   flagged four notes where the tool caught other pixels (the hosts, other stretches); check
   any flag the same way, by region, before you call it a fault.
5b. **Against draft-02**, to `P/review/film-03/COMPARE.md`: holds per 30 s and the longest hold,
   for the film and for each scene, both drafts side by side; the events, each draft-02 event
   gone, moved or still there, and every new one with what it is.
6. **Contact sheets:**
   - one frame every 2 s, to `P/review/film-03/contact-sheet.jpg`;
   - a small one for the owner (one frame every 6 s, at most 2,000 px wide, JPEG), to
     `P/review/film-03/contact-sheet-small.jpg`.

## Rules
- Every heavy job goes through `$S/bin/heavy`, one at a time.
- **Disk is short: about 3 GB free.** During draft-01's render it fell to 0.75 GB, because
  HyperFrames' extract cache took 2.5 GB of host frames.
  - So keep the frames in memory, as Lesson 5's final render did. Read
    `$S/l5film/lab/final-run/render-final.sh` first.
  - Render with `--frames-cache-dir=/dev/shm/l6-d03-extract` and
    `HYPERFRAMES_EXTRACT_CACHE_MAX_MB=8192`.
  - Remove `/dev/shm/l6-d03-extract` when the render ends, a failed render included (a trap on
    exit).
  - `/dev/shm` holds 16 GB, and the machine has about 14 GB free.
  - Note the entries in `/tmp/hyperframes-extract-cache-0` before you render. Afterwards remove
    only the entries your render added there, if any (`$S/l6-kit-pass/bin/clips.sh` shows how).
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
