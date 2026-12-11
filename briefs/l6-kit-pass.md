# Brief: Lesson 6's film, the kit pass (after the five scene groups)

All fourteen scenes are finished: groups A to E have had their critic rounds and polish passes.
Over those rounds the lead sent a list of items "to the kit pass": the film kit's own fixes that
show on screen, the docs and board tools the scene builders were not allowed to touch, and local
builds that could move into the kit. You run that pass. Its first rule: no scene's picture
changes, except where an item below says it should, and every changed pixel is accounted for.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

## Read, lean (the model budget is tight)
- `$S/briefs/l6-film-scenes-common.md`: the series' rules, the standing calls and the Prove
  section.
- `P/LEAD-ANSWERS.md`, calls 110, 116 to 118, 120 to 124, 128 and 131 to 136. Each one sends
  something to the kit pass. Read only what each says about it.
- `P/lab/s01-cold-open/BUILD-NOTES.md` § For the kit pass, and `P/lab/s07-slide/BUILD-NOTES.md`
  § For the kit pass.
- The fix and polish sections of `P/lab/s10-sing/BUILD-NOTES.md` and
  `P/lab/s12-recap/BUILD-NOTES.md`, for the local builds of groups D and E.
- `P/BUILD-GUIDE.md` § Proving a scene; `P/tools/CHANGES.md`'s newest entries.

## Sort first
Write `P/KIT-PASS.md` before you change anything. List every item the reading turns up, sorted
three ways.

1. **On screen now:** a fix the film shows. They are:
   - the chapter cards' title fade, linear if it is shorter than 0.3 s (116, 121);
   - the ring timers at r 24 or more, for phones (131, 136), with clearance kept;
   - the matched cut's row lines snapped to whole pixels on both sides together: S11's last
     frame and S12's first (133);
   - the ghost line clipped at the hollow rings' edges (110), if S1 has not done it;
   - the board's 8c pulse, so that the board and the scene agree (122);
   - near-layer parallax under every slow push (124). Find each slow push in the film. If its
     near layer shows no parallax, give it the per-layer rates groups D and E use (132), or name
     the move a zoom in HANDOFFS.
   - **Seek order on every scene (120, 128).** Render one late frame first, then the same frame
     after two earlier frames, and compare. Where a scene fails, take its faded lines out of the
     paint, in the scene, as 120 does.
2. **Docs and board tools now:** HANDOFFS, STORYBOARD, BUILD-GUIDE and the board tools catch up
   with what is built. That covers:
   - A's and B's "For the kit pass" lists;
   - the stale counts and the dimmed-bead docs (117);
   - `assets/lib/frames.js`'s note of the old end push span (135).
   Every number comes from the scenes and tools as they stand, never from memory.
3. **Later, not in this pass:** moving the local builds into the kit. That covers:
   - `data-own` as `L.para`'s default;
   - D's lit guide row, voice-line switch, path riding the rows, the figures in `board.js` and
     the per-layer push rig;
   - E's `CUT_LINE_A` in `L.RECAP`, the tspan part lighting and `data-clear-skip` on
     `L.roomCut`'s ghost layers;
   - `L.typeLayer` re-laying text out after a scale change;
   - a faded line going out of the paint in the kit itself;
   - whether S1's ghost-line cut becomes `L.TUNE`'s default.
   These carry risk for this film and pay off only in the next one. List each in a new
   `P/KIT-HYGIENE.md`, with the files and lines it touches and how to prove it, for Lesson 7's
   first step.

If an item does not fit this sorting, or a fix would change a scene's picture in a way its item
does not name, stop that item and say so in the hand-back.

## Prove
- **Before any change**, render a baseline. For each of the fourteen scenes, take eight stills
  spread across the scene, plus the first and last frame of every cut, through `tools/lab.mjs`.
  Keep only what you need to compare against later: a hash per still, or reduced copies.
- **After the changes**, render the same set and compare. Every still that differs must be
  explained by an item in group 1, with a crop of before and after. A difference no item
  explains is a regression: fix it before you hand back.
- **For each group 1 item:** its numbers. These are the fade's curve and length, the rings'
  clearance, the rows' contrast on both sides of the cut, the push's layer rates or its renamed
  move, and the seek-order pixel differences per scene.
- **The checks**, on every scene a change touched:
  - the probe;
  - `tools/clearance.mjs`, 0 failures;
  - contrast;
  - fresh 60 and 30 fps clips with measure.py.
  And once for the film:
  - the root check (`hyperframes check`), 0 errors;
  - clock-lint, silent;
  - merc-tags `--check`;
  - `board-geom.py` and `board-sweep.py`, 0 failures.

## What you may change
- The kit in `P/assets/lib/` (back it up first into `$S/l6-pre-kit/`).
- The scene files, only where an item in group 1 needs it.
- `P/HANDOFFS.md`, `P/STORYBOARD.md` and `P/BUILD-GUIDE.md`, by exact replacement only. Never
  rewrite them whole.
- The board tools, to match.
- `P/KIT-PASS.md` and `P/KIT-HYGIENE.md`.
- Log every change in `P/tools/CHANGES.md`.
- Do not touch `script.json`, the cue sheet, `assets/audio/`, `captions/`, `FACTS.md`,
  `DECISIONS.md` or `LEAD-ANSWERS.md`. The sound step runs at the same time and owns the audio
  and the captions.

## Rules
- Every heavy job (browser, render, ffmpeg, frame loading) goes through `$S/bin/heavy`. Run long
  jobs in the background and wait for them.
- Keep `P/KIT-PASS.md` current as you go, so the pass can resume if a limit or a worker restart
  stops you.
- **Disk:** about 3 GB is free, it is shared, and the sound step writes about 1 GB now. Keep
  this pass's own files under 300 MB, and remove only files this pass made.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Hand back
- The sorted list, and what you did with each item.
- The regression comparison: how many stills, how many differ, and each difference with its
  item.
- The checks.
- What you put in `KIT-HYGIENE.md`.
- Anything you decided or could not do.
